#!/usr/bin/env python3
"""Append newly settled BETSPRO Analysts' Picks to picks.csv (run daily by GitHub Actions).

Reads the public record (the same data as https://betspro.online/pages/track-record) and appends
every settled pick that is not in the file yet. Existing rows are never changed.
"""
import csv, io, json, os, urllib.request
from datetime import datetime, timezone

URL = os.environ.get("BETSPRO_URL", "https://script.google.com/macros/s/AKfycbx-y6b9CXfivKF3AIp_EOwM1BmATsVIOweEw_MZM8SiCFLJI8m_ffavGXkG-c1kuuyR/exec?op=tips")
FILE = "picks.csv"
COLS = ["id", "published_ms", "published_utc", "kickoff", "sport", "competition", "match", "pick", "book",
        "odds", "probability", "score", "outcome", "prev_seal", "seal"]

def main():
    raw = urllib.request.urlopen(urllib.request.Request(URL, headers={"User-Agent": "betspro-track-record"}), timeout=60).read()
    # keep numbers exactly as published (the seal is computed from their text form)
    data = json.loads(raw, parse_float=str, parse_int=str)
    have, rows = set(), []
    if os.path.exists(FILE):
        rows = list(csv.DictReader(open(FILE, newline="", encoding="utf-8")))
        have = {r["id"] for r in rows}
    new = [x for x in reversed(data.get("history", [])) if x.get("r") and x.get("hx") and x["id"] not in have]
    new.sort(key=lambda x: int(x["t"]))
    for x in new:
        comp = (x.get("c") + " - " if x.get("c") else "") + (x.get("lg") or "")
        rows.append({
            "id": x["id"], "published_ms": x["t"],
            "published_utc": datetime.fromtimestamp(int(x["t"]) / 1000, timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3] + "Z",
            "kickoff": x["st"], "sport": "basketball" if x.get("sp") == "bb" else "football", "competition": comp,
            "match": f'{x.get("h", "")} - {x.get("a", "")}', "pick": x.get("l", ""), "book": x.get("bk", ""),
            "odds": x["o"], "probability": x["p"], "score": x.get("res") or "",
            "outcome": {"won": "won", "lost": "lost"}.get(x["r"], "void"), "prev_seal": x.get("ph", ""), "seal": x["hx"]})
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=COLS, lineterminator="\n")
    w.writeheader(); w.writerows(rows)
    open(FILE, "w", encoding="utf-8", newline="").write(buf.getvalue())
    print(f"{len(new)} new, {len(rows)} total")

if __name__ == "__main__":
    main()
