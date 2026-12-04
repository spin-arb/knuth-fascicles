# Algorithm 7.2.2.4C (CEGAR cuts)

> Finds Hamiltonian cycles with a SAT solver: solve a relaxation, find the short cycles in the answer, add clauses that cut them, repeat.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-17/concepts/algorithm-7-2-2-4c/

Concept `algorithm-7-2-2-4c`, type algorithm.

# Algorithm 7.2.2.4C (CEGAR cuts)

Finds Hamiltonian cycles with a SAT solver: solve a relaxation, find the short cycles in the answer, add clauses that cut them, repeat.

- **Record**: `algorithm-7-2-2-4c` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-2-4c.toml))
- **Type**: algorithm

## Where it is treated

| How | Section |
|---|---|
| defined | `pf8a:7.2.2.4:alg-C` (no unit record yet) |
| defines (unit record) | pf8a [§7.2.2.4 Hamiltonian paths and cycles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-17/works/pf8a/7.2.2.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → implements | [Counterexample-guided abstraction refinement (CEGAR)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-17/concepts/cegar/) | (observed) | pf8a:7.2.2.4 p.40 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-17/sources/#src-fasc8a-ps-gz)) algorithm title |
| → implements | [Algorithm 7.2.2.2C (conflict-driven clause learning SAT solver)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-17/concepts/algorithm-7-2-2-2c/) | (observed) | pf8a:7.2.2.4 p.47 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-17/sources/#src-fasc8a-ps-gz)) implemented as an extension of Algorithm 7.2.2.2C |
| → solves | [Hamiltonian path and cycle problems](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-17/concepts/hamiltonian-cycle-problem/) | (observed) | pf8a:7.2.2.4 p.40 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-17/sources/#src-fasc8a-ps-gz)) |
| → implements | [Cycle cover](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-17/concepts/cycle-cover/) | (provisional) | pf8a:7.2.2.4 p.38 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-17/sources/#src-fasc8a-ps-gz)) Fig. 127 shows cycle covers in the SAT-encodings subsection |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

No external classifications recorded yet.
