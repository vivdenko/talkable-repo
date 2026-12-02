"use client";

import { useEffect } from "react";

type Props = {
  email: string;
  signedAt: string;
  signature: string;
  siteId: string;
};

declare global {
  interface Window {
    _talkableq?: unknown[];
  }
}

export function TalkableOffer({ email, signedAt, signature, siteId }: Props) {
  useEffect(() => {
    if (!siteId || !email || !signedAt || !signature) return;

    window._talkableq = window._talkableq || [];
    window._talkableq.push([
      "authenticate_customer",
      { email, signed_at: signedAt, signature },
    ]);
    window._talkableq.push([
      "register_affiliate",
      { campaign_tags: "invite-only" },
    ]);

    const src = `https://d2jjzw81hqbuqv.cloudfront.net/integration/clients/${siteId}.min.js`;
    if (document.querySelector(`script[src="${src}"]`)) return;

    const script = document.createElement("script");
    script.async = true;
    script.src = src;
    document.body.appendChild(script);
  }, [email, signedAt, signature, siteId]);

  return <div id="talkable-offer" />;
}
