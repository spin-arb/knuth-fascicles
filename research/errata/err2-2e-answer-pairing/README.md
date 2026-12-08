# errata-resolution--err2-2e-answer-pairing: Volume 2 (2nd edition) answer errata placed by section

**Question.** err2-2e-resolution (#182) left the 250 answer-page rows of Knuth's Volume 2
2nd-edition list (`err2-2e.ps.gz`) in the block unit `v2e2:answers`, and `incorporated = unknown`
on all 725 rows. Place the answer rows in the sections whose exercises they answer, and decide,
where a free source settles it, whether a change reached the 3rd edition. Rule frozen in
[LOG.md](LOG.md) at 08:15Z before any answer body or 3rd-edition list was read (09:20Z amendments
made while implementing, before any row changed).

## Result

**171 of 250 answer rows placed** in `v2e2:<section>`; 79 stay in `v2e2:answers` (observed, unchanged).

| basis | rows | standing |
|---|---|---|
| A1 anchor: the answer and its exercise changed together (same number, same date or topic) | 85 | observed |
| strict sandwich between two anchors of one section, no other section anchored between | 44 | observed |
| rule P: the subject names one of the page's candidate sections | 42 | provisional |

87 anchors (85 pairs in [data/pairs.tsv](data/pairs.tsv) plus the two rows that name their section)
cover 26 sections and are monotone in page (0 T1 violations); placed answer numbers never run
backwards across pages within a section (0 inversions). Each provisional row's reason is in
[data/provisional.tsv](data/provisional.tsv); every change is in [data/changes.tsv](data/changes.tsv).

**Incorporation into the 3rd edition decided for 6 rows** ([data/incorporation.tsv](data/incorporation.tsv)):

| row | change | 3rd edition | evidence |
|---|---|---|---|
| 252 | plan: rename Algorithm 4.3.3C to T | carried out | Appendix C lists 4.3.3T, no 4.3.3C |
| 253 | plan: rename Theorem 4.3.3C to B | carried out | Appendix C lists Theorems 4.3.3A, B only |
| 706 | answer 4.7-8 becomes an algorithm (G1-G3) | carried out | Appendix C: Algorithm 4.7G, answer page 720 |
| 18 | new exercises 3.1-20, 21 (Algorithm K) | carried out | all2-prepre rerates 3.1-21 from 42, this row's rating |
| 363 | new exercise 4.5.4-43 (Blum integers) | carried out | all2-prepre corrects its line 3 (S_m to Q_m) |
| 216 | plan: eliminate Section 4.2.3 | **not** carried out | 3rd-edition contents keep 4.2.3 (p.246); Appendix C lists Programs 4.2.3A, D, M |

The other 719 rows stay `unknown`: no free source shows the 3rd edition's text, and absence from
an errata list is not evidence. The 3rd-edition lists also show exercise numbers were not always
kept: 4.5.4-41 and 4.6.4-68 in the 3rd edition are not err2-2e's exercises of those numbers.

## Checks

- [tools/check.py](tools/check.py) (independent of the placer; reads base rows by `git show`):
  171 placements re-derived, no other row or field changed; 0 problems.
- Re-read (seed 20261208): 10 of 10 sampled pairs agree; 6 of 6 incorporation decisions agree.
- Validator 0 problems; `frontier.py check` 0 errors.
- err2-2e-resolution's checker reports 34 rows "placed in a section without an answer item":
  page-item rows this rule places; explained in LOG.md 10:05Z.
- Author check only; no second reader.

## Handoff

- 79 answer rows remain in `v2e2:answers`, mostly one-line formula fixes on boundary pages with no
  named subject. A numbering rule (answer N on a page between anchors of S and T, where only one of
  them has an exercise N, or N falls between neighbouring anchors' numbers) would place many; it
  needs its own frozen rule.
- 3rd-edition Appendix C answer algorithms (e.g. 4.5.4F, 4.6.4C/N) corroborate three placements;
  an Appendix-C-based anchor rule for 2nd-edition pages would need a per-algorithm identity test.
- Incorporation for the rest needs the 3rd edition's text, which is not freely available; the
  3rd-edition lists all2-prepre and all2-pre still have no rows (idea claim
  errata-v2-v3-earlier-changes).

## Rebuild

After fetching and digest-checking `err2-2e.ps.gz`, `2-appc.ps.gz`, `all2-prepre.ps.gz`,
`all2-pre.ps.gz`, `all2.ps.gz` into `sources/cache/` and rendering them (`gs -sDEVICE=pdfwrite`,
`pdftotext -layout`), from the repository root at the parent of this change:
`python3 -I research/errata/err2-2e-answer-pairing/tools/pairs.py` (candidate pairs),
`python3 -I research/errata/err2-2e-answer-pairing/tools/third_refs.py` (I3 candidates),
`python3 -I research/errata/err2-2e-answer-pairing/tools/place.py --apply`, then
`python3 -I research/errata/err2-2e-answer-pairing/tools/check.py origin/master`.
