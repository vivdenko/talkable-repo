#!/usr/bin/env python3
"""Check Shopify prospects.

Usage:
    python3 prospects/check_shopify.py prospects/shopify_candidates.csv prospects/shopify_checked.csv

The input CSV needs a `url` column; other columns are carried through.
For each site it checks:
  - the site answers (HTTP status, final URL after redirects)
  - it runs on Shopify (/products.json answers with products, or Shopify CDN in the HTML)
  - when a product was last updated (activity signal)
  - which referral or loyalty apps load on the storefront (script names in the HTML)
  - program pages: /apps/loyalty/rewards, /pages/rewards, /pages/referral, /pages/affiliate,
    plus footer links whose text contains refer / reward / affiliate
"""
import csv
import datetime as dt
import json
import os
import re
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlparse

from fetch import fetch, normalize, root

APPS = {
    "ReferralCandy": ["referralcandy"],
    "Smile.io": ["smile.io", "sweettooth", "js.smile.io", "#smile-"],
    "Yotpo": ["yotpo"],
    "Social Snowball": ["socialsnowball", "social-snowball"],
    "UpPromote": ["uppromote"],
    "Friendbuy": ["friendbuy"],
    "LoyaltyLion": ["loyaltylion"],
    "Rivo": ["rivo.io"],
    "Referral Rock": ["referralrock"],
    "Growave": ["growave"],
    "Talkable": ["talkable"],
}
EXTRA_PATHS = [
    "/apps/loyalty/rewards",
    "/pages/rewards",
    "/pages/referral",
    "/pages/affiliate",
]
# Require program context so Smile/Yotpo i18n ("This offer is no longer available") is ignored.
CLOSED_PATTERNS = [
    re.compile(
        r"(affiliate|referral|rewards?)\s+program.{0,60}(has ended|no longer|shut down|discontinued)",
        re.I | re.S,
    ),
    re.compile(
        r"(has ended|no longer|shut down|discontinued).{0,60}(affiliate|referral)\s+program",
        re.I | re.S,
    ),
    re.compile(r"codes?\s+(have\s+)?(stopped|no longer)\s+work", re.I),
    re.compile(r"(affiliate|referral)\s+(program\s+)?(has\s+)?(ended|been\s+discontinued|shut\s+down)", re.I),
]
FOOTER_TEXT_RE = re.compile(r"(refer|reward|affiliate)", re.I)
NEW_COLS = ["final_url", "http_status", "is_shopify", "shopify_signal",
            "last_product_update", "days_since_update", "apps_detected",
            "talkable_detected", "proof", "program_status", "checked_at", "error"]
PROOF_DIR = Path(__file__).resolve().parent / "proof"


class LinkParser(HTMLParser):
    """Collect (href, link_text) pairs from HTML."""

    def __init__(self):
        super().__init__()
        self.links = []
        self._href = None
        self._parts = []

    def handle_starttag(self, tag, attrs):
        if tag.lower() != "a":
            return
        href = dict(attrs).get("href")
        if href:
            self._href = href
            self._parts = []

    def handle_data(self, data):
        if self._href is not None:
            self._parts.append(data)

    def handle_endtag(self, tag):
        if tag.lower() == "a" and self._href is not None:
            text = " ".join(self._parts).strip()
            self.links.append((self._href, text))
            self._href = None
            self._parts = []


def detect_apps(html: str) -> list:
    low = html.lower()
    found = []
    for name, keys in APPS.items():
        for k in keys:
            if k in low:
                found.append((name, k))
                break
    return found


def last_update(products: list):
    stamps = [p.get("updated_at") or p.get("published_at") for p in products]
    stamps = [s for s in stamps if s]
    if not stamps:
        return None
    return max(dt.datetime.fromisoformat(s.replace("Z", "+00:00")) for s in stamps)


def domain_slug(url: str) -> str:
    host = urlparse(url).netloc.lower()
    if host.startswith("www."):
        host = host[4:]
    return re.sub(r"[^a-z0-9.-]+", "_", host) or "unknown"


def snippet_around(html: str, needle: str, width: int = 200) -> str:
    low = html.lower()
    i = low.find(needle.lower())
    if i < 0:
        return ""
    start = max(0, i - width // 2)
    end = min(len(html), i + len(needle) + width // 2)
    return re.sub(r"\s+", " ", html[start:end]).strip()


def closed_hits(html: str) -> list:
    hits = []
    for pat in CLOSED_PATTERNS:
        m = pat.search(html)
        if m:
            hits.append(re.sub(r"\s+", " ", m.group(0)).strip()[:80])
    return hits


def footer_program_links(base_url: str, html: str) -> list:
    parser = LinkParser()
    try:
        parser.feed(html)
    except Exception:  # noqa: BLE001
        return []
    out = []
    seen = set()
    for href, text in parser.links:
        if not href or not FOOTER_TEXT_RE.search(text or ""):
            continue
        full = urljoin(base_url + "/", href)
        if full in seen:
            continue
        # Prefer same-host links
        if urlparse(full).netloc and urlparse(full).netloc != urlparse(base_url).netloc:
            continue
        seen.add(full)
        out.append((full, text.strip()[:80]))
    return out


def save_proof(domain: str, blocks: list) -> None:
    PROOF_DIR.mkdir(parents=True, exist_ok=True)
    path = PROOF_DIR / f"{domain}.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n\n".join(blocks))
        f.write("\n")


def check(row: dict) -> dict:
    out = dict(row)
    out.update({c: "" for c in NEW_COLS})
    checked = dt.datetime.now(dt.timezone.utc)
    checked_s = checked.strftime("%Y-%m-%d %H:%M UTC")
    checked_day = checked.date().isoformat()
    out["checked_at"] = checked_s
    url = normalize(row.get("url", ""))
    if not url:
        out["error"] = "no url"
        return out

    status, final_url, html, err = fetch(url)
    out["http_status"], out["final_url"] = status, final_url
    if status == 429:
        out["error"] = "couldn't check (rate-limited)"
        return out
    if err and not html:
        out["error"] = err
        return out

    base = root(final_url or url)
    pages = [(final_url or url, html)]

    # Extra fixed paths
    for path in EXTRA_PATHS:
        p_status, p_final, p_html, p_err = fetch(base + path)
        if p_status == 429:
            out["error"] = "couldn't check (rate-limited)"
            # keep whatever we already have
            continue
        if p_status == 200 and p_html and not p_err:
            pages.append((p_final or (base + path), p_html))

    # Footer / nav links that look like program pages
    for link_url, _text in footer_program_links(base, html):
        if any(link_url.rstrip("/") == u.rstrip("/") for u, _ in pages):
            continue
        p_status, p_final, p_html, p_err = fetch(link_url)
        if p_status == 429:
            out["error"] = "couldn't check (rate-limited)"
            continue
        if p_status == 200 and p_html and not p_err:
            pages.append((p_final or link_url, p_html))

    signals = []
    home_low = html.lower()
    if "cdn.shopify.com" in home_low or "shopify.theme" in home_low:
        signals.append("shopify cdn in html")
    p_status, _, body, p_err = fetch(base + "/products.json?limit=250")
    products = []
    if p_status == 200 and not p_err:
        try:
            products = json.loads(body).get("products", [])
            signals.append("products.json")
        except (ValueError, AttributeError):
            pass
    out["is_shopify"] = "yes" if signals else "no"
    out["shopify_signal"] = "; ".join(signals)
    last = last_update(products)
    if last:
        out["last_product_update"] = last.date().isoformat()
        out["days_since_update"] = (checked - last).days

    app_names = []
    proofs = []
    proof_blocks = []
    closed = []
    for page_url, page_html in pages:
        for name, matched in detect_apps(page_html):
            if name not in app_names:
                app_names.append(name)
            proof = f'matched="{matched}" on={page_url} checked={checked_day}'
            if proof not in proofs:
                proofs.append(proof)
            snip = snippet_around(page_html, matched, 200)
            if snip:
                proof_blocks.append(f"## {name} | {matched}\nURL: {page_url}\nDATE: {checked_day}\n{snip}")
        for phrase in closed_hits(page_html):
            closed.append(f'matched="{phrase}" on={page_url} checked={checked_day}')
            snip = snippet_around(page_html, phrase, 200)
            if snip:
                proof_blocks.append(f"## CLOSED | {phrase}\nURL: {page_url}\nDATE: {checked_day}\n{snip}")

    out["apps_detected"] = "; ".join(a for a in app_names if a != "Talkable") or "none found"
    out["talkable_detected"] = "yes" if "Talkable" in app_names else "no"
    out["proof"] = " | ".join(proofs)
    if closed:
        out["program_status"] = "closed: " + " | ".join(closed)
    else:
        out["program_status"] = "active" if app_names else ""

    if proof_blocks:
        save_proof(domain_slug(base), proof_blocks)
    return out


def main(src: str, dst: str) -> None:
    with open(src, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    results = [None] * len(rows)

    def run_one(idx_row):
        idx, row = idx_row
        return idx, check(row)

    with ThreadPoolExecutor(max_workers=2) as pool:
        futs = []
        for i, row in enumerate(rows):
            if i > 0:
                time.sleep(2)
            futs.append(pool.submit(run_one, (i, row)))
        for fut in as_completed(futs):
            idx, result = fut.result()
            results[idx] = result

    cols = list(rows[0].keys()) + [c for c in NEW_COLS if c not in rows[0]] if rows else NEW_COLS
    with open(dst, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        w.writerows(results)

    live = [r for r in results if str(r.get("http_status")) == "200"]
    rate = [r for r in results if str(r.get("http_status")) == "429"
            or "rate-limited" in (r.get("error") or "")]
    shop = [r for r in live if r.get("is_shopify") == "yes"]
    stale = [r for r in shop if r.get("days_since_update") != "" and str(r.get("days_since_update")).isdigit()
             and int(r["days_since_update"]) > 90]
    tk = [r for r in results if r.get("talkable_detected") == "yes"]
    with_app = [r for r in shop if r.get("apps_detected") not in ("", "none found")]
    closed = [r for r in results if str(r.get("program_status", "")).startswith("closed")]
    print(f"checked {len(results)} | live {len(live)} | on Shopify {len(shop)} | "
          f"stale >90d {len(stale)} | Talkable found {len(tk)} | referral/loyalty app found {len(with_app)} | "
          f"rate-limited {len(rate)} | closed-program flag {len(closed)}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
