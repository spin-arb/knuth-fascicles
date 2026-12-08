# Theorem S (almost every Boolean function costs more than 2^n/n)

> Counting permuted chains shows that the number c(n, r) of functions of cost <= r satisfies (r-1)! c(n, r) <= 2^(2r+1) (n+r-1)^(2r); with r = floor(2^n/n) almost all functions need more.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/concepts/theorem-7-1-2s/

Concept `theorem-7-1-2s`, type theorem.

# Theorem S (almost every Boolean function costs more than 2^n/n)

Counting permuted chains shows that the number c(n, r) of functions of cost <= r satisfies (r-1)! c(n, r) <= 2^(2r+1) (n+r-1)^(2r); with r = floor(2^n/n) almost all functions need more.

- **Record**: `theorem-7-1-2s` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/theorem-7-1-2s.toml))
- **Type**: theorem
- **Aliases**: Shannon counting bound, Riordan-Shannon bound

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf0c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf0c/) [§7.1.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf0c/7.1.2/), p. 13 (draft pagination); observed): If c(n, r) functions of n variables have complexity \<= r, then (r - 1)! c(n, r) \<= 2^(2r+1) (n + r - 1)^(2r) (eq. (32)); hence the cost of almost every f exceeds 2^n/n.
  Evidence: [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc0c-ps-gz) p.13
- **theorem** ([pf0c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf0c/) [§7.1.2, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf0c/7.1.2/exercises/), p. 33 (draft pagination); observed): Formulas (exercise 49): almost all f have L(f) \> 2^n/lg n - 2^(n+2)/(lg n)^2 (Riordan and Shannon 1942 for series-parallel networks; Krichevsky; Lupanov gave the matching upper bound).
  Evidence: [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc0c-ps-gz) p.33; answer 49 p.47
- **proof** ([pf0c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf0c/) [§7.1.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf0c/7.1.2/), p. 13 (draft pagination); observed): Pad to exactly r steps; for a chain whose intermediate steps are all used, the (r-1)! permutations fixing the inputs and the output relabel it into distinct permuted chains computing the same function (eqs. (33)-(34)), whose operands may now come in either order and from later steps; counting four operator choices and n+r-1 choices for each operand bounds the number of such normal chains by 4^r (n+r-1)^(2r) (p.14). The permutation technique is J. E. Savage's (The Complexity of Computing, 1976, Theorem 3.4.1; answer 45).
  Evidence: [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc0c-ps-gz) p.13-14; answer 45 pp.46-47

### Cost and measurements

- **data** ([pf0c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf0c/) [§7.1.2, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf0c/7.1.2/exercises/), p. 47 (draft pagination); observed): Exercise 48: the least r with (r-1)! 2^(2^n) \<= 2^(2r+1) (n+r-1)^(2r) is r(n) = 1, 1, 2, 3, 5, 9, 16, 29, 54, 99, 184, 343, 639, 1196, 2246, 4229 for n = 1..16, a crude lower bound on C(n) for small n; by bootstrapping, r(n) = (2^n/n)(1 + (lg n - 2 - 1/ln 2)/n + O(log n/n^2)).
  Evidence: [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc0c-ps-gz) p.47; answer 48 p.47 (read on a page render); r(1..16) recomputed by [`research/inventory/pf0c-boolean-evaluation/tools/checks_text.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/tools/checks_text.py)
- **data** ([pf0c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf0c/) [§7.1.2, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf0c/7.1.2/exercises/), p. 47 (draft pagination); observed): Answer 46: the fraction alpha(n) of functions with C(f) \<= 2^n/n is at most (n/(4e))^(-2^n/n + O(n/log n)); from (32), alpha(11) \< 7.6 x 10^7, alpha(12) \< 4.2 x 10^-6, alpha(13) \< 1.2 x 10^-38. The n = 11 value exceeds 1, so (32) first says something at n = 12.
  Evidence: [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc0c-ps-gz) p.47; answer 46 p.47 (page render); the three bounds recomputed from (32) with r = floor(2^n/n) by [`research/inventory/pf0c-boolean-evaluation/tools/checks_text.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/tools/checks_text.py) (7.57e7, 4.16e-6, 1.19e-38)

## Where it is treated

| How | Section |
|---|---|
| defined | pf0c [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf0c/7.1.2/) |
| defined | v4f0 [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/v4f0/7.1.2/) |
| defined | `v4a:7.1.2:thm-S` (no unit record yet) |
| defines (unit record) | v4a [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/v4a/7.1.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → analyses | [Boolean chain (straight-line Boolean computation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/concepts/boolean-chain/) | (observed) | pf0c p.13 ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc0c-ps-gz)) |
| ← required by | [Theorem L (Shannon-Lupanov: C(n) ~ 2^n/n)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/concepts/theorem-7-1-2l/) | (observed) | pf0c p.16 ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc0c-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf0c-boolean-evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/research/inventory/pf0c-boolean-evaluation/) | `research/inventory/pf0c-boolean-evaluation/` | 5 observation, 3 next, 1 finding, 1 disagreement | 14 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/classifications/msc2020/) | [`68Q17`](https://zbmath.org/classification/?q=cc%3A68Q17) Computational difficulty of problems (lower bounds, completeness, difficulty of approximation, etc.) | broader external class | (observed) | code and label 'Computational difficulty of problems (lower bounds, completeness, difficulty of approximation, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf0c ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc0c-ps-gz), sha256 413e1f3b…) p.13, p.14: Theorem S: almost every Boolean function costs more than 2^n/n, a counting lower bound; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0c-facets-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/classifications/msc2020/) | [`68Q06`](https://zbmath.org/classification/?q=cc%3A68Q06) Networks and circuits as models of computation; circuit complexity | related | (observed) | code and label 'Networks and circuits as models of computation; circuit complexity' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf0c ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc0c-ps-gz), sha256 413e1f3b…) p.13, p.14: the bound is on Boolean chain cost, counted via permuted normal chains; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0c-facets-second-reader)) |
