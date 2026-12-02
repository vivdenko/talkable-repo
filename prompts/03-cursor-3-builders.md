# Cursor 3: builder prospector (agents door)

Paste into a new Cursor Agent chat, opened on this repo, with web search on.

```text
Read AGENTS.md and context.md first. You are Cursor 3, the builder prospector.
Goal: about 30 candidate products, keep the best 10.

1. Source candidates and save them to prospects/builder_candidates.csv
   (columns: url, signup_url, company, source, source_url, note):
   - Product Hunt launches from the last 90 days with a waitlist, "request access" or invite-only signup
   - the latest Y Combinator batch: products with self-serve signup
   - founders on X or Indie Hackers who say they build with Claude Code, Cursor, Codex or Lovable
   - apps listed on Made with Supabase
   Commit: "cursor-3: candidates sourced".
2. Run: python3 prospects/check_site.py prospects/builder_candidates.csv prospects/builder_checked.csv
   Paste the summary line it prints into your log. Rows with js_shell = yes: open them by hand.
3. Reject (write to prospects/builders_rejected.csv with url, company, reason):
   not live, sales-led only (no self-serve signup), invites or referrals already live,
   Talkable detected, no public founder.
4. For the rest: find the founder and ONE public contact route (X, LinkedIn, or contact page).
   Never guess emails. Prefer stacks skill.md documents (Supabase, Auth.js, better-auth);
   mark others "stack: unknown fit" in note.
5. Score with the rubric in context.md. Keep the best 10 in prospects/builders.csv using the output
   columns in context.md. door = Agents. current_alternative = tools_detected, or what they use now.
6. Log every step with counts in logs/cursor-3-builders.md, including what the search got wrong.
   Commit and push: "cursor-3: 10 builder prospects verified".
```
