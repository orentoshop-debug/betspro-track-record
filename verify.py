#!/usr/bin/env python3
"""Recompute every BETSPRO seal in picks.csv and follow the chain.

seal = first 16 hex chars of SHA-256("BPT|" + prev_seal + "|" + id + "|" + published_ms
                                     + "|" + book + "|" + odds + "|" + probability + "|" + kickoff)
Usage: python3 verify.py [picks.csv]
"""
import csv, hashlib, sys

path = sys.argv[1] if len(sys.argv) > 1 else "picks.csv"
rows = list(csv.DictReader(open(path, newline="", encoding="utf-8")))
by_seal = {r["seal"]: r for r in rows}
bad, missing = [], []
for r in rows:
    s = "|".join(["BPT", r["prev_seal"], r["id"], r["published_ms"], r["book"], r["odds"], r["probability"], r["kickoff"]])
    if hashlib.sha256(s.encode("utf-8")).hexdigest()[:16] != r["seal"]:
        bad.append(r)
    if r["prev_seal"] != "genesis" and r["prev_seal"] not in by_seal:
        missing.append(r)

print(f"{len(rows)} picks, {len(rows) - len(bad)} seals valid")
for r in bad:
    print(f"  INVALID seal: {r['id']} ({r['match']})")
for r in missing:
    print(f"  previous seal {r['prev_seal']} not in file before {r['match']} ({r['kickoff'][:10]}): "
          "that pick is still open, or it was removed")
sys.exit(1 if bad else 0)
