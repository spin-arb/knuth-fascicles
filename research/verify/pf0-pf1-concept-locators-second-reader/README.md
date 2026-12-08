# reproduce-and-verify--pf0-pf1-concept-locators-second-reader

**Question.** Do the 20 sampled printed locators of fascicle-inventory--printed-pf0-pf1-concept-locators
(`research/inventory/printed-pf0-pf1-concept-locators/data/second-reader-sample.tsv`, seed 20261208,
read at master `3aa6db6ada`) hold when a different participant re-reads them? This is the stop test's
second reading for mechanism `concept-locators:pf0-pf1-printed` of idea claim
`printed-concept-locators-remaining` ("a second participant re-reads 20 random locators and agrees in
at least 18"), mechanism `verify:second-reader:fascicle-inventory--printed-pf0-pf1-concept-locators`.

The sample has 7 item locators (4 into Volume 4A: Theorems 7.1.1G, 7.1.2S, 7.1.4B, 7.1.4J−; 3 into
Fascicle 1: Theorems 7.1.3P′, 7.1.4A, 7.1.4U) and 13 section locators (8 into Volume 4A, 5 into
Fascicle 0; graphical-degree-sequence is sampled twice, once per target). The author derived them
mechanically (`locate.py`) from the records' draft `at` pages and the offsets of
`v4a-printed-units/segments.tsv` and the v4f0/v4f1 `page-zones.tsv`. This reading reuses none of those
tools or tables: it reads the draft text and re-derives each pair's offset locally from the printed
errata's own old-text quotations.

## Frozen rule and budget (set 2026-12-08, before any draft page was read)

The rule is the one used for the pf5-pf6 second reading
(`research/verify/pf5-pf6-concept-locators-second-reader/README.md`), with three changes the sample's
shape forces, fixed here in advance.

**Sources.** `fasc0a.ps.gz`, `fasc0b.ps.gz`, `fasc0c.ps.gz`, `fasc1a.ps.gz`, `fasc1b.ps.gz` from their
registry URLs; each SHA-256 must equal its registry pin; rendered with ghostscript (`pdfwrite`) and
`pdftotext -layout` as a reading aid, not committed. **Folio (change 1):** these drafts put the
section number at the left of odd-page heads ("7 COMBINATORIAL SEARCHING 11"), so the leading integer
is taken only when the first non-blank line contains "COMBINATORIAL ALGORITHMS" (even-page head);
otherwise the trailing integer. A page without one takes the folio between its two located neighbours
when they differ by exactly 2. Errata: `sources/knuth/errata/err4a.textxt`, `err4f0.textxt`,
`err4f1.textxt` (vendored, registry pins). `all4a-pre` has no vendored TeX form (its integrated rows
carry summaries, not old texts) and is not used for B. The printed Fascicles 0 and 1 and Volume 4A are
not read; nothing here raises a standing.

**Matching.** Case-insensitive on a letters-only form (ligatures expanded); a term also matches on the
skeleton with lowercase "c" and ff/fi/fl removed from both sides (these renderings drop them, as in the
earlier readings). Terms are fixed in `data/terms.tsv` before reading: item headings for item rows,
subject words from the record's label and aliases for section rows.

**Tests per sampled row:**

- **A (draft reading).** item row: the heading occurs on the draft page that the draft unit record
  gives for the printed item's `draft_item`/`draft`; the printed unit's page for the item equals the
  row's listed printed page. section row: at least one listed draft page carries a term. Listed pages
  without a term are page-level misses (an observation, not a disagreement); each is read by eye once.
- **B (local offset), change 2:** offsets are taken **per (draft page, printed page) pair**, not per
  row, because the author's rule crosses alignment zones within one row (text and answers, e.g. pf0b
  p.8 -> 54 and p.56 -> ~159). For each pair with a numeric printed page P and offset o = P - d (item
  rows: printed item page minus draft item page), every key `\bugonpage`/`\improvepage`/`\amendpage
  T.Q` of the target's errata (4a, 4f0 or 4f1) with Q in [P - 1, P + 1] and an explicit old text
  (`old \becomes new`), TeX stripped to its longest run of plain words (>= 2 words or >= 8
  characters, else uninformative), is searched on draft pages Q - o - 1, Q - o, Q - o + 1. On Q - o:
  agrees. Only on a neighbour: contradicts. On none: uninformative. **Change 3:** a printed page given
  as `unknown` has no offset to test (the author claims none; A alone applies to it); a page marked
  `~P` is tested at P and reported as approximate.
- **C (record integrity).** The concept file on master lists the printed locator in the same list
  (`defined_in`/`occurs_in`) as the draft locator it mirrors.

**Row verdict.** *agrees* if A passes, B has no contradiction and C passes; otherwise *disagrees*,
naming the failing test. No informative B key: verdict on A and C, marked "offset not locally tested".

**Stop test.** Met if at least 18 of 20 agree. A disagreement is examined once by eye and reported with
both readings. No record is changed. A negative control measures how often each section row's terms
occur on the draft's other pages.

**Budget.** This session, lease to 2026-12-08T13:19Z; one fetch per draft; no paid source.

## Amendment 1 (2026-12-08, after the first run, before any verdict was read by eye)

The first run located pf0a folios at eleven different form-feed shifts: on answer pages the even head
reads "48 ANSWERS TO EXERCISES 7", without "COMBINATORIAL ALGORITHMS", so the frozen rule took the
trailing section number 7 as the folio. The amended rule strips the draft's own section number from
either end of the head (left on odd pages, right on even pages) and takes the integer at the other end;
heads without the section number keep the frozen rule. It changes folio location only. After it every
draft sits at one constant shift (pf0a 9, pf0b 3, pf0c 5, pf1a 4, pf1b 7; `data/folios.tsv`). No
sampled page moved: the 20 verdicts were the same under both rules.

## Result (2026-12-08)

**The stop test is met: 20 of 20 sampled locators agree** (`data/verdicts.tsv`; per-assertion rows in
`data/results.tsv`). All five draft digests equal their registry pins (fasc0a `3fc8eac4...`, fasc0b
`f704c4ba...`, fasc0c `413e1f3b...`, fasc1a `9c86bfde...`, fasc1b `f48aa27b...`).

- **A, draft reading.** All 7 item headings stand on the draft page the draft unit gives for the
  printed item's draft item, and each printed item page equals the listed page. Read by eye: pf1a p.27
  "Theorem P′" (rendered "P0"), pf0c p.13 "Theorem S", pf1b p.35 "Theorem B", pf1b p.40 "Theorem J−"
  (the jump-down theorem, beside J+), pf0b p.20 "Theorem G", pf1b p.46 "Theorem A", pf1b p.32 "Theorem
  U". All 13 section locators: the subject occurs on at least one listed draft page. Two listed pages
  lack the frozen terms: pf0c p.48 is answer 58 (the cost-7 functions with eight 1s and the 9656
  solutions) and carries the subject without the word "S-box"; **pf1a p.2 does not carry the subject**
  (it is the section's historical opening and the definitions (1)-(3); CRC and MXOR appear only on
  p.51, with equations (179)-(183)). The record's method entry "Eight bytes at a time ..." is keyed
  `at = "pf1a:p2"` while its own evidence names p.51, so the printed page 134 the author derived from it
  rests on a mis-keyed `at`; the section locator v4a:7.1.3 stands through p.51 -> 183. Reported below,
  not edited (the record is outside this investigation's paths).
- **B, local offset (frozen).** Only 2 informative keys within one page of a sampled printed page, both
  agreeing (err4f0 4f0.55 "NP-complete" on pf0b p.9 at +46; 4f0.130 on pf0c p.34 at +96), 0
  contradictions, 9 uninformative; 4 pairs untested because the author gives no printed page (pf0a ->
  v4a:7, folios 17-66 unaligned). `err4a` holds only the post-2021 corrections, and `all4a-pre` has no
  old texts, so Volume 4A keys are sparse. 18 rows are therefore "offset not locally tested" under the
  frozen rule.
- **Supplementary offset test** (declared after B came back thin; it enters no verdict;
  `data/offsets.tsv`). The same search over every key within 10 printed pages of a sampled page, per
  distinct (draft, target, offset): **36 agree, 0 contradict**, 41 uninformative. Confirmed: pf0b ->
  v4f0 +46 (12 agree) and +103 (1), pf0c -> v4f0 +96 (2) and +143 (7), pf0c -> v4a +96 (1), pf1a ->
  v4a +132 (4), pf1a -> v4f1 +0 (3), pf1b -> v4f1 +70 (6). pf0a -> v4f0 +0 has one informative key
  (4f0.24, "the smallest circle that passes through u and v") that the matcher misses because a margin
  index entry interrupts the line; read by eye, it stands on pf0a p.24, as +0 predicts. Not locally
  confirmed: pf0b -> v4a +46 (one uninformative key) and pf1b -> v4a +202 (no keys). Both are
  consistent with confirmed offsets: +46 is the confirmed pf0b -> v4f0 offset (Fascicle 0's pages
  carried into 4A unchanged, as pf0c's +96 is into both), and +202 = +70 (pf1b -> v4f1, confirmed) +
  132 (v4f1 -> v4a, confirmed for 7.1.3 by pf1a's +0 and +132), assuming 7.1.4 keeps 7.1.3's shift.
- **C, record integrity.** In all 20 records the printed locator stands in the same list as the draft
  locator it mirrors (all `defined_in`).
- **Control** (`data/control.tsv`). Most terms occur on 1-16% of unlisted pages; loose are
  graphical/degree sequence 18%, Algorithm B/bipartite 24%, symmetric 24%, and "fill|contour" 100%
  (the c/fi-dropping skeleton reduces "fill" to "ll"). Those rows were read by eye: pf0a p.29 opens
  "Graphical degree sequences" (Havel's method), p.30 continues; pf0a p.22 states "Algorithm B
  (Bipartiteness testing)", p.23 its bipartite example; pf0b p.31 opens "Symmetric Boolean functions";
  pf1a p.44 opens "Filling" with the horizontal edge vectors H(x), p.45 continues with the edge
  vectors and contour pieces.

**Standing.** Unchanged. The printed volumes are not read; the reading confirms the draft pages and the
offsets at them, which is what the provisional standings already claim.

**Not done.** The other 241 of the 261 added or upgraded locators were outside the sample. The
mis-keyed `at` of cyclic-redundancy-check (pf1a:p2 for the eight-bytes MXOR method, whose page is
p.51) and the printed page 134 derived from it are left for a holder of that record.
