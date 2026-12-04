# Exact cover problem (XC)

> Choose options (sets of items) so that every primary item is covered exactly once and every secondary item at most once; equivalently, choose rows of a 0-1 matrix summing to 1 in every primary column. The central problem of Section 7.2.2.1.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/exact-cover-problem/

Concept `exact-cover-problem`, type problem.

# Exact cover problem (XC)

Choose options (sets of items) so that every primary item is covered exactly once and every secondary item at most once; equivalently, choose rows of a 0-1 matrix summing to 1 in every primary column. The central problem of Section 7.2.2.1.

- **Record**: `exact-cover-problem` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/exact-cover-problem.toml))
- **Type**: problem
- **Aliases**: XC, exact covering, set partitioning (as a 0-1 matrix problem), tiling (geometric exact cover)

## Where it is treated

| How | Section |
|---|---|
| defined | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/works/pf5c/7.2.2.1/) |
| defined | `v4b:7.2.2.1` (no unit record yet); same section number recorded in [pf5c §7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/works/pf5c/7.2.2.1/) |
| occurs | pf9b [§7.2.2.8 A potpourri of puzzles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/works/pf9b/7.2.2.8/) |
| uses (unit record) | pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/works/pf5b/7.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → generalises | `perfect-matching-problem` (no concept record yet) | (observed) | pf5c:7.2.2.1 p.38 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5c-ps-gz)): X2C is perfect matching |
| → generalises | [Maximum bipartite matching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/bipartite-matching/) | (observed) | pf5c:7.2.2.1 p.39 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5c-ps-gz)): 2D matching (2DM) is the X2C case with options 'X_j Y_k' |
| → specialises | [Exact covering with colors (XCC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/xcc-problem/) | (observed) | pf5c:7.2.2.1 p.24 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5c-ps-gz)): ordinary exact cover is a special case of XCC |
| → requires | [Primary and secondary items](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/primary-and-secondary-items/) | (observed) | pf5c:7.2.2.1 p.7 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5c-ps-gz)) |
| → reduces-to | [Satisfiability (SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/satisfiability-problem/) | (provisional) | pf9b p.9 margin index hints: exact cover problem; XC problem; SAT solver |
| ← solved by | [Algorithm 7.2.2.1C (exact covering with colors)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/algorithm-7-2-2-1c/) | (observed) | pf5c:7.2.2.1 p.24 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5c-ps-gz)): XC is a special case of XCC |
| ← solved by | [Algorithm 7.2.2.1N (counting exact covers by bitwise dynamic programming)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/algorithm-7-2-2-1n/) | (observed) | pf5c:7.2.2.1 exercise 40, pp.63-64 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5c-ps-gz)): counts its solutions |
| ← solved by | [Algorithm 7.2.2.1X (exact cover via dancing links)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/algorithm-7-2-2-1x/) | (observed) | pf5c:7.2.2.1 p.5 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5c-ps-gz)); programs.html entry DLX1 ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-programs-html)) |
| ← approached by | [Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/dancing-links/) | (observed) | pf5c:7.2.2.1 pp.2-5 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5c-ps-gz)); also programs.html entry DLX1 ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-programs-html)) |
| ← reduced from | [Enigma machine](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/enigma-machine/) | (provisional) | pf9b p.9 margin index hints: exact cover problem; XC problem; SAT solver |
| ← approached by | [Factoring an exact cover problem](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/factoring-an-exact-cover-problem/) | (observed) | pf5c:7.2.2.1 pp.19-22 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5c-ps-gz)) |
| ← approached by | [Exploiting local equivalence (bipairs)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/local-equivalence/) | (observed) | pf5c:7.2.2.1 pp.42-44 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5c-ps-gz)) |
| ← generalised by | [Minimum-cost exact cover (and min-cost XCC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/min-cost-exact-cover/) | (observed) | pf5c:7.2.2.1 p.47 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5c-ps-gz)): costs added to options |
| ← approached by | [MRV heuristic (minimum remaining values)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/mrv-heuristic/) | (observed) | pf5c:7.2.2.1 p.5 step X3 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5c-ps-gz)) |
| ← approached by | [Preprocessing exact cover options (blocking and forcing)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/option-preprocessing/) | (observed) | pf5c:7.2.2.1 pp.44-47 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5c-ps-gz)) |
| ← exemplified by | [Pentominoes](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/pentomino/) | (observed) | pf5c:7.2.2.1 pp.16-18 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5c-ps-gz)) |
| ← exemplified by | [Polycubes (and the Soma cube)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/polycube/) | (observed) | pf5c:7.2.2.1 pp.18-22 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5c-ps-gz)) |
| ← exemplified by | [Polyominoes (and their packing as exact cover)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/polyomino/) | (observed) | pf5c:7.2.2.1 pp.15-18 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5c-ps-gz)) |
| ← approached by | [Primary and secondary items](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/primary-and-secondary-items/) | (observed) | pf5c:7.2.2.1 p.7 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5c-ps-gz)) |
| ← approached by | [Sparse-set data structures](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/sparse-set/) | (observed) | programs.html entry SSXCC0 ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-programs-html)) |
| ← exemplified by | [Sudoku (as exact cover)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/sudoku/) | (observed) | pf5c:7.2.2.1 pp.10-13 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5c-ps-gz)) |
| ← generalised by | [Exact covering with colors (XCC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/xcc-problem/) | (observed) | pf5c:7.2.2.1 p.24 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5c-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/msc2020/) | [`05B40`](https://zbmath.org/classification/?q=cc%3A05B40) | broader external class | (provisional) | code and label 'Combinatorial aspects of packing and covering' verified in MSC_2020.csv (sha256 f7c88935...d3c78c, msc2020.org, retrieved 2026-12-04); placement is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) | related | (provisional) | code and label 'Combinatorics in computer science' verified in MSC_2020.csv (sha256 f7c88935...d3c78c, msc2020.org, retrieved 2026-12-04); placement is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/msc2020/) | [`90C09`](https://zbmath.org/classification/?q=cc%3A90C09) | related | (provisional) | code and label 'Boolean programming' verified in MSC_2020.csv (sha256 f7c88935...d3c78c, msc2020.org, retrieved 2026-12-04); placement is a classification judgement; the 0-1 equation view of p.19 |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/wikidata/) | [`Q388260`](https://www.wikidata.org/wiki/Q388260) | close match | (observed) | Wikidata Q388260 rev 1941414171 ([`research/inventory/concepts-dancing-links/data/wikidata-sparql-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-dancing-links/data/wikidata-sparql-2026-12-04.json) (query.wikidata.org, 2026-12-04)): label 'exact cover', description 'disjoint family of sets, drawn from a larger collection, with the same union...'; the item describes the covering family rather than the search problem |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/wikipedia/) | [`en:Exact_cover`](https://en.wikipedia.org/wiki/Exact_cover) | exact match | (observed) | enwiki sitelink 'Exact cover' of Wikidata Q388260 ([`research/inventory/concepts-dancing-links/data/wikidata-sparql-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-dancing-links/data/wikidata-sparql-2026-12-04.json) (query.wikidata.org, 2026-12-04)) |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
