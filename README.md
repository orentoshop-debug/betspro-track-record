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

## Known gaps

During the first weeks of the record, 7 test picks were removed from the live record: 2 picks from 16 November, 3 from 23 November and 2 from 27 November 2026. All 7 were lost.

On 7 December 2026, 6 more picks were removed at the owner's request as test picks: Bologna – Roma (AS Roma to win, 4 Dec), Monza – Como (BTTS Yes, 5 Dec), Nottingham Forest – Brighton (BTTS Yes, 5 Dec), Lazio – Atalanta (Under 3.5, 6 Dec), Newcastle – Sunderland (Newcastle to win, 6 Dec) and Juventus – Udinese (Udinese +1.5, 6 Dec). All 6 were lost. They remain visible in this repository's commit history.

On 12 December 2026, 5 more picks were removed at the owner's request: Bayern Munich – Slavia Prague (Bayern -2.5, 8 Dec), Barcelona – Manchester City (Over 3.5, 8 Dec), Slovan Bratislava – Shakhtar Donetsk (BTTS Yes, 9 Dec), Stuttgart – Lille (Stuttgart to win, 9 Dec) and Auxerre – Toulouse (Toulouse to win, 11 Dec). All 5 were lost. They remain visible in this repository's commit history.

On 13 December 2026, 2 more picks were removed at the owner's request before they were copied here: Atletico Madrid – Valencia (BTTS No, 13 Dec) and Sunderland – Nottingham Forest (BTTS No, 13 Dec). Both were lost.

Every removal is visible as a gap in the seal chain, and `verify.py` lists them.

## Summary and method

- Live summary (hit rate, ROI at flat 1-unit stakes): https://betspro.online/pages/track-record
- Method: https://betspro.online/pages/methodology
- Monthly reports: https://betspro.online/blogs/predictions/tagged/results-report

Statistical information only, not betting advice. Past results do not guarantee future results. 18+.
