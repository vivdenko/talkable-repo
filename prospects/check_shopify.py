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
"""
import csv
import datetime as dt
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urlparse

from fetch import fetch, normalize, root

APPS = {
    "ReferralCandy": ["referralcandy"],
    "Smile.io": ["smile.io", "sweettooth"],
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
NEW_COLS = ["final_url", "http_status", "is_shopify", "shopify_signal",
            "last_product_update", "days_since_update", "apps_detected",
            "talkable_detected", "checked_at", "error"]


def detect_apps(html: str) -> list:
    low = html.lower()
    return [name for name, keys in APPS.items() if any(k in low for k in keys)]


def last_update(products: list):
    stamps = [p.get("updated_at") or p.get("published_at") for p in products]
    stamps = [s for s in stamps if s]
    if not stamps:
        return None
    return max(dt.datetime.fromisoformat(s.replace("Z", "+00:00")) for s in stamps)


def check(row: dict) -> dict:
    out = dict(row)
    out.update({c: "" for c in NEW_COLS})
    out["checked_at"] = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    url = normalize(row.get("url", ""))
    if not url:
        out["error"] = "no url"
        return out
    status, final_url, html, err = fetch(url)
    out["http_status"], out["final_url"] = status, final_url
    if err:
        out["error"] = err
        return out
    signals = []
    low = html.lower()
    if "cdn.shopify.com" in low or "shopify.theme" in low:
        signals.append("shopify cdn in html")
    p_status, _, body, p_err = fetch(root(final_url or url) + "/products.json?limit=250")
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
        out["days_since_update"] = (dt.datetime.now(dt.timezone.utc) - last).days
    apps = detect_apps(html)
    out["apps_detected"] = "; ".join(a for a in apps if a != "Talkable") or "none found"
    out["talkable_detected"] = "yes" if "Talkable" in apps else "no"
    return out


def main(src: str, dst: str) -> None:
    with open(src, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    with ThreadPoolExecutor(max_workers=8) as pool:
        results = list(pool.map(check, rows))
    cols = list(rows[0].keys()) + [c for c in NEW_COLS if c not in rows[0]] if rows else NEW_COLS
    with open(dst, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows(results)
    live = [r for r in results if r["http_status"] == 200]
    shop = [r for r in live if r["is_shopify"] == "yes"]
    stale = [r for r in shop if r["days_since_update"] != "" and int(r["days_since_update"]) > 90]
    tk = [r for r in results if r["talkable_detected"] == "yes"]
    with_app = [r for r in shop if r["apps_detected"] != "none found"]
    print(f"checked {len(results)} | live {len(live)} | on Shopify {len(shop)} | "
          f"stale >90d {len(stale)} | Talkable found {len(tk)} | referral/loyalty app found {len(with_app)}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
