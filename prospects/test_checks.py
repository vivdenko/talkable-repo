"""Offline tests for the check scripts: fetch() is replaced with canned pages.

Run: python3 prospects/test_checks.py
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_shopify  # noqa: E402
import check_site  # noqa: E402

SHOP_HTML = '<html><script src="https://cdn.shopify.com/s/x.js"></script><script src="https://js.referralcandy.com/a.js"></script></html>'
PRODUCTS = json.dumps({"products": [{"updated_at": "2026-11-20T10:00:00-05:00"}, {"updated_at": "2025-01-01T00:00:00Z"}]})
BUILDER_HTML = ('<html><script src="/_next/static/a.js"></script><script>var s="https://abc.supabase.co"</script>'
                '<h1>Join the waitlist</h1><p>' + 'word ' * 60 + '</p></html>')


def fake_fetch(url):
    if url.endswith("/products.json?limit=250"):
        return (200, url, PRODUCTS, "") if "shop" in url else (404, url, "", "")
    if any(url.endswith(p) for p in (
        "/apps/loyalty/rewards", "/pages/rewards", "/pages/referral", "/pages/affiliate"
    )):
        return 404, url, "", ""
    if "dead" in url:
        return ("", "", "", "ConnectionError: refused")
    if "shop" in url:
        return 200, url, SHOP_HTML, ""
    return 200, url, BUILDER_HTML, ""


check_shopify.fetch = fake_fetch
check_site.fetch = fake_fetch

r = check_shopify.check({"url": "shop.example.com"})
assert r["is_shopify"] == "yes" and "products.json" in r["shopify_signal"], r
assert r["apps_detected"] == "ReferralCandy" and r["talkable_detected"] == "no", r
assert r["last_product_update"] == "2026-11-20", r
assert 'matched="referralcandy"' in r["proof"], r
assert r["program_status"] == "active", r

r = check_shopify.check({"url": "dead.example.com"})
assert r["error"].startswith("ConnectionError") and r["is_shopify"] == "", r

r = check_site.check({"url": "app.example.com"})
assert "waitlist" in r["waitlist_signals"] and "Supabase" in r["auth_hints"], r
assert r["framework_hints"] == "Next.js" and r["tools_detected"] == "none found", r
assert r["js_shell"] == "no", r

print("all offline checks passed")
