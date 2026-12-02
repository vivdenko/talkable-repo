# Shopify door: setup log (Dec 2, 2026, Kyiv time)

Store: Talkable Test Store (talkable-test-store-akzdovb4), development store, Basic test plan, sample data on.
App: Talkable Platform, https://apps.shopify.com/talkable-platform

| Time | Step | Minutes | Friction | Event Talkable can log |
| --- | --- | --- | --- | --- |
| 13:23 to 13:30 | Partner org + development store + identity verification | ~7 | Development stores require ID verification before any third-party app installs. Testing only; live merchants skip it | none |
| 13:31 | Install from the App Store listing, approve data access | <1 | none | App installed, store connected |
| 13:31 to 13:33 | Talkable builds the program automatically | ~2 | Screen promises "under a minute" | Program created in test mode |
| 13:33 | Program ready in the AI Assistant chat | 0 | See below | AI Assistant session started |
| next | Owner reviews, asks for changes, approves | you | | Approval |
| next | Shopify steps: theme app embed (required), Thank you page block (optional) | you | Embed is a theme editor step outside Talkable | App embed enabled |
| next | Owner confirms launch | you | | Launched (Live) |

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
