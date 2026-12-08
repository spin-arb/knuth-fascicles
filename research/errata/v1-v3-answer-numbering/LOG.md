# LOG: errata-resolution--v1-v3-answer-numbering

## 2026-12-08 13:58Z: frozen rule and budget (before any row is changed)

**Scope.** Answer-page rows (Volume 1 pp.466-618, Volume 2 pp.538-725, Volume 3 pp.584-747) of the
nine lists keyed to the current editions: Volume 1 3rd ed. (err1.textxt, all1-pre.ps.gz,
all1-prepre.ps.gz), Volume 2 3rd ed. (err2.textxt, all2-pre.ps.gz, all2-prepre.ps.gz), Volume 3
2nd ed. (err3.textxt, all3-pre.ps.gz, all3-prepre.ps.gz). Targets: rows whose head names a single
answer number and that are `provisional`, or `observed` only in the Answers zone (`v*:answers`).
Earlier-edition lists (err1-2e, err2-2e, err3-1e) are out of scope (different pagination).

**Pool.** Per edition: (a) every `observed` row of the three lists on an answer page whose unit is a
contents section (number from its `ans-N` item when present); (b) every anchor in the latest anchor
table of the edition (`research/errata/all{1,2,3}-prepre-resolution/data/answer-anchors.tsv`,
supersets of the earlier tables). Target rows never enter the pool.

**Candidates.** Every unit of `research/errata/v1-v3-contents-units/data/contents-v*.tsv` before the
Answers (chapters and header sections included: nothing assumes a unit has no exercises).

**Rule O (order).** Unit T is eliminated for a row on page p if a pooled entry of a later unit lies on
a page < p, or one of an earlier unit on a page > p (answers follow the contents order).
**Rule N (numbering).** T is eliminated if a pooled answer of T numbered m lies on page q with
q < p and m > n, or q > p and m < n (answers of one section are in exercise order). Same-page
entries and equal numbers eliminate nothing.

**Verdict A.** Exactly one candidate left: the row is placed in that unit, item `v*:<unit>:ans-<n>`,
standing `observed`; a different earlier placement is a correction and is counted. Zero candidates:
a contradiction, recorded, row unchanged. Several: row unchanged.
**Tier B (reported, weaker).** If removing header units whose contents span is zero pages (start page
equal to the next unit's) and for which no row of any list names an exercise or answer leaves one
candidate, the finding is recorded as `provisional`; the inventory row changes only when its unit
is still the bare Answers zone, and keeps `provisional`.

**Pre-checks.** T1 (pooled order is monotone) and N1 (pooled numbering is monotone within a
section) must hold; any violation is examined and either explained by a recorded amendment or the
offending entry is excluded before the rule is applied.

**Re-read.** At least 20 changed rows (or all, if fewer) re-read against Knuth's list (vendored TeX
or the digest-checked PostScript): page and answer number of the head, and kind.

**Budget.** About two hours of agent time; no new source beyond the pinned lists and the existing
anchor tables; no fetch of any book.

## 14:25Z: first dry run (no row changed) and amendments, recorded before applying

Dry run (`tools/place.py` without `--apply`): pre-check N1 fails twice in Volume 3, both through
one pooled entry, `err3.textxt:40` (p.615, answer 45, placed `v3:5.2` observed): 5.2's answers 10
and 13 are on pp.617-618 (all3-pre:104-105), and all3-pre:103 is the new answer 45 on the same
p.615, observed in 5.1.4 as the pair of the new exercise 5.1.4-45. p.615 is shared (Appendix C's
Program 5.2C starts there), so the row's section came from a page anchor that cannot decide it.

- **Amendment 1.** `err3.textxt:40` leaves the pool and is decided as a target like any other row.
- **Amendment 2.** Rows on answer pages whose head names no single answer number (bare lines, "new
  answer", several answers) are decided by rule O alone; their item is kept.
- **Amendment 3.** Tier B never changes an `observed` row (that standing is for the Answers zone,
  and a tier-B section would overstate it); it fills the section of a `provisional` Answers-zone row
  only, keeping `provisional`.

One contradiction (no candidate left) is recorded, not resolved: all1-prepre:551 (p.572, line 2 of
answer 12, read on the rendered list: the head is as tabulated). 2.3.1 is out by numbering (its
answers 30-37 are on pp.570-571) and 2.3.2 by order, because the Appendix C anchors put Program
2.3.1C on pp.572-573 in 2.3.1. Appendix C (`1-appc.ps.gz`, digest-checked, read 14:20Z) names
programs by the section of their algorithm, so a program printed as the answer to a later
section's exercise would give a wrong-section anchor; whether that is so here needs the book.
The row stays provisional in 2.3.2.

## 14:40Z: amendment 4, before applying

The p.572 contradiction disappears when the Appendix C *program* anchors are left out, and a
sensitivity run (pool without those anchors) shows 6 more verdict-A rows that rest on them
(err1:161, err1:172, all1-prepre:483-484 and :550, all3-pre:131). Since the p.572 case gives
located evidence that a program anchor can name the algorithm's section rather than the answer's,
**amendment 4:** a verdict-A row changes only when the same single section is also decided without
the Appendix C program anchors; otherwise it is reported as `A program-dependent` and left
unchanged. Algorithm and theorem anchors and the exercise/answer pairs are unaffected.

## 15:10Z: applied and checked

Fixed point reached; 217 rows changed (unit, item, standing only). An earlier apply rewrote quoted
fields through the csv module's quoting; it was reverted and the reader set to QUOTE_NONE before the
final apply. Re-read of 25 changed rows against the lists: 0 disagreements. Result in README.md.
