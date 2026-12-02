"use client";

import { useRouter } from "next/navigation";
import { authClient } from "@/lib/auth-client";

export function SignOutButton() {
  const router = useRouter();

  return (
    <button
      type="button"
      onClick={async () => {
        await authClient.signOut();
        router.push("/signin");
        router.refresh();
      }}
      style={{
        border: "1px solid #d1d5db",
        borderRadius: 8,
        padding: "0.45rem 0.8rem",
        background: "#fff",
        cursor: "pointer",
        fontWeight: 600,
      }}
    >
      Sign out
    </button>
  );
}
