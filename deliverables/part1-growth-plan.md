# Part 1. First teams live in 90 days

**Target: 25 teams live by day 90, 8 by day 30.** Live = launch approved and at least one real invite or referral.
Math (assumptions): 500 accounts contacted × 8% positive replies = 40 → 70% start setup = 28 → 60% go live = 17, plus 8 inbound from the App Store and agent channels = 25.
It is realistic because the product is fast. I ran both setups today: the Shopify app built a full program in 2 minutes and went live after about 8 minutes of steps; my coding agent had a working invite on localhost in 4 minutes.

## Who first, and what they use today
1. **Shopify brands with repeat purchases ($1–20M) already paying for a referral or affiliate app.** 17 of my 20 verified stores run one: Social Snowball (7), UpPromote (6), Yotpo (4), Smile.io (2), ReferralCandy (1). Pitch: the same result, free, live in one sitting, from the team behind American Eagle's and Puma's programs.
2. **Product teams that ship with coding agents and gate signup** (waitlist, request access, invite-only). 34 of the 35 I checked run no referral program, and none uses a referral or waitlist tool: they run a form and invite by hand, or ask their agent to hand-roll codes. Pitch: one prompt; Talkable handles codes, limits, fraud and attribution.

Shopify goes first: the demand and the spend already exist, and in my test the Shopify flow reached live without leaving Talkable's assistant. The agent flow stalled at the claim step (below).

## Three channels
1. **Founder-led outbound to a verified list that agents rebuild every week** (Part 2 is batch one). 50 accounts a week, opening with a fact from their own store or launch. Why: targets are finite and nameable, it costs nothing, and replies teach the pitch fast.
2. **Shopify App Store.** The listing went live on November 4, 2026 with 0 reviews and sits under "Affiliate programs", while two older Talkable listings (14 and 4 reviews, one at $59 a month) still show. Move it to Referrals, retire the old listings, and ask the first 10 live merchants for reviews. Why: merchants search there with intent.
3. **Be the skill agents load.** The most-installed referral skill for coding agents (52.3K installs) names 10 tools and never Talkable. Publish Talkable's skill in skill directories, propose it for that skill, and post the one-prompt setup with real timings. Why: builders ask their agent, and the agent picks the tool.

## How we measure
North star: teams live per week, split by door and channel.

| Stage | Agents door (inside the coding agent) | Shopify door (inside Shopify admin) |
| --- | --- | --- |
| Reached | skill.md fetched with `?src=<channel>` | Listing visit from a UTM-tagged link |
| Started | Sandbox created; agent named in the `X-Talkable-Client` header | App installed, store connected |
| Built | AI campaign built; test invite redeemed `ok` | Program built in test mode |
| Committed | Claim email sent → claimed or moved | Program approved, app embed on |
| Live | Launched + first real redemption | Launched + first real share |
| Value | 10 redemptions | First referred order |

Two gaps to fix in week one, both found in my own test:
- **The source is lost.** Everyone pastes the same prompt. Give each channel its own prompt URL (`skill.md?src=...`) and have the skill pass it into sandbox creation.
- **"Moved" claims stall.** If the owner's email already has a Talkable login, the program moves accounts and the agent loses its key, so it cannot launch. Track claim outcome against launch rate; fix by letting the skill re-authenticate after a move.

Weekly report: the share of started teams that are live within 14 days.

## First experiment
**Concierge vs self-serve** on the first 60 outbound accounts (one segment, same opener, 30 per arm). Arm A gets the link or prompt. Arm B gets an offer to set it up together in 15 minutes.
Metric: share of accounts live within 14 days. **Pass:** B at least 2× A and 4 or more live → make the call the default ask. **Stop:** B no better than A after 14 days, or fewer than 2 live → keep self-serve and fix the flow instead.
