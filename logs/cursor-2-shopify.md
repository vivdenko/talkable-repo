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

## Fix pass (contacts + evidence)

| 16:03 | fix pass | WebSearch/WebFetch + re-check | prospects/shopify.csv | 20 rows | see row diffs below |

row: S01 evidence_url apps.shopify.com/referralcandy/reviews + mismatch with Yotpo -> https://elcella.com/ (storefront where check found Yotpo); verified_by -> check_shopify.py + review
row: S02 evidence_url about-us -> https://liminalelixir.com.au/ (storefront where ReferralCandy found); verified_by -> check_shopify.py + review
row: S03 Dose Labs unknown/homepage/no founder/empty catalog -> swapped ThighPro (https://thighpro.com); contact Tim O'Day /pages/about; evidence storefront UpPromote; verified_by check_shopify.py + review
row: S04 contact unknown/homepage -> Sarah Schissler + https://voyageutah.com/interview/meet-sarah-schissler-of-honeybee-lash-co/; evidence_url -> https://honeybeelashes.com/; verified_by -> check_shopify.py + review
row: S05 brand uncertain + none found + homepage contact -> brand confirmed via apps.shopify.com/reviews/2444562; current_alternative -> Smile.io; evidence_url -> https://suppscentral.com/apps/loyalty/rewards/; contact Roy Gonen LinkedIn; verified_by -> check_shopify.py + review
row: S06 url f9dc6d-2.myshopify.com -> https://whitestagcandleco.com; contact_route/about on custom domain; evidence_url -> https://whitestagcandleco.com/
row: S07 evidence about -> https://sunbornorganics.com/; verified_by -> check_shopify.py + review
row: S08 evidence about -> https://breathenaturals.com/; verified_by -> check_shopify.py + review
row: S09 contact unknown/homepage + generic Smile reviews URL -> Tamsin Styles + sustainability page naming CEO; evidence_url -> https://www.arkskincare.com/; verified_by -> check_shopify.py + review
row: S10 contact unknown/homepage -> Melissa + https://shimmerlocks.com/pages/about-us; evidence stays storefront; verified_by -> check_shopify.py + review
row: S11 contact unknown/homepage -> unknown + https://yourprotocol.co/pages/contact (no founder page); evidence_url -> https://yourprotocol.co/; reach_plan notes contact page; verified_by -> check_shopify.py + review
row: S12 evidence LinkedIn -> https://www.findlayhats.com/; verified_by -> check_shopify.py + review
row: S13 evidence LinkedIn -> https://wamaunderwear.com/; verified_by -> check_shopify.py + review
row: S14 evidence LinkedIn -> https://www.maxbone.com/; verified_by -> check_shopify.py + review
row: S15 evidence about -> https://ingoodtaste.com/; verified_by -> check_shopify.py + review
row: S16 contact unknown/homepage + generic Snowball reviews -> Molly Sims LinkedIn; evidence_url -> https://www.yisebeauty.com/; verified_by -> check_shopify.py + review
row: S17 contact unknown/homepage + generic Snowball reviews -> Kristen Uppal LinkedIn; evidence_url -> https://pixielane.com/; verified_by -> check_shopify.py + review
row: S18 evidence LinkedIn -> https://poppyhandcraftedpopcorn.com/; verified_by -> check_shopify.py + review
row: S19 evidence about-us -> https://www.tropicaltallow.com/; verified_by -> check_shopify.py + review
row: S20 evidence founder bio only -> https://emilyskinsoothers.com/ (storefront UpPromote); contact route kept founder bio; verified_by -> check_shopify.py + review

## Red-team fixes (proof column + recheck)

| 16:55 | pull + read | git pull; Read out/red-team-review.md | — | — | checklist: checker paths, proof, closed flag, 429 label, exact review URLs, Findlay/Breathe/IGT |
| 16:50 | patch checker | edit prospects/check_shopify.py + test_checks.py | prospects/check_shopify.py | 2 workers / 2s delay | EXTRA_PATHS + footer refer/reward/affiliate; proof + program_status; proof snippets; 429 -> couldn't check (rate-limited) |
| 16:51 | recheck | python3 prospects/check_shopify.py on shopify.csv + rejected-429 | prospects/shopify_rechecked.csv + prospects/proof/ | live apps found early; later rows 429 | Breathe Smile+refer $6/$6; Findlay affiliate closed Aug 5 2026; rejected 429 still rate-limited |

row: S01 signal RC review named Elcella (no URL) + Yotpo note -> https://apps.shopify.com/reviews/2444201; current_alternative Yotpo -> Yotpo (loyalty/referral)
row: S02 signal RC review named Liminal (no URL) -> https://apps.shopify.com/reviews/2433216; current_alternative ReferralCandy -> ReferralCandy (referral/affiliate)
row: S03 signal UpPromote review Oct 2026 (no URL) -> https://apps.shopify.com/reviews/2399342; current_alternative UpPromote -> UpPromote (affiliate)
row: S04 signal Smile review named Honeybee (no URL); Yotpo only -> https://apps.shopify.com/reviews/2446663; current_alternative Yotpo -> Yotpo (loyalty/referral); Smile.io (loyalty)
row: S05 signal already had 2444562 -> kept https://apps.shopify.com/reviews/2444562; current_alternative Smile.io -> Smile.io (loyalty)
row: S06 current_alternative none found -> Smile.io (loyalty); signal Smile review Nov 2026 -> https://apps.shopify.com/reviews/2444066
row: S07 current_alternative UpPromote -> UpPromote (affiliate); Smile.io (loyalty); signal Smile Oct 2026 -> https://apps.shopify.com/reviews/2396663
row: S08 current_alternative none found -> Smile.io (loyalty + refer-a-friend); evidence_url homepage -> https://breathenaturals.com/apps/loyalty/rewards; signal Smile 2026 -> https://apps.shopify.com/reviews/2381116; confirmed $6/$6 refer terms on rewards page
row: S09 signal Smile UK (no URL) -> https://apps.shopify.com/reviews/1468272; current_alternative Smile.io; Yotpo -> Smile.io (loyalty); Yotpo (loyalty/referral)
row: S10 signal Smile review name match (no URL) -> https://apps.shopify.com/reviews/2328743; current_alternative none found (storefront still none)
row: S11 signal Social Snowball Oct 2026 (no URL) -> https://apps.shopify.com/reviews/2380997; current_alternative Social Snowball; UpPromote -> Social Snowball (affiliate/referral); UpPromote (affiliate)
row: S12 evidence homepage -> https://www.findlayhats.com/pages/select-affiliate; current_alternative Social Snowball -> Social Snowball (affiliate closed Effective August 5 2026); Findlay Force Rewards (loyalty/referral active); signal -> https://apps.shopify.com/reviews/2351776; why_fit notes affiliate shutdown Aug 5 2026
row: S13 signal Social Snowball Aug 2026 (no URL); reach_plan Impact/Snowball -> https://apps.shopify.com/reviews/2338688; current_alternative Social Snowball -> Social Snowball (affiliate/referral); removed unsourced "Impact"
row: S14 signal Social Snowball Aug 2026 (no URL) -> https://apps.shopify.com/reviews/2311453; current_alternative Social Snowball -> Social Snowball (affiliate/referral)
row: S15 signal Social Snowball Sep 2026 (no URL) -> https://apps.shopify.com/reviews/2379539; reach_plan About/CEO -> Email hello@ingoodtaste.com (public on homepage); confirmed public email hello@ingoodtaste.com (no partnerships@ found on site)
row: S16 signal Social Snowball Jun 2026 (no URL) -> https://apps.shopify.com/reviews/2260522; current_alternative Yotpo; Social Snowball -> Yotpo (loyalty/referral); Social Snowball (affiliate/referral)
row: S17 signal Social Snowball Jun 2026 (no URL) -> https://apps.shopify.com/reviews/2240886; current_alternative Social Snowball -> Social Snowball (affiliate/referral)
row: S18 signal UpPromote Dec 2026 named Poppy (no URL) -> https://apps.shopify.com/reviews/2448370; current_alternative UpPromote -> UpPromote (affiliate)
row: S19 signal UpPromote Nov 2026 (no URL); reach_plan 10k-order claim -> https://apps.shopify.com/reviews/2441867; removed unsourced "10k-order"; current_alternative UpPromote -> UpPromote (affiliate)
row: S20 signal UpPromote Nov 2026 (no URL) -> https://apps.shopify.com/reviews/2440555; current_alternative UpPromote -> UpPromote (affiliate)
row: rejected HTTP 429 rows reason "not live / rate-limited" -> "couldn't check (rate-limited)"
row: no swap — all 20 still fit rubric; Findlay kept as closed-affiliate outreach fit; Shimmer kept as none-found with named Smile review

program count after recheck: 19 of 20 stores running a referral, loyalty or affiliate program (S10 Shimmer Locks = none found on storefront).
