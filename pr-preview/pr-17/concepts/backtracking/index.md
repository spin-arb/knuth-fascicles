# Backtrack programming

> Depth-first search of partial solutions with undoing; Section 7.2.2 and the framework of 7.2.2.1-7.2.2.9.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-17/concepts/backtracking/

Concept `backtracking`, type technique.

# Backtrack programming

Depth-first search of partial solutions with undoing; Section 7.2.2 and the framework of 7.2.2.1-7.2.2.9.

- **Record**: `backtracking` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/backtracking.toml))
- **Type**: technique

## Where it is treated

| How | Section |
|---|---|
| defined | `v4b:7.2.2` (no unit record yet); same section number recorded in [pf5b §7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-17/works/pf5b/7.2.2/) |
| defined | `v4f5:7.2.2` (no unit record yet); same section number recorded in [pf5b §7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-17/works/pf5b/7.2.2/) |
| occurs | pf8a [§7.2.2.4 Hamiltonian paths and cycles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-17/works/pf8a/7.2.2.4/) |
| occurs | pf9b [§7.2.2.8 A potpourri of puzzles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-17/works/pf9b/7.2.2.8/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| ← implemented by | [Algorithm 7.2.2.4H (All Hamiltonian cycles)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-17/concepts/algorithm-7-2-2-4h/) | (observed) | pf8a:7.2.2.4 p.11 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-17/sources/#src-fasc8a-ps-gz)) subsection 'Searching exhaustively' |
| ← implemented by | [Algorithm 7.2.2.4W (Warnsdorf's rule)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-17/concepts/algorithm-7-2-2-4w/) | (observed) | programs.html entry BACK-WARNSDORF ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-17/sources/#src-programs-html)) and pf8a:7.2.2.4 p.iv ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-17/sources/#src-fasc8a-ps-gz)) preface pairs W with BACK-WARNSDORF |
| ← implemented by | [Algorithm 7.2.2.8P (Perfect digital invariants)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-17/concepts/algorithm-7-2-2-8p/) | (provisional) | pf9b p.12 margin index hints: backtrack algorithm |
| ← implemented by | [Algorithm 7.2.2B](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-17/concepts/algorithm-7-2-2b/) | (observed) | pf8a:7.2.2.4 p.37 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-17/sources/#src-fasc8a-ps-gz)) cites Algorithm 7.2.2B |
| ← exemplified by | [Discrete dissections](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-17/concepts/discrete-dissection/) | (observed) | programs.html entry BACK-DISSECT ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-17/sources/#src-programs-html)) |
| ← exemplified by | [Skeleton multiplication puzzles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-17/concepts/skeleton-multiplication-puzzle/) | (observed) | programs.html entry BACK-SKELETON ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-17/sources/#src-programs-html)); pf9b:7.2.2.8 p.14 ([fasc9b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-17/sources/#src-fasc9b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-17/classifications/msc2020/) | [`68T20`](https://zbmath.org/classification/?q=cc%3A68T20) | broader external class | (provisional) | classification judgement; verify against a pinned MSC2020 file |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-17/classifications/wikipedia/) | [`en:Backtracking`](https://en.wikipedia.org/wiki/Backtracking) | exact match | (provisional) | title judgement; verify the article exists and matches |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
