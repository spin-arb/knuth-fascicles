# Backtrack programming

> Systematic generation of all sequences x1...xn satisfying a property Pn, by extending a partial sequence one component at a time and abandoning (cutting off) a prefix as soon as an intermediate property Pl fails, then undoing the last choice and trying the next. The search traverses the backtrack tr

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/backtracking/

Concept `backtracking`, type technique.

# Backtrack programming

Systematic generation of all sequences x1...xn satisfying a property Pn, by extending a partial sequence one component at a time and abandoning (cutting off) a prefix as soon as an intermediate property Pl fails, then undoing the last choice and trying the next. The search traverses the backtrack tree depth-first using memory proportional to its depth; Section 7.2.2 frames 7.2.2.1-7.2.2.9.

- **Record**: `backtracking` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/backtracking.toml))
- **Type**: technique
- **Aliases**: backtrack, backtrack search, Tatonniren (Gauss)

## Where it is treated

| How | Section |
|---|---|
| defined | pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/works/pf5b/7.2.2/) |
| defined | `v4f5:7.2.2` (no unit record yet); same section number recorded in [pf5b §7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/works/pf5b/7.2.2/) |
| defined | `v4b:7.2.2` (no unit record yet); same section number recorded in [pf5b §7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/works/pf5b/7.2.2/) |
| occurs | pf8a [§7.2.2.4 Hamiltonian paths and cycles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/works/pf8a/7.2.2.4/) |
| occurs | pf9b [§7.2.2.8 A potpourri of puzzles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/works/pf9b/7.2.2.8/) |
| uses (unit record) | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/works/pf5c/7.2.2.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Backtrack tree (search tree) and its profile](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/backtrack-tree/) | (observed) | pf5b:7.2.2 p.3 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5b-ps-gz)) |
| → applied-to | [n queens problem](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/n-queens-problem/) | (observed) | pf5b:7.2.2 pp.3-6 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5b-ps-gz)) |
| → applied-to | [Langford pairs](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/langford-pairs/) | (observed) | pf5b:7.2.2 pp.6-8 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5b-ps-gz)) |
| → applied-to | [Word rectangles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/word-rectangle/) | (observed) | pf5b:7.2.2 pp.8-9 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5b-ps-gz)) |
| → applied-to | [Commafree codes](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/commafree-code/) | (observed) | pf5b:7.2.2 pp.9-18 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5b-ps-gz)) |
| → applied-to | [Polyominoes (and their packing as exact cover)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/polyomino/) | (observed) | pf5b:7.2.2 exercise 76, answer p.52: connected-subset generation counts polyomino placements ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5b-ps-gz)) |
| ← implemented by | [Algorithm 7.2.2.1X (exact cover via dancing links)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/algorithm-7-2-2-1x/) | (observed) | pf5c:7.2.2.1 p.5 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5c-ps-gz)): levels l with backtrack list x_0..x_T |
| ← implemented by | [Algorithm 7.2.2.4H (All Hamiltonian cycles)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/algorithm-7-2-2-4h/) | (observed) | pf8a:7.2.2.4 p.11 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc8a-ps-gz)) subsection 'Searching exhaustively' |
| ← implemented by | [Algorithm 7.2.2.4W (Warnsdorf's rule)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/algorithm-7-2-2-4w/) | (observed) | programs.html entry BACK-WARNSDORF ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-programs-html)) and pf8a:7.2.2.4 p.iv ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc8a-ps-gz)) preface pairs W with BACK-WARNSDORF |
| ← implemented by | [Algorithm 7.2.2.8P (Perfect digital invariants)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/algorithm-7-2-2-8p/) | (provisional) | pf9b p.12 margin index hints: backtrack algorithm |
| ← implemented by | [Algorithm 7.2.2B (Basic backtrack)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/algorithm-7-2-2b/) | (observed) | pf5b:7.2.2 p.2 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5b-ps-gz)); pf8a:7.2.2.4 p.37 cites Algorithm 7.2.2B ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc8a-ps-gz)) |
| ← implemented by | [Algorithm 7.2.2C (Four-letter commafree codes)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/algorithm-7-2-2c/) | (observed) | pf5b:7.2.2 pp.16-18 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5b-ps-gz)) |
| ← implemented by | [Algorithm 7.2.2L (Langford pairs)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/algorithm-7-2-2l/) | (observed) | pf5b:7.2.2 pp.6-7 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5b-ps-gz)) |
| ← implemented by | [Algorithm 7.2.2W (Walker's backtrack)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/algorithm-7-2-2w/) | (observed) | pf5b:7.2.2 p.5 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5b-ps-gz)) |
| ← required by | [Backtrack tree (search tree) and its profile](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/backtrack-tree/) | (observed) | pf5b:7.2.2 p.3 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5b-ps-gz)) |
| ← exemplified by | [Commafree codes](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/commafree-code/) | (observed) | pf5b:7.2.2 pp.9-18 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5b-ps-gz)) |
| ← approached by | [Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/dancing-links/) | (observed) | pf5c:7.2.2.1 p.1 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5c-ps-gz)): motivation is that backtrack algorithms must undo their changes |
| ← exemplified by | [Discrete dissections](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/discrete-dissection/) | (observed) | programs.html entry BACK-DISSECT ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-programs-html)) |
| ← required by | [Dynamic ordering of choices (minimum remaining values)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/dynamic-variable-ordering/) | (observed) | pf5b:7.2.2 pp.10-11 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5b-ps-gz)) |
| ← exemplified by | [Langford pairs](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/langford-pairs/) | (observed) | pf5b:7.2.2 pp.6-8 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5b-ps-gz)) |
| ← exemplified by | [n queens problem](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/n-queens-problem/) | (observed) | pf5b:7.2.2 pp.3-6 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5b-ps-gz)) |
| ← approached by | [Progress reports and the completion estimate of a backtrack search](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/progress-report/) | (observed) | pf5c:7.2.2.1 p.9 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5c-ps-gz)) |
| ← required by | [Reversible memory: UNDO stack with stamping](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/reversible-memory-stack/) | (observed) | pf5b:7.2.2 pp.15-16 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5b-ps-gz)) |
| ← exemplified by | [Skeleton multiplication puzzles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/skeleton-multiplication-puzzle/) | (observed) | programs.html entry BACK-SKELETON ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-programs-html)); pf9b:7.2.2.8 p.14 ([fasc9b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc9b-ps-gz)) |
| ← exemplified by | [Word rectangles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/word-rectangle/) | (observed) | pf5b:7.2.2 pp.8-9 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/msc2020/) | [`68T20`](https://zbmath.org/classification/?q=cc%3A68T20) | related | (observed) | MSC2020 'Problem solving in the context of artificial intelligence (heuristics, search strategies, etc.)'; code and label verified in [`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv) (msc2020); match strength is our judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) | broader external class | (observed) | MSC2020 'Combinatorics in computer science'; code and label verified in [`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv) (msc2020); match strength is our judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/wikidata/) | [`Q798554`](https://www.wikidata.org/wiki/Q798554) | exact match | (provisional) | Wikidata search API 2026-12-04: label 'backtracking', description 'class of algorithm' ([`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv)); entity not pinned |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/wikipedia/) | [`en:Backtracking`](https://en.wikipedia.org/wiki/Backtracking) | exact match | (provisional) | title judgement; verify the article exists and matches |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
