# errata-resolution--all1-prepre-chapter2-appendices: the Chapter 2, appendix and index entries of Knuth's earliest Volume 1 errata

**Question.** Resolve the last 165 entries of the archival list `all1-prepre.ps.gz` ("Earliest
errata to Volume 1 (3rd edition)": changes from the first printing of 1997 to January 2011, all made
in later printings): the Chapter 2 text-page entries (ords 222-379, pp.233-457) into
`inventory/errata/all1-prepre.ps.gz/p232-464.tsv` and the appendix and index entries (ords
605-611, pp.620-629) into `p619-630.tsv`. This is the handoff of
[all1-prepre-chapter1](../all1-prepre-chapter1/README.md); with it every entry of the list has a row.

**Frozen rule and budget:** [LOG.md](LOG.md) (frozen at 06:46Z before any in-scope entry body was
read).

## Method

Source: `sources/registry.tsv` row `all1-prepre.ps.gz`, fetched into the gitignored
`sources/cache/`, digest match, rendered with Ghostscript (`pdfwrite`). Heads are the committed
`research/errata/all1-prepre-resolution/data/heads.tsv`; re-running that investigation's
`tools/heads.py` on the fresh rendering gives a table identical on all eight columns. Bodies were
read in a `pdftotext -layout` dump and then every list page holding an in-scope Chapter 2 entry
(pdf pages 18-30) on 150 dpi page images; the appendix and index entries (pdf pages 47-48) carry no
formulas and were read in the text dump. `data/annotations.psv` holds `ord|spec|nature|concepts|summary`;
`tools/build_rows.py` is the chapter-1 builder with the zones changed and one named-unit exception
(below).

Shared section-start pages, decided by the chapter-1 rule (an exercise closes the earlier section;
a named section line or definition opens the later one): p.273 (exercise 28 of 2.2.3, two rows),
p.298 (exercise 11 of 2.2.5), p.318 (exercise 22 of 2.3), p.348 (exercise 20 of 2.3.2), p.363 (the
entry names lines 5-9 of 2.3.4.1), p.372 (the definition of oriented walk, the subject of 2.3.4.2)
and p.399 (exercise 32 of 2.3.4.4, two rows). Six bare-page rows stay provisional: p.348 line -15
(2.3.3 by default), p.399 line 3 (placed in 2.3.4.4, whose exercise 32 follows lower on the page),
p.406 lines 9 and -9 (2.3.4.6), p.435 line -11 (2.5) and p.457 line -7 (2.6).

Named-unit exception: ord 611 collects the index changes "on page 628 and following". The contents
spans are of the later printing in which Appendix C occupies pp.628-629 and the index starts on
p.630 (ord 609 records exactly this shift, from the 27th printing). The entry names the existing
index, so its unit is `v1:index` with the page as printed, `observed` by the entry's own words.

## Result

165 rows, dated 15 July 1997 to 7 January 2011: Chapter 2 158 (69 bugs, 17 amendments, 72
improvements), appendices and index 7 (3 bugs, 3 amendments, 1 plan).

| standing | basis | rows |
|---|---|---|
| observed | page inside one contents span | 149 |
| observed | shared start page, side decided by a named item | 9 |
| observed | unit named by the entry (pre-27th-printing index page) | 1 |
| provisional | shared start page, bare page | 6 |

159 observed, 6 provisional. Twelve rows link existing concept records: `graph` (3: the 2008 walk,
path and cycle definitions of 2.3.4.1 and the path-to-walk changes that follow),
`directed-graph` (4: oriented walk and oriented path, 2.3.4.2), `hamiltonian-cycle-problem` (the
Hamiltonian circuit to cycle terminology note), `catalan-number` (Euler's 1751 letter to Goldbach
in the 2.3.4.6 history), `forest-binary-tree-correspondence` (the 45-degree clockwise rotation of
2.3.2), `nearest-common-ancestor-problem` (inclusive and proper ancestors, 2.3) and `coroutine`
(Coroutine E of the elevator simulation).

With this take `all1-prepre.ps.gz` is resolved in full: 607 of 607 entries (the four page-666
worked examples excluded) across five row files.

## Checks

- Heads re-extracted from the digest-checked source: identical to the committed table on all eight
  columns.
- Every in-scope Chapter 2 list page read on page images; the seeded sample of 20 (seed 20261208,
  over ords 222-379 and 605-611: 230, 252, 264, 281, 289, 303, 315, 322, 334, 336, 352, 354, 357,
  359, 368, 373, 375, 379, 605, 608) agrees on kind (bug mark, slanted or upright head, plan
  leader), page and location for all 20.
- `python3 software/validate/validate.py`: 0 problems. Author check only; no second reader.

## Findings for others

- The 2004 and 2008 terminology notes (ords 317, 318) list about forty further lines on pp.374-381,
  578, 580 and 584 that changed (Eulerian circuit to trail, Hamiltonian circuit to cycle, path to
  walk) without their own entries; the Answers lines among them are not separate rows here.
- Ord 609 dates Volume 1's Appendix C (Index to Algorithms and Theorems, pp.628-629) to the 27th
  printing and the move of the index to p.630; rows keyed to index pages before that printing use the
  older page.

## Handoff

None within all1-prepre: every entry has a row. Open for others: a second reader for all three
all1-prepre takes (answers, Chapter 1, this one); `err1-2e.ps.gz` (2nd-edition changes) remains
unresolved.

## Rebuild

From the repository root, with the source in `sources/cache/` as above:
`python3 -I research/errata/all1-prepre-chapter2-appendices/tools/build_rows.py`.
