# errata-resolution--v3e1-contents-units: LOG (append-only)

## 11:50Z search and pin (before any contents entry is read)

Question: place err3-1e's text-page rows (Volume 3, 1st edition, work `v3e1`) by section, using a
free scan of that edition's printed contents. err3-1e-resolution's handoff named DNB, SWB, HEBIS
and LoC as untried; err1-2e-answer-pairing found the 2nd-edition Volume 1 contents at HeBIS.

- K10plus SRU (`pica.isb=020103803X`): 15 records, 4 dated 1973 and 2 dated 1975; no TOC link.
  GBV `dms/<lib>/toc/<PPN>.PDF` for the six 1973/1975 PPNs, five libraries: all 404.
- HeBIS SRU (`pica.isb=020103803X`): 2 records. PPN 009840443 (1973) carries a catalogue-enrichment
  contents scan, `scans.hebis.de/00/98/40/00984044_toc.pdf`; PPN 009840451 (1975) none.
  Fetched 11:49Z through a local bundle of the system and proxy CAs plus the scans host's missing
  intermediate (GlobalSign AlphaSSL CA 2025, from its AIA URL), as in err1-2e-answer-pairing;
  verification not disabled. 3 pages, 52,028 bytes, SHA-256 430b5775...e5dcb9, Last-Modified
  Wed, 26 Aug 2015 05:08:24 GMT. Pinned as registry row `v3e1-contents-scan`.

## 11:53Z frozen rule (before the scan's contents entries are read and before any row changes)

**Sources.** `err3-1e.ps.gz` rows as committed in `inventory/errata/err3-1e.ps.gz/` (master
86af5b65), whose heads and bodies err3-1e-resolution already read into
`research/errata/err3-1e-resolution/data/annotations.psv`; the scan above, rendered at 300 dpi.

**T0 (identity and pagination test, a failure stops the work and is the finding).** The scan must
show Volume 3 (Sorting and Searching) with a 1973 or earlier imprint, i.e. the 1st edition, not the
1998 2nd. Then every one of err3-1e-resolution's 8 anchors (data/anchors.tsv) must lie in the span
the contents give the section it names (a shared start page counts if the anchor is on the side it
names), and the list's answer zone (p.571 on) must start at or after the contents' Answers entry.

**Contents table.** `data/contents-v3e1.tsv`: section number, a short title of ours, start page,
each start page checked by eye on the rendered image. Facts only: no transcription of titles.

**Rule (a): text rows** on pp.1 to the page before Answers whose unit is `v3e1` or `v3e1:5`, by the
contents-span rules of err1-2e-answer-pairing (LOG 10:35Z and 10:55Z amendments), units
`v3e1:<section>`:
- R1: page inside exactly one span, not a shared start page: that section, observed.
- R2: shared start page of E after P; the head or body names an exercise or answer: P, observed;
  names E's heading, epigraph, title or opening lines: E, observed.
- R2P: otherwise, read the body; exactly one candidate matches the row's subject: that section,
  provisional, reason in `data/shared.tsv`. A bare misprint or one-word change stays unchanged.
- Front matter unchanged. Appendix and index rows move to `v3e1:app-<x>` / `v3e1:index` by the
  spans, observed; pages past the last listed entry stay at `v3e1`.
- Items: a row placed observed whose annotation names an item takes `v3e1:<S>:<item>`; otherwise
  the page item stays.
- Rows already in a named section: unchanged. Rows already at `v3e1:5` may only move to a
  Chapter-5 section; a disagreement (span outside Chapter 5) stops and is recorded.

**Answers (b)** are out of this rule (251 rows in `v3e1:answers`); if time remains, a separate
frozen amendment before any answer body is read.

`incorporated` and all other fields unchanged.

**Checks.** (1) an independent checker re-derives every placement from the contents table and
confirms changed rows equal `data/changes.tsv`, nothing else changed; (2) T0 passes; (3) seeded
re-read (seed 20261208) of 10 R1 rows and up to 10 shared-page decisions, at least 9 of 10 each
agree; (4) validator and `frontier.py check` pass; (5) err3-1e-resolution's `tools/check.py` run and
any disagreement explained by this rule.

**Budget.** This session (lease to 19:49Z). Free sources only.
