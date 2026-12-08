# errata-resolution--v3e1-contents-units: Volume 3 (1st edition) errata placed by its printed contents

**Question.** err3-1e-resolution located Knuth's 705-entry list of changes to Volume 3's 1st
edition (`err3-1e.ps.gz`, work `v3e1`) only by the 8 entries that name their own section, leaving
290 text rows at work level, 145 at chapter level and 251 answers unplaced, because no free
pagination of that edition was known. Does a free contents of the 1973 Volume 3 exist, and what does
it place? Programme `errata-resolution`; mechanism `errata:err3-1e.ps.gz:v3e1-contents`.

**Rule and budget:** [LOG.md](LOG.md), frozen at 11:53Z before the contents were read, reusing the
contents-span rules and answer-pairing rule of research/errata/err1-2e-answer-pairing; part (b)
frozen at 11:57Z before any answer row changed, with one correction (11:59Z) recorded before
applying.

## Result

**A free contents exists.** HeBIS (the Hessian union catalogue) serves a catalogue-enrichment scan of
the TH Darmstadt copy of Volume 3, imprint 1973 (HeBIS PPN 009840443; title page and contents
pp.x-xi), pinned as registry row `v3e1-contents-scan`. GBV/K10plus and its Ilmenau scans have none
for this edition. `data/contents-v3e1.tsv` records section numbers, short titles of ours and the
start pages, each checked on the image. The pagination fits the list: Answers at p.571 (the list's
answer zone), Appendix A p.701, Appendix B p.705, Index p.710; every one of the 8 named anchors
lies in the span of the section it names (T0).

**err3-1e now:** 611 of 705 rows in a named section (550 observed, 61 provisional), up from 6.

| | before | after |
|---|---|---|
| text rows in a section | 4 | 425 (417 observed, 8 provisional) |
| text rows at chapter level (`v3e1:5`, `v3e1:6`) | 145 | 9 (chapter introductions, pp.5-10, 389-392) |
| text rows at work level | 290 | 5 (3 bare misprints on shared start pages, a pointer on p.451, and the two out-of-order heads printed as pp.585-586) |
| answers in a section | 2 | 186 (133 observed, 53 provisional) |
| answers in the chapter-5 introduction | 0 | 4 (provisional) |
| answers left in `v3e1:answers` | 251 | 63 |
| back matter by unit | 1 | 8 (app-a 3, app-b 3, index 2); endpapers p.726-727 stay at work level |

Text rows (436 changes, `data/changes.tsv`): 383 inside one span, 38 on a shared start page and
naming an exercise (exercises close the earlier section), 8 placed provisionally by subject on a
shared page and 7 back-matter rows. Answers (188 changes, `data/changes-answers.tsv`): 83
exercise-answer pairs and 2 self-naming answers give anchors in 22 sections; 81 anchor rows, 50
strictly sandwiched rows and 57 provisional by subject.

**Two earlier readings corrected.** Row 503 (p.594) was taken as evidence for 5.2.1; it is the
moved answer 40 and new answers 41-43 to 5.1.4's exercises, so it is now 5.1.4's (the page-605 fact
it records still holds). Answer rows 488 and 585, paired by date alone, contradicted the page order
and were not used.

## Checks

`tools/check.py` re-derives all 624 changes from the contents table, pairs and anchor order, and
diffs every row against the base: 0 problems (and catches seeded mutations). Re-reads with seed
20261208: 10 of 10 span placements, 10 of 10 pairs; all 13 shared-page decisions were made by
reading the rendered entries. Validator 0 problems. err3-1e-resolution's own checker objects only to
rows this rule moved, as expected of its anchors-only rule. Author check only; no second reader.

## Handoff

- **63 answers** remain in `v3e1:answers`; `tools/pairs.py --topic` lists same-number pairs of other
  dates for reading, restricted as in the frozen rule. Not run here.
- **Incorporation** into the 2nd edition stays `unknown`; now that rows carry sections, a test
  against the 1998 edition's free contents (registry `v3-contents-scan`) and Appendix C, as in
  research/errata/v2e2-v3e1-incorporation, is possible by section.
- The rows' items under a section (`v3e1:<S>:ex-N`, `ans-N`) are 1st-edition numbers; exercise
  numbers changed between editions, so a join to `v3` needs content evidence.

## Rebuild

From the repository root at the parent of this change, with `err3-1e.ps.gz` fetched and
digest-checked: `python3 -I research/errata/v3e1-contents-units/tools/place_text.py --apply`, then
`tools/place.py --apply`, then `tools/check.py`.
