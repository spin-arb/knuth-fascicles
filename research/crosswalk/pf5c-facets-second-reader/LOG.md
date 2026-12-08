# classification-crosswalk--pf5c-facets-second-reader: log

Append-only. Times UTC.

## 2026-12-08 01:20 frozen before reading

**Range.** The 26 concept records whose first `defined_in` locator is pre-fascicle 5c (Section
7.2.2.1, dancing links) at master `2e90db2841`: all 70 of their provisional facets (36 MSC2020, 17
Wikidata, 17 Wikipedia; none is ACM CCS or OEIS) and all 5 of their provisional relations
(algorithm-7-2-2-1c-dollar implements branch-and-bound; algorithm-7-2-2-1x variant-of
algorithm-7-2-2b; dancing-links applied-to discrete-dissection; exact-cover-problem reduces-to
satisfiability-problem; mrv-heuristic specialises dynamic-variable-ordering). Facets already
`observed` are left as they are. Content statements, unit records and exercise tables are outside
the range. No live hold owned any of these records when this hold was taken (an earlier hold with
the same id, taken 00:48 and released 01:09, left no branch, record or delta).

**Sources.** `fasc5c.ps.gz` from its registry URL; digest must equal the registry pin (1d0cb9e9…).
Rendered with ghostscript and pdftotext as a reading aid, not committed; printed page n is
form-feed page n+5 of the rendered text. MSC2020 `MSC_2020.csv` from msc2020.org, digest must equal
the pin f7c88935…. Wikidata and Wikipedia only through the answer saved by the first reader
(research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json, Special:EntityData,
2026-12-08T00:39:59Z); no fresh call.

**Rule.** Same as research/crosswalk/pf0b-pf9b-facets-second-reader (and pf0c, pf7a, pf8a before it):
- A facet goes from `provisional` to `observed` only if (a) its code, label or sitelink is found by
  this reader in the pinned authority file or saved authority answer, (b) a page of the draft that
  this reader cites says what the placement assumes about the concept, and (c) this reader agrees
  with the match strength after reading the page. The evidence then names the checked file and page
  and keeps the match strength a classification judgement.
- A disagreement corrects the match (or the code, only to one read in the pinned file) and leaves
  the facet `provisional`, with the reason appended.
- A provisional relation becomes `observed` only if this reader reads it on a cited page.
- No new facets; nothing guessed; what cannot be checked stays as it is and is listed.

**Budget.** This session, at most about two hours of reading; no fresh Wikidata call.

## 2026-12-08 01:55 reading and verdicts

- Fetched `fasc5c.ps.gz` (1d0cb9e9…), `MSC_2020.csv` (f7c88935…), and, for the three relations
  that point outside 7.2.2.1, `fasc5b.ps.gz` (0e8695be…), `fasc9b.ps.gz` (d8ebee21…) and
  `fasc6a.ps.gz` (a2004921…); every digest equals its registry pin. ghostscript was installed in
  the container to render the drafts. Offsets: printed page n is form-feed page n+5 in fasc5c, n+4
  in fasc5b, n+3 in fasc9b.
- Check (a), `tools/check.py`: 70/70 provisional facet codes found with the labels and sitelinks
  quoted (`data/check-a.tsv`).
- Check (b), reading pf5c pp.5-6, 9-10, 15, 18-20, 24, 26, 28-29, 33-34, 36, 40-41, 43-49, 52-54,
  56-57, 61, 63-64, 69, 86: every placement's basis is on the page cited in
  `data/facet-verdicts.tsv`. Check (c): this reader agrees with 68 and disagrees with 2
  (Algorithm P 68R05 relatedMatch -> broadMatch; polycube 05B50 broadMatch -> relatedMatch; reasons
  in README.md and the verdicts file).
- Relations: 3 of 5 read on their pages (pf5c pp.53-54; pf9b p.20; pf5b pp.10, 26 with pf5c
  p.61). Algorithm X variant-of 7.2.2B and exact cover reduces-to SAT not read on any page and left
  provisional; pf6a exercise 125 checked and found to be a different exercise.
- `tools/apply.py`: 24 records edited, 68 facets observed, 2 corrected and kept provisional, 3
  relations observed; every edit re-parsed and compared field by field.
- `tools/probe.py` after writing: 30/30 phrases found on their cited pages (`data/probe.txt`).
- software/validate/validate.py: 0 problems, 11 accepted by the baseline.
