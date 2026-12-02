import { betterAuth } from "better-auth";
import { createAuthMiddleware } from "better-auth/api";
import Database from "better-sqlite3";
import path from "path";
import { normalizeInviteCode, redeemInvite } from "@/lib/talkable";

const dbPath = path.join(process.cwd(), "data.sqlite");

function inviteFromHeaders(headers: Headers | undefined) {
  if (!headers) return null;
  const cookie = headers.get("cookie") || "";
  const match = cookie.match(/(?:^|;\s*)talkable_invite=([^;]*)/);
  if (!match) return null;
  try {
    return normalizeInviteCode(decodeURIComponent(match[1]));
  } catch {
    return null;
  }
}

export const auth = betterAuth({
  database: new Database(dbPath),
  emailAndPassword: {
    enabled: true,
  },
  hooks: {
    after: createAuthMiddleware(async (ctx) => {
      if (ctx.path !== "/sign-up/email") return;

      const email = ctx.context.newSession?.user?.email;
      if (!email) return;

      const code = inviteFromHeaders(ctx.headers);
      if (!code) return;

      const ip =
        ctx.headers?.get("x-forwarded-for")?.split(",")[0]?.trim() ||
        ctx.headers?.get("x-real-ip") ||
        null;

      // Anyone can still sign up; redeem when a code is present.
      const status = await redeemInvite({ code, email, ip });
      if (status === "invalid" || status === "used_up") {
        console.warn(`[talkable] invite redeem status=${status} for ${email}`);
      }
    }),
  },
});
