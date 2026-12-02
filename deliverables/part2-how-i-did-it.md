# Part 2.3. How I did it

Everything below is in the repo: https://github.com/vivdenko/talkable-repo (prompts word for word, check scripts, one log per agent, a timeline in LOG.md, and a commit for each step).

## Setup: 5 agents, one shared brief
| Agent | Tool | Job |
| --- | --- | --- |
| Claude | Claude app (web research, Claude in Chrome, git) | Product research, Shopify test install, this repo, Part 1, messages |
| Cursor 1 | Cursor Agent | Ran Talkable's skill.md on a test app and timed each step |
| Cursor 2 | Cursor Agent + web search | Found and verified Shopify stores |
| Cursor 3 | Cursor Agent + web search | Found and verified builder teams |
| Claude 2 | New Claude chat, no history | Red-team review against the brief |

All agents read the same `context.md` (product facts, fit rubric, output columns) and `AGENTS.md` (log every step, commit each milestone, never invent a contact). Skills used: Talkable's own skill.md, and the coreyhaines31/marketingskills pack (referrals, cold-email, ab-testing, analytics) in Cursor.

## Pipeline
1. **Source** with web search. Shopify: stores named in App Store reviews of ReferralCandy, Smile.io, Social Snowball, UpPromote and Yotpo. Builders: recent Product Hunt launches, YC W26, founders posting about Claude Code or Cursor, Made with Supabase.
2. **Check by script** from my machine: `check_shopify.py` (site live, `/products.json` proves Shopify, last product update, referral apps in the page source) and `check_site.py` (waitlist or invite wording, auth stack, referral or waitlist tools, empty JS shells).
3. **Reject by rubric**, with a reason logged for every company.
4. **Fix pass** after my review of all 30 rows.
5. **Independent spot check** with a different source (web search, not the agents' pages).
6. **Red-team review** of the whole submission in a fresh chat.

## Checks, in numbers
| Check | Result |
| --- | --- |
| Shopify candidates sourced | 46 |
| Not live (12 blocked by Shopify's bot shield, 2 connection errors) | 14 rejected |
| Not on Shopify | 4 rejected |
| Below the rubric | 8 rejected |
| Kept | 20 Shopify stores; 17 of them run a referral, loyalty or affiliate app today |
| Builder candidates sourced | 35, all live; 9 with waitlist or invite wording; none with a referral or waitlist tool (1 had a hand-built referral program) |
| Builders rejected | 16 (sales-led only, referral program already live, wrong product at the URL, no public founder, empty JS shell) |
| Kept | 10 builder teams |
| My review of the 30 rows | 8 Shopify rows lacked a named contact, 7 had a generic evidence link, 3 had a wrong or uncertain fact |
| Fix pass | 19 rows corrected, 1 replaced; 1 row still has only a contact page |
| Spot check with a different source | 3 of 3 confirmed (founder names, brand domain, YC batch) |

## What the agents got wrong, and how it was caught
- **Names matched to the wrong store.** An App Store review said "Dose"; the agent picked a different Dose than the one that wrote the review. The script found no products, so the row was swapped.
- **Generic evidence.** Seven rows cited a whole App Store reviews page instead of proof about that store. Caught in my review; replaced with the storefront page where the script found the app.
- **Wrong product at the URL.** One builder domain belonged to a different company with the same name. Caught by hand while checking an empty JS shell.
- **Tooling.** Python's `urllib` failed on SSL certificates on the Mac; the agent switched to `requests` and logged it. Twelve Shopify stores blocked the checker (HTTP 429) and were rejected rather than guessed.

## Product used hands-on, not just read about
- **Shopify door, run by Claude in Chrome:** a development store, then install to live. The program was built in 2 minutes and reached live after about 8 minutes of product steps.
- **Agents door, run by Cursor:** a test app with Talkable's skill.md. A working invite on localhost in 4 minutes. Launch was blocked when the claim moved the program into my existing Talkable account; it was launched from the Talkable admin instead.
- **Logs:** both test runs, with 18 friction points, are in `out/findings-shopify.md` and `out/findings-agents.md`.
