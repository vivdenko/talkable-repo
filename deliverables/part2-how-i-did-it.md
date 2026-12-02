# Part 2.3. How I did it

Everything is in the public repo: https://github.com/vivdenko/talkable-repo. It holds every prompt word for word, the check scripts, one log per agent, a timeline in `LOG.md`, and a commit for each step.

## Setup: 5 agents, one shared brief

| Agent | Tool | Job |
| --- | --- | --- |
| Claude | Claude app (web search, Claude in Chrome, git) | Product research, the Shopify test install, the repo, Part 1, the messages |
| Cursor 1 | Cursor Agent | Ran Talkable's skill.md on a test app and timed each step |
| Cursor 2 | Cursor Agent + web search | Found and checked the Shopify stores |
| Cursor 3 | Cursor Agent + web search | Found and checked the builder teams |
| Claude 2 | New Claude chat, no history | Red-team review against the brief |

All agents read the same `context.md` (product facts, fit rubric, output columns) and `AGENTS.md` (log every step, commit each milestone, never invent a contact, never send). Skills: Talkable's own skill.md, plus the marketingskills pack (referrals, cold-email, ab-testing, analytics) in Cursor.

Excerpt from the Cursor 2 prompt (`prompts/02-cursor-2-shopify.md`):

```text
1. Source candidates: Shopify App Store reviews of ReferralCandy, Smile.io, Yotpo,
   Social Snowball and UpPromote show the reviewing store's name and country...
2. Run: python3 prospects/check_shopify.py prospects/shopify_candidates.csv ...
3. Reject: not live, not on Shopify, Talkable detected, no product update in 90+ days...
4. Find a founder or marketing lead and ONE public contact route. Never guess emails.
```

## Pipeline

1. **Source with web search.** For Shopify, I used stores named in App Store reviews of five referral, loyalty and affiliate apps. For builders, I used recent Product Hunt launches, YC W26, and founders posting about Claude Code or Cursor.
2. **Check by script.** `check_shopify.py` confirms the site is live, proves Shopify via `/products.json`, finds the last product update, and detects referral, loyalty and affiliate apps. `check_site.py` looks for waitlist or invite wording, the auth stack and referral tools, and flags empty JS shells.
3. **Reject by rubric.** A reason is logged for every company.
4. **Review.** I reviewed the rows, ran a fix pass, and spot-checked against a different source.
5. **Red team.** A fresh Claude chat graded the full submission against the brief (`prompts/04-claude-red-team.md`).
6. **Fix and recheck.** The output is `prospects/shopify_rechecked.csv`, plus the saved proof in `prospects/proof/`.

## Checks, in numbers (`out/check-stats.md`)

| Check | Result |
| --- | --- |
| Shopify candidates | 46 sourced, 20 kept, 26 rejected |
| Shopify rejections | 12 couldn't be checked (rate-limited, HTTP 429), 2 connection errors, 4 not on Shopify, 8 below the rubric |
| Shopify programs today | 19 of 20 run one: 12 with customer referral, 7 affiliate or loyalty only, 1 none found |
| Builder candidates | 35 checked by script: all live; 9 with waitlist or invite wording; none loads a referral or waitlist tool |
| Builder outcome | 16 rejected, 13 passed but scored lower, 6 kept; 4 more sourced so the segment is fully gated, for 10 kept |
| Contact routes (30) | 1 public email, 11 LinkedIn, 6 X, 12 About or contact page |
| Spot check, different source | 3 of 3 confirmed |

## What review caught, and what changed

- **My review:** 8 Shopify rows had no named contact, 7 had a generic evidence link, and 3 had a wrong fact. The fix pass corrected 19 rows and replaced 1.
- **The red team caught what I missed.** Two message openers were false: Findlay had closed its affiliate program on August 5, 2026, and Breathe already runs a $6/$6 refer-a-friend. The checker only read homepages. The experiment was too small to read (about 1 team live per arm). "Live" had three definitions. Four builders had open signup, and the LinkedIn notes ran over 200 characters.
- **Fixes:**
  - The checker now also reads `/apps/loyalty/rewards`, `/pages/rewards`, `/pages/referral`, `/pages/affiliate` and footer links, and flags "program closed" text.
  - It saves the matched string, page and date for each store.
  - Every Shopify row now links its own App Store review.
  - 4 builders were replaced, so all 10 are gated.
  - The experiment now randomizes at the reply, so each arm gets about 20 replies.
  - Part 1 and the messages were rewritten from the rechecked facts.

## What this taught me

- **Script proof isn't reviewer proof.** A match in the page source convinced the script, but nobody reviewing opens the source. Every claim now has a link a person can click.
- **An outside reviewer is worth a step.** A chat with no history caught two false openers that my own review passed. That check runs before anything is sent.
- **Contact routes are the bottleneck, not the list.** Only 1 of 30 accounts has a public email, so the outbound channel needs an email-finding step.

## Product used hands-on, not just read about

- **Shopify door, run by Claude in Chrome:**
  - Went from a development store to launch.
  - The program was built in 2 minutes and was ready to launch after about 8 minutes of product steps.
  - It launched at 16:18 Kyiv time.
- **Agents door, run by Cursor:**
  - Ran on a test app with Talkable's skill.md.
  - Had a working invite on localhost in 4 minutes.
  - The claim then "moved" into my existing Talkable account and the agent lost its key, so I launched it from the Talkable admin at 16:19.
- **Logs:** 16 friction points in Talkable's two flows (8 per door), with timings, are in `out/findings-shopify.md` and `out/findings-agents.md`.
