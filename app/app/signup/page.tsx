"use client";

import Link from "next/link";
import { useRouter, useSearchParams } from "next/navigation";
import { FormEvent, Suspense, useEffect, useState } from "react";
import { authClient } from "@/lib/auth-client";
import styles from "../auth.module.css";

const INVITE_COOKIE = "talkable_invite";

function readInviteCookie() {
  if (typeof document === "undefined") return "";
  const match = document.cookie.match(/(?:^|;\s*)talkable_invite=([^;]*)/);
  return match ? decodeURIComponent(match[1]) : "";
}

function writeInviteCookie(code: string) {
  const cleaned = code.trim();
  if (!cleaned || !/^[A-Za-z0-9]+$/.test(cleaned)) {
    document.cookie = `${INVITE_COOKIE}=; Max-Age=0; Path=/; SameSite=Lax`;
    return;
  }
  document.cookie = `${INVITE_COOKIE}=${encodeURIComponent(cleaned)}; Max-Age=3600; Path=/; SameSite=Lax`;
}

function SignupForm() {
  const router = useRouter();
  const searchParams = useSearchParams();
  const [name, setName] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [invite, setInvite] = useState("");
  const [error, setError] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    const fromUrl = (searchParams.get("invite") || "").trim();
    if (fromUrl && /^[A-Za-z0-9]+$/.test(fromUrl)) {
      writeInviteCookie(fromUrl);
      setInvite(fromUrl);
      return;
    }
    setInvite(readInviteCookie());
  }, [searchParams]);

  async function onSubmit(e: FormEvent) {
    e.preventDefault();
    setError(null);
    setLoading(true);
    writeInviteCookie(invite);

    const { error: signUpError } = await authClient.signUp.email({
      name,
      email,
      password,
      callbackURL: "/dashboard",
    });

    setLoading(false);
    if (signUpError) {
      setError(signUpError.message || "Could not sign up");
      return;
    }
    router.push("/dashboard");
    router.refresh();
  }

  return (
    <main className={styles.main}>
      <p className={styles.brand}>InviteNotes</p>
      <h1 className={styles.title}>Create account</h1>
      <form className={styles.form} onSubmit={onSubmit}>
        <label className={styles.label}>
          Name
          <input
            className={styles.input}
            value={name}
            onChange={(e) => setName(e.target.value)}
            required
            autoComplete="name"
          />
        </label>
        <label className={styles.label}>
          Email
          <input
            className={styles.input}
            type="email"
            value={email}
            onChange={(e) => setEmail(e.target.value)}
            required
            autoComplete="email"
          />
        </label>
        <label className={styles.label}>
          Password
          <input
            className={styles.input}
            type="password"
            value={password}
            onChange={(e) => setPassword(e.target.value)}
            required
            minLength={8}
            autoComplete="new-password"
          />
        </label>
        <label className={styles.label}>
          Invite code
          <input
            className={styles.input}
            value={invite}
            onChange={(e) => {
              const next = e.target.value;
              setInvite(next);
              writeInviteCookie(next);
            }}
            autoComplete="off"
            placeholder="Optional for now"
          />
        </label>
        {error ? <p className={styles.error}>{error}</p> : null}
        <button className={styles.button} type="submit" disabled={loading}>
          {loading ? "Signing up…" : "Sign up"}
        </button>
      </form>
      <p className={styles.footer}>
        Already have an account? <Link href="/signin">Sign in</Link>
      </p>
    </main>
  );
}

export default function SignupPage() {
  return (
    <Suspense fallback={<main className={styles.main}>Loading…</main>}>
      <SignupForm />
    </Suspense>
  );
}
