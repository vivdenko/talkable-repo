# Part 1. First teams live in 90 days

**Target: 25 teams live by day 90, 6 by day 30.** Live = launched + first real share or invite.

How 25 adds up (assumed rates; real ones replace them in week 3): 500 accounts contacted in weeks 2–6 × 8% positive replies × 70% start × 60% go live = 17, plus 8 inbound. Day 30: 150 accounts contacted by day 16 → 5 live, plus 1 inbound.

## Who first, and what they use today

1. **Shopify brands with repeat purchases** come first. My Shopify test was ready to launch in about 8 minutes; the agent test stalled at the claim step. 19 of my 20 checked stores already run a program: 12 have customer referral (Social Snowball, Yotpo, Smile.io, ReferralCandy) and 7 have affiliate or loyalty only. Pitch to the 7: add refer-a-friend beside their app. Pitch to the 12: the same job, free, from [the platform behind Puma and American Eagle](https://linkedin.com/company/talkable).
2. **Gated product teams in the coding-agent ecosystem.** Today: a waitlist or invite gate with no referral tool (none of the 35 builder sites I checked loads one). Pitch: one prompt turns it into invites.

## Three channels

1. **Founder-led outbound.** 100 accounts a week in weeks 2–6, on lists agents build and check (Part 2 is batch one). Each message opens with a fact from the account's own site. Route: public email, else a LinkedIn note (200 characters max) or X. Only 1 of my 30 had one, so week one adds an email-finding step. Why: finite targets, zero cost, feeds the experiment.
2. **Shopify App Store.** [The listing](https://apps.shopify.com/talkable-platform) has 0 reviews and sits under "Affiliate programs", next to an older [$59/month Talkable app](https://apps.shopify.com/talkable-referrals). Move it to [Loyalty and rewards](https://apps.shopify.com/categories/marketing-and-conversion-customer-loyalty-loyalty-and-rewards), retire the old listings, and ask the first 10 live merchants for reviews. Why: it's where merchants install.
3. **Be the skill agents load.** [The referral-program skill](https://skills.sh/coreyhaines31/marketingskills/referral-program) has 52.3K installs and never mentions Talkable. Send it a pull request, list skill.md in skill directories, and post the one-prompt setup with timings. Why: agents recommend what their skill lists.

**Left out of the first 90 days, on purpose:** paid ads (no budget); SEO and content ("Social Snowball alternative" pages start in week 2 but pay off after day 90); communities and Product Hunt (reach, but few installs go live without a case study, so they come after the first live teams).

## How we measure

North star: teams live per week, by door and channel. Weekly: % of started teams live in 14 days.

| Stage | Agents door (coding agent) | Shopify door (Shopify admin) |
| --- | --- | --- |
| Reached | skill.md fetch with `?src=` tag | Listing visit with UTM tag |
| Started | Sandbox (+ agent name) | App installed |
| Built | Test invite ok, claim sent | Program approved, embed on |
| Live | Launched + first real invite | Launched + first real share |
| Value | First invite redeemed | First referred order |

Week-one fixes from my test: pass `?src=` into sandbox creation (everyone pastes one prompt, so the source is lost), and let the agent sign in again after a "moved" claim drops its key.

## First experiment: link or call, assigned at the reply

Same first message to everyone. Positive replies alternate within each door: A gets the install link or prompt, B gets a 15-minute setup together. That's ~20 replies per arm by week 6 (~8 live in A at assumed rates). Metric: % live within 14 days of the reply, read in week 8.

- **Pass:** B ≥ A + 5 → offer the call to every reply (about 5 hours of calls for 5+ extra teams).
- **Stop:** B ≤ A + 1 → stay link-first; fix where A stalls. In between: 20 more replies per arm.
