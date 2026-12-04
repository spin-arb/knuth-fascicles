# Algorithm 7.2.2C (Four-letter commafree codes)

> A backtrack that finds every commafree code of g four-letter words over an m-letter alphabet containing 0001 or 0010, branching on cyclic classes in dynamic order, colouring every word green (chosen), red (excluded) or blue (undecided), maintaining seven sequential prefix/suffix/class lists per word

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/algorithm-7-2-2c/

Concept `algorithm-7-2-2c`, type algorithm.

# Algorithm 7.2.2C (Four-letter commafree codes)

A backtrack that finds every commafree code of g four-letter words over an m-letter alphabet containing 0001 or 0010, branching on cyclic classes in dynamic order, colouring every word green (chosen), red (excluded) or blue (undecided), maintaining seven sequential prefix/suffix/class lists per word with inverse lists, a 'poison list' lookahead, and all state changes recorded on an UNDO stack with stamping.

- **Record**: `algorithm-7-2-2c` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-2c.toml))
- **Type**: algorithm
- **Aliases**: Algorithm C (Section 7.2.2)

## Where it is treated

| How | Section |
|---|---|
| defined | `pf5b:7.2.2:alg-C` (no unit record yet) |
| defines (unit record) | pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/works/pf5b/7.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Commafree codes](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/commafree-code/) | (observed) | pf5b:7.2.2 p.17 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5b-ps-gz)) |
| → implements | [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/backtracking/) | (observed) | pf5b:7.2.2 pp.16-18 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5b-ps-gz)) |
| → implements | [Reversible memory: UNDO stack with stamping](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/reversible-memory-stack/) | (observed) | pf5b:7.2.2 p.18 steps C3, C5 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5b-ps-gz)) |
| → implements | [Dynamic ordering of choices (minimum remaining values)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/dynamic-variable-ordering/) | (observed) | pf5b:7.2.2 p.18 step C2 and exercise 44 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5b-ps-gz)) |
| → implements | [Sparse-set data structures](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/sparse-set/) | (provisional) | pf5b:7.2.2 pp.12-13, 18: sequential lists with inverse lists and permutation-preserving deletion, the structure the sparse-set record names (our identification; Knuth's term here is 'sequential allocation redux') ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/msc2020/) | [`94A45`](https://zbmath.org/classification/?q=cc%3A94A45) | related | (observed) | MSC2020 'Prefix, length-variable, comma-free codes'; code and label verified in [`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv) (msc2020); match strength is our judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) | broader external class | (observed) | MSC2020 'Combinatorics in computer science'; code and label verified in [`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv) (msc2020); match strength is our judgement |
