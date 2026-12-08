# errata-resolution--v1-v3-answer-numbering: Volumes 1-3 answer rows placed by pooled anchors and answer order

**Question.** Each of the three current-edition errata lists of Volumes 1, 2 and 3 (after 2021, 2011-2021,
before 2011) placed its answer-page rows with its own anchors; many stayed `provisional` ("by numbering
and topic"). Pooling every observed answer row and anchor of an edition, and adding the fact that one
section's answers appear in exercise order, which of those rows are decided to exactly one section, and do
any earlier placements contradict it?

**Frozen rule, amendments and budget:** [LOG.md](LOG.md) (rule frozen 13:58Z before any row changed;
amendments 1-4 recorded at 14:25Z and 14:40Z after dry runs and before applying).

## Method

`tools/place.py` (standard library; run from the repository root, `--apply` writes the rows).

- **Pool**, per edition: every `observed` row of the three lists on an answer page whose unit is a
  contents section, and every anchor of the latest anchor table
  (`research/errata/all{1,2,3}-prepre-resolution/data/answer-anchors.tsv`).
- **Candidates:** every unit of the pinned contents (`research/errata/v1-v3-contents-units/data/`) before
  the Answers, chapters and header sections included.
- **Rule O** (order): a unit is out if a later unit has a pooled entry on an earlier page, or an earlier
  unit one on a later page. **Rule N** (numbering): a unit is out if one of its pooled answers with a
  higher number lies on an earlier page, or one with a lower number on a later page.
- **Verdict A:** one candidate left: placed there, item `v*:<section>:ans-<n>`, `observed`. Decided rows
  join the pool and the rule runs again until nothing changes (5 passes in Volume 1, fewer elsewhere;
  `data/decisions.tsv` gives each row's pass).
- **Amendment 4:** a verdict A that depends on an Appendix C *program* anchor (it differs when those
  anchors are left out) changes nothing and is reported as `A-program-dependent`.
- **Tier B** (reported only): unique once zero-span header sections with no exercise evidence are left
  out. It would change only a provisional Answers-zone row; none qualified, so no row changed by it.

Pre-checks T1 (pooled order monotone) and N1 (pooled numbering monotone within a section) hold with 0
violations on every pass after amendment 1 (`data/precheck.tsv`).

## Result

217 rows changed (`data/decisions.tsv`), only in the unit, item and standing columns:

| volume | raised to observed, section unchanged | placed from the Answers zone | corrected | 
|---|---|---|---|
| 1 (err1, all1-pre, all1-prepre) | 85 | 1 | 1 |
| 2 (err2, all2-pre, all2-prepre) | 74 | 4 | 1 |
| 3 (err3, all3-pre, all3-prepre) | 44 | 6 | 1 |

Provisional rows before and after: err1 52 to 34, all1-pre 43 to 26, all1-prepre 182 to 131, err2 23 to
12, all2-pre 37 to 23, all2-prepre 133 to 83, err3 6 to 5, all3-pre 32 to 17, all3-prepre 105 to 77
(613 to 408).

Corrections:

- `err3.textxt:40` (p.615, line -2 of answer 45) was in 5.2 from a page anchor; 5.2's answers 10 and
  13 are on pp.617-618, and all3-pre:103 is the new answer 45 of 5.1.4 on the same page. It is 5.1.4's
  answer 45 (its anchor row in `all3-prepre-resolution/data/answer-anchors.tsv`, p.615 = 5.2, stays
  true as a page fact: Program 5.2C also starts there).
- `all1-prepre.ps.gz:385` (p.469, answer 15(e)) was in 1.2.2; 1.2.2's answer 11 is on p.470, so it is
  1.2.1's answer 15 (its topic, an order on n-tuples, fits 1.2.1).
- `all2-pre.ps.gz:121` (p.569, top half of the page) was in 3.3.3; it lies inside 3.3.2's answers.

Not decided: 6 rows depend on Appendix C program anchors; 1 contradiction (below); 35 tier-B rows
(30 agree with their current section, 5 observed Answers-zone rows it would place; mostly the chapter-5
introduction and 3.1, 4.1, 4.2.1); 355 rows open, nearly all between a
section and an adjacent header section (1.2, 1.3, 3.3, 5.3, 5.4 ...) or across sections with no anchor.

**Contradiction.** `all1-prepre.ps.gz:551` (p.572, line 2 of answer 12; head read on the rendered list)
has no candidate: 2.3.1's answers 30-37 are on pp.570-571, and Appendix C's "Program 2.3.1C, 572-573"
puts 2.3.1 on p.573, which excludes 2.3.2. Without the program anchors the row falls in 2.3.2, as
placed. Appendix C names a program by its algorithm's section, so a program printed as the answer to a
later section's exercise gives a wrong-section anchor; that is the likely reading, unconfirmed without
the book. The row is unchanged and provisional, and every decision that rests on a program anchor was
held back (amendment 4).

## Checks

- Re-read (`data/reread.tsv`): 25 changed rows (every placement and correction, and 11 raised rows spread
  over the lists), heads read in the vendored TeX files or the digest-checked PostScript lists rendered
  by ghostscript: page, answer number and kind agree in all 25; one page number was lost in the text
  layer (all1-prepre:518) and is kept from the original heads table.
- Three raised rows take their answer number from an item set by earlier pairing work, not from the
  head ("that answer", "new answer"): all1-prepre:420, err2:111, all2-prepre:396.
- Only columns unit, item and standing differ from master (checked on the diff).
- Vendored errata files unmodified (`frontier.py check`).

## Next

- A copy of the book's answer pages would settle the 355 open rows and the program-anchor question;
  none is freely available. Short of that, the open rows between a section and a header section close
  if the header is shown to have no exercises.
- The same pooling applies to the earlier-edition lists (err1-2e, err2-2e, err3-1e) against their own
  pairs.
