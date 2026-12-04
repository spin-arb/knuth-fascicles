# Exact cover problem (XC)

> Choose options so that every primary item is covered exactly once; with colours and multiplicities in Knuth's extensions.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-18/concepts/exact-cover-problem/

Concept `exact-cover-problem`, type problem.

# Exact cover problem (XC)

Choose options so that every primary item is covered exactly once; with colours and multiplicities in Knuth's extensions.

- **Record**: `exact-cover-problem` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/exact-cover-problem.toml))
- **Type**: problem
- **Aliases**: XC

## Where it is treated

| How | Section |
|---|---|
| defined | `v4b:7.2.2.1` (no unit record yet); same section number recorded in [pf5c §7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-18/works/pf5c/7.2.2.1/) |
| occurs | pf9b [§7.2.2.8 A potpourri of puzzles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-18/works/pf9b/7.2.2.8/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → reduces-to | [Satisfiability (SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-18/concepts/satisfiability-problem/) | (provisional) | pf9b p.9 margin index hints: exact cover problem; XC problem; SAT solver |
| ← solved by | [Algorithm 7.2.2.1C$ (min-cost covers)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-18/concepts/algorithm-7-2-2-1c-dollar/) | (observed) | programs.html entry DLX5 ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-18/sources/#src-programs-html)) |
| ← solved by | [Algorithm 7.2.2.1C (color-controlled covers)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-18/concepts/algorithm-7-2-2-1c/) | (observed) | programs.html entry DLX2 ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-18/sources/#src-programs-html)) |
| ← solved by | [Algorithm 7.2.2.1M (general column sums)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-18/concepts/algorithm-7-2-2-1m/) | (observed) | programs.html entry DLX3 ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-18/sources/#src-programs-html)) |
| ← solved by | [Algorithm 7.2.2.1X (exact cover via dancing links)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-18/concepts/algorithm-7-2-2-1x/) | (observed) | programs.html entry DLX1 ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-18/sources/#src-programs-html)) |
| ← solved by | [Algorithm 7.2.2.1Z (dancing with ZDDs)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-18/concepts/algorithm-7-2-2-1z/) | (observed) | programs.html entry DLX6 ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-18/sources/#src-programs-html)) |
| ← approached by | [Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-18/concepts/dancing-links/) | (observed) | programs.html entry DLX1 ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-18/sources/#src-programs-html)) |
| ← reduced from | [Enigma machine](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-18/concepts/enigma-machine/) | (provisional) | pf9b p.9 margin index hints: exact cover problem; XC problem; SAT solver |
| ← approached by | [Sparse-set data structures](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-18/concepts/sparse-set/) | (observed) | programs.html entry SSXCC0 ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-18/sources/#src-programs-html)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-18/classifications/msc2020/) | [`05B40`](https://zbmath.org/classification/?q=cc%3A05B40) | broader external class | (provisional) | classification judgement; verify against a pinned MSC2020 file |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-18/classifications/wikipedia/) | [`en:Exact_cover`](https://en.wikipedia.org/wiki/Exact_cover) | exact match | (provisional) | title judgement; verify the article exists and matches |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
