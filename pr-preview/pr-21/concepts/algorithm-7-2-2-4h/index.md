# Algorithm 7.2.2.4H (All Hamiltonian cycles)

> Exhaustive search that visits every Hamiltonian cycle of a graph, maintaining forced edges with reversible sparse-set structures.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/concepts/algorithm-7-2-2-4h/

Concept `algorithm-7-2-2-4h`, type algorithm.

# Algorithm 7.2.2.4H (All Hamiltonian cycles)

Exhaustive search that visits every Hamiltonian cycle of a graph, maintaining forced edges with reversible sparse-set structures.

- **Record**: `algorithm-7-2-2-4h` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-2-4h.toml))
- **Type**: algorithm

## Where it is treated

| How | Section |
|---|---|
| defined | `pf8a:7.2.2.4:alg-H` (no unit record yet) |
| defines (unit record) | pf8a [§7.2.2.4 Hamiltonian paths and cycles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/works/pf8a/7.2.2.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Hamiltonian path and cycle problems](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/concepts/hamiltonian-cycle-problem/) | (observed) | pf8a:7.2.2.4 p.14 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/sources/#src-fasc8a-ps-gz)) |
| → implements | [Sparse-set data structures](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/concepts/sparse-set/) | (observed) | programs.html entry SSHAM ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/sources/#src-programs-html)); pf8a:7.2.2.4 p.iv ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/sources/#src-fasc8a-ps-gz)) preface pairs H with SSHAM |
| → implements | [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/concepts/backtracking/) | (observed) | pf8a:7.2.2.4 p.11 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/sources/#src-fasc8a-ps-gz)) subsection 'Searching exhaustively' |
| ← has variant | [Algorithm 7.2.2.4B (All directed or bidirected Hamiltonian cycles)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/concepts/algorithm-7-2-2-4b/) | (provisional) | pf8a:7.2.2.4 p.34 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/sources/#src-fasc8a-ps-gz)) step names B1-B16 parallel H1-H16 (our reading of the structure) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

No external classifications recorded yet.
