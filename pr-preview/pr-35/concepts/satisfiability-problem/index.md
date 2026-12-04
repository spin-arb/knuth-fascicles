# Satisfiability (SAT)

> Decide whether a Boolean formula in conjunctive normal form has a satisfying assignment; the subject of Section 7.2.2.2.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/concepts/satisfiability-problem/

Concept `satisfiability-problem`, type problem.

# Satisfiability (SAT)

Decide whether a Boolean formula in conjunctive normal form has a satisfying assignment; the subject of Section 7.2.2.2.

- **Record**: `satisfiability-problem` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/satisfiability-problem.toml))
- **Type**: problem

## Where it is treated

| How | Section |
|---|---|
| defined | `v4b:7.2.2.2` (no unit record yet); same section number recorded in [pf6a §7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/works/pf6a/7.2.2.2/) |
| defined | `v4f6:7.2.2.2` (no unit record yet); same section number recorded in [pf6a §7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/works/pf6a/7.2.2.2/) |
| occurs | pf8a [§7.2.2.4 Hamiltonian paths and cycles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/works/pf8a/7.2.2.4/) |
| occurs | pf9b [§7.2.2.8 A potpourri of puzzles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/works/pf9b/7.2.2.8/) |
| uses (unit record) | pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/works/pf5b/7.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| ← solved by | [Algorithm 7.2.2.2A (very basic SAT solver)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/concepts/algorithm-7-2-2-2a/) | (observed) | programs.html entry SAT0 ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/sources/#src-programs-html)) |
| ← solved by | [Algorithm 7.2.2.2B (teeny tiny SAT solver)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/concepts/algorithm-7-2-2-2b/) | (observed) | programs.html entry SAT0W ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/sources/#src-programs-html)) |
| ← solved by | [Algorithm 7.2.2.2C (conflict-driven clause learning SAT solver)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/concepts/algorithm-7-2-2-2c/) | (observed) | programs.html entry SAT13 ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/sources/#src-programs-html)) |
| ← solved by | [Algorithm 7.2.2.2D (Davis-Putnam SAT solver)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/concepts/algorithm-7-2-2-2d/) | (observed) | programs.html entry SAT10 ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/sources/#src-programs-html)) |
| ← solved by | [Algorithm 7.2.2.2L (lookahead 3SAT solver)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/concepts/algorithm-7-2-2-2l/) | (observed) | programs.html entry SAT11 ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/sources/#src-programs-html)) |
| ← solved by | [Algorithm 7.2.2.2S (survey propagation SAT solver)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/concepts/algorithm-7-2-2-2s/) | (observed) | programs.html entry SAT9 ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/sources/#src-programs-html)) |
| ← solved by | [Algorithm 7.2.2.2W (WalkSAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/concepts/algorithm-7-2-2-2w/) | (observed) | programs.html entry SAT8 ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/sources/#src-programs-html)) |
| ← reduced from | [Commafree codes](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/concepts/commafree-code/) | (observed) | pf5b:7.2.2 exercise 46, answer p.43: the one-word-per-class question is encoded in CNF and given to Algorithm 7.2.2.2C ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/sources/#src-fasc5b-ps-gz)) |
| ← reduced from | [Enigma machine](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/concepts/enigma-machine/) | (provisional) | pf9b p.9 margin index hints: SAT solver |
| ← reduced from | [Exact cover problem (XC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/concepts/exact-cover-problem/) | (provisional) | pf9b p.9 margin index hints: exact cover problem; XC problem; SAT solver |
| ← reduced from | [Hamiltonian path and cycle problems](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/concepts/hamiltonian-cycle-problem/) | (observed) | pf8a:7.2.2.4 p.37 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/sources/#src-fasc8a-ps-gz)) subsection 'SAT encodings' |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/classifications/msc2020/) | [`68R07`](https://zbmath.org/classification/?q=cc%3A68R07) | broader external class | (provisional) | classification judgement; verify against a pinned MSC2020 file |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/classifications/wikipedia/) | [`en:Boolean_satisfiability_problem`](https://en.wikipedia.org/wiki/Boolean_satisfiability_problem) | exact match | (provisional) | title judgement; verify the article exists and matches |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
