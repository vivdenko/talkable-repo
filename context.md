# Talkable test task: shared brief (every agent reads this first)

## The task (from Talkable)
Self-serve Talkable is free to start and has two integrations. Treat them as one product. No paid budget.
- Part 1: one-page plan to get the first teams running a live referral program in 90 days
  (target, who first and what they use today, up to 3 channels, measurement incl. the setup step
  inside the coding agent or Shopify admin, first experiment).
- Part 2.1: 30 companies that fit: name, link, integration, why, how to reach them.
- Part 2.2: first messages to 5 of them, ready to send (not sent).
- Part 2.3: how it was done: tools, prompts, how the output was checked.

## Product facts (checked Dec 2, 2026)
Agents door (agents.talkable.com):
- User pastes: `Add a Talkable invite program to this product. Follow https://www.talkable.com/skill.md`
  into Cursor, Claude Code or Codex.
- The agent creates a sandbox (no account or API key up front), asks Talkable's AI assistant to build the
  campaign, adds an invite block on signed-in pages plus a signup check, tests on localhost, sends the owner
  a claim email, and launches only when the owner approves in chat.
- States: sandbox -> claimed -> launched. Campaign status Test / Live. Invite redemption returns ok / invalid / used_up.
- Talkable sees: sandbox creation, assistant runs, claim, launch, invite redemptions, the `X-Talkable-Client`
  header (which agent is calling). It does NOT see which channel the user came from: the prompt is the same for everyone.
- Documented stacks: Supabase auth, Auth.js, better-auth, Google/Apple SSO, magic links; Node and Python signing.

Shopify door (shopify.talkable.com, App Store listing `talkable-platform`):
- Listing launched Nov 4, 2026. 0 reviews. Category: Affiliate programs. Free; paid plans may come later.
- Install -> Talkable builds the program in about 2 minutes, in test mode, without asking anything.
- Out of the box: landing page (/pages/share), floating widget, account dashboard, post-purchase Thank you
  page offer, Apple/Google Wallet pass. Offer $15 / $15 (20% of an assumed $75 order value on a new store).
  Default Talkable branding, not the store's.
- Live requires: owner approves, theme app embed turned on (required), Thank you block (optional), owner confirms launch.
- Two older Talkable listings are still live: `talkable-lite` (free, 14 reviews, 2019) and `talkable-referrals` ($59/month, 4 reviews).

Proof to use in messages: 16 years of referral programs, enterprise brands (American Eagle, Puma, J.Crew), as stated in Talkable's brief.

## Goal and definitions
(Starting defaults. Final values are in `deliverables/part1-growth-plan.md`: Live = launched + first real share or invite; target 25 by day 90, 6 by day 30.)
- Live = launch approved + at least 1 real invite or referral.
- Default target: 25 teams live by day 90, 8 by day 30.

## Who first (starting hypothesis; tested and narrowed in the final plan)
1. Shopify brands with repeat purchases, running a referral app or none (the revenue band was an unverified assumption and was dropped).
2. Builder teams with a signup flow and a waitlist or invite gate, shipping with coding agents.
List split: 20 Shopify + 10 builders.

## Fit rubric (score 0-5, keep >= 3)
Shopify: on Shopify (proof) | repeat-purchase category | product updated in the last 90 days |
  referral app detected OR none | public contact route.
Builders: live product with self-serve signup | waitlist / request access / invite gate OR active users |
  shipped in the last 12 months | no invite or referral program live | founder reachable in public |
  bonus if the stack is one skill.md documents.

## Output columns (prospects/shopify.csv and prospects/builders.csv)
id, company, url, door, category, fit_score, why_fit, evidence_url, current_alternative, signal,
contact_name, contact_route, reach_plan, verified_by, checked_at
- why_fit: 20 words max, must be backed by evidence_url.
- current_alternative: app or tool found on their site, or `none found`.
- contact_route: a public URL (contact page, founder LinkedIn or X). Never an invented email.

## Rules
- No fact without a URL you opened. Unknown = `unknown`.
- Exclude current Talkable customers and anyone already using Talkable.
- Log every rejected company with its reason in the matching *_rejected.csv (columns: url, company, reason).
