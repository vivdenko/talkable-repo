#!/usr/bin/env python3
"""Check builder (agents-door) prospects.

Usage:
    python3 prospects/check_site.py prospects/builder_candidates.csv prospects/builder_checked.csv

The input CSV needs a `url` column; an optional `signup_url` column is checked too.
For each product it records:
  - the site answers (HTTP status, final URL)
  - waitlist / request-access / invite-gate wording
  - auth stack hints (skill.md documents Supabase, Auth.js/next-auth, better-auth)
  - referral, waitlist or affiliate tools already on the page
  - referral wording already on the page ("refer a friend", "invite friends")
  - whether the HTML is a near-empty JS shell (then text checks are unreliable: check by hand)
"""
import csv
import datetime as dt
import re
import sys
from concurrent.futures import ThreadPoolExecutor

from fetch import fetch, normalize

WAITLIST = ["waitlist", "wait list", "request access", "early access", "invite-only", "invite only",
            "invite code", "get an invite", "beta access", "join the beta", "private beta"]
AUTH = {
    "Supabase": ["supabase.co", "supabase"],
    "Auth.js / next-auth": ["next-auth", "authjs", "/api/auth/"],
    "better-auth": ["better-auth"],
    "Clerk": ["clerk.com", "clerk.accounts", "__clerk"],
    "Firebase": ["firebaseapp.com", "firebase"],
    "Auth0": ["auth0.com"],
}
TOOLS = {
    "GrowSurf": ["growsurf"],
    "Viral Loops": ["viral-loops", "viralloops"],
    "GetWaitlist": ["getwaitlist"],
    "LaunchList": ["launchlist"],
    "Waitlister": ["waitlister"],
    "Rewardful": ["rewardful"],
    "Dub": ["dub.co", "dubcdn"],
    "FirstPromoter": ["firstpromoter"],
    "ReferralHero": ["referralhero"],
    "Prefinery": ["prefinery"],
    "Talkable": ["talkable"],
}
REFERRAL_TEXT = ["refer a friend", "invite friends", "invite your friends", "referral program",
                 "referral link", "earn credits", "give $", "get $"]
FRAMEWORK = {"Next.js": ["/_next/"], "Lovable": ["lovable"], "Framer": ["framerusercontent"],
             "Webflow": ["webflow"], "Bubble": ["bubble.io"]}
NEW_COLS = ["final_url", "http_status", "waitlist_signals", "auth_hints", "tools_detected",
            "referral_text_found", "talkable_detected", "framework_hints", "js_shell", "checked_at", "error"]


def hits(low: str, table: dict) -> list:
    return [name for name, keys in table.items() if any(k in low for k in keys)]


def visible_text_len(html: str) -> int:
    text = re.sub(r"<script.*?</script>|<style.*?</style>|<[^>]+>", " ", html, flags=re.S | re.I)
    return len(" ".join(text.split()))


def check(row: dict) -> dict:
    out = dict(row)
    out.update({c: "" for c in NEW_COLS})
    out["checked_at"] = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    pages = [normalize(row.get("url", ""))]
    if row.get("signup_url"):
        pages.append(normalize(row["signup_url"]))
    html_all, errors = "", []
    for i, url in enumerate(p for p in pages if p):
        status, final_url, html, err = fetch(url)
        if i == 0:
            out["http_status"], out["final_url"] = status, final_url
        if err:
            errors.append(err)
        html_all += "\n" + html
    out["error"] = "; ".join(errors)
    low = html_all.lower()
    out["waitlist_signals"] = "; ".join(w for w in WAITLIST if w in low) or "none found"
    out["auth_hints"] = "; ".join(hits(low, AUTH)) or "unknown"
    tools = hits(low, TOOLS)
    out["tools_detected"] = "; ".join(t for t in tools if t != "Talkable") or "none found"
    out["talkable_detected"] = "yes" if "Talkable" in tools else "no"
    out["referral_text_found"] = "; ".join(t for t in REFERRAL_TEXT if t in low) or "none found"
    out["framework_hints"] = "; ".join(hits(low, FRAMEWORK)) or "unknown"
    out["js_shell"] = "yes" if html_all and visible_text_len(html_all) < 200 else "no"
    return out


def main(src: str, dst: str) -> None:
    with open(src, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    with ThreadPoolExecutor(max_workers=8) as pool:
        results = list(pool.map(check, rows))
    cols = (list(rows[0].keys()) + [c for c in NEW_COLS if c not in rows[0]]) if rows else NEW_COLS
    with open(dst, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows(results)
    live = [r for r in results if r["http_status"] == 200]
    wait = [r for r in live if r["waitlist_signals"] != "none found"]
    tools = [r for r in live if r["tools_detected"] != "none found"]
    shell = [r for r in live if r["js_shell"] == "yes"]
    print(f"checked {len(results)} | live {len(live)} | waitlist/invite wording {len(wait)} | "
          f"referral or waitlist tool found {len(tools)} | JS shell, check by hand {len(shell)}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
