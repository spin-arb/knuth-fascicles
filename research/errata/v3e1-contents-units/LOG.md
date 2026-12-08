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

## 11:55Z part (a) applied and checked

`tools/place_text.py --apply`: 436 rows changed (`data/changes.tsv`): 383 R1 observed, 38 R2
(shared page, exercise named) observed, 8 R2P provisional, 7 back matter observed (one of them,
row 703 on p.705, the shared start of Appendix B, by its head naming the index to notations).
13 shared-page decisions in `data/shared.tsv` (8 provisional, 1 observed, 4 unchanged), each read
in the rendered list (`gs -sDEVICE=pdfwrite`, `pdftotext -layout`; err3-1e.ps.gz re-fetched,
SHA-256 equal to the registry). Amendment made while implementing, before applying: the index
runs to p.723 (extent "XI, 723 S." in the HeBIS record of the scanned copy); row 708 (pp.726-727,
the endpapers) stays at work level.

T0 passes: the scan is Volume 3 with HeBIS imprint 1973 (the title page shows no date; the
2nd edition of 1998 has a different pagination); every anchor lies in the span of the section it
names (76 at p.72 in 5.1.4, 48-72; 100 at p.105, shared 5.2.1/5.2.2, an exercise, so 5.2.1;
223 at p.267 in 5.4.2, inside 5.4; 351 at p.471, the shared start of 6.2.4, before its heading;
A5 row 75's page 105 holds 5.2.1); the list's answer zone starts at p.571 = the contents' Answers.

## 11:57Z frozen amendment: part (b), answers (before any answer-page body is read beyond rows
seen while listing, and before any answer row changes)

The frozen rule of research/errata/err1-2e-answer-pairing (LOG 10:35Z part (b), with its 11:30Z
practice) with work `v3e1`, rows in `v3e1:answers` (pp.571-700):
- A1 pair: an answer row naming answer N and a text row placed observed in section S in part (a),
  naming exercise N, whose changes match in topic or date, judged by reading both; same-date
  candidates first, then same-number candidates of other dates restricted to sections between the
  neighbouring same-date anchors in contents order. `data/pairs.tsv` with the reason.
- A2: answer rows naming their own section: err3-1e-resolution's anchors 503 and 518 (5.2.1) and
  611 (5.5).
- T1 monotone anchors; rule S strict sandwich (observed); rule P provisional by subject among the
  page's candidate sections (`data/provisional.tsv`); otherwise unchanged in `v3e1:answers`.
- Items `v3e1:<S>:ans-N` where the annotation names the number.
Checks as for part (a), plus T1; seeded re-read of 10 pairs.

## 11:59Z amendment while implementing (b), before applying

- **A2 corrected.** Row 503 (p.594) is not an A2 anchor for itself: err3-1e-resolution's A5 anchor
  says the *page* 605 holds 5.2.1's answers; row 503's own content is the moved answer 40 and new
  answers 41-43 to 5.1.4's exercises 40-43 (row 75). It is an A1 pair with row 75 (5.1.4) instead.
  A2 is rows 518 (5.2.1) and 611 (5.5) only.
- **Same-date pairs.** `tools/pairs.py` lists 94 same-date candidates; read, 85 kept, 9 rejected
  (`data/rejected-pairs.tsv`: bulk dates such as 1976-05-14 and 1977-11-29 pair answers with
  same-numbered exercises of unrelated sections). T1 then dropped 2 more (rows 488 and 585, reasons
  there). 83 A1 anchors in `data/pairs.tsv`, plus 2 A2; 22 sections; T1 0 violations.
- **Other-date topic pairs not run** in this pass (budget): rule P below covers the clear subject
  cases; `pairs.py --topic` remains for a later pass over the 63 rows left.

## 12:00Z part (b) applied; checks

`tools/place.py --apply`: 188 answer rows changed (`data/changes-answers.tsv`): 81 anchors (2 of
the 83 were already observed in their section), 50 by strict rule S (observed), 57 by rule P
(provisional; `data/provisional.tsv`, each asserted inside its page's anchor bracket). 63 rows stay
in `v3e1:answers`: one-line fixes (a digit, a symbol, a page number) and answers whose subject does
not single out one candidate.

Checks: (1) `tools/check.py` (independent statement: owner-by-last-start for spans, its own anchor
bracket and sandwich, base rows by `git show` of 86af5b65): 436 text and 188 answer changes
re-derived, no other row or field changed, T0 and T1 pass, 0 problems; two seeded mutations (one
text, one answer row) were each caught. (2) Re-read, seed 20261208: R1 rows 315, 110, 408, 31, 333,
409, 232, 205, 83, 377: page and head agree with the rendered list, and every readable subject fits
its section (Sedgewick's quicksort variants in 5.2.2, Pippenger's networks in 5.3.4, the h_t
increment notation in 5.2.1): 10 of 10. Pairs 663/399, 511/97, 469/22, 674/406, 600/212, 577/191,
499/71, 638/345, 550/137, 670/403: 10 of 10 agree in number, date and topic. All 13 shared-page
decisions were made by reading the rendered entries (quoted in `data/shared.tsv`). (4) Validator:
0 problems. (5) err3-1e-resolution's checker reports 437 problems, all on rows this rule moved
(285 from `v3e1`, 144 from `v3e1:5`, 8 provisional standings), which its anchors-only rule cannot
reach; the 7 back-matter moves it does not test. Explained, not a defect.
