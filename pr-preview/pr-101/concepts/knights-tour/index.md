# Knight's tour

> A Hamiltonian path or cycle in the graph of knight moves on a board; 7.2.2.4 treats its history, heuristics and censuses.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/concepts/knights-tour/

Concept `knights-tour`, type puzzle.

# Knight's tour

A Hamiltonian path or cycle in the graph of knight moves on a board; 7.2.2.4 treats its history, heuristics and censuses.

- **Record**: `knights-tour` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/knights-tour.toml))
- **Type**: puzzle

## Where it is treated

| How | Section |
|---|---|
| defined | pf8a [§7.2.2.4 Hamiltonian paths and cycles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/works/pf8a/7.2.2.4/) |
| occurs | `pf8a:7.2.2.4:ex-160` (no unit record yet) |
| occurs | `pf8a:7.2.2.4:ex-161` (no unit record yet) |
| occurs | `pf8a:7.2.2.4:ex-210` (no unit record yet) |
| uses (unit record) | pf2b [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/works/pf2b/7.2.1.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → exemplifies | [Hamiltonian path and cycle problems](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/concepts/hamiltonian-cycle-problem/) | (observed) | pf8a:7.2.2.4 p.2 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/sources/#src-fasc8a-ps-gz)) subsection 'Hamiltonian paths in antiquity' |
| → exemplifies | [Hamiltonian path and cycle problems](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/concepts/hamiltonian-cycle-problem/) | (observed) | pf8a:7.2.2.4 p.18 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/sources/#src-fasc8a-ps-gz)) subsection 'A census of knight's tours' |
| ← approached by | [Algorithm 7.2.2.4E (Enumerate Hamiltonian cycles)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/concepts/algorithm-7-2-2-4e/) | (observed) | pf8a:7.2.2.4:ex-210 p.61 (generating functions of closed m x n knight's tours via Algorithm E) |
| ← approached by | [Algorithm 7.2.2.4W (Warnsdorf's rule)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/concepts/algorithm-7-2-2-4w/) | (observed) | pf8a:7.2.2.4 p.6 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/sources/#src-fasc8a-ps-gz)) subsection 'A greedy heuristic' |
| ← approached by | [Transfer-matrix method](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/concepts/transfer-matrix-method/) | (observed) | pf8a:7.2.2.4 p.45 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/sources/#src-fasc8a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all4a-pre.ps.gz:359`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/errata/#all4a-pre-ps-gz-359) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/works/v4a/) | p. 668, replacement for second paragraph of answer 232 | answer | The second paragraph of answer 232 is replaced: essentially only two king's tours reach length 8+56 sqrt 2, and Nikolai Beluhov proved the longest n x n king's tours for even n have length n + n(n-1) sqrt 2. | (provisional) |
| [`err4f2.textxt:144`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/errata/#err4f2-textxt-144) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/works/v4f2/) | p. 113, last line of answer 76 | math | Answer 76 (toroidal knight's tours): summation range k = 1..d-1 corrected to k = 0..d. | (observed) |
| [`err4f2.textxt:65`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/errata/#err4f2-textxt-65) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/works/v4f2/) | p. 72, line 3 of exercise 76 | notation | Exercise 76 (northeasterly knight's tour on a torus): the step relation is a congruence, not an equality. | (observed) |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/classifications/msc2020/) | [`00A08`](https://zbmath.org/classification/?q=cc%3A00A08) Recreational mathematics | broader external class | (provisional) | classification judgement; verify against a pinned MSC2020 file |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/classifications/wikipedia/) | [`en:Knight's_tour`](https://en.wikipedia.org/wiki/Knight's_tour) | exact match | (provisional) | title judgement; verify the article exists and matches |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
