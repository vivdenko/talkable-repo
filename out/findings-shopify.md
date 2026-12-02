# Shopify door: setup log (Dec 2, 2026, Kyiv time)

Store: Talkable Test Store (talkable-test-store-akzdovb4), development store, Basic test plan, sample data on.
App: Talkable Platform, https://apps.shopify.com/talkable-platform

| Time | Step | Minutes | Friction | Event Talkable can log |
| --- | --- | --- | --- | --- |
| 13:23 to 13:30 | Partner org + development store + identity verification | ~7 | Development stores require ID verification before any third-party app installs. Testing only; live merchants skip it | none |
| 13:31 | Install from the App Store listing, approve data access | <1 | none | App installed, store connected |
| 13:31 to 13:33 | Talkable builds the program automatically | ~2 | Screen promises "under a minute" | Program created in test mode |
| 13:33 | Program ready in the AI Assistant chat | 0 | See below | AI Assistant session started |
| 16:02 | Asked the AI Assistant: friend reward 15% off instead of $15 | <1 | It flagged that "first order" is not enforced: the advocate is rewarded for any friend who buys, new or existing | Assistant session, proposed change |
| 16:03 | Approved the change in the chat (Approve / Decline card) | <1 | none: Talkable created the new Shopify discounts and deleted the old one by itself | Offer changed |
| 16:03 | Approved the program in chat | <1 | none | approve_onboarding_setup |
| 16:13 | Theme editor deep link from the assistant, app embed already switched on, clicked Save | ~1 of work (10 incl. our delay) | Deep link opens a new browser tab; a merchant must find Save | App embed confirmed by Shopify |
| 16:14 | Assistant shows "Ready to launch" checklist | 0 | After launch the assistant can no longer change the offer, brand or sharing channels | Ready to launch |
| 16:18 | Owner confirms launch (launch card: Approve) | <1 | none: launch check passed, 4 campaigns + wallet pass live | Launched (Live) |

## What the program contains out of the box
- 4 campaigns: landing page (/pages/share), floating widget, account dashboard (/pages/referral-dashboard), post-purchase (Thank you page), plus an Apple/Google Wallet pass.
- Offer: $15 for the advocate, $15 for the friend. Set as 20% of a $75 default order value, because the store had no order history.
- Rewards: single-use Shopify discount codes, synced automatically. Advocate reward released after 7 days.
- Branding: Talkable defaults, not the store's colors and fonts.

## Friction points to quote in Part 1
1. A first-time installer sees a yellow banner: "Back after you uninstalled Talkable? Import the program setup file". It reads as an error on the first screen.
2. The cookie banner has only "Accept" and covers the AI Assistant message box.
3. The program starts in Talkable's default brand, not the store's. Out of the box, it doesn't look like the merchant's brand.
4. The landing page is not added to the store menu. Merchants must link it themselves, or it gets no traffic.
5. The default reward is based on a $75 assumed order value for new stores. It's fine for a test, but it may be wrong for a real store with real order history.
6. Chat timestamps show 3:32 AM while it was 13:32 in Kyiv (US time zone).

## Listing facts
- Launched November 4, 2026. 0 reviews. Category: Affiliate programs.
- Two older Talkable listings still live: talkable-lite (free, 14 reviews, 2019) and talkable-referrals ($59/month, 4 reviews).

## Second test session (16:02-16:14)
- Hands-on work from change request to "Ready to launch": about 4 minutes, excluding our own 10-minute pause.
- Install to ready-to-launch, counting only the product's own steps: about 8 minutes.
- Friction 7: the assistant stops being able to edit the offer, brand or sharing once the program is live. Post-launch optimisation moves to the admin UI, which a self-serve merchant has never seen.
- Friction 8: the "friend's first order" wording is not enforced by default; the assistant caught it and asked, which is good, but a merchant who skips the question rewards repeat customers too.
