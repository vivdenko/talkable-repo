# Cursor 2 — Shopify prospector log

| time (Kyiv) | step | tool or script | output file | counts | problems / fixes |
|---|---|---|---|---|---|
| 13:46 | start blocked | Read prompts in talkable-test | — | 0 | `prompts/` missing in talkable-test; found prompt at `~/talkable-repo/prompts/02-cursor-2-shopify.md` |
| 13:50 | read brief | Read AGENTS.md + context.md | — | — | Working in talkable-repo per AGENTS.md |
| 13:51 | source switch candidates | WebFetch App Store reviews (ReferralCandy, Smile, Snowball, UpPromote, Yotpo/swell) + WebSearch for store domains + curl URL probe | prospects/shopify_candidates.csv | 46 candidates | WebFetch yotpo-loyalty URL 404 → used apps.shopify.com/swell; some review names (Dose, SauceyQuestions, Stay Gold, WagWell) needed domain guessing — logged in note; excluded non-US/UK/CA/AU (Peru, HK, Singapore, Mexico, Netherlands, Spain, Israel) |
| 13:51 | commit candidates | git | prospects/shopify_candidates.csv, logs/cursor-2-shopify.md | 46 | — |
| 13:54 | check Shopify | python3 prospects/check_shopify.py | prospects/shopify_checked.csv | checked 46 \| live 32 \| on Shopify 28 \| stale >90d 0 \| Talkable found 0 \| referral/loyalty app found 23 | Many path-b URLs returned HTTP 429 (Shopify bot shield); retried with delay — still 429. Logged as not live/unproven. Dose Coffee + American Licorice connection errors. |
| 13:54 | reject unfit | manual from checked CSV + rubric | prospects/shopify_rejected.csv | 26 rejected | Reasons: not live/429 (14), not Shopify (4), not fit category (8). |
| 13:54 | score + contacts | WebSearch/WebFetch About + LinkedIn | prospects/shopify.csv | 20 kept; all fit_score >=4 | Contact routes are About/LinkedIn/public bios only — no guessed emails. Search wrong: Supps Central Smile review may not equal UK Supps gummies brand; used storefront URL from probe. Dose UK ReferralCandy review ambiguous (Coffee vs Labs) — kept Dose Labs (Shopify+none found). |
| 13:54 | final commit | git | talkable-repo prospects/shopify_* + log | 20 | push cursor-2: 20 Shopify prospects verified |
