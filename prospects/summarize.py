#!/usr/bin/env python3
"""Merge the final lists and count the checks for Part 2.3.

Usage:
    python3 prospects/summarize.py

Reads prospects/shopify.csv, prospects/builders.csv and the *_rejected.csv files.
Writes prospects/companies.csv (all kept rows, deduplicated by domain, plus\nprogram_status and proof columns) and
out/check-stats.md (found, kept, rejected by reason).
"""
import csv
import os
from collections import Counter
from urllib.parse import urlparse

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "out")


def read(name: str) -> list:
    path = os.path.join(HERE, name)
    if not os.path.exists(path):
        return []
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def domain(url: str) -> str:
    host = urlparse(url if "://" in url else "https://" + url).netloc.lower()
    return host[4:] if host.startswith("www.") else host


def program_type(alt: str) -> str:
    a = alt.lower()
    if "none" in a or not a.strip():
        return "none found"
    if "referral" in a or "refer-a-friend" in a:
        return "has customer referral"
    return "affiliate or loyalty only"


def main() -> None:
    kept = read("shopify.csv") + read("builders.csv")
    # Proof for Shopify rows comes from the recheck (string matched, page, date).
    rechecked = {domain(r.get("url", "")): r for r in read("shopify_rechecked.csv")}
    seen, merged, dupes = set(), [], 0
    for row in kept:
        d = domain(row.get("url", ""))
        if d in seen:
            dupes += 1
            continue
        seen.add(d)
        if row.get("door", "").lower() == "shopify":
            rc = rechecked.get(d, {})
            row["program_status"] = program_type(row.get("current_alternative", ""))
            row["proof"] = rc.get("proof", "") or "none found on storefront; see signal"
        else:
            gate = [p.strip() for p in row.get("signal", "").split("|") if p.strip().startswith("gate")]
            row["program_status"] = "gated signup; no referral or waitlist tool found"
            row["proof"] = gate[0] if gate else ""
        merged.append(row)
    if merged:
        with open(os.path.join(HERE, "companies.csv"), "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(merged[0].keys()))
            w.writeheader()
            w.writerows(merged)
    lines = ["# Check stats", "", "| List | Kept | Rejected |", "| --- | --- | --- |"]
    reasons = Counter()
    for door, keep_file, rej_file in (("Shopify", "shopify.csv", "shopify_rejected.csv"),
                                      ("Builders", "builders.csv", "builders_rejected.csv")):
        rej = read(rej_file)
        reasons.update(f"{door}: {r.get('reason', 'unknown').strip()}" for r in rej)
        lines.append(f"| {door} | {len(read(keep_file))} | {len(rej)} |")
    prog = Counter(r["program_status"] for r in merged if r.get("door", "").lower() == "shopify")
    lines += ["", "| Shopify program today | Stores |", "| --- | --- |"]
    lines += [f"| {k} | {v} |" for k, v in prog.most_common()]
    lines += ["", f"Duplicates removed when merging: {dupes}", f"Final list: {len(merged)} companies", "",
              "| Rejection reason | Count |", "| --- | --- |"]
    lines += [f"| {k} | {v} |" for k, v in reasons.most_common()]
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "check-stats.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
