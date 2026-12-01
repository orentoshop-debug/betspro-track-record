# BETSPRO Track Record

Every settled Analysts' Pick published by [BETSPRO](https://betspro.online), a free football and basketball analytics site. Wins and losses, appended automatically every hour by a GitHub Action (`update.py`) that reads the public record. Rows are never rewritten, so the commit history of this repository is an independent, dated copy of the record.

## Files

- `picks.csv`: one row per settled pick: id, published time (ms and UTC), kick-off, sport, competition, match, pick, book, odds, model probability, score, outcome (won / lost / void), previous seal, seal.
- `update.py`: the hourly job that appends new settled picks.
- `verify.py`: recomputes every seal and follows the chain. Run `python3 verify.py`.

## How the seals work

Each pick is sealed when it is published, before kick-off:

```
seal = first 16 hex characters of
       SHA-256("BPT|" + previous seal + "|" + id + "|" + published_ms + "|" + book + "|" + odds + "|" + probability + "|" + kickoff)
```

Because every seal includes the previous one, a pick cannot be changed without its seal failing, and a removed pick leaves a gap that `verify.py` reports. The `book` column is only part of the seal input; BETSPRO does not recommend any bookmaker.

## Known gaps (beta, November 2026)

During the first weeks of the record, 7 test picks were removed from the live record: 2 picks from 16 November, 3 from 23 November and 2 from 27 November 2026. All 7 were lost. Their removal is visible as gaps in the seal chain, and `verify.py` lists them. No pick has been removed since 1 December 2026, and every pick from that date forms an unbroken chain.

## Summary and method

- Live summary (hit rate, ROI at flat 1-unit stakes): https://betspro.online/pages/track-record
- Method: https://betspro.online/pages/methodology
- Monthly reports: https://betspro.online/blogs/predictions/tagged/results-report

Statistical information only, not betting advice. Past results do not guarantee future results. 18+.
