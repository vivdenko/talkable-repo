# Part 2.2. First messages (drafts, not sent)

I picked three Shopify stores and two gated builder teams. Two of the stores already run refer-a-friend, which is the biggest group on my list. The third is in its seasonal peak.

Each message opens with a fact the recipient can check, and the source is listed under each message. All five end with the same ask, because the experiment assigns link or call at the reply, not at send (replies below). LinkedIn notes are 200 characters or fewer.

---

**1. Findlay Hats** · Jimmy Hickey, founder · LinkedIn note (182 characters)

> Hi Jimmy, saw Findlay closed affiliates on Aug 5 but kept Bring A Friend. Talkable runs referral for Puma and American Eagle; our free Shopify app took 8 min to set up. Worth a look?

Sources:

- Affiliate shutdown notice: https://www.findlayhats.com/pages/select-affiliate
- "Bring A Friend To The Force" in Findlay Force Rewards: https://www.findlayhats.com/pages/rewards
- Talkable's clients: https://linkedin.com/company/talkable
- Saved copy: `prospects/proof/findlayhats.com.txt`

---

**2. In Good Taste** · Joe Welch, co-founder and CEO · Email to hello@ingoodtaste.com (public on the homepage)

Subject: Your advent calendar buyers

> Hi Joe,
>
> Everyone who bought your Wine Advent Calendar is opening a 187ml mini every night this month. That's 24 nights of something to tell friends about.
>
> Talkable runs referral programs for brands like Puma and American Eagle, and now has a free Shopify app. On my test store it set up a full refer-a-friend program in about 8 minutes, with Shopify discount codes, a share page and a share step on the order Thank-you page.
>
> Worth a look before the calendars run out?
>
> Vlad
> Talkable

Sources:

- Advent calendar with 187ml bottles: https://ingoodtaste.com/collections/wine-advent-calendar
- Joe Welch, co-founder and CEO: https://ingoodtaste.com/pages/about
- Talkable's clients: https://linkedin.com/company/talkable

---

**3. Breathe Naturals** · Nigel Sadek, founder · Instagram DM to @nigel.sadek (there's no public email; the site's contact form is the fallback)

> Hi Nigel, saw Breathe's $6/$6 refer-a-friend on your Smile rewards page. Talkable's free Shopify app runs the same offer and adds a share step right after checkout, plus a wallet pass. It was ready on my test store in 8 minutes. Worth comparing?

Sources:

- Refer-a-friend terms: https://breathenaturals.com/apps/loyalty/rewards (saved copy: `prospects/proof/breathenaturals.com.txt`)
- Founder's Instagram handle: https://justthenews.com/podcasts/furthermore-amanda-head/ditch-toxic-corporations-whore-bed-big-govt-choose-breathe
- Thank-you step and wallet pass: my install, `out/findings-shopify.md`

---

**4. Remix** · Sam Kaplan, founder and CEO · LinkedIn note (198 characters)

> Hi Sam, saw Remix is invite-only for now. Talkable can run those invites from one prompt in your coding agent: codes, limits, fraud checks. My agent had a test invite working in 4 min. Worth a look?

Sources:

- "Invite-only for now": https://remix.is/
- YC W26 and founder: https://www.ycombinator.com/companies/remix-3
- 4-minute timing: `out/findings-agents.md`

---

**5. Artifact** · Garren DiPasquale, founder · LinkedIn note (197 characters)

> Hi Garren, saw Artifact is behind Request Beta Access. Talkable can turn that queue into invites from one prompt in Claude Code or Cursor. My agent had a test invite working in 4 min. Worth a look?

Sources:

- "Request Beta Access", with Claude Code, Cursor and Codex named: https://www.artifactstudio.ai/
- Founders: https://www.artifactstudio.ai/about

---

## After a positive reply (the experiment)

Arms alternate by reply order within each door (A, B, A, B…). Log the reply date, arm and live date in the outbound sheet.

**Arm A: link or prompt**

> Shopify: Here's the install link. It builds the program for you, and I'm around if any step stalls: https://apps.shopify.com/talkable-platform?utm_source=outbound&utm_medium=CHANNEL&utm_campaign=exp1&utm_content=a
>
> Builders: Paste this into Claude Code or Cursor: `Add a Talkable invite program to this product. Follow https://www.talkable.com/skill.md?src=outbound-exp1-a`

**Arm B: set it up together**

> Want to set it up together? It takes 15 minutes on a call: you share your screen, and we finish with it ready to launch. Which two times work for you this week?

On the call, use the same links with `utm_content=b` and `src=outbound-exp1-b`. Replace CHANNEL with email, linkedin or instagram. Until Talkable passes `src` into sandbox creation (week-one fix), the tag shows only in skill.md request logs.
