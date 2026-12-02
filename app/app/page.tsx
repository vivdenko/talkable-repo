import Link from "next/link";
import styles from "./page.module.css";

export default function Home() {
  return (
    <main className={styles.main}>
      <p className={styles.brand}>InviteNotes</p>
      <h1 className={styles.title}>Notes that grow with invites</h1>
      <p className={styles.lead}>
        A tiny notes app. Sign up, invite friends, keep things simple.
      </p>
      <div className={styles.actions}>
        <Link className={styles.primary} href="/signup">
          Sign up
        </Link>
        <Link className={styles.secondary} href="/signin">
          Sign in
        </Link>
      </div>
    </main>
  );
}
