import { headers } from "next/headers";
import { redirect } from "next/navigation";
import { TalkableOffer } from "@/components/TalkableOffer";
import { auth } from "@/lib/auth";
import { talkableIdentity } from "@/lib/talkable";
import styles from "../dashboard/page.module.css";

export default async function AccountPage() {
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
        <a className={styles.link} href="/dashboard">
          Dashboard
        </a>
      </header>
      <h1 className={styles.title}>Account</h1>
      <p className={styles.lead}>
        Profile for <strong>{session.user.name}</strong> ({session.user.email})
      </p>
      <section className={styles.panel}>
        <h2>Profile</h2>
        <p>Name: {session.user.name}</p>
        <p>Email: {session.user.email}</p>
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
