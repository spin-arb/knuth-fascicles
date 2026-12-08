# reproduce-and-verify--pf0-handoff-locators-second-reader

**Question.** Do the six new printed locators of fascicle-inventory--printed-pf0-handoff-locators
(#189; `research/inventory/printed-pf0-handoff-locators/data/second-reader-sample.tsv`, all of them,
read at master `3649b28ce4`) hold when a different participant re-reads them? Mechanism
`verify:second-reader:fascicle-inventory--printed-pf0-handoff-locators`; that investigation's frozen
rule requires agreement in all six.

The rows: two-sat and implication-digraph pf0b:7.1.1 -> v4f0:7.1.1 (provisional) and v4a:7.1.1
(observed), draft pp.11,14 -> 57,60 and p.15 -> 61; langford-pairs pf0a:7 -> v4f0:7 (provisional, pp.1,2,8
-> 1,2,8) and v4a:7 (observed, pp.2,8 -> 2,8; p.1 unknown). All are section locators in `defined_in`.
The author derived them with `locate.py` from the v4f0 page zones, the 4A segment offsets and
`section7-pages.tsv`, and read the draft pages with `pstext.py` (PostScript show-strings). This reading
reuses none of those tools or tables.

## Frozen rule and budget (set 2026-12-08, before any draft page was read)

The rule of `research/verify/pf0-pf1-concept-locators-second-reader/README.md` with its Amendment 1
(folio location), unchanged except for the sample.

**Sources.** `fasc0a.ps.gz`, `fasc0b.ps.gz` fetched afresh from their registry URLs; each SHA-256 must
equal its registry pin; rendered with ghostscript (`pdfwrite`) and `pdftotext -layout` (a different
toolchain from the author's `pstext.py`) as a reading aid, not committed. Folio by Amendment 1 of that
rule. Errata for test B: vendored `sources/knuth/errata/err4f0.textxt` and `err4a.textxt` (registry
pins). The printed Fascicle 0 and Volume 4A are not read; nothing here raises a standing.

**Matching.** As in that rule (letters-only, ligatures expanded, plus the c/ff/fi/fl-dropping skeleton).
Terms fixed in `data/terms.tsv` before reading: two-sat `2SAT|Krom`; implication-digraph
`implication|digraph`; langford-pairs `Langford`.

**Tests per row.** A (draft reading: at least one listed draft page carries a term; misses are
page-level observations, each read by eye once); B (local offset per (draft page, printed page) pair,
errata keys with Q in [P-1, P+1] and an informative old text, searched at Q-o and its neighbours:
agree / contradict / uninformative; `unknown` printed pages untested); C (the printed locator stands in
the same list as the draft locator it mirrors). Row verdict *agrees* iff A and C pass and B has no
contradiction; no informative key gives "offset not locally tested". The supplementary search within
10 printed pages is run and reported as in that reading, entering no verdict.

**Additional checks (declared now, enter no verdict).** (D) The four all4a-pre rows that the author's
check (b) cites (`all4a-pre.ps.gz:14, :51, :232, :269`): their integrated summary is read in the
repository's errata records, and the draft material they describe (display (4); exercise 5's wording;
answer 8; answer 54) is located in the pf0a/pf0b rendering, to see whether it lies in the draft unit the
locator mirrors. (E) The author's finding that implication-digraph's `at = pf0b:p15` precedes the
digraph's naming on p.16 is re-read.

**Stop test.** Met if all 6 agree. A disagreement is examined once by eye and reported with both
readings. No record is changed. A negative control gives each term's share of the drafts' other pages.

**Budget.** This session, lease to 2026-12-08T13:53Z; one fetch per draft; no paid source.

## Result (2026-12-08)

**The stop test is met: 6 of 6 locators agree** (`data/verdicts.tsv`; per-assertion rows in
`data/results.tsv`; by-eye reads in `data/by-eye.tsv`). Both draft digests equal their registry pins
(fasc0a `3fc8eac4...`, fasc0b `f704c4ba...`); folios at one constant shift (pf0a 9, pf0b 3;
`data/folios.tsv`), as in the pf0-pf1 reading.

- **A, draft reading.** Every row carries its subject on at least one listed draft page. The one
  page-level miss, pf0a p.1 (both langford-pairs rows), is the chapter opener whose folio sits at the
  foot, so the head rule cannot locate it; read by eye it opens with the Langford pairs problem
  (231213) and the five basic questions. Two-sat's control share is loose (80%: the letters-only form
  of "2SAT" is "sat"); pp.11 and 14 were read by eye and carry Krom clauses and "the 2SAT problem".
- **B, local offset (frozen).** 4 informative keys within one page, all agreeing, 0 contradictions:
  err4f0 4f0.56 "truth tables" on pf0b p.10 and 4f0.60 "in a paper" on p.14 (+46), and 4f0.8
  "coding and cryptography" on pf0a p.8 (+0). The two v4a:7.1.1 rows and v4a:7 have no informative
  key (err4a holds only post-2021 corrections; all4a-pre has no vendored old texts): "offset not
  locally tested".
- **Supplementary offset test** (`data/offsets.tsv`, enters no verdict): pf0b->v4f0 +46 8 agree,
  0 contradict, 3 uninformative; pf0b->v4a +46 1 agree, 1 uninformative; pf0a->v4f0 +0 1 agree, 1
  uninformative; pf0a->v4a +0 no keys. So the 7.1.1 offset +46 into Volume 4A is now confirmed by one
  err4a key, where the pf0-pf1 reading had none.
- **C, record integrity.** In all six rows the printed locator stands in `defined_in` beside its draft
  locator.
- **D, the cited all4a-pre rows.** Each of the four rows the author's check (b) cites describes
  material that stands in the mirrored draft unit: display (4) on pf0a p.3, exercise 5's "exactly k
  positions apart" on p.36, answer 8's Skolem variant on p.48 (all pf0a:7, the first two at offset 0
  to the row's v4a page, as section7-pages.tsv has), and answer 54 on pf0b p.60 (7.1.1).
- **E, the author's p.15/16 finding.** Partly differs: Fig. 6 ("The digraph corresponding to all
  implications of (40) and (41)") and "This digraph does contain cycles" stand on p.15 in this
  rendering; p.16 holds the general 2SAT construction, the strong-component lemma and Theorem K. The
  record's `at = "pf0b:p15"` already names a page where the digraph appears; adding printed p.62 would
  be an extension, not a correction. No edit is needed or made.

**Standing.** Unchanged. The printed Fascicle 0 and Volume 4A are not read; the reading confirms the
draft pages and the offsets at them, which is what the provisional (v4f0) and observed (v4a, through
integrated errata rows) standings already claim.

**Not done.** p.1's printed 4A page stays `unknown` (no observed alignment row, and none sought here).
