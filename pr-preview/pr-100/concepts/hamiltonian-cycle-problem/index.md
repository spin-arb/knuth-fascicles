# Hamiltonian path and cycle problems

> Find, list or count paths or cycles that visit every vertex of a graph exactly once; the subject of Section 7.2.2.4.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/concepts/hamiltonian-cycle-problem/

Concept `hamiltonian-cycle-problem`, type problem.

# Hamiltonian path and cycle problems

Find, list or count paths or cycles that visit every vertex of a graph exactly once; the subject of Section 7.2.2.4.

- **Record**: `hamiltonian-cycle-problem` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/hamiltonian-cycle-problem.toml))
- **Type**: problem
- **Aliases**: Hamiltonian circuit, spanning cycle, HC, HP

## Where it is treated

| How | Section |
|---|---|
| defined | pf8a [§7.2.2.4 Hamiltonian paths and cycles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/works/pf8a/7.2.2.4/) |
| uses (unit record) | pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/works/pf4a/7.2.1.6/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → reduces-to | [Satisfiability (SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/concepts/satisfiability-problem/) | (observed) | pf8a:7.2.2.4 p.37 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/sources/#src-fasc8a-ps-gz)) subsection 'SAT encodings' |
| ← solved by | [Algorithm 7.2.2.4B (All directed or bidirected Hamiltonian cycles)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/concepts/algorithm-7-2-2-4b/) | (observed) | pf8a:7.2.2.4 p.34 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/sources/#src-fasc8a-ps-gz)) |
| ← solved by | [Algorithm 7.2.2.4C (CEGAR cuts)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/concepts/algorithm-7-2-2-4c/) | (observed) | pf8a:7.2.2.4 p.40 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/sources/#src-fasc8a-ps-gz)) |
| ← solved by | [Algorithm 7.2.2.4E (Enumerate Hamiltonian cycles)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/concepts/algorithm-7-2-2-4e/) | (observed) | pf8a:7.2.2.4 p.26 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/sources/#src-fasc8a-ps-gz)) |
| ← solved by | [Algorithm 7.2.2.4F (Long paths by flipping)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/concepts/algorithm-7-2-2-4f/) | (provisional) | pf8a:7.2.2.4 p.10 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/sources/#src-fasc8a-ps-gz)) |
| ← solved by | [Algorithm 7.2.2.4H (All Hamiltonian cycles)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/concepts/algorithm-7-2-2-4h/) | (observed) | pf8a:7.2.2.4 p.14 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/sources/#src-fasc8a-ps-gz)) |
| ← solved by | [Algorithm 7.2.2.4W (Warnsdorf's rule)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/concepts/algorithm-7-2-2-4w/) | (provisional) | pf8a:7.2.2.4 p.7 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/sources/#src-fasc8a-ps-gz)) heuristic: may fail to find a path |
| ← approached by | [Counterexample-guided abstraction refinement (CEGAR)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/concepts/cegar/) | (observed) | pf8a:7.2.2.4 p.40 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/sources/#src-fasc8a-ps-gz)) |
| ← approached by | [Color coding](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/concepts/color-coding/) | (provisional) | pf8a:7.2.2.4 p.42 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/sources/#src-fasc8a-ps-gz)) placement as a subsection of 7.2.2.4 only; body is a placeholder |
| ← generalised by | [Cycle cover](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/concepts/cycle-cover/) | (provisional) | pf8a:7.2.2.4 p.38 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/sources/#src-fasc8a-ps-gz)) Fig. 127 |
| ← exemplified by | [Knight's tour](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/concepts/knights-tour/) | (observed) | pf8a:7.2.2.4 p.2 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/sources/#src-fasc8a-ps-gz)) subsection 'Hamiltonian paths in antiquity' |
| ← exemplified by | [Knight's tour](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/concepts/knights-tour/) | (observed) | pf8a:7.2.2.4 p.18 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/sources/#src-fasc8a-ps-gz)) subsection 'A census of knight's tours' |
| ← exemplified by | [SB(m, n), shift and save or bump](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/concepts/shift-and-save-or-bump-digraph/) | (observed) | pf8a:7.2.2.4:ex-223 to ex-225 pp.62-63 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/sources/#src-fasc8a-ps-gz)) |
| ← approached by | [SIMPATH (ZDDs of simple paths)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/concepts/simpath/) | (observed) | programs.html entry SIMPATH ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/sources/#src-programs-html)) change files for Hamiltonian paths |
| ← approached by | [Sparse-set data structures](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/concepts/sparse-set/) | (observed) | programs.html entry SSHAM ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/sources/#src-programs-html)) |
| ← generalised by | [Theorem 7.2.1.6S (Sekanina: the cube of a connected graph is Hamiltonian)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/concepts/theorem-7-2-1-6s/) | (observed) | pf4a p.30: Hamiltonicity of G^3 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/sources/#src-fasc4a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all4a-pre.ps.gz:26`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/errata/#all4a-pre-ps-gz-26) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/works/v4a/) | p. 15, lines -19 and -18 | notation | The terms spanning path and spanning cycle are given their symbols P_n and C_n. | (observed) |
| [`all4a-pre.ps.gz:28`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/errata/#all4a-pre-ps-gz-28) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/works/v4a/) | p. 15, line -11 | wording | A phrase calling something the combinatorial problem of all is changed to call it a problem of graph theory. | (observed) |
| [`all4a-pre.ps.gz:29`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/errata/#all4a-pre-ps-gz-29) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/works/v4a/) | p. 15, line -10 | cross-ref | A forward reference to Section 7.3.3 is retargeted to Section 7.2.2.4 (Hamiltonian paths and cycles). | (observed) |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/classifications/msc2020/) | [`05C45`](https://zbmath.org/classification/?q=cc%3A05C45) Eulerian and Hamiltonian graphs | broader external class | (provisional) | classification judgement; verify against a pinned MSC2020 file |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/classifications/msc2020/) | [`05C85`](https://zbmath.org/classification/?q=cc%3A05C85) Graph algorithms (graph-theoretic aspects) | related | (provisional) | classification judgement; verify against a pinned MSC2020 file |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/classifications/wikipedia/) | [`en:Hamiltonian_path_problem`](https://en.wikipedia.org/wiki/Hamiltonian_path_problem) | close match | (provisional) | title judgement; verify the article exists and matches |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
