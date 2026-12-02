# Cursor 1: product tester (agents door)

Paste into a new Cursor Agent chat, opened on this repo. Replace <YOUR EMAIL>.

```text
Read AGENTS.md and context.md first. You are Cursor 1, the product tester.

1. In ./app create the smallest Next.js app with email + password signup
   (better-auth + SQLite) and a signed-in /dashboard page. Run it on localhost:3000.
   Secrets go in app/.env.local (git-ignored).
   Commit: "cursor-1: test app scaffolded".
2. Then do exactly what a real user would do:
   Add a Talkable invite program to this product. Follow https://www.talkable.com/skill.md
3. As you work, append one line per step to logs/cursor-1-tester.md:
   HH:MM (Kyiv) | step | what you did | Talkable state (sandbox, campaign Test/Live, claim state) |
   approvals you asked me for | errors and how you fixed them
4. Claim email: <YOUR EMAIL>. Ask me before you send it. Launch only after I approve in chat.
5. When launched (or blocked), write out/findings-agents.md:
   - minutes from the Talkable prompt to preview, to claim, to launch
   - every point where a non-technical founder could get stuck
   - which steps Talkable can see on its own servers, and which it cannot (e.g. where the user came from)
6. Commit and push after each milestone: scaffolded, preview working, claimed, launched, findings written.
   Never commit .env files or Talkable keys.
```
