# Talkable Growth Marketer test task

Vladyslav Vivdenko, December 2, 2026. Several AI agents worked in this repo in parallel. Every step is logged and committed, so the history shows how the work was done and checked.

## Start here

Submitted files: [`Talkable_test_Vladyslav_Vivdenko.pdf`](deliverables/Talkable_test_Vladyslav_Vivdenko.pdf) (all answers) and [`Talkable_test_30_companies_Vladyslav_Vivdenko.xlsx`](deliverables/Talkable_test_30_companies_Vladyslav_Vivdenko.xlsx) (30 companies + reject log).

| Brief item | Answer |
| --- | --- |
| Part 1. Growth plan (one page) | [`deliverables/part1-growth-plan.md`](deliverables/part1-growth-plan.md) |
| Part 2.1. 30 companies | [`deliverables/part2-30-companies.csv`](deliverables/part2-30-companies.csv) (full columns, evidence and proof: [`prospects/companies.csv`](prospects/companies.csv)) |
| Part 2.2. First messages to 5 (not sent) | [`deliverables/part2-messages.md`](deliverables/part2-messages.md) |
| Part 2.3. Tools, prompts, checks | [`deliverables/part2-how-i-did-it.md`](deliverables/part2-how-i-did-it.md), [`prompts/`](prompts/), [`LOG.md`](LOG.md) |
| Hands-on runs of both setups | [`out/findings-shopify.md`](out/findings-shopify.md), [`out/findings-agents.md`](out/findings-agents.md) |

Logs are written by the agents as they worked. Mistakes they made and fixed are left in on purpose: they are the evidence for "how you checked the output".

## Who does what

| Agent | Tool | Job | Prompt | Log |
| --- | --- | --- | --- | --- |
| Claude | Claude app: web research, Claude in Chrome, git | Research, Shopify test install, plan and messages, this repo | (chat) | `logs/claude.md` |
| Cursor 1 | Cursor Agent | Runs Talkable's skill.md on a test app, times each step | `prompts/01-cursor-1-tester.md` | `logs/cursor-1-tester.md` |
| Cursor 2 | Cursor Agent, web search | Finds and verifies Shopify brands | `prompts/02-cursor-2-shopify.md` | `logs/cursor-2-shopify.md` |
| Cursor 3 | Cursor Agent, web search | Finds and verifies builder teams | `prompts/03-cursor-3-builders.md` | `logs/cursor-3-builders.md` |
| Claude 2 | New Claude chat | Red-team review of everything | `prompts/04-claude-red-team.md` | `logs/claude.md` |

Shared rules: `AGENTS.md`. Shared brief: `context.md`. Timeline: `LOG.md`.

## How the lists are checked
1. Agents source candidates with web search (`prospects/*_candidates.csv`).
2. Scripts check every site from my machine: live or not, on Shopify (`/products.json`),
   last product update, referral/loyalty/waitlist tools in the page, auth stack hints.
   `python3 prospects/check_shopify.py ...`, `python3 prospects/check_site.py ...`
3. Agents reject by the rubric and log each reason (`prospects/*_rejected.csv`).
4. Claude reviews all 30 rows; agents fix them; 3 rows are spot-checked against a different source.
5. `python3 prospects/summarize.py` merges the lists and writes the counts to `out/check-stats.md`.
6. A fresh Claude chat reviews the output against the brief and opens 10 random rows; its fixes are applied and the Shopify stores rechecked (`prospects/shopify_rechecked.csv`, `prospects/proof/`).

Offline tests for the scripts: `python3 prospects/test_checks.py`.

## Folders
- `prompts/` every prompt, word for word
- `logs/` one log per agent
- `prospects/` candidates, checked lists, rejected lists, scripts
- `out/` findings from the hands-on product tests, check stats
- `app/` test app used for the agents-door setup
- `deliverables/` final answers to Part 1 and Part 2
