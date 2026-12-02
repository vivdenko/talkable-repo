# Work log (timeline, Kyiv time, Dec 2, 2026)

Each agent keeps its own detailed log in `logs/`. This file is the timeline across all of them.
Format: time | who | step | evidence

| Time | Who | Step | Evidence |
| --- | --- | --- | --- |
| 12:10 | Claude (chat, web search) | Read the brief. Opened agents.talkable.com, shopify.talkable.com and talkable.com/skill.md. Found two gaps: the setup prompt is the same for everyone, so Talkable cannot see which channel a setup came from; the most-installed referral skill for agents (52.3K installs on skills.sh) names Rewardful, Mention Me and Dub.co, never Talkable | context.md, logs/claude.md |
| 12:30 | Claude (chat) | Wrote the one-day delivery plan: 5 chats, schedule, prompts, check rules | logs/claude.md |
| 13:20 | Claude in Chrome + human | Created a Shopify Partner organization. Human entered account details, accepted the Partner agreement and passed identity verification | out/findings-shopify.md |
| 13:30 | Claude in Chrome | Created development store "Talkable Test Store" (Basic test plan, sample data) | out/findings-shopify.md |
| 13:31 | Claude in Chrome | Installed Talkable Platform from the Shopify App Store | out/findings-shopify.md |
| 13:33 | Talkable | Program built automatically in test mode (about 2 minutes) | out/findings-shopify.md |
| 13:40 | Claude (Claude Code tools) | Connected this repo. Wrote AGENTS.md, context.md, prompts 01-03 and 06, check scripts (check_shopify.py, check_site.py, summarize.py) | first commit |
| 13:44 | Human (Cursor terminal) | Installed 8 marketing skills (coreyhaines31/marketingskills) into .agents/skills for Cursor | commit 23d1da0 |
| 13:46 | Claude | Checked the installed referrals skill: it names Rewardful (8 times), Tolt, PartnerStack, Mention Me, Viral Loops, ReferralCandy, GrowSurf, Friendbuy, FirstPromoter and Dub.co. Talkable: 0 mentions. Evidence for channel 3 (be the skill agents load) | grep of .agents/skills/referrals |
| 13:46-13:56 | Cursor 1 (Cursor Agent) | Built test app InviteNotes (Next.js + better-auth + SQLite), ran Talkable skill.md: sandbox 13:52, AI campaign ready 13:53, invite redeemed ok on localhost 13:56 | out/findings-agents.md, logs/cursor-1-tester.md |
| 13:50-13:54 | Cursor 3 (Cursor Agent) | Sourced 35 builder products, ran check_site.py (35 live, 9 with waitlist or invite wording, 3 JS shells checked by hand), rejected 16, kept 10 | prospects/builders.csv, builders_rejected.csv |
| 13:51-13:54 | Cursor 2 (Cursor Agent) | Sourced 46 Shopify stores from App Store reviews of ReferralCandy, Smile.io, Social Snowball, UpPromote, Yotpo; ran check_shopify.py (32 live, 28 on Shopify, 23 with a referral or loyalty app); rejected 26, kept 20 | prospects/shopify.csv, shopify_rejected.csv |
| 15:52-15:55 | Cursor 1 + human | Claim email sent and claimed. Status 'moved': the email already had a Talkable login (from the Shopify install), so the program moved into that account and the agent's sandbox key stopped working. Launch must now happen in Talkable admin | out/findings-agents.md |
| 15:58 | Claude | Ran summarize.py: 30 kept (20 + 10), 42 rejected with reasons. Reviewed all 30 rows: 8 Shopify rows have no named contact (homepage only); 7 Shopify rows cite a generic App Store review page as evidence; S01 evidence and alternative disagree; S05 brand match uncertain (Cursor 2 flagged it); S06 uses a myshopify.com address. Sent back to Cursor 2 for a fix pass | out/check-stats.md, prospects/companies.csv |
| 16:02-16:14 | Claude in Chrome | Shopify door: asked the AI Assistant for a 15% friend reward, approved the change and the program, turned on the app embed in the theme editor. Stopped at "Ready to launch" for the owner's yes | out/findings-shopify.md |
| 16:05 | Claude in Chrome | Agents door: found the InviteNotes campaign (Test) in Talkable admin; Launch is in the campaign's actions menu. Stopped for the owner's yes | LOG.md |
| 16:18 | Claude in Chrome, owner said yes in chat | Shopify door launched: approved the launch card in the AI Assistant. All four campaigns and the wallet pass live without errors | out/findings-shopify.md |
| 16:19 | Claude in Chrome, owner said yes in chat | Agents door launched from Talkable admin (Campaigns > InviteNotes > Launch). Status LIVE | LOG.md |
| 16:20 | Cursor 2 | Fix pass: 7 contacts filled, generic evidence URLs replaced by storefront pages, S01/S05/S06 fixed, S03 swapped (Dose Labs -> ThighPro). 1 row left with a contact page only (Your Protocol) | logs/cursor-2-shopify.md, commit 1757c19 |
| 16:24 | Claude (web search) | Independent spot check of 3 rows: In Good Taste co-founder and CEO Joe Welch confirmed; yisebeauty.com confirmed as Molly Sims' YSE Beauty; Remix confirmed as YC W26 with founder Sam Kaplan. 3 of 3 pass | logs/claude.md |
| 16:30 | Claude | Wrote deliverables/part1-growth-plan.md, part2-messages.md, part2-how-i-did-it.md from the repo's findings, lists and logs | deliverables/ |
| 16:33 | Claude | Self-check before red team: every number traced to a log or CSV; fixed 2 overstatements (builders with no referral program: 34 of 35, not 35; fix pass: 19 corrected + 1 replaced, not 20); trimmed one DM to under 50 words | deliverables/ |
| 16:38 | Claude 2 (fresh chat, web search) | Red-team review against the brief: 6 of 8 brief items pass. Fails: first experiment cannot be read at 30 accounts per arm; 2 of 5 message openers false (Findlay affiliate program closed Aug 5, 2026; Breathe runs refer-a-friend on Smile). Shopify evidence links do not show the apps to a visitor (1 of 7 sampled supported); builder rows 3 of 3 supported | out/red-team-review.md |
