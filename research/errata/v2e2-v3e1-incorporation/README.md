# errata-resolution--v2e2-v3e1-incorporation: which archival errata reached the next edition

**Question.** err2-2e (Volume 2, 2nd edition, 725 rows) had `incorporated` decided for 6 rows;
err3-1e (Volume 3, 1st edition, 705 rows) for 3. err1-2e already records its bugs and amendments as
in the 3rd edition, implied by its introduction. Decide the rest where a free source supports it,
by one rule frozen in [LOG.md](LOG.md) (10:40Z, T3 added 11:05Z) before reading any row against it.

## Result

**err2-2e: 704 bug and amendment rows recorded as in the 3rd edition**, by Knuth's own catalogue
note: taocp.html lists err2-2e as "the main changes between the second and third editions of
Volume 2". The value says so and says it is not checked row by row. 2 rows carry an Appendix C
reading instead (row 164, the new subsection 3.5F: Definition 3.5P, Lemmas 3.5P1-P4, Algorithm 3.5L,
Theorems 3.5G and 3.5P, pp.171-175; row 639, Algorithm 4.5.4L, answer pp.667-668). The 15 open
plans stay `unknown`. Totals: 709 in (707 bugs and amendments, 2 plans), 1 not (plan 216), 15 unknown.

**The test of the note (T1).** Before applying it, each bug or amendment that introduces a
lettered item the next edition's Appendix C would index was looked up ([data/t1.tsv](data/t1.tsv)):

| file | determinate test rows | listed | absent | verdict |
|---|---|---|---|---|
| err2-2e | 3 (164, 639, 706) | 3 | 0 | rule applied |
| err3-1e | 5 (sections by topic) | 4 | 1 (row 632) | over the frozen 10%: not applied |

**err3-1e stays `unknown`.** Its Appendix C has Theorems 5.1.4H and 5.2.1I and Algorithms 5.1.4G
and 5.1.4H for four introductions, but no entry for new answer 42's two-way-branching tree search
(Andersson, steps U1-U6). Either the algorithm did not enter the 2nd edition under that letter or
Appendix C omits it; no free source decides.

**Plans.** No plan was decided: neither contents nor Appendix C settles the revision plans, and
the 3rd-edition lists show the planned notations (two-dot intervals, K_n) only in new text, which
is not evidence for the printing (T3).

Every change: [data/changes.tsv](data/changes.tsv). Findings: [findings.tsv](findings.tsv).

## Standing

The class value is an author's collective statement, not a row-level observation: an individual
amendment could still have been revised or dropped. T1 is small (3 rows for Volume 2) and its own
power depends on Appendix C being complete, which the err3-1e result puts in question.

## Checks

[tools/check.py](tools/check.py) (independent of tools/apply.py, compares every cell with the base
by `git show`): 704 changed cells, all `incorporated`, 0 problems. Re-read 20 random changed rows:
kind 20/20. T1 table re-read 9/9. Validator 0 problems. Author check only.

## Handoff

- err3-1e (702 rows): decide whether Volume 3's Appendix C indexes answer algorithms completely
  (e.g. compare every lettered answer algorithm in all3-prepre/all3-pre with 3-appc); if it does,
  algorithm U is evidence against row 632 only and a re-frozen rule could apply the note.
- err1-2e's class rule was applied without this test; the same T1 against 1-appc would test it.
- Row-level incorporation for Volume 2 needs the 3rd edition's text (not free).

## Rebuild

Fetch and digest-check err2-2e, err3-1e, 2-appc, 3-appc, all2-prepre, all2-pre, all3-prepre,
all3-pre and taocp.html; render the PostScript with `gs -sDEVICE=pdfwrite` and `pdftotext
-layout`. From the repository root at the parent of this change:
`tools/segment.py RENDERED HEADS > bodies.tsv` (heads in
research/errata/archival-edition-changes/data/), `tools/lettered.py err2-2e bodies.tsv 2-appc.txt`,
then `python3 -I research/errata/v2e2-v3e1-incorporation/tools/apply.py --apply` and
`tools/check.py origin/master`.
