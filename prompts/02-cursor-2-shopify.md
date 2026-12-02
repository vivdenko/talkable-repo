# Cursor 2: Shopify prospector

Paste into a new Cursor Agent chat, opened on this repo, with web search on.

```text
Read AGENTS.md and context.md first. You are Cursor 2, the Shopify prospector.
Goal: about 40 candidate Shopify brands, keep the best 20.

1. Source candidates and save them to prospects/shopify_candidates.csv
   (columns: url, company, source, source_url, note):
   a) Switch candidates: Shopify App Store reviews of ReferralCandy, Smile.io, Yotpo,
      Social Snowball and UpPromote show the reviewing store's name and country.
      Take US, UK, CA and AU stores from reviews dated 2025-2026, then find each store's website.
   b) Repeat-purchase brands with no referral app: supplements, coffee, skincare,
      pet food, apparel basics. Prefer independent brands, roughly $1-20M revenue.
   Commit: "cursor-2: candidates sourced".
2. Run: python3 prospects/check_shopify.py prospects/shopify_candidates.csv prospects/shopify_checked.csv
   Paste the summary line it prints into your log.
3. Reject (write to prospects/shopify_rejected.csv with url, company, reason):
   not live, not on Shopify, Talkable detected, no product update in 90+ days, not a fit by the rubric.
4. For the rest: open the site, find a founder or marketing lead and ONE public contact route
   (About page, LinkedIn or X profile URL, or the site's contact page). Never guess emails.
5. Score with the rubric in context.md. Keep the best 20 in prospects/shopify.csv using the output
   columns in context.md. door = Shopify. current_alternative = apps_detected from the check.
6. Log every step with counts in logs/cursor-2-shopify.md, including what the search got wrong.
   Commit and push: "cursor-2: 20 Shopify prospects verified".
```
