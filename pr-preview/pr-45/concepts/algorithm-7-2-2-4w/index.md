# Algorithm 7.2.2.4W (Warnsdorf's rule)

> A greedy heuristic that extends a path by moving to a neighbour of least remaining degree, optionally toward target vertices.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-45/concepts/algorithm-7-2-2-4w/

Concept `algorithm-7-2-2-4w`, type algorithm.

# Algorithm 7.2.2.4W (Warnsdorf's rule)

A greedy heuristic that extends a path by moving to a neighbour of least remaining degree, optionally toward target vertices.

- **Record**: `algorithm-7-2-2-4w` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-2-4w.toml))
- **Type**: algorithm

## Where it is treated

| How | Section |
|---|---|
| defined | `pf8a:7.2.2.4:alg-W` (no unit record yet) |
| defines (unit record) | pf8a [§7.2.2.4 Hamiltonian paths and cycles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-45/works/pf8a/7.2.2.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Knight's tour](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-45/concepts/knights-tour/) | (observed) | pf8a:7.2.2.4 p.6 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-45/sources/#src-fasc8a-ps-gz)) subsection 'A greedy heuristic' |
| → solves | [Hamiltonian path and cycle problems](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-45/concepts/hamiltonian-cycle-problem/) | (provisional) | pf8a:7.2.2.4 p.7 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-45/sources/#src-fasc8a-ps-gz)) heuristic: may fail to find a path |
| → implements | [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-45/concepts/backtracking/) | (observed) | programs.html entry BACK-WARNSDORF ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-45/sources/#src-programs-html)) and pf8a:7.2.2.4 p.iv ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-45/sources/#src-fasc8a-ps-gz)) preface pairs W with BACK-WARNSDORF |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

No external classifications recorded yet.
