# Dynamic ordering of choices (minimum remaining values)

> Letting each node of a backtrack search decide which variable to branch on next (and in what order to try its values) from the current state, rather than fixing the order x1, x2, ..., xn; the classic rule branches on a variable with the fewest remaining legal values, making forced moves (one value l

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/concepts/dynamic-variable-ordering/

Concept `dynamic-variable-ordering`, type technique.

# Dynamic ordering of choices (minimum remaining values)

Letting each node of a backtrack search decide which variable to branch on next (and in what order to try its values) from the current state, rather than fixing the order x1, x2, ..., xn; the classic rule branches on a variable with the fewest remaining legal values, making forced moves (one value left) first.

- **Record**: `dynamic-variable-ordering` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/dynamic-variable-ordering.toml))
- **Type**: technique
- **Aliases**: dynamic ordering, search rearrangement, minimum remaining values, MRV, fewest remaining choices

## Where it is treated

| How | Section |
|---|---|
| defined | pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/works/pf5b/7.2.2/) |
| uses (unit record) | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/works/pf5c/7.2.2.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/concepts/backtracking/) | (observed) | pf5b:7.2.2 pp.10-11 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/sources/#src-fasc5b-ps-gz)) |
| → applied-to | [Commafree codes](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/concepts/commafree-code/) | (observed) | pf5b:7.2.2 pp.10-11 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/sources/#src-fasc5b-ps-gz)) |
| ← implemented by | [Algorithm 7.2.2C (Four-letter commafree codes)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/concepts/algorithm-7-2-2c/) | (observed) | pf5b:7.2.2 p.18 step C2 and exercise 44 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/sources/#src-fasc5b-ps-gz)) |
| ← specialised by | [MRV heuristic (minimum remaining values)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/concepts/mrv-heuristic/) | (provisional) | pf5c:7.2.2.1 exercise 9 (p.61) ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/sources/#src-fasc5c-ps-gz)) names MRV; pf5b:7.2.2 subsection 'Dynamic ordering of choices' p.10 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/sources/#src-fasc5b-ps-gz)); the link is our reading, target owned by fascicle-inventory--concepts-backtracking |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/classifications/msc2020/) | [`68T20`](https://zbmath.org/classification/?q=cc%3A68T20) | broader external class | (observed) | MSC2020 'Problem solving in the context of artificial intelligence (heuristics, search strategies, etc.)'; code and label verified in [`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv) (msc2020); match strength is our judgement |
