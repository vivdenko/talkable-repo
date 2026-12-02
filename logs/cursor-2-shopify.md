# Cursor 2 — Shopify prospector log

| time (Kyiv) | step | tool or script | output file | counts | problems / fixes |
|---|---|---|---|---|---|
| 13:46 | start blocked | Read prompts in talkable-test | — | 0 | `prompts/` missing in talkable-test; found prompt at `~/talkable-repo/prompts/02-cursor-2-shopify.md` |
| 13:50 | read brief | Read AGENTS.md + context.md | — | — | Working in talkable-repo per AGENTS.md |
| 13:51 | source switch candidates | WebFetch App Store reviews (ReferralCandy, Smile, Snowball, UpPromote, Yotpo/swell) + WebSearch for store domains + curl URL probe | prospects/shopify_candidates.csv | 46 candidates | WebFetch yotpo-loyalty URL 404 → used apps.shopify.com/swell; some review names (Dose, SauceyQuestions, Stay Gold, WagWell) needed domain guessing — logged in note; excluded non-US/UK/CA/AU (Peru, HK, Singapore, Mexico, Netherlands, Spain, Israel) |
| 13:51 | commit candidates | git | prospects/shopify_candidates.csv, logs/cursor-2-shopify.md | 46 | — |
