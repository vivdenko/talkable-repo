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
