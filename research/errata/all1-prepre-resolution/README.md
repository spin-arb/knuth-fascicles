# errata-resolution--all1-prepre-resolution: the answer pages of Knuth's earliest Volume 1 errata, and more answer-section anchors

**Question.** (a) Resolve the answer-page entries (pp.466-618) of the archival list
`all1-prepre.ps.gz` ("Earliest errata to Volume 1 (3rd edition)": the notes Knuth kept in his
copy from the first printing of 1997 to January 2011; last updated 16 August 2022; all made in
later printings) into `inventory/errata/all1-prepre.ps.gz/p465-618.tsv`. (b) Use the list's
exercise/answer pairs as new anchors in the Volume 1 answer-page table of
[all1-pre-resolution](../all1-pre-resolution/README.md), and raise the `all1-pre` and `err1`
answer rows that the frozen rule S then decides.

**Frozen rule and budget:** [LOG.md](LOG.md) (frozen at 05:07Z before any entry body was read;
one count correction and one amendment recorded before building rows, with their reasons).

## Method

Source: `sources/registry.tsv` row `all1-prepre.ps.gz` (261,910 bytes), fetched into the gitignored
`sources/cache/` and digest-checked (match); rendered with `gs -q -sDEVICE=pdfwrite` (50 pages)
to `sources/cache/all1-prepre.pdf`. `tools/heads.py` (the all1-pre extractor, default path
changed) finds 611 heads: 4 worked examples and 607 entries (10 roman-page, 361 text-page, 225
answer-page, 11 appendix/index-page). The 225 answer-page bodies were read from a poppler layout
dump (scratch, not committed); `data/annotations.psv` holds the location spec, nature, concept
link and own-words summary of each; `tools/build_rows.py` (the all1-pre builder, restricted to
pp.465-618) joins them with the heads and decides standing.

**Pairs.** `tools/pairs.py` lists every same-date candidate (an answer-page head and a text-page
head naming the same exercise number, or a new exercise and a new answer). Read against their
bodies, 11 changes are kept in `data/pairs.tsv` (12 rows, since one change spans two answer
lines). They anchor 1.2.2, 1.2.3, 1.2.6 (pp.489 and 491), 1.2.9 (p.496, its first anchor), 1.2.11.2,
1.3.3 (pp.522 and 526), 2.3 (p.563, its first anchor) and 2.3.4.2 (p.583). `tools/answer_sections.py`
(the all1-pre tool reading both pair tables) gives 126 anchors; test T1 (section order never
decreases as the page grows) holds with 0 violations.

## Result

**(a)** 225 rows: 115 bugs, 49 amendments, 61 improvements, no plans; dated 24 April 1997 to
6 January 2011. Two rows link concept records (`combinatorial-number-system`, answer 56 of 1.2.6;
`matrix-tree-theorem`, the new answer 21 of 2.3.4.2).

| standing | basis | rows |
|---|---|---|
| observed | rule S (anchors of the section strictly on both sides) | 38 |
| observed | answer matched to its exercise (pair) | 12 |
| observed | Answers zone only (pp.598, 600; section undecided) | 7 |
| provisional | answer section by numbering and topic | 168 |

57 observed, 168 provisional.

**(b)** 7 rows elsewhere move from `provisional` to `observed` (`data/upgrades.tsv`,
`tools/apply_upgrades.py`), units and items unchanged: all1-pre answer 62 of 1.2.6 (p.490); err1
answers 31, 58 and 62 of 1.2.6 (pp.486, 489, 490) and 13, 21 and 23 of 1.3.3 (pp.523-525). all1-pre
is now 140 observed / 43 provisional; err1 is 134 / 52 (41 of them answers). No observed row
anywhere is contradicted by the new anchors.

**A correction to the anchor method.** Appendix C labels "Program C" (pp.572-573) with Section
2.3.1, but this list's answer 12 on p.572 follows 2.3.1's answers 30-31 (p.570) and 37 (p.571), so
p.572 already holds a later section's answers. Appendix C labels such a program by the section of
the algorithm it implements, not by the exercise it answers. Those two anchors are excluded from
rule S here (2.3.1 spans 565-571); no earlier row depended on them. Every other program-labelled
Appendix C anchor deserves the same check (below).

## Checks

- Second extraction of every head with `pdftotext -layout`: `tools/check_heads.py` aligns the two
  sequences on (page, date); 603 heads align, with 0 bug-mark disagreements. Poppler splits 8
  heads across lines (losing their page or date); 3 of them are in this take's range (ords 405,
  517, 518, pp.481 and 543) and were read in the layout text: page, date and mark agree.
- Seeded sample (seed 20261208) of 20 answer-page entries (ords 388, 410, 422, 439, 447, 461,
  473, 494, 510, 512, 515, 517, 533, 537, 538, 545, 547, 552, 594, 600) checked on Ghostscript page
  images (pdf pages 30-46): kind (mark, upright or slanted head), page and location agree for all
  20. The reading corrected six summaries before rows were built (two end-of-answer marks, two
  decrements by c, a range limit and an over-specific term).
- `python3 software/validate/validate.py`: 0 problems. Author check only; no second reader.

## Findings for others

- 1.2.9 and 2.3 now have an answer anchor (p.496, p.563); 1.2.5, 1.2.8, 1.3.1, 1.4.1, 1.4.2, 1.4.5,
  2.2.1, 2.3.4.3, 2.3.4.6 and 2.6 still have none.
- The 6 January 2011 entries rename the revised algorithms stated in answers (A', R', B' in 1.4.4;
  T' in 2.3.1; B', C' in 2.4; A'', A* in 2.5) to tell them apart from the text's algorithms. Those
  primed names are what Appendix C indexes, which is where the Program C mislabel above surfaced.
- The list marks several entries as printing-specific (for example p.53 "12th thru 14th printings
  only", p.139 and p.211 "in 3rd, 4th, 5th printings"); all are text pages, in the handoff.

## Handoff

The 382 entries outside pp.465-618 (ordinals 5-379: roman pages and text pages 1-464; 605-611:
Appendix A, B and C and the index) have heads in `data/heads.tsv` but no rows. Next row:
`all1-prepre.ps.gz:5` (p.iv). The same tools apply (`build_rows.py` with the zone filter widened
and the all1-pre text-page rules); the contents spans and shared-page rule are in
`research/errata/v1-v3-contents-units`. Also next: check each program-labelled Appendix C anchor
against the answer numbering around it, as was done for Program C.

## Rebuild

From the repository root, with the source rendered as above:
`python3 -I research/errata/all1-prepre-resolution/tools/heads.py --tsv research/errata/all1-prepre-resolution/data/heads.tsv`,
`python3 -I research/errata/all1-prepre-resolution/tools/pairs.py`,
`python3 -I research/errata/all1-prepre-resolution/tools/answer_sections.py 7de54b406af94ca0e36d0c6ebf91520661b79750 --tsv research/errata/all1-prepre-resolution/data/answer-anchors.tsv`,
`python3 -I research/errata/all1-prepre-resolution/tools/build_rows.py 7de54b406af94ca0e36d0c6ebf91520661b79750`,
`python3 -I research/errata/all1-prepre-resolution/tools/apply_upgrades.py 7de54b406af94ca0e36d0c6ebf91520661b79750`,
`python3 -I research/errata/all1-prepre-resolution/tools/check_heads.py`.
