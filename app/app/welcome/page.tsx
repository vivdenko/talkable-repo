import { headers } from "next/headers";
import { redirect } from "next/navigation";
import { TalkableOffer } from "@/components/TalkableOffer";
import { auth } from "@/lib/auth";
import { talkableIdentity } from "@/lib/talkable";
import styles from "../dashboard/page.module.css";

export default async function WelcomePage() {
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
          Go to dashboard
        </a>
      </header>
      <h1 className={styles.title}>Welcome</h1>
      <p className={styles.lead}>
        You&apos;re in. Invite friends when you&apos;re ready.
      </p>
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
