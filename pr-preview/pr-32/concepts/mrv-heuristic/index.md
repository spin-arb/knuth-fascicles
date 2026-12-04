# MRV heuristic (minimum remaining values)

> MRV (minimum remaining values): branch on the active primary item with the fewest remaining options; Knuth's default choice rule in Algorithms X, C, M and their variants.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/mrv-heuristic/

Concept `mrv-heuristic`, type technique.

# MRV heuristic (minimum remaining values)

MRV (minimum remaining values): branch on the active primary item with the fewest remaining options; Knuth's default choice rule in Algorithms X, C, M and their variants.

- **Record**: `mrv-heuristic` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/mrv-heuristic.toml))
- **Type**: technique
- **Aliases**: MRV, minimum remaining values, branch on the item with fewest options, sharp preference heuristic (variant), nonsharp preference heuristic (variant)

## Where it is treated

| How | Section |
|---|---|
| defined | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/works/pf5c/7.2.2.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → specialises | [Dynamic ordering of choices (minimum remaining values)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/dynamic-variable-ordering/) | (provisional) | pf5c:7.2.2.1 exercise 9 (p.61) ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5c-ps-gz)) names MRV; pf5b:7.2.2 subsection 'Dynamic ordering of choices' p.10 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5b-ps-gz)); the link is our reading, target owned by fascicle-inventory--concepts-backtracking |
| → applied-to | [Exact cover problem (XC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/exact-cover-problem/) | (observed) | pf5c:7.2.2.1 p.5 step X3 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5c-ps-gz)) |
| → applied-to | [Multiple covering with colors (MCC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/mcc-problem/) | (observed) | pf5c:7.2.2.1 p.33 step M3 and exercise 166 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5c-ps-gz)) |
| ← implemented by | [Algorithm 7.2.2.1C (exact covering with colors)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/algorithm-7-2-2-1c/) | (observed) | pf5c:7.2.2.1 p.26 step C3 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5c-ps-gz)) |
| ← implemented by | [Algorithm 7.2.2.1M (covering with multiplicities and colors)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/algorithm-7-2-2-1m/) | (observed) | pf5c:7.2.2.1 p.33 step M3 and exercise 166 (p.81, answer p.167) ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5c-ps-gz)) |
| ← implemented by | [Algorithm 7.2.2.1X (exact cover via dancing links)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/algorithm-7-2-2-1x/) | (observed) | pf5c:7.2.2.1 p.5 step X3 and exercise 9 (p.61, answer p.121) ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5c-ps-gz)) |
| ← analysed by | [Lemma 7.2.2.1D (dominant nodes of a direct-sum search tree)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/lemma-7-2-2-1d/) | (observed) | pf5c:7.2.2.1 pp.40-41 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5c-ps-gz)) |
| ← exemplified by | [Sudoku (as exact cover)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/sudoku/) | (observed) | pf5c:7.2.2.1 p.13 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5c-ps-gz)): forced moves arise from length-1 lists |
| ← required by | [Theorem 7.2.2.1E (search-tree size of Algorithm X)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/theorem-7-2-2-1e/) | (observed) | pf5c:7.2.2.1 p.34 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5c-ps-gz)): D(n) bounds the tree when step X3 uses MRV |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/msc2020/) | [`68T20`](https://zbmath.org/classification/?q=cc%3A68T20) | broader external class | (provisional) | code and label 'Problem solving in the context of artificial intelligence (heuristics, search strategies, etc.)' verified in MSC_2020.csv (sha256 f7c88935...d3c78c, msc2020.org, retrieved 2026-12-04); placement is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
