# Talkable Growth Marketer test task

Work repo for the test task. Several AI agents work in it in parallel; every step is logged and committed,
so the history shows how the work was done and checked.

## Who does what

| Agent | Tool | Job | Prompt | Log |
| --- | --- | --- | --- | --- |
| Claude | Claude app: web research, Claude in Chrome, git | Research, Shopify test install, plan and messages, this repo | (chat) | `logs/claude.md` |
| Cursor 1 | Cursor Agent | Runs Talkable's skill.md on a test app, times each step | `prompts/01-cursor-1-tester.md` | `logs/cursor-1-tester.md` |
| Cursor 2 | Cursor Agent, web search | Finds and verifies Shopify brands | `prompts/02-cursor-2-shopify.md` | `logs/cursor-2-shopify.md` |
| Cursor 3 | Cursor Agent, web search | Finds and verifies builder teams | `prompts/03-cursor-3-builders.md` | `logs/cursor-3-builders.md` |
| Claude 2 | New Claude chat | Red-team review of everything | `prompts/06-claude-red-team.md` | `logs/claude.md` |

Shared rules: `AGENTS.md`. Shared brief: `context.md`. Timeline: `LOG.md`.

## How the lists are checked
1. Agents source candidates with web search (`prospects/*_candidates.csv`).
2. Scripts check every site from the human's machine: live or not, on Shopify (`/products.json`),
   last product update, referral/loyalty/waitlist tools in the page, auth stack hints.
   `python3 prospects/check_shopify.py ...`, `python3 prospects/check_site.py ...`
3. Agents reject by the rubric and log each reason (`prospects/*_rejected.csv`).
4. The human opens every kept link and checks 10 rows in depth.
5. `python3 prospects/summarize.py` merges the lists and writes the counts to `out/check-stats.md`.
6. A fresh Claude chat reviews the output against the brief.

Offline tests for the scripts: `python3 prospects/test_checks.py`.

## Folders
- `prompts/` every prompt, word for word
- `logs/` one log per agent
- `prospects/` candidates, checked lists, rejected lists, scripts
- `out/` findings from the hands-on product tests, check stats
- `app/` test app used for the agents-door setup
- `deliverables/` final Part 1 and Part 2 texts
