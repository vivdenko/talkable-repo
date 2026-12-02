import { headers } from "next/headers";
import { redirect } from "next/navigation";
import { TalkableOffer } from "@/components/TalkableOffer";
import { auth } from "@/lib/auth";
import { talkableIdentity } from "@/lib/talkable";
import { SignOutButton } from "./sign-out-button";
import styles from "./page.module.css";

export default async function DashboardPage() {
  const session = await auth.api.getSession({
    headers: await headers(),
  });

  if (!session) {
    redirect("/signin");
  }

  const identity = talkableIdentity(session.user.email);

  return (
    <main className={styles.main}>
      <header className={styles.header}>
        <p className={styles.brand}>InviteNotes</p>
        <div className={styles.headerActions}>
          <a className={styles.link} href="/account">
            Account
          </a>
          <SignOutButton />
        </div>
      </header>
      <h1 className={styles.title}>Dashboard</h1>
      <p className={styles.lead}>
        Signed in as <strong>{session.user.email}</strong>
      </p>
      <section className={styles.panel}>
        <h2>Your notes</h2>
        <p>Welcome in. Your personal notes space is ready.</p>
      </section>
      {identity?.site_id ? (
        <TalkableOffer
          email={identity.email}
          signedAt={identity.signed_at}
          signature={identity.signature}
          siteId={identity.site_id}
        />
      ) : null}
    </main>
  );
}
