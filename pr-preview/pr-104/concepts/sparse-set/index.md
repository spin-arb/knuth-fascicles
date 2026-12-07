# Sparse-set data structures

> Paired permutation and inverse arrays that support constant-time deletion and exact undoing during backtracking.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-104/concepts/sparse-set/

Concept `sparse-set`, type data-structure.

# Sparse-set data structures

Paired permutation and inverse arrays that support constant-time deletion and exact undoing during backtracking.

- **Record**: `sparse-set` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/sparse-set.toml))
- **Type**: data-structure

## Where it is treated

| How | Section |
|---|---|
| occurs | pf8a [§7.2.2.4 Hamiltonian paths and cycles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-104/works/pf8a/7.2.2.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Hamiltonian path and cycle problems](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-104/concepts/hamiltonian-cycle-problem/) | (observed) | programs.html entry SSHAM ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-104/sources/#src-programs-html)) |
| → applied-to | [Exact cover problem (XC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-104/concepts/exact-cover-problem/) | (observed) | programs.html entry SSXCC0 ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-104/sources/#src-programs-html)) |
| ← implemented by | [Algorithm 7.2.2.4B (All directed or bidirected Hamiltonian cycles)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-104/concepts/algorithm-7-2-2-4b/) | (observed) | programs.html entry SSBIDIHAM ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-104/sources/#src-programs-html)); programs.html entry SSDIHAM ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-104/sources/#src-programs-html)) |
| ← implemented by | [Algorithm 7.2.2.4H (All Hamiltonian cycles)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-104/concepts/algorithm-7-2-2-4h/) | (observed) | programs.html entry SSHAM ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-104/sources/#src-programs-html)); pf8a:7.2.2.4 p.iv ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-104/sources/#src-fasc8a-ps-gz)) preface pairs H with SSHAM |
| ← implemented by | [Algorithm 7.2.2C (Four-letter commafree codes)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-104/concepts/algorithm-7-2-2c/) | (provisional) | pf5b:7.2.2 pp.12-13, 18: sequential lists with inverse lists and permutation-preserving deletion, the structure the sparse-set record names (our identification; Knuth's term here is 'sequential allocation redux') ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-104/sources/#src-fasc5b-ps-gz)) |
| ← implemented by | [Dancing cells](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-104/concepts/dancing-cells/) | (observed) | programs.html entry SSXCC0 ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-104/sources/#src-programs-html)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f5.textxt:23`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-104/errata/#err4f5-textxt-23) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-104/works/v4f5/) | p. 39, new copy for two lines after {\eq(23)} | bibliography | After equation (23): adds that the data-structuring technique is called a sparse-set representation, citing Briggs and Torczon (1993). | (provisional) |
| [`err4f6.textxt:126`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-104/errata/#err4f6-textxt-126) | [v4f6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-104/works/v4f6/) | p. 211, line 7 of answer 137 | algorithm | Adds the missing assignment p' <- t after LINK(t) <- p'' on line 7 of answer 137. | (observed) |
| [`err4f6.textxt:127`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-104/errata/#err4f6-textxt-127) | [v4f6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-104/works/v4f6/) | p. 211, last line of answer 137 | cross-ref | Appends to answer 137 that these swapping techniques are sparse-set representations, citing 7.2.2-(16) through (23). | (observed) |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-104/classifications/msc2020/) | [`68P05`](https://zbmath.org/classification/?q=cc%3A68P05) Data structures | broader external class | (provisional) | classification judgement; verify against a pinned MSC2020 file |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
