# Rules for every agent in this repo (Cursor, Claude Code, Claude chat)

This repo holds a Growth Marketer test task for Talkable. Several agents work in it at once.
The git history and the log files are the evidence for Part 2.3 ("how you did it").

## Before you start
1. Read `context.md` (product facts, goal, fit rubric, output columns, rules).
2. Read your prompt file in `prompts/`. The human pastes it into your chat word for word.

## While you work
- Write only to your own files, so parallel agents never conflict:
  - Cursor 1 (tester): `app/`, `logs/cursor-1-tester.md`, `out/findings-agents.md`
  - Cursor 2 (Shopify): `prospects/shopify_*`, `prospects/shopify.csv`, `logs/cursor-2-shopify.md`
  - Cursor 3 (builders): `prospects/builder_*`, `prospects/builders.csv`, `logs/cursor-3-builders.md`
  - Claude (writer): `deliverables/`, `LOG.md`, `logs/claude.md`
- Log every important step in your log file, one line each:
  `HH:MM (Kyiv) | step | tool or script used | output file | counts | problems found and how you fixed them`
- Record failures too: wrong facts, dead links, hallucinated names, errors. They are part of the evidence.

## Commits
- Commit after each milestone, not at the end: `git add <your files> && git commit -m "<agent>: <what changed>"`.
- Then `git pull --rebase && git push`.
- Prefix: `cursor-1:`, `cursor-2:`, `cursor-3:`, `claude:`, `human:`.

## Never
- Never commit secrets: `.env*`, Talkable API keys, private keys, sandbox files from `~/.config/talkable/`.
- Never invent a fact, a person or an email. Unknown = `unknown`.
- Never send a message to a prospect. Drafts only.
