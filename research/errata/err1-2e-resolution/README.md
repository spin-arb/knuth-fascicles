# errata-resolution--err1-2e-resolution: Volume 1 (2nd edition) archival errata, resolved row by row

**Question.** The archival decision (research/errata/archival-edition-changes) found that
`err1-2e.ps.gz`, Knuth's list of changes to Volume 1's 2nd edition (1973) noted from 1975 to 1997,
is errata to that printed edition and in scope, with work id `v1e2`, but that no free pagination
source exists for that edition: its rows can be located only by named anchors. Resolve every
entry. Programme `errata-resolution`; mechanism `errata:err1-2e.ps.gz`; idea claim
`errata-v2-v3-earlier-changes`.

**Rule and budget:** [LOG.md](LOG.md), frozen at 08:15Z before any entry body was read: the rule
frozen for err3-1e (research/errata/err3-1e-resolution/LOG.md, 08:01Z with its 08:03Z amendment)
with work `v1e2`. An **anchor** is an entry whose own text names the section containing the change;
a cross-reference from changed text never is. **LCA rule:** a row lies in the lowest common section
of the nearest anchors on either side in list order; with an anchor on one side only, the work.
Answers: a section only when the same section anchors both sides, otherwise `v1e2:answers`.
**incorporated:** the list's introduction implies its changes went into the 3rd edition, so bugs
and amendments carry `v1 3rd ed. (implied by the list's introduction; not checked row by row)`;
plans `unknown`.

## Result

**507 of 507 entries resolved** in `inventory/errata/err1-2e.ps.gz/` (pv-xxi 6, p1-463 271,
p465-606 217, p608-637 13): 111 bugs, 379 amendments, 17 plans; all observed.

| unit | rows | basis |
|---|---|---|
| a named section (1.1, 1.2.2, 1.2.11.1, 1.2.11.2 twice, 2.3.2, 2.3.4.2) | 7 | the entry is an anchor |
| `v1e2:1.2.11.2` | 1 | an answer between two 1.2.11.2 anchors |
| `v1e2:2.3` | 7 | text between the 2.3.2 and 2.3.4.2 anchors (pp.345-368) |
| `v1e2` | 262 | text with an anchor on one side only: pp.1-331 before the first, pp.377-463 after the last |
| `v1e2` | 18 | front matter (6); appendices and endpapers not named (12) |
| `v1e2:index` | 1 | the entry names the index |
| `v1e2:answers` | 211 | answers without same-section anchors on both sides |

(The `v1e2` rows are located by page; their section is `unknown` because nothing in the list names
it.) Natures: answer 105, math 71, history 49, bibliography 49, new-exercise 33, wording 31,
program 28, new-text 27, exercise 27, cross-ref 26, notation 23, typo 16, algorithm 10, table 6,
figure 5, index 1. 19 rows link existing concepts (matrix-tree-theorem 4, binary-tree-traversal 3,
combinatorial-number-system 2, stirling-approximation 2, stirling-subset-number 2, and one each of
ballot-number, basic-hypergeometric-series, catalan-number, gaussian-binomial-coefficient,
generating-function, prepostorder, series-parallel-graph, spanning-tree); no concept records were
created.

**Why so coarse.** Only 7 of 507 entries name their own section, and just 2 in the text, both in
Chapter 2. Ords 459-460 ("new answer before Section 2.3.4.3") name the next section, not their own,
and are not anchors.

**What the list contains.** Much of Volume 1's 3rd edition in draft: the Concrete Mathematics
notations (Iverson brackets, rising and falling powers, Stirling cycle and subset numbers,
coefficient extraction, the perpendicular sign), the etymology of algorithm, the announcement that
MMIX will replace MIX, Coffman and Leighton's distributed-fit allocation, Morris's and
Lindstrom-Dwyer's stackless traversals, the triangulation-frieze correspondence, and many history
notes (Turing's Reversion Storage, Zuse, Kolmogorov's graph machines, De Moivre's ballot result,
Borchardt rather than Kirchhoff for the matrix tree theorem, Sylvester before Cayley).

## Checks

- `tools/check.py` (independent of the builder): 507 rows, ids exactly 4..510, heads' page,
  location, date, key and kind reproduced; incorporated by kind; every unit re-derived from the
  anchors by a differently stated rule; anchors in section order in both zones; 0 problems.
  Validator: 0 problems.
- 20-row re-read (seed 20261208) against the rendered list: kind 20/20, location 20/20.
- Author check only; no second reader.

## Handoff

- **Pagination of the 2nd edition.** A free contents of Volume 1 (2nd edition, 1973) would place
  the 262 one-sided text rows at once: run the contents-span rules of
  research/errata/v1-v3-contents-units with units `v1e2:<section>`. GVK enrichment found none
  (archival decision); other catalogues untried.
- **Answers by section:** 211 rows in `v1e2:answers`; the method of
  research/errata/err2-2e-answer-pairing (exercise-answer anchors and sandwiching) would place many.
- **Incorporation:** the implied 3rd-edition incorporation is not checked row by row.
- Remaining errata mechanisms of the idea claim: the four current-edition lists (all2-prepre,
  all2-pre, all3-prepre, all3-pre).

## Rebuild

From the repository root, after fetching and digest-checking `err1-2e.ps.gz` into
`sources/cache/` and rendering it as in research/errata/archival-edition-changes/README.md:
`python3 -I research/errata/err1-2e-resolution/tools/build_rows.py`, then
`python3 -I research/errata/err1-2e-resolution/tools/check.py`.
