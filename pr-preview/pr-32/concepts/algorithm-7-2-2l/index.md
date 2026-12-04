# Algorithm 7.2.2L (Langford pairs)

> A backtrack that visits all Langford pairings of order n in lexicographic order, keeping the still-unused values in a singly linked list p0 p1 ... pn and removing a value k by pj <- pk; on retreat the single assignment pj <- k restores it, because pk was untouched meanwhile. Knuth calls this the ger

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/algorithm-7-2-2l/

Concept `algorithm-7-2-2l`, type algorithm.

# Algorithm 7.2.2L (Langford pairs)

A backtrack that visits all Langford pairings of order n in lexicographic order, keeping the still-unused values in a singly linked list p0 p1 ... pn and removing a value k by pj <- pk; on retreat the single assignment pj <- k restores it, because pk was untouched meanwhile. Knuth calls this the germ of dancing links.

- **Record**: `algorithm-7-2-2l` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-2l.toml))
- **Type**: algorithm
- **Aliases**: Algorithm L

## Where it is treated

| How | Section |
|---|---|
| defined | `pf5b:7.2.2:alg-L` (no unit record yet) |
| defines (unit record) | pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/works/pf5b/7.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Langford pairs](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/langford-pairs/) | (observed) | pf5b:7.2.2 p.7 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5b-ps-gz)) |
| → implements | [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/backtracking/) | (observed) | pf5b:7.2.2 pp.6-7 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5b-ps-gz)) |
| → implements | [Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/dancing-links/) | (observed) | pf5b:7.2.2 p.7: the undo pj <- k is 'the germ of an idea called dancing links' ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5b-ps-gz)) |
| → variant-of | [Algorithm 7.2.1.2X (Lexicographic permutations with restricted prefixes)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/algorithm-7-2-1-2x/) | (observed) | pf5b:7.2.2 p.6: 'a Langford-inspired adaptation of Algorithm 7.2.1.2X' ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/msc2020/) | [`05A05`](https://zbmath.org/classification/?q=cc%3A05A05) | related | (observed) | MSC2020 'Permutations, words, matrices'; code and label verified in [`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv) (msc2020); match strength is our judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) | broader external class | (observed) | MSC2020 'Combinatorics in computer science'; code and label verified in [`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv) (msc2020); match strength is our judgement |
