# errata-resolution--err1-2e-answer-pairing: Volume 1 (2nd edition) errata placed by section

**Question.** err1-2e-resolution (#186) located Knuth's Volume 1 2nd-edition change list
(`err1-2e.ps.gz`, 507 entries) only by the 7 entries that name their own section, because no free
pagination of the 2nd edition (1973) was known: 280 rows stayed at work level and 211 answer rows
in `v1e2:answers`. Find a free pagination; place the text rows by section; then place the answer
rows by pairing them with their exercises, as err2-2e-answer-pairing (#184) did for Volume 2.
Rules frozen in [LOG.md](LOG.md) at 10:35Z, before any row changed and before answer bodies were
read; amendments at 10:55Z, before (a) was applied.

## A free contents of the 2nd edition

The HeBIS union catalogue (Hesse) serves catalogue-enrichment contents scans for four copies of
Volume 1, 2nd edition (1973 printings, including the 3rd printing and the World Student Series),
with start pages for every section, the Answers (p.465), the two appendices and the index (p.617).
The four OCR layers agree on every start page they parse (0 conflicts); one copy is pinned as
registry row `v1e2-contents-scan` and both contents pages were checked on the image.
[data/contents-v1e2.tsv](data/contents-v1e2.tsv) records section numbers, short titles and start
pages. The earlier search (GVK, K10plus, Bowker lists without page numbers) had missed it.

## Result

**410 of 507 rows move to a finer unit** (336 observed, 74 provisional); every other field unchanged.

| rows | before | now | basis |
|---|---|---|---|
| 212 | work level or `v1e2:2.3` | section | R1: the page lies inside one section's span (observed) |
| 31 | work level | section | R2: shared start page, the entry names an exercise, so the earlier section (observed) |
| 21 | work level | section | R2P: shared start page, subject names one side (provisional, [data/shared.tsv](data/shared.tsv)) |
| 11 | work level | `v1e2:app-a`, `app-b`, `index` | back-matter spans (observed) |
| 60 | `v1e2:answers` | section | A1 anchor: answer N paired with exercise N's change, same date or topic ([data/pairs.tsv](data/pairs.tsv)) |
| 22 | `v1e2:answers` | section | strict sandwich between anchors of one section (observed) |
| 53 | `v1e2:answers` | section | rule P: subject names one candidate section (provisional, [data/provisional.tsv](data/provisional.tsv)) |

err1-2e now: 407 rows in a named section (333 observed, 74 provisional), 76 in `v1e2:answers`,
12 at work level (6 front matter, 5 one-word changes on shared pages, the endpaper tables), 12 in
the appendices and index. Answers: 141 of 217 answer-page rows are in a section (was 6).
65 answer anchors in 25 sections are monotone in page against the contents (T1, 0 violations);
every row already observed in a named section lies in that section's span (T0).
Every change: [data/changes-text.tsv](data/changes-text.tsv), [data/changes-answers.tsv](data/changes-answers.tsv).

## Checks

- [tools/check.py](tools/check.py), independent of the placers (reads base rows by `git show`,
  its own span and sandwich derivations): 410 changes re-derived, equal to the changes tables, no
  other field changed, T0 and T1 pass; 0 problems.
- Re-read (seed 20261208): 10 of 10 sampled pairs agree in number and topic; 10 of 10 sampled
  shared-page decisions agree.
- Validator 0 problems; `frontier.py check` 0 errors.
- err1-2e-resolution's checker reports 473 problems, all from its anchors-only rule (399 rows in
  sections it cannot reach, 74 provisional); explained in LOG.md 12:05Z.
- Author check only; no second reader.

## Handoff

- **76 answer rows** remain in `v1e2:answers`, mostly one-line fixes in the MIX answers
  (pp.502-529), where no 1.3 or 1.4 exercise change pairs with its answer. A frozen numbering rule
  (answer N between anchors of S and T, with exercise counts per section) would place many; the
  2nd edition's exercise counts are not in a free source.
- **err3-1e** (Volume 3, 1st edition, 705 rows, 302 at work level and 251 in answers) is the same
  problem: HeBIS and other union catalogues may hold a contents scan of the 1973 Volume 3 too;
  then this method applies unchanged.
- The text rows now in sections could feed exercise-level joins with the 3rd edition, but exercise
  numbers changed between editions (err2-2e-answer-pairing), so a join needs content evidence.

## Rebuild

Fetch and digest-check `err1-2e.ps.gz` into `sources/cache/`, render it (`gs -sDEVICE=pdfwrite`,
`pdftotext -layout`). From the repository root at the parent of this change:
`python3 -I research/errata/err1-2e-answer-pairing/tools/place_text.py --apply`, then
`python3 -I research/errata/err1-2e-answer-pairing/tools/pairs.py` (and `--topic`) to list
candidate pairs, `python3 -I research/errata/err1-2e-answer-pairing/tools/place.py --apply`, then
`python3 -I research/errata/err1-2e-answer-pairing/tools/check.py origin/master`.
