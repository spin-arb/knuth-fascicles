# n queens problem

> Place n queens on an n x n board with no two in the same row, column or diagonal; count or list the placements. Section 7.2.2's running example for backtracking, data structures, Walker's bitwise method and Monte Carlo tree-size estimation.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/concepts/n-queens-problem/

Concept `n-queens-problem`, type problem.

# n queens problem

Place n queens on an n x n board with no two in the same row, column or diagonal; count or list the placements. Section 7.2.2's running example for backtracking, data structures, Walker's bitwise method and Monte Carlo tree-size estimation.

- **Record**: `n-queens-problem` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/n-queens-problem.toml))
- **Type**: problem
- **Aliases**: eight queens problem, 8 queens puzzle, Q(n)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **formula** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/works/pf5b/7.2.2/), p. 3 (draft pagination); observed): Encoding: one queen per row, xk = column of the queen in row k, Dk = {1..n}; Pn(x1..xn) holds iff xj != xk and |xk - xj| != k - j for all 1 \<= j \< k \<= n. Pl is the same restricted to k \<= l, so testing Pl given Pl-1 needs only k = l. Equivalently the numbers xk, xk + k and xk - k are each distinct.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/sources/#src-fasc5b-ps-gz) pp.3-4

### Cost and measurements

- **cost** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/works/pf5b/7.2.2/), p. 4 (draft pagination); observed): n = 16 enumeration: about 98 mems per node with naive comparisons, 30 with Boolean arrays (Algorithm B\*), 8 with Walker's bit vectors (Algorithm W, 9.1 gigamems).
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/sources/#src-fasc5b-ps-gz) pp.4-5
- **data** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/works/pf5b/7.2.2/), p. 5 (draft pagination); observed): Q(n) for n = 0..16: 1, 1, 0, 0, 2, 10, 4, 40, 92, 352, 724, 2680, 14200, 73712, 365596, 2279184, 14772512. Q(27) = 234,907,967,154,122,528 (Preusser and Engelhardt, 2016).
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/sources/#src-fasc5b-ps-gz) pp.5-6; agrees with OEIS A000170 terms 0-16 ([`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv))
- **data** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/works/pf5b/7.2.2/), p. 3 (draft pagination); observed): Backtrack tree (Algorithm 7.2.2B order): n = 4 has 17 nodes, profile (1,4,6,4,2), solutions 2413 and 3142; n = 8 has 2057 nodes, profile (1,8,42,140,344,568,550,312,92), i.e. about 0.01% of the 8^8 = 16,777,216 sequences; n = 16 has 1,141,190,303 nodes with profile peaking near level 12.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/sources/#src-fasc5b-ps-gz) pp.3-4; agree with OEIS A319283 a(4), a(8), a(16) and A319235 ([`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv))

### History

- **history** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/works/pf5b/7.2.2/), p. 6 (draft pagination); observed): Proposed by Max Bezzel (1848) and Franz Nauck (1850). Gauss (27 Sep 1850, to Schumacher) described finding all solutions by backtracking and listed the 12 lexicographically first representatives under rotation and reflection: 15863724, 16837425, 24683175, 25713864, 25741863, 26174835, 26831475, 27368514, 27581463, 35281746, 35841726, 36258174. Q(n) for n \<= 11 computed by hand in the 19th century (Sprague computed Q(11), 1899); Onnen Q(12) = 14,200 by hand (1910); Walker Q(13) (SWAC, 1960); Kennedy Q(14) (IBM 1620, 120 hours, 1963); Bunch Q(15) (1974); Bitner Q(16); Preusser and Engelhardt Q(27) on FPGA clusters over 383 days, 2,024,110,796 subproblems (2016).
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/sources/#src-fasc5b-ps-gz) pp.5-6, 25

## Where it is treated

| How | Section |
|---|---|
| defined | pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/works/pf5b/7.2.2/) |
| uses (unit record) | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/works/pf5c/7.2.2.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → exemplifies | [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/concepts/backtracking/) | (observed) | pf5b:7.2.2 pp.3-6 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/sources/#src-fasc5b-ps-gz)) |
| → counts | `oeis:A000170` (no concept record yet) | (observed) | OEIS A000170 'Number of ways of placing n nonattacking queens on an n X n board', cites pre-fascicle 5B ([`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv)) |
| ← solved by | [Algorithm 7.2.2B (Basic backtrack)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/concepts/algorithm-7-2-2b/) | (observed) | pf5b:7.2.2 pp.3-5, Algorithm B* ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/sources/#src-fasc5b-ps-gz)) |
| ← solved by | [Algorithm 7.2.2W (Walker's backtrack)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/concepts/algorithm-7-2-2w/) | (observed) | pf5b:7.2.2 p.5 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/sources/#src-fasc5b-ps-gz)) |
| ← approached by | [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/concepts/backtracking/) | (observed) | pf5b:7.2.2 pp.3-6 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/sources/#src-fasc5b-ps-gz)) |
| ← approached by | [Primary and secondary items](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/concepts/primary-and-secondary-items/) | (observed) | pf5c:7.2.2.1 pp.6-8 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/sources/#src-fasc5c-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/classifications/oeis/) | [`A000170`](https://oeis.org/A000170) | exact match | (observed) | terms 0-16 agree with pf5b p.5; entry pinned in [`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv) (oeis) |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/classifications/oeis/) | [`A319283`](https://oeis.org/A319283) | related | (observed) | number of nodes of the n-queens backtrack tree; a(4)=17, a(8)=2057, a(16)=1141190303 agree with pf5b pp.3-4; pinned in authorities.tsv (oeis) |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/classifications/oeis/) | [`A319284`](https://oeis.org/A319284) | related | (observed) | profiles of the n-queens backtrack tree (triangle); cites pre-fascicle 5B; pinned in authorities.tsv (oeis) |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/classifications/oeis/) | [`A319235`](https://oeis.org/A319235) | related | (observed) | profile of the 8-queens backtrack tree, 1,8,42,140,344,568,550,312,92, agrees with pf5b p.3; pinned in authorities.tsv (oeis) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/classifications/msc2020/) | [`00A08`](https://zbmath.org/classification/?q=cc%3A00A08) | broader external class | (observed) | MSC2020 'Recreational mathematics'; code and label verified in [`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv) (msc2020); match strength is our judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/classifications/msc2020/) | [`05A15`](https://zbmath.org/classification/?q=cc%3A05A15) | related | (observed) | MSC2020 'Exact enumeration problems, generating functions'; code and label verified in authorities.tsv (msc2020); match strength is our judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/classifications/wikipedia/) | [`en:Eight_queens_puzzle`](https://en.wikipedia.org/wiki/Eight_queens_puzzle) | close match | (provisional) | title judgement; verify the article exists and matches |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
