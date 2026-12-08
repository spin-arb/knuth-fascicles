# errata-resolution--err2-2e-resolution: Volume 2 (2nd edition) archival errata, resolved row by row

**Question.** The archival decision (research/errata/archival-edition-changes) found that
`err2-2e.ps.gz`, Knuth's transcript of sixteen years of notes in his copy of Volume 2's 2nd
edition (copies printed since January 1981), is errata to that printed edition, in scope, and
locatable section by section through the free 2nd-edition contents scan (`v2e2-contents-scan`).
Resolve every entry. Idea claim `errata-v2-v3-earlier-changes`; mechanism `errata:err2-2e.ps.gz`.

**Rule and budget:** [LOG.md](LOG.md), frozen at 07:30Z before entry bodies were read (with a
07:40Z amendment for answers, made before any answer page was read, and a 08:05Z contents
override found in the list itself). Work `v2e2`, units `v2e2:<section>` from the contents spans
(rules R1-R3 of research/errata/v1-v3-contents-units); front matter and endpapers at work level;
answers in `v2e2:answers` unless the entry names its section; `incorporated = unknown` (the list
does not say which changes reached the 3rd edition).

## Result

**725 of 725 entries resolved** in `inventory/errata/err2-2e.ps.gz/` (pv-xii 5, p1-177 175,
p178-515 279, p516-658 252, p659-693 14): 215 bugs, 492 amendments, 18 plans.

| standing | rows | basis |
|---|---|---|
| observed | 674 | page inside one contents span |
| observed | 38 | shared start page, decided by a named exercise, heading or subject (for example the new exercises appended to a section's exercise list on the page where the next section starts) |
| observed | 6 | front matter (5) and the endpapers (1), work level |
| observed | 2 | answers that name their section (3.6-7, 4.2.1-1) |
| provisional | 5 | shared start pages with no deciding item (pp.9, 75, 136, 250 twice) |

Natures: answer 197, math 93, history 77, bibliography 68, new-exercise 60, new-text 47,
exercise 42, wording 38, cross-ref 33, typo 23, notation 21, table 13, algorithm 7, program 3,
index 2, figure 1. 26 rows link existing concepts (binary-gcd-algorithm 6, ran-array-generator 6,
floating-point-rounding 4, greatest-common-divisor 4, multiple-precision-division 4,
jacobi-symbol 2); no concept records were created.

**A contents correction.** The printed contents give Section 4.4 the start page 300; the list's
own 1981 bug on p.xii (ord 8) changes it to 302, and the scan's p.xii line -6 is that 4.4 line.
The entries on p.301 are indeed Section 4.3.3's exercises. The builder applies the override
(`data/overrides.tsv`); the archival record's contents file is left as the faithful reading.

**What the list contains.** Beyond corrections, much of it is the 3rd edition in draft: new
exercises and answers throughout (Algorithm K's cycles, lagged Fibonacci theory, birthday
spacings, Kolmogorov-Smirnov formulas, Montgomery multiplication, BBP digit extraction, rational
reconstruction, Perron's criterion, Strassen's division-free determinant, Lagrange inversion),
history (Ferranti Mark I, Fisher-Yates, Aryabhata, the Nine Chapters, Gauss and the FFT, Gauss
and Hensel's Lemma) and plans (IEEE 754, dropping Section 4.2.3, renaming Algorithm 4.3.3C and
Theorem C, continuant notation K_n, two-dot intervals).

## Checks

- `tools/check.py` (independent of the builder): 725 rows, ids exactly 4..728, heads' page,
  location, date, key and kind reproduced; every unit among the deepest spans holding its page;
  0 problems. Validator: 0 problems.
- 20-row re-read (seed 20261208) against the rendered list: kind 20/20, location 20/20.
- Author check only; no second reader.

## Handoff

- **Answers by section:** 250 answer-page rows sit in `v2e2:answers`. Most new answers match new
  exercises by number and topic; a pairing pass (as all1-pre-resolution's `pairs.tsv`) would place
  them in sections, with standing set by that pass's own frozen rule.
- **Incorporation:** `unknown` throughout; a row-by-row check against the 3rd edition (err2.textxt
  rows and the 3rd-edition contents) could settle many.
- **Joining to `v2`:** section numbers are identical in both editions (archival decision), so
  `v2e2:<s>` joins `v2:<s>` directly.
- Next archival files: `err3-1e.ps.gz` and `err1-2e.ps.gz` by named anchors (no free contents
  found for those editions).

## Rebuild

From the repository root, after fetching and digest-checking `err2-2e.ps.gz` into
`sources/cache/` and rendering it as in research/errata/archival-edition-changes/README.md:
`python3 -I research/errata/err2-2e-resolution/tools/build_rows.py`, then
`python3 -I research/errata/err2-2e-resolution/tools/check.py`.
