<!-- BEGIN:nextjs-agent-rules -->

## This is NOT the Next.js you know

This version has breaking changes — APIs, conventions, and file structure may all differ from your training data. Read the relevant guide in `node_modules/next/dist/docs/` (resolved from this file's directory; in monorepos the `next` package may not be visible from the repo root) before writing any code. Heed deprecation notices.

This block is written and re-added by `next dev` — verify at `node_modules/next/dist/server/lib/generate-agent-files.js`. Removing it from a diff only re-creates the uncommitted change; committing it with your work keeps the tree clean.

<!-- END:nextjs-agent-rules -->

## Talkable invite program

Signed-in users invite friends with a Talkable invite block. Each environment has its own Talkable site. Talkable
keeps the copy, the brand, the number of invites per user, the layout and the signup URL of the block. Do not
change them in this repo.

To change them, or to finish the setup, ask the owner. The owner can do it in Talkable, or ask an agent to
follow `https://www.talkable.com/skill.md` again.

- Block: `components/TalkableOffer.tsx`, on `/dashboard`, `/account`, `/welcome`
- Signup check: `lib/auth.ts` (after `/sign-up/email`) + `lib/talkable.ts`
- Site IDs: development invitenotes-development, staging none, production none.
- Config: `TALKABLE_SITE_ID` and `TALKABLE_PRIVATE_API_KEY` in each environment. `.env.local` has the development
  values. Never print or commit a key.
