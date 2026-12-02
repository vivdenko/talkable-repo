import crypto from "crypto";

export function talkableIdentity(email: string) {
  const key = process.env.TALKABLE_PRIVATE_API_KEY;
  if (!key) {
    if (process.env.NODE_ENV === "development") {
      console.warn(
        "[talkable] TALKABLE_PRIVATE_API_KEY is missing; invite block will stay hidden.",
      );
    }
    return null;
  }

  const normalized = email.toLowerCase();
  const signedAt = String(Math.floor(Date.now() / 1000));
  const signature = crypto
    .createHmac("sha256", key)
    .update(`invite-only:v1:${normalized}:${signedAt}`)
    .digest("hex");

  return {
    email: normalized,
    signed_at: signedAt,
    signature,
    site_id: process.env.TALKABLE_SITE_ID || "",
  };
}

export function normalizeInviteCode(raw: string | null | undefined) {
  const code = (raw || "").trim();
  if (!code || !/^[A-Za-z0-9]+$/.test(code)) return null;
  return code;
}

export async function redeemInvite(opts: {
  code: string;
  email: string;
  ip?: string | null;
}): Promise<"ok" | "invalid" | "used_up" | "failed"> {
  const key = process.env.TALKABLE_PRIVATE_API_KEY;
  const siteSlug = process.env.TALKABLE_SITE_ID;
  if (!key || !siteSlug) {
    if (process.env.NODE_ENV === "development") {
      console.warn(
        "[talkable] missing TALKABLE_SITE_ID or TALKABLE_PRIVATE_API_KEY; skipping redeem.",
      );
    }
    return "failed";
  }

  try {
    const res = await fetch("https://www.talkable.com/api/v2/invite_redemptions", {
      method: "POST",
      headers: {
        Authorization: `Bearer ${key}`,
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        site_slug: siteSlug,
        code: opts.code,
        email: opts.email.toLowerCase(),
        ...(opts.ip ? { ip_address: opts.ip } : {}),
      }),
    });

    if (res.status === 429) return "failed";

    const data = (await res.json()) as {
      ok?: boolean;
      result?: { status?: string };
    };

    const status = data?.result?.status;
    if (status === "ok" || status === "invalid" || status === "used_up") {
      return status;
    }
    return "failed";
  } catch {
    return "failed";
  }
}
