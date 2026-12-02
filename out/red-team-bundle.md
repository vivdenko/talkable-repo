# The brief (from Talkable)

Test assignment: Growth Marketer at Talkable. This assignment shows how you would grow one of our products and how you work with AI agents. Using AI agents is required. Most candidates need about 3 to 4 hours.

The product: For 16 years Talkable has run referral programs for enterprise e-commerce brands such as American Eagle, Puma and J.Crew. Our new self-serve version is free to start and has two integrations:
- agents.talkable.com: the user pastes one prompt into their coding agent, and the agent sets up the referral program in their product.
- shopify.talkable.com: Shopify merchants install the app from the Shopify App Store.
Treat it as one product. There is no paid budget.

Part 1. Growth plan (one page). How would you get the first teams running a live referral program in the next 90 days? Set your own target and include:
- Who you would target first, and what they use today instead.
- Up to 3 channels, and why.
- What you would measure and how, including the setup step that happens inside the user's coding agent or Shopify admin.
- Your first experiment, and how you would know whether it works.

Part 2. Show what your agents can do
1. Find 30 companies that fit the product: name, link, which integration, why, and how you would reach them.
2. Write first messages to 5 of them, ready to send (please don't send them).
3. Briefly show how you did it: tools, prompts, and how you checked the output.


---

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


---

# Part 2.2. First messages (drafts, not sent)

Picked from the top-scored rows: 2 Shopify stores switching from a paid app, 1 Shopify store with no referral app, 2 builder teams.
Each opens with a fact the recipient can check; the source is linked under each message.
Arms match the first experiment: A = link or prompt, B = offer to set it up together.

---

**1. Findlay Hats** · Jimmy Hickey, founder · LinkedIn · Arm A

> Hi Jimmy, I noticed Findlay Hats runs Social Snowball on its store. Talkable, the referral platform behind American Eagle and Puma, now has a free Shopify app. On my test store it built and launched a full referral program in about 8 minutes. Worth a look? apps.shopify.com/talkable-platform

Fact source: Social Snowball script on https://www.findlayhats.com/ (found by check_shopify.py)

---

**2. In Good Taste** · Joe Welch, co-founder and CEO · Email · Arm B

Subject: Referrals for your wine flights

> Hi Joe,
>
> I saw In Good Taste runs Social Snowball for affiliates. Talkable, the referral platform behind American Eagle and Puma, now has a free Shopify app that turns existing customers into referrers. On my test store it built the program, created the Shopify discount codes and went live in about 8 minutes.
>
> Open to 15 minutes this week to set it up on your store together?
>
> Vlad, Talkable

Fact source: Social Snowball script on https://ingoodtaste.com/ (check_shopify.py); Joe Welch named co-founder and CEO on https://ingoodtaste.com/pages/about

---

**3. Breathe Naturals** · Nigel Sadek, founder · Site contact form · Arm A

> Hi Nigel, deodorant is a re-buy product, and I couldn't find a referral program on Breathe Naturals today. Talkable, the referral platform behind American Eagle and Puma, now has a free Shopify app. On a test store it built a share page, a widget and a customer dashboard, then went live in about 8 minutes. Install link: apps.shopify.com/talkable-platform

Fact source: no referral or loyalty app found on https://breathenaturals.com/ (check_shopify.py); founder named on https://breathenaturals.com/pages/about-breathe-naturals-deodorant

---

**4. Remix** · Sam Kaplan, founder · LinkedIn · Arm B

> Hi Sam, Remix signup is invite-only right now. Talkable can run those invites: one prompt in Claude Code or Cursor adds the invite block and signup check. My agent had it working in 4 minutes; Talkable handles codes and fraud. 15 minutes this week to wire it into Remix together?

Fact source: "invite-only" on https://remix.is/ (check_site.py); YC W26, founder Sam Kaplan on https://www.ycombinator.com/companies/remix-3

---

**5. Skiss** · Tyronne "TJ" M., founder · LinkedIn · Arm A

> Hi TJ, I read your Indie Hackers post on building Skiss in six weeks. The same agent can handle growth: paste "Add a Talkable invite program to this product. Follow https://www.talkable.com/skill.md" into Claude Code and it adds invites to your signed-in pages, free to start. My agent reached a working test invite in 4 minutes. Want to try it on Skiss?

Fact source: https://www.indiehackers.com/post/i-built-a-design-library-for-websites-in-six-weeks-heres-launch-week-tzCGRfXvXJo09CH8wOFo


---

# Part 2.3. How I did it

Everything below is in the repo: https://github.com/vivdenko/talkable-repo (prompts word for word, check scripts, one log per agent, a timeline in LOG.md, and a commit for each step).

## Setup: 5 agents, one shared brief
| Agent | Tool | Job |
| --- | --- | --- |
| Claude | Claude app (web research, Claude in Chrome, git) | Product research, Shopify test install, this repo, Part 1, messages |
| Cursor 1 | Cursor Agent | Ran Talkable's skill.md on a test app and timed each step |
| Cursor 2 | Cursor Agent + web search | Found and verified Shopify stores |
| Cursor 3 | Cursor Agent + web search | Found and verified builder teams |
| Claude 2 | New Claude chat, no history | Red-team review against the brief |

All agents read the same `context.md` (product facts, fit rubric, output columns) and `AGENTS.md` (log every step, commit each milestone, never invent a contact). Skills used: Talkable's own skill.md, and the coreyhaines31/marketingskills pack (referrals, cold-email, ab-testing, analytics) in Cursor.

## Pipeline
1. **Source** with web search. Shopify: stores named in App Store reviews of ReferralCandy, Smile.io, Social Snowball, UpPromote and Yotpo. Builders: recent Product Hunt launches, YC W26, founders posting about Claude Code or Cursor, Made with Supabase.
2. **Check by script** from my machine: `check_shopify.py` (site live, `/products.json` proves Shopify, last product update, referral apps in the page source) and `check_site.py` (waitlist or invite wording, auth stack, referral or waitlist tools, empty JS shells).
3. **Reject by rubric**, with a reason logged for every company.
4. **Fix pass** after my review of all 30 rows.
5. **Independent spot check** with a different source (web search, not the agents' pages).
6. **Red-team review** of the whole submission in a fresh chat.

## Checks, in numbers
| Check | Result |
| --- | --- |
| Shopify candidates sourced | 46 |
| Not live (12 blocked by Shopify's bot shield, 2 connection errors) | 14 rejected |
| Not on Shopify | 4 rejected |
| Below the rubric | 8 rejected |
| Kept | 20 Shopify stores; 17 of them run a referral, loyalty or affiliate app today |
| Builder candidates sourced | 35, all live; 9 with waitlist or invite wording; none with a referral or waitlist tool (1 had a hand-built referral program) |
| Builders rejected | 16 (sales-led only, referral program already live, wrong product at the URL, no public founder, empty JS shell) |
| Kept | 10 builder teams |
| My review of the 30 rows | 8 Shopify rows lacked a named contact, 7 had a generic evidence link, 3 had a wrong or uncertain fact |
| Fix pass | 19 rows corrected, 1 replaced; 1 row still has only a contact page |
| Spot check with a different source | 3 of 3 confirmed (founder names, brand domain, YC batch) |

## What the agents got wrong, and how it was caught
- **Names matched to the wrong store.** An App Store review said "Dose"; the agent picked a different Dose than the one that wrote the review. The script found no products, so the row was swapped.
- **Generic evidence.** Seven rows cited a whole App Store reviews page instead of proof about that store. Caught in my review; replaced with the storefront page where the script found the app.
- **Wrong product at the URL.** One builder domain belonged to a different company with the same name. Caught by hand while checking an empty JS shell.
- **Tooling.** Python's `urllib` failed on SSL certificates on the Mac; the agent switched to `requests` and logged it. Twelve Shopify stores blocked the checker (HTTP 429) and were rejected rather than guessed.

## Product used hands-on, not just read about
- **Shopify door, run by Claude in Chrome:** a development store, then install to live. The program was built in 2 minutes and reached live after about 8 minutes of product steps.
- **Agents door, run by Cursor:** a test app with Talkable's skill.md. A working invite on localhost in 4 minutes. Launch was blocked when the claim moved the program into my existing Talkable account; it was launched from the Talkable admin instead.
- **Logs:** both test runs, with 18 friction points, are in `out/findings-shopify.md` and `out/findings-agents.md`.


---

# Part 2.1. The 30 companies (prospects/companies.csv)

```csv
id,company,url,door,category,fit_score,why_fit,evidence_url,current_alternative,signal,contact_name,contact_route,reach_plan,verified_by,checked_at
S01,Elcella,https://elcella.com,Shopify,supplements,5,UK Shopify gut supplements; Yotpo on storefront; founders public.,https://elcella.com/,Yotpo,ReferralCandy App Store review named Elcella UK Nov 2026; check found Yotpo on homepage,Dr Madusha Peiris,https://uk.linkedin.com/in/madusha-peiris-72372a58,LinkedIn note: free Talkable Shopify install vs Yotpo loyalty stack.,check_shopify.py + review,2026-12-02
S02,Liminal Elixirs,https://liminalelixir.com.au,Shopify,skincare,5,AU handmade skincare; ReferralCandy on storefront; founder on About.,https://liminalelixir.com.au/,ReferralCandy,ReferralCandy App Store review named Liminal Elixirs AU Nov 2026,Sarah Josh,https://liminalelixir.com.au/pages/about-us,DM via About: switch ReferralCandy to Talkable free Shopify app.,check_shopify.py + review,2026-12-02
S03,ThighPro,https://thighpro.com,Shopify,apparel,4,US apparel on Shopify with UpPromote; founder Tim O'Day on About.,https://thighpro.com/,UpPromote,UpPromote App Store review Oct 2026; check found UpPromote on storefront,Tim O'Day,https://thighpro.com/pages/about,About/founder: Talkable customer referral vs UpPromote affiliate.,check_shopify.py + review,2026-12-02
S04,Honeybee Lash Co.,https://honeybeelashes.com,Shopify,beauty,4,US lash supplies on Shopify with Yotpo; Smile review names store.,https://honeybeelashes.com/,Yotpo,Smile.io review Nov 2026 Honeybee Lash Co US; check found Yotpo on homepage,Sarah Schissler,https://voyageutah.com/interview/meet-sarah-schissler-of-honeybee-lash-co/,Founder interview: Talkable post-purchase vs Yotpo referrals.,check_shopify.py + review,2026-12-02
S05,Supps Central,https://suppscentral.com,Shopify,supplements,4,US supplements; Smile loyalty live; exact Smile review names store.,https://suppscentral.com/apps/loyalty/rewards/,Smile.io,Smile.io review https://apps.shopify.com/reviews/2444562 names Supps Central; Smile scripts on loyalty page,Roy Gonen,https://www.linkedin.com/in/roy-gonen,LinkedIn (co-founder): Talkable free referral beside Smile loyalty.,check_shopify.py + review,2026-12-02
S06,White Stag Candle Co,https://whitestagcandleco.com,Shopify,home,4,US candle brand on Shopify; active catalog; no referral app.,https://whitestagcandleco.com/,none found,Smile.io review Nov 2026; check Shopify yes none found; legal notice lists whitestagcandleco.com,Brenda DeBrosse,https://whitestagcandleco.com/pages/about,About-page note: Talkable for repeat candle buyers.,check_shopify.py + review,2026-12-02
S07,Sunborn Organics,https://sunbornorganics.com,Shopify,skincare,5,US baby/parent skincare; UpPromote on storefront; founder on About.,https://sunbornorganics.com/,UpPromote,Smile.io review Oct 2026; check found UpPromote on homepage,Gia,https://sunbornorganics.com/pages/about,About outreach: Talkable vs UpPromote affiliate stack.,check_shopify.py + review,2026-12-02
S08,Breathe Naturals,https://breathenaturals.com,Shopify,personal care,5,US deodorant on Shopify; founder story; no referral app.,https://breathenaturals.com/,none found,Smile.io review 2026; check Shopify yes none found,Nigel Sadek,https://breathenaturals.com/pages/about-breathe-naturals-deodorant,Founder About: free Talkable customer referral loop.,check_shopify.py + review,2026-12-02
S09,ARK Skincare,https://www.arkskincare.com,Shopify,skincare,4,UK skincare; Smile.io and Yotpo on storefront; CEO named publicly.,https://www.arkskincare.com/,Smile.io; Yotpo,Smile.io App Store review UK; check found Smile.io; Yotpo on homepage,Tamsin Styles,https://www.arkskincare.com/pages/ark-skincares-sustainability-mission,CEO named on site: Talkable App Store free vs paid loyalty stack.,check_shopify.py + review,2026-12-02
S10,Shimmer Locks,https://shimmerlocks.com,Shopify,hair,4,US hair brand on Shopify; active; no referral app; owner on About.,https://shimmerlocks.com/,none found,Smile.io review name match 2026; check Shopify yes none found,Melissa,https://shimmerlocks.com/pages/about-us,Owner About: add Talkable invite on account pages.,check_shopify.py + review,2026-12-02
S11,Your Protocol,https://yourprotocol.co,Shopify,supplements,5,US supplements; Social Snowball and UpPromote on storefront.,https://yourprotocol.co/,Social Snowball; UpPromote,Social Snowball review Oct 2026 named Your Protocol; check found both apps,unknown,https://yourprotocol.co/pages/contact,No public founder page found; use store contact page for Talkable outreach.,check_shopify.py + review,2026-12-02
S12,Findlay Hats,https://www.findlayhats.com,Shopify,apparel,5,US hat brand; Social Snowball on storefront; founder LinkedIn.,https://www.findlayhats.com/,Social Snowball,Social Snowball review Sep 2026 named Findlay Hats; check found Social Snowball,Jimmy Hickey,https://www.linkedin.com/in/jimmyhickey,LinkedIn: Talkable free Shopify referral vs Social Snowball cost.,check_shopify.py + review,2026-12-02
S13,WAMA Underwear,https://wamaunderwear.com,Shopify,apparel,5,US apparel basics; Social Snowball on storefront; founder LinkedIn.,https://wamaunderwear.com/,Social Snowball,Social Snowball review Aug 2026 named WAMA; check found Social Snowball,Shakib Nassiri,https://www.linkedin.com/in/shakibnassiri,LinkedIn: switch Impact/Snowball stack to Talkable.,check_shopify.py + review,2026-12-02
S14,maxbone,https://www.maxbone.com,Shopify,pet,4,US pet brand; Social Snowball on storefront; founder LinkedIn.,https://www.maxbone.com/,Social Snowball,Social Snowball review Aug 2026 named maxbone; check found Social Snowball,Parisa Fowles-Pazdro,https://www.linkedin.com/in/parisa-fowles-pazdro-06455575,LinkedIn: Talkable post-purchase pet referral offer.,check_shopify.py + review,2026-12-02
S15,In Good Taste,https://ingoodtaste.com,Shopify,food/beverage,4,US wine DTC; Social Snowball on storefront; co-founders on About.,https://ingoodtaste.com/,Social Snowball,Social Snowball review Sep 2026 named In Good Taste; check found Social Snowball,Joe Welch,https://ingoodtaste.com/pages/about,About/CEO: Talkable for mini-bottle trial referrals.,check_shopify.py + review,2026-12-02
S16,YISE Beauty,https://yisebeauty.com,Shopify,beauty,4,US beauty; Yotpo and Social Snowball on storefront; founder LinkedIn.,https://www.yisebeauty.com/,Yotpo; Social Snowball,Social Snowball review Jun 2026 named YISE Beauty; check found Yotpo; Social Snowball,Molly Sims,https://www.linkedin.com/in/molly-sims-productions,LinkedIn founder: Talkable free vs dual loyalty/affiliate apps.,check_shopify.py + review,2026-12-02
S17,Pixie Lane,https://pixielane.com,Shopify,apparel,4,US apparel; Social Snowball on storefront; founder LinkedIn.,https://pixielane.com/,Social Snowball,Social Snowball review Jun 2026 named PixieLane; check found Social Snowball,Kristen Uppal,https://www.linkedin.com/in/kristen-uppal-745456176,LinkedIn founder: Talkable Shopify door for kid apparel repeats.,check_shopify.py + review,2026-12-02
S18,Poppy Handcrafted Popcorn,https://poppyhandcraftedpopcorn.com,Shopify,snacks,5,US snacks; UpPromote on storefront; founder Ginger Frank LinkedIn.,https://poppyhandcraftedpopcorn.com/,UpPromote,UpPromote review Dec 2026 named Poppy; check found UpPromote,Ginger Frank,https://www.linkedin.com/in/ginger-murphy-frank-97b78515b,LinkedIn: Talkable customer referral vs UpPromote affiliates.,check_shopify.py + review,2026-12-02
S19,Tropical Tallow,https://www.tropicaltallow.com,Shopify,skincare,5,US tallow skincare; UpPromote on storefront; founder on About.,https://www.tropicaltallow.com/,UpPromote,UpPromote review Nov 2026 named Tropical Tallow; check found UpPromote,Brittany,https://www.tropicaltallow.com/pages/about-us,About: free Talkable for 10k-order DTC referral loop.,check_shopify.py + review,2026-12-02
S20,Emily Skin Soothers,https://emilyskinsoothers.com,Shopify,skincare,5,US herbal skincare; UpPromote on storefront; founder public bio.,https://emilyskinsoothers.com/,UpPromote,UpPromote review Nov 2026 named Emily Skin Soothers; check found UpPromote,Michael Arsenault,https://www.internalartsacu.com/aboutmike.html,Founder page: Talkable vs UpPromote for eczema-care repeats.,check_shopify.py + review,2026-12-02
b01,Skiss,https://skiss.co/,Agents,design-library,5,Self-serve signup; shipped Nov 2026 with Claude Code; no referral tool,https://app.skiss.co/signup,none found,Indie Claude Code launch + PH,Tyronne M. (TJ),https://www.linkedin.com/in/tmaxxco,DM LinkedIn about Talkable skill.md invite block for Skiss accounts,cursor-3,2026-12-02
b02,Solo,https://thesolo.ai/,Agents,business-os,5,Private-beta request access; Cursor/Claude Code/Codex builders,https://thesolo.ai/,none found,Waitlist waves for vibe-coders,Rahul Chandrasekaran,https://www.linkedin.com/in/rahulchandrasekaran,Comment on his Solo LinkedIn post with skill.md invite offer,cursor-3,2026-12-02
b03,Artifact,https://www.artifactstudio.ai/,Agents,agent-harness,5,Waitlist/request beta; harness for Claude Code Cursor Codex,https://www.artifactstudio.ai/,none found,Pre-launch waitlist for agent builders,Garren DiPasquale,https://www.linkedin.com/in/garren,LinkedIn note tying Talkable invites to Artifact beta cohorts,cursor-3,2026-12-02
b04,Hexby,https://hexby.ai/,Agents,design-devtools,5,Free beta signup; designs with Claude Code Cursor Codex,https://hexby.ai/signup/,none found,PH Dec 2026 free beta,Honey Mittal,https://www.linkedin.com/in/honeymittal,LinkedIn to Honey: invite loop for Hexby beta seats,cursor-3,2026-12-02
b05,Emdash,https://emdash.com/,Agents,coding-agents,5,Get early access; ADE for Claude Code and Codex,https://emdash.com/,none found,YC W26 early access + open source ADE,Raban von Spiegel,https://x.com/rabanspiegel,X reply on Emdash launch threads with skill.md paste path,cursor-3,2026-12-02
b06,Remix,https://remix.is/,Agents,ai-content,5,Invite-only gate live; YC W26 self-serve later path,https://remix.is/,none found,Invite-only AI video agent,Sam Kaplan,https://www.linkedin.com/in/samrkaplan,LinkedIn: Talkable for Remix invite codes and creator invites,cursor-3,2026-12-02
b07,Cue,https://www.cuedesign.space/,Agents,ui-components,4,Live paid product; Cue Mobile invite-only; Cursor/Lovable stack,https://www.cuedesign.space/llms-full.txt,none found,Indie Cursor builders + invite-only mobile,Alok Srivastava,https://x.com/Alok619308,X DM referencing his build-in-public Cue posts,cursor-3,2026-12-02
b08,Fixture,https://www.fixture.ai/,Agents,crm,4,Request access early access; YC W26 agentic CRM,https://www.ycombinator.com/companies/fixture,none found,YC W26 request-access CRM,Matt Riley,https://x.com/matthewriley,X note: Talkable invites for Fixture early access cohorts,cursor-3,2026-12-02
b09,Orthogonal,https://www.orthogonal.com/,Agents,agent-infra,4,Live self-serve; Supabase auth hint; agent marketplace,https://www.orthogonal.com/,none found,YC W26 + PH Dec; Supabase stack,Christian Pickett,https://x.com/chrisspickett,X: skill.md invites for Orthogonal seller/buyer orgs,cursor-3,2026-12-02
b10,beacon.sh,https://beacon.sh/,Agents,agent-memory,4,Self-serve Sign in; memory for Cursor Claude Code Codex,https://beacon.sh/,none found,Nov 2026 PH #1 coding-agent tool,Justin D'Souza,https://x.com/jqdsouza,X reply on Beacon launch with Talkable invite sandbox offer,cursor-3,2026-12-02
```
