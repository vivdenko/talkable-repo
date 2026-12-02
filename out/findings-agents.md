# Findings: Talkable agents door (Cursor 1 tester)

Kyiv time, 2026-12-02. Product: InviteNotes in `app/`.

## Timing

| Milestone | Clock (Kyiv) | Minutes from Talkable prompt |
| --- | --- | ---: |
| Talkable skill / sandbox create | 13:52 | 0 |
| AI campaign preview ready (Test) | 13:53 | ~1 |
| Local preview + redeem `ok` | 13:56 | ~4 |
| Claim link sent | 15:52 | ~120 (waiting on owner email) |
| Claim completed (`moved`) | 15:55 | ~123 |
| Launch | — | **blocked** — after `moved`, agent cannot launch via API; owner launches in Talkable |

Active work on Talkable setup itself was ~4 minutes to preview, then ~3 minutes from claim email to `moved` once the owner acted.

## Where a non-technical founder can get stuck in Talkable's flow

1. **Permission prompts** — sandbox create, credential files under `~/.config/talkable/`, and `git push` each need explicit approval. Auto-review can stop mid-flow.
2. **Dev server must restart** after the agent writes Talkable keys to `.env.local`, or the invite block stays hidden with no visible error.
3. **Preview needs `?tkbl_campaign_id=…`** until launch; without it the block looks “broken”.
4. **Invite code hard to copy for agents** — block is cross-origin iframe; a11y tools don’t see the code (header `x-talkable-offer-code` works for automation).
5. **Claim email must be exact** — a typo hands the program to someone else, and nothing asks to confirm it.
6. **`moved` claim outcome** — if the email already has a Talkable login, keys on disk go stale; founder must copy a new private API key from Talkable “API integration” into `.env.local`, then launch in Talkable admin (agent cannot finish launch).
7. **Open signup** — anyone can still register until the product closes signup; founder must decide before treating the program as invite-only.
8. **No share image** — the campaign brief had no `og:image`, so shared invite links preview empty unless someone adds one.

Not Talkable's flow (our own test setup, listed for completeness): Cursor first opened a folder without the prompts, and the fresh SQLite database needed `npx auth migrate --yes` before signup worked.

## What Talkable can see on its servers vs not

**Talkable can see**

- Sandbox create, site slug, campaign build via AI assistant (brief text, brand tokens, URLs).
- Client header `X-Talkable-Client` (e.g. `cursor`).
- Advocate create / offer code issuance when the block loads (signed email + campaign id).
- Invite redemptions API (`ok` / `invalid` / `used_up`) with email + code (+ optional IP).
- Claim link send + claim/move into the owner’s Talkable account.
- Admin launch (when done in Talkable), campaign Test/Live status.

**Talkable cannot see (or only partially)**

- Which chat product / IDE channel started the work beyond the client header (Cursor vs Claude Code vs Codex is only as good as `X-Talkable-Client`).
- Local product traffic that never hits Talkable (plain `/signup` without redeem, notes content, better-auth sessions).
- Whether the founder opened the preview URL, or which agent transcript ran the steps.
- The private API key after `moved` until the founder pastes a new one (old sandbox key is dead).
- Production deploy / env secrets on the founder’s host — only what the live site later sends to Talkable APIs.

## Current state

- Site ID: `invitenotes-development`
- Campaign: InviteNotes (development), Test at claim time; launched by the owner from the Talkable admin at 16:19 (Live)
- Local: `TALKABLE_SITE_ID` updated; `TALKABLE_PRIVATE_API_KEY` is still the pre-claim sandbox key, which stopped working after the move (friction 6)
