# Theorem L (Shannon-Lupanov: C(n) ~ 2^n/n)

> The most expensive n-variable functions cost (2^n/n)(1 + Theta(lg n/n)): Theorem S gives the lower bound, and Lupanov's split of the truth table into a 2^k x 2^(n-k) array with l groups of rows gives the upper bound.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/theorem-7-1-2l/

Concept `theorem-7-1-2l`, type theorem.

# Theorem L (Shannon-Lupanov: C(n) ~ 2^n/n)

The most expensive n-variable functions cost (2^n/n)(1 + Theta(lg n/n)): Theorem S gives the lower bound, and Lupanov's split of the truth table into a 2^k x 2^(n-k) array with l groups of rows gives the upper bound.

- **Record**: `theorem-7-1-2l` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/theorem-7-1-2l.toml))
- **Type**: theorem
- **Aliases**: Lupanov representation, Shannon-Lupanov method

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### How it works

- **construction** ([pf0c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf0c/) [§7.1.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf0c/7.1.2/), p. 14 (draft pagination); observed): Lupanov: view the truth table as a 2^k x 2^(n-k) array; split the rows into l groups of m_i rows; for group i and each nonzero column type t let g_it be the OR of the minterms of x1..xk for rows where t has a 1 and h_it the OR of the minterms of x(k+1)..xn for columns of type t; then f is the OR of all g_it AND h_it (eq. (37) for the 6-bit prime detector (35)-(36)). Cost at most t(k) + t(n-k) + (l-1) + sum_i ((2^m_i - m_i - 1) + 2^(n-k) + (2^m_i - 2)) (eq. (38)).
  Evidence: [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc0c-ps-gz) p.14-15; 4 x 16 prime array (36) recomputed by [`research/inventory/pf0c-boolean-evaluation/tools/checks_text.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/tools/checks_text.py)

### Results

- **theorem** ([pf0c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf0c/) [§7.1.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf0c/7.1.2/), p. 15 (draft pagination); observed): With C(n) the cost of the hardest n-variable functions: C(n) \>= (2^n/n)(1 + lg n/n + O(1/n)) (eq. (39)) and C(n) \<= (2^n/n)(1 + 3 lg n/n + O(1/n)) (eq. (40)).
  Evidence: [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc0c-ps-gz) p.15; proof p.16: (39) from Theorem S (exercise 48); (40) with k = floor(2 lg n), l = ceil(2^k/(n - 3 lg n)) (exercise 53)

### Cost and measurements

- **data** ([pf0c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf0c/) [§7.1.2, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf0c/7.1.2/exercises/), p. 46 (draft pagination); observed): Best (k, l) for the bound (38) when n = 5..16: (2,2) 39, (2,2) 67, (2,1) 109, (3,2) 175, (3,2) 279, (4,4) 471, (4,4) 803, (4,3) 1329, (5,6) 2355, (5,5) 4045, (5,5) 7141, (5,4) 12431 (answer 52; the Volume 4 Fascicle 0 errata amend the last line of answer 52).
  Evidence: [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc0c-ps-gz) p.46; answer 52 p.46; sources/knuth/errata/err4f0.textxt line 821 (4f0.190, dated 10.07.05) amends it in the printed fascicle; not recomputed

### Examples

- **example** ([pf0c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf0c/) [§7.1.2, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf0c/7.1.2/exercises/), p. 47 (draft pagination); observed): Six-bit prime detector (35): DNF and CNF of minimum length cost 53 and 43, (37) optimized costs 30, the row split on x5x6 (exercise 51) costs 17, and the 5-variable catalogue suggests a 14-step chain (answer 55). A later Volume 4A erratum (4a.571, dated 25.03.22) changes a cost in line 2 of answer 55 from 29 to 28; how that maps onto this draft's figures is not established.
  Evidence: [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc0c-ps-gz) p.47; answers 50-55 pp.46-48; sources/knuth/errata/err4a.textxt (4a.571, answer 55)

## Where it is treated

| How | Section |
|---|---|
| defined | pf0c [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf0c/7.1.2/) |
| defined | v4f0 [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4f0/7.1.2/) |
| defined | `v4a:7.1.2:thm-L` (no unit record yet) |
| defines (unit record) | v4a [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4a/7.1.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → analyses | [Boolean chain (straight-line Boolean computation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/boolean-chain/) | (observed) | pf0c p.15 ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc0c-ps-gz)) |
| → requires | [Theorem S (almost every Boolean function costs more than 2^n/n)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/theorem-7-1-2s/) | (observed) | pf0c p.16 ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc0c-ps-gz)) |
| → requires | [n-to-2^n binary decoder (all minterms)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/binary-decoder/) | (observed) | pf0c p.15 ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc0c-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf0c-boolean-evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/inventory/pf0c-boolean-evaluation/) | `research/inventory/pf0c-boolean-evaluation/` | 5 observation, 3 next, 1 finding, 1 disagreement | 14 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/msc2020/) | [`68Q06`](https://zbmath.org/classification/?q=cc%3A68Q06) Networks and circuits as models of computation; circuit complexity | broader external class | (observed) | code and label 'Networks and circuits as models of computation; circuit complexity' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf0c ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc0c-ps-gz), sha256 413e1f3b…) p.15: Theorem L: the cost C(n) of the most expensive n-variable functions is asymptotically 2^n/n (Shannon-Lupanov), a circuit-complexity result; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0c-facets-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/msc2020/) | [`68Q17`](https://zbmath.org/classification/?q=cc%3A68Q17) Computational difficulty of problems (lower bounds, completeness, difficulty of approximation, etc.) | related | (observed) | code and label 'Computational difficulty of problems (lower bounds, completeness, difficulty of approximation, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf0c ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc0c-ps-gz), sha256 413e1f3b…) p.15, p.16: the lower half (39) is a lower bound, proved from Theorem S; the upper half is a construction; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0c-facets-second-reader)) |
