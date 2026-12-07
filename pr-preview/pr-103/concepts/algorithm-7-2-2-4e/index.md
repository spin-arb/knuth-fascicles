# Algorithm 7.2.2.4E (Enumerate Hamiltonian cycles)

> Counts Hamiltonian cycles by dynamic programming over frontier states ('m-classes') stored in a trie, rather than visiting each cycle.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/concepts/algorithm-7-2-2-4e/

Concept `algorithm-7-2-2-4e`, type algorithm.

# Algorithm 7.2.2.4E (Enumerate Hamiltonian cycles)

Counts Hamiltonian cycles by dynamic programming over frontier states ('m-classes') stored in a trie, rather than visiting each cycle.

- **Record**: `algorithm-7-2-2-4e` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-2-4e.toml))
- **Type**: algorithm

## Where it is treated

| How | Section |
|---|---|
| defined | `pf8a:7.2.2.4:alg-E` (no unit record yet) |
| defines (unit record) | pf8a [§7.2.2.4 Hamiltonian paths and cycles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/works/pf8a/7.2.2.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Hamiltonian path and cycle problems](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/concepts/hamiltonian-cycle-problem/) | (observed) | pf8a:7.2.2.4 p.26 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/sources/#src-fasc8a-ps-gz)) |
| → implements | [Transfer-matrix method](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/concepts/transfer-matrix-method/) | (observed) | pf8a:7.2.2.4 p.45 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/sources/#src-fasc8a-ps-gz)) History: the approach 'often called the transfer-matrix' method |
| → applied-to | [Knight's tour](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/concepts/knights-tour/) | (observed) | pf8a:7.2.2.4:ex-210 p.61 (generating functions of closed m x n knight's tours via Algorithm E) |
| ← has variant | [Algorithm 7.2.2.4E+ (Hamiltonian paths)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/concepts/algorithm-7-2-2-4e-plus/) | (observed) | programs.html entry DYNAHAMP ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/sources/#src-programs-html)); pf8a:7.2.2.4 p.iv ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/sources/#src-fasc8a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/classifications/msc2020/) | [`05A15`](https://zbmath.org/classification/?q=cc%3A05A15) Exact enumeration problems, generating functions | related | (provisional) | classification judgement; verify against a pinned MSC2020 file |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
