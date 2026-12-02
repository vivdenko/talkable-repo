# Part 1. First teams live in 90 days

**Target: 25 teams live by day 90, 8 by day 30.** Live = launch approved + at least one real invite or referral.
Assumed funnel: 500 accounts contacted × 8% positive replies = 40 → 70% start setup = 28 → 60% go live = 17, plus 8 inbound from the App Store and agent channels.
I ran both setups today: the Shopify app built a full program in 2 minutes and was live after about 8 minutes of steps; my coding agent had a working invite on localhost in 4 minutes.

## Who first, and what they use today
1. **Shopify brands with repeat purchases ($1–20M) that pay for a referral or affiliate app.** 17 of my 20 verified stores run one: Social Snowball (7), UpPromote (6), Yotpo (4), Smile.io (2), ReferralCandy (1). Pitch: the same result, free, live in one sitting, from the team behind American Eagle's and Puma's programs.
2. **Product teams that ship with coding agents and gate signup** (waitlist, request access, invite-only). 34 of the 35 I checked have no referral program and none uses a referral tool: they invite by hand or have their agent hand-roll codes. Pitch: one prompt; Talkable handles codes, limits and fraud.

Shopify first: demand and spend already exist, and in my test it reached live inside Talkable's assistant. The agent flow stalled at the claim step (below).

## Three channels
1. **Founder-led outbound to a list agents rebuild weekly** (Part 2 is batch one): 50 accounts a week, each message opening with a fact from their own store or launch. Why: finite, nameable targets; zero cost; fast learning.
2. **Shopify App Store.** The listing (live since November 4, 2026) has 0 reviews and sits under "Affiliate programs", while two older Talkable listings still show (one at $59 a month). Move it to Referrals, retire the old listings, ask the first 10 live merchants for reviews. Why: merchants search there with intent.
3. **Be the skill agents load.** The most-installed referral skill for coding agents (52.3K installs) names 10 tools, not Talkable. Publish Talkable's skill in skill directories, propose it for that skill, and post the one-prompt setup with real timings. Why: builders ask their agent, and the agent picks the tool.

## How we measure
North star: teams live per week, by door and channel.

| Stage | Agents door (inside the coding agent) | Shopify door (inside Shopify admin) |
| --- | --- | --- |
| Reached | skill.md fetched with `?src=<channel>` | Listing visit from a UTM link |
| Started | Sandbox created; agent named in `X-Talkable-Client` | App installed, store connected |
| Built | AI campaign built; test invite redeemed `ok` | Program built in test mode |
| Committed | Claim sent → claimed or moved | Program approved, app embed on |
| Live | Launched + first real redemption | Launched + first real share |
| Value | 10 redemptions | First referred order |

Two gaps from my own test, fixed in week one:
- **The source is lost:** everyone pastes the same prompt. Give each channel its own prompt URL (`skill.md?src=...`) and pass it into sandbox creation.
- **"Moved" claims stall:** if the owner already has a Talkable login, the program moves accounts and the agent loses its key, so it cannot launch. Track claim outcome against launch rate; let the skill re-authenticate after a move.

Weekly report: share of started teams live within 14 days.

## First experiment
**Concierge vs self-serve** on the first 60 outbound accounts (one segment, same opener, 30 per arm). Arm A gets the link or prompt; arm B gets an offer to set it up together in 15 minutes.
Metric: share live within 14 days. **Pass:** B at least 2× A and 4+ live → the call becomes the default ask. **Stop:** B no better than A, or fewer than 2 live → keep self-serve and fix the flow.
