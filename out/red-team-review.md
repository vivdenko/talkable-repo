# Red-team review (fresh Claude chat with web search, no history), 16:38 Kyiv

Status: all ranked fixes below were applied between 16:46 and 17:43 (see `LOG.md`). The review is kept unedited as evidence of how the output was checked.

Overall: I'd move this candidate forward. The measurement section and the hands-on product tests are better than most submissions. The parts I can click don't hold up yet, though. Two of the five "ready to send" openers say something false, and the Shopify evidence links don't show the apps they claim. The brief is testing exactly this skill ("how you checked the output"), so these problems cost more than their size suggests.

1. Brief items
#	Item	Call	Reason
P1.1	Your own target	Pass	25 live by day 90, "live" is defined, and the funnel math adds up (40 → 28 → 16.8 ≈ 17, plus 8 inbound). The day-30 figure of 8 isn't derived from anything.
P1.2	Who first, and what they use today	Pass	Two segments, backed by your own counts. I recounted the CSV: SS 7, UpPromote 6, Yotpo 4, Smile 2, RC 1 all match. The weak spot is that affiliate apps do a different job from customer referral, so "same result, free" will get "we already have that."
P1.3	Up to 3 channels, and why	Pass	Three channels, each with a reason and a specific first move.
P1.4	Measurement, including the in-agent and in-admin step	Pass	Strongest section: per-door stages, plus two tracking gaps you found by running the setup yourself. One problem: "live" is defined three different ways on the page.
P1.5	First experiment, and how you'd know	Fail	At your own rates, a 30-account arm expects about 1 team live (30 × 8% × 70% × 60% = 1.0). So the "fewer than 2 live → stop" line fires almost whatever the real effect is, and 4 vs 1 can't be told apart from noise.
P2.1	30 companies with all fields	Pass	Every field is filled for all 30. But 11 of the 20 Shopify "contact routes" are pages you can't send a message from, and my sample found one contradicted row and one wrong "none found."
P2.2	5 messages, ready to send	Fail	Two openers are false. The email draft has no email address. All three LinkedIn notes are over the 200-character limit, and one is over 300.
P2.3	Tools, prompts, checks	Pass	The repo is public and has prompts/. Gaps: no prompt appears in the doc itself. The builder counts don't reconcile (35 checked − 16 rejected = 19, but 10 kept). The 12 stores that returned HTTP 429 are labelled "not live", but they're actually "couldn't check."
2. Claims with no source and no "assumption" label

Part 1

"$1–20M": there's no revenue data anywhere in the CSV.
"Pay for a referral or affiliate app" and "spend already exist": a script on the page shows the app is installed, not that the store is on a paid plan.
"The same result, free": affiliate commissions and customer refer-a-friend are different results.
Builders "invite by hand or have their agent hand-roll codes": your checks show the absence of a referral tool, not how these teams invite.
The listing's launch date, 0 reviews, and "Affiliate programs" category have no link. They're true: the listing is called Talkable Platform, is free, has no reviews yet, launched November 4, 2026, and sits under Affiliate programs. Just add the link. 
apps.shopify.com
"Two older Talkable listings… one at $59 a month": no link.
"Merchants search there with intent": no data.
"52.3K installs… names 10 tools": the skill isn't named and there's no link.
"Builders ask their agent, and the agent picks the tool": no source.

CSV

19 of the 20 Shopify signal cells cite an App Store review with no URL. Only S05 links one.
The builder signals (YC batch, Product Hunt date or rank) are unlinked everywhere except b08.
S13's "Impact/Snowball stack": Impact doesn't appear anywhere else in the bundle.
S19's "10k-order DTC": no source.
3. Ten random rows (drawn with random.sample)
Row	What the evidence page shows	Supports why_fit?
S02 Liminal Elixirs	It's an Australian skincare brand, but a visitor sees no rewards or referral wording and nothing naming ReferralCandy	No
S03 ThighPro	The products are padded compression shorts and leggings for baseball, softball, lacrosse and football, and there's no sign of an affiliate program	No
S05 Supps Central	A points program (3 per $1) whose anchors carry a "#smile-" prefix and whose images sit on SweetTooth storage, Smile's former name	Yes
S07 Sunborn	It does sell baby and parent skincare, but the only program visible is a customer loyalty scheme, with no affiliate program	Partly
S12 Findlay Hats	The footer has an affiliate link and a rewards link, but the affiliate page is now a shutdown notice: codes stopped working on August 5, 2026	Contradicted
S16 YISE Beauty	Molly Sims's skincare line, with rewards and ambassador pages linked but no app named	Partly
S18 Poppy	An affiliate sign-up link and a points program, with no platform named	Partly
b03 Artifact	It's gated behind "Request Beta Access", names Claude Code, Cursor and Codex, and lists Garren DiPasquale	Yes
b06 Remix	The homepage says "Invite-only for now."	Yes
b09 Orthogonal	An agent API marketplace with a get-your-key CTA; Supabase appears only in image hostnames	Yes, but "auth hint" is overstated 
liminalelixir.com.au
 +10

What this means: the builder rows hold up (3 of 3). The Shopify rows mostly don't: 1 of 7 is supported by what a reviewer sees. That's because your proof sits in the page source, and nobody reviewing will open the source. Also, 3 of the 7 stores (Sunborn, Findlay, Poppy) run a loyalty program the CSV doesn't list.

4. Message facts
Msg	What the source shows	Call
1 Findlay	The affiliate program was shut down in August (see above). On the homepage the founder signs as "Jimmy", with no surname	False as written. Don't send
2 In Good Taste	The About page lists Joe Welch as Co-founder, CEO ✓. The homepage sells 187 ml minis, advent calendars and a wine club, so "wine flights" in the subject is off. No affiliate link is visible	Name confirmed. The app can't be verified, and the subject line needs changing
3 Breathe	The rewards page runs a refer-a-friend program: $6 off for the friend, $6 to the referrer per purchase, and it shows Smile.io markers. Nigel Sadek signs as Founder ✓	False. "Couldn't find a referral program" is wrong
4 Remix	YC's page has Remix in Winter 2026, with Sam Kaplan as Founder/CEO. It lists the site as remix.re, which redirects to remix.is ✓	Confirmed
5 Skiss	Indie Hackers returned an error, so I couldn't open the post. Skiss is a website design-capture library, which fits the post title. But Cue, which is also on your list, has its own six-weeks design-library story on IH	Unverified. Confirm TJ wrote the post 
www.findlayhats.com
 +7

The pattern: your checker reports which scripts load on the page, not what the store actually runs today. Its Smile check only looks at the homepage, while Breathe's referral program lives on /apps/loyalty/rewards. That's the same path your own S05 evidence uses.

5. Part 1 vs Part 2

What matches: the app counts, the outbound channel, and the "open with a fact from their store" approach.

What doesn't:

Segment 2 says the builders "gate signup." Only 5 of the 10 builder rows are gated. b01, b04, b09 and b10 have open signup, and message 5 goes to b01. Most rows also show teams that build for coding-agent users, not teams that build with coding agents.
The experiment says "one segment, same opener." The five drafts span three segments and five openers, yet they're labelled as arms.
The week-one fix is ?src= tracking, but no message carries it. The prompt on agents.talkable.com has no query parameters, and message 5 pastes it unchanged. 
agents.talkable.com
"Live" has three definitions: invite or referral, redemption, and share.
LinkedIn can't carry 50 messages a week on a free account. Free accounts get 200-character notes, and only 5 notes per month. 
phantombuster
6. Does Part 1 fit on one page?

Barely. It's 659 words. I rendered it three ways:

A4, Arial 11 pt: exactly one page.
US Letter: one line spills onto page 2.
Word default styles: about 1.5 pages.

Cut about 100 words. Also, the "Two gaps" bullets need a blank line above them, or they collapse into one paragraph when exported.

7. Top 5 fixes, ranked
Rewrite the five messages after rechecking each fact.
Findlay: open on the August shutdown.
Breathe: drop it, or say "you already run refer-a-friend on Smile."
In Good Taste: find an email address, and use the advent calendars as the hook instead of "wine flights."
LinkedIn notes: cut them to 200 characters or less.
Add per-arm src/UTM tags.
Make the Shopify evidence provable to someone who clicks.
Link the App Store review.
Add a proof column with the string the script matched and the date, and commit the fetched HTML.
Make the checker also fetch /apps/loyalty/rewards and /pages/rewards, and flag "program closed" text.
Recount the "17 of 20".
Randomize at the positive reply, not at send. Use the same first message for everyone. When someone replies, alternate link vs call. Your funnel gives about 20 replies per arm. At your 42% reply-to-live rate, that's about 8 live in arm A, so you can actually read the result.
Make segment 2 match the builder rows. Either redefine the segment or replace b01, b04, b09 and b10. Then send message 5 to a gated team, and settle on one definition of "live."
Source or label everything in section 2, then trim to one Letter page. Also reconcile 35 → 16 → 10 builders and relabel the HTTP 429 stores as "couldn't check." Cutting the unsourced lines gets you most of the 100 words.

I can make fixes 1 and 2 in your repo: the rewritten messages, and a patched check_shopify.py re-run over all 20 stores.

Sources: vivdenko/talkable-repo (I cloned it to check the prompts, check_shopify.py and the builder CSVs)