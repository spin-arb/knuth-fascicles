# classification-crosswalk--pf5b-pf9c-facets-second-reader: log

Append-only. Times UTC.

## 2026-12-08 01:35 frozen before reading

**Range.** The 17 concept records whose first `defined_in` locator is pre-fascicle 5b (Section
7.2.2, backtracking) or 9c (Section 7.2.2.9, estimating backtrack costs) at master `3e60d9d9c3`
and that carry a provisional facet or relation: all 38 of their provisional facets (pf5b: 13
Wikidata, 11 Wikipedia, 1 MSC2020, 1 ACM CCS; pf9c: 10 MSC2020, 1 Wikidata, 1 Wikipedia; no OEIS)
and all 3 of their provisional relations (algorithm-7-2-2c implements sparse-set;
stratified-tree generalises backtrack-tree; theorem-7-2-2-9v generalises algorithm-7-2-2-9p).
Facets already `observed` are left as they are. Content statements, unit records and exercise
tables are outside the range. pf5b's `algorithm-7-2-2e` and `backtracking` have no provisional
facet or relation and are not touched. No live hold owned any of these records when this hold was
taken.

**Sources.** `fasc5b.ps.gz` and `fasc9c.ps.gz` from their registry URLs; digests must equal the
registry pins (0e8695be…, db40a834…). Rendered with ghostscript and pdftotext as a reading aid,
not committed. MSC2020 `MSC_2020.csv` from msc2020.org, digest must equal f7c88935…. ACM CCS 2012
SKOS file from dl.acm.org, digest must equal 49f79117…. Wikidata and Wikipedia through the answer
saved by the 7.2.2 first reader
(research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json); the one item it
does not hold (Q1539564, whose first reading cites only an unpinned search hit) gets one fresh
Special:EntityData call, saved under `data/`.

**Rule.** Same as research/crosswalk/pf5c-facets-second-reader (and pf0b-pf9b, pf0c, pf7a, pf8a
before it):
- A facet goes from `provisional` to `observed` only if (a) its code, label or sitelink is found by
  this reader in the pinned authority file or saved authority answer, (b) a page of the draft that
  this reader cites says what the placement assumes about the concept, and (c) this reader agrees
  with the match strength after reading the page. The evidence then names the checked file and page
  and keeps the match strength a classification judgement.
- A disagreement corrects the match (or the code, only to one read in the pinned file) and leaves
  the facet `provisional`, with the reason appended.
- A provisional relation becomes `observed` only if this reader reads it on a cited page.
- No new facets; nothing guessed; what cannot be checked stays as it is and is listed.

**Budget.** This session, at most about two hours of reading; one fresh Wikidata call.

## 2026-12-08 02:15 reading and verdicts

- Fetched `fasc5b.ps.gz` (0e8695be…), `fasc9c.ps.gz` (db40a834…), `MSC_2020.csv` (f7c88935…) and
  the ACM CCS 2012 SKOS file (49f79117…); every digest equals its pin. ghostscript was installed
  in the container to render the drafts. Offsets: printed page n is form-feed page n+4 in fasc5b,
  n+3 in fasc9c.
- One fresh Special:EntityData call for Q1539564 (importance sampling), saved trimmed with the raw
  response's digest as `data/items-Q1539564.json`.
- Check (a), `tools/check.py`: 38/38 provisional facet codes found with labels, CCS paths and
  sitelinks quoted (`data/check-a.tsv`).
- Check (b), reading pf5b pp.2-3, 5, 7-13, 15-18, 20, 26, 28, 40 and pf9c pp.1-2, 5-12: every
  placement's basis is on the page cited in `data/facet-verdicts.tsv`. Check (c): this reader
  agrees with 32 and disagrees with 6 (word rectangle x2, n queens x2, Theorem 7.2.2E, dynamic
  ordering CCS; reasons in README.md and the verdicts file).
- Relations: 2 of 3 read on their pages (pf5b pp.12-13, 17-18; pf9c pp.6, 12). Stratified tree
  generalises backtrack tree not read on any page and left provisional (`UNREAD` in
  `tools/apply.py`).
- `tools/apply.py`: 17 records edited, 32 facets observed, 6 corrected and kept provisional, 2
  relations observed; every edit re-parsed and compared field by field. A first run stopped on
  the unread relation after writing some records; those writes were discarded with
  `git checkout -- inventory/` and the tool rerun from clean master records.
- `tools/probe.py` after writing: 31/31 phrases found on their cited pages (`data/probe.txt`).
- software/validate/validate.py: 0 problems, 11 accepted by the baseline.
