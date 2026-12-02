# Cursor 1 (tester) log — Kyiv time

| HH:MM (Kyiv) | step | what you did | Talkable state (sandbox, campaign Test/Live, claim state) | approvals you asked me for | errors and how you fixed them |
|---|---|---|---|---|---|
| 13:46 | locate prompt | Workspace was talkable-test (no prompts/); found prompt at ~/talkable-repo/prompts/01-cursor-1-tester.md | none | none | prompts missing in Cursor workspace; used talkable-repo as canonical per AGENTS.md |
| 13:50 | scaffold sync | Synced Next.js app (better-auth + SQLite + /dashboard) into talkable-repo/app; fresh .env.local (no secrets copied); npm install | none | user approved sync to talkable-repo | better-sqlite3 install scripts pending — rebuilding |
| 13:51 | scaffold ready | App on localhost:3000; email/password signup+signin; /dashboard 200 for signed-in user (cursor1-owner@example.com / TestPass123!) | none | none | Auth schema missing on fresh sqlite — fixed with `npx auth migrate --yes` |
| 13:52 | Talkable sandbox | Created sandbox site_slug sandbox-73083d7dc756; keys in ~/.config/talkable/sandboxes/ (not in repo) | sandbox created; unclaimed | approved sandbox credential write | none |
| 13:52 | Talkable AI brief | prompt_ai_assistant session 14530; wrote TALKABLE_* to app/.env.local | sandbox; AI running | none | none |
| 13:53 | Talkable AI done | Campaign InviteNotes (development) id 1911231 status Test; updated AGENTS.md Site ID | sandbox; campaign Test; unclaimed | none | none |
| 13:54 | restart + preview | Restarted Next with Talkable env; signed in; opened /dashboard?tkbl_campaign_id=1911231; iframe 366x616 loaded | sandbox; campaign Test; unclaimed | none | a11y tree hides iframe content; got code from x-talkable-offer-code header |
| 13:56 | redeem test | API redeem friend1@example.com -> ok; product signup friend1-product@example.com with talkable_invite cookie succeeded | sandbox; campaign Test; unclaimed; redemption ok | none | anyone can still sign up (open signup) — will ask before closing |
| 13:56 | preview milestone | Preview ready; asking owner for claim email + launch | sandbox; campaign Test; unclaimed; redemption ok | Asking: claim email confirm, launch?, close open signup? | Claim email placeholder was <your email> — need real address |
| 15:52 | claim link sent | POST claim_link to vlad.vivdenko@gmail.com (ok, expires_in set) | sandbox; campaign Test; claim email sent | owner gave claim email | none |
| 15:55 | claim done | Owner pressed claim button; status=moved; new Site ID invitenotes-development; updated AGENTS.md + TALKABLE_SITE_ID | claimed/moved into owner account; campaign still Test until owner launches in Talkable; local keys stale | none | After moved, agent has no working API key — owner must paste private key from Talkable API integration page into app/.env.local; launch must be done in Talkable (not agent API) |
