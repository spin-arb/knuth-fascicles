# Algorithm 7.2.2W (Walker's backtrack)

> R. J. Walker's organisation of backtracking: on entering a node at level l it computes, all at once, the whole set Sl of values x in Dl for which Pl(x1,...,xl-1,x) holds, then repeatedly takes and removes the smallest element of Sl, instead of testing the elements of Dl one at a time.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/algorithm-7-2-2w/

Concept `algorithm-7-2-2w`, type algorithm.

# Algorithm 7.2.2W (Walker's backtrack)

R. J. Walker's organisation of backtracking: on entering a node at level l it computes, all at once, the whole set Sl of values x in Dl for which Pl(x1,...,xl-1,x) holds, then repeatedly takes and removes the smallest element of Sl, instead of testing the elements of Dl one at a time.

- **Record**: `algorithm-7-2-2w` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-2w.toml))
- **Type**: algorithm
- **Aliases**: Algorithm W, Walker's method

## Where it is treated

| How | Section |
|---|---|
| defined | `pf5b:7.2.2:alg-W` (no unit record yet) |
| defines (unit record) | pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/works/pf5b/7.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → variant-of | [Algorithm 7.2.2B (Basic backtrack)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/algorithm-7-2-2b/) | (observed) | pf5b:7.2.2 p.5: 'a variant of Algorithm B' ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5b-ps-gz)) |
| → implements | [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/backtracking/) | (observed) | pf5b:7.2.2 p.5 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5b-ps-gz)) |
| → solves | [n queens problem](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/n-queens-problem/) | (observed) | pf5b:7.2.2 p.5 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5b-ps-gz)) |
| → attributed-to | `person:robert-j-walker` (no concept record yet) | (observed) | pf5b:7.2.2 p.5 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) | broader external class | (observed) | MSC2020 'Combinatorics in computer science'; code and label verified in [`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv) (msc2020); match strength is our judgement |
