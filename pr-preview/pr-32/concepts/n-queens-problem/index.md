# n queens problem

> Place n queens on an n x n board with no two in the same row, column or diagonal; count or list the placements. Section 7.2.2's running example for backtracking, data structures, Walker's bitwise method and Monte Carlo tree-size estimation.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/n-queens-problem/

Concept `n-queens-problem`, type problem.

# n queens problem

Place n queens on an n x n board with no two in the same row, column or diagonal; count or list the placements. Section 7.2.2's running example for backtracking, data structures, Walker's bitwise method and Monte Carlo tree-size estimation.

- **Record**: `n-queens-problem` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/n-queens-problem.toml))
- **Type**: problem
- **Aliases**: eight queens problem, 8 queens puzzle, Q(n)

## Where it is treated

| How | Section |
|---|---|
| defined | pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/works/pf5b/7.2.2/) |
| uses (unit record) | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/works/pf5c/7.2.2.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → exemplifies | [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/backtracking/) | (observed) | pf5b:7.2.2 pp.3-6 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5b-ps-gz)) |
| → counts | `oeis:A000170` (no concept record yet) | (observed) | OEIS A000170 'Number of ways of placing n nonattacking queens on an n X n board', cites pre-fascicle 5B ([`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv)) |
| ← solved by | [Algorithm 7.2.2B (Basic backtrack)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/algorithm-7-2-2b/) | (observed) | pf5b:7.2.2 pp.3-5, Algorithm B* ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5b-ps-gz)) |
| ← solved by | [Algorithm 7.2.2W (Walker's backtrack)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/algorithm-7-2-2w/) | (observed) | pf5b:7.2.2 p.5 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5b-ps-gz)) |
| ← approached by | [Monte Carlo estimation of backtrack cost](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/backtrack-cost-estimation/) | (observed) | pf5b:7.2.2 pp.18-20 and exercise 6 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5b-ps-gz)) |
| ← approached by | [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/backtracking/) | (observed) | pf5b:7.2.2 pp.3-6 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5b-ps-gz)) |
| ← approached by | [Primary and secondary items](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/primary-and-secondary-items/) | (observed) | pf5c:7.2.2.1 pp.6-8 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5c-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/oeis/) | [`A000170`](https://oeis.org/A000170) | exact match | (observed) | terms 0-16 agree with pf5b p.5; entry pinned in [`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv) (oeis) |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/oeis/) | [`A319283`](https://oeis.org/A319283) | related | (observed) | number of nodes of the n-queens backtrack tree; a(4)=17, a(8)=2057, a(16)=1141190303 agree with pf5b pp.3-4; pinned in authorities.tsv (oeis) |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/oeis/) | [`A319284`](https://oeis.org/A319284) | related | (observed) | profiles of the n-queens backtrack tree (triangle); cites pre-fascicle 5B; pinned in authorities.tsv (oeis) |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/oeis/) | [`A319235`](https://oeis.org/A319235) | related | (observed) | profile of the 8-queens backtrack tree, 1,8,42,140,344,568,550,312,92, agrees with pf5b p.3; pinned in authorities.tsv (oeis) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/msc2020/) | [`00A08`](https://zbmath.org/classification/?q=cc%3A00A08) | broader external class | (observed) | MSC2020 'Recreational mathematics'; code and label verified in [`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv) (msc2020); match strength is our judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/msc2020/) | [`05A15`](https://zbmath.org/classification/?q=cc%3A05A15) | related | (observed) | MSC2020 'Exact enumeration problems, generating functions'; code and label verified in authorities.tsv (msc2020); match strength is our judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/wikipedia/) | [`en:Eight_queens_puzzle`](https://en.wikipedia.org/wiki/Eight_queens_puzzle) | close match | (provisional) | title judgement; verify the article exists and matches |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
