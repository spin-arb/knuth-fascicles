# Algorithm 7.2.1.6H (Learning a monotone Boolean function)

> Determines an unknown monotone Boolean function from at most two evaluations per Christmas-tree row, by binary search on each row's threshold using the relative complements (Hansel 1966), which lie in earlier rows; worst-case optimal.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/concepts/algorithm-7-2-1-6h/

Concept `algorithm-7-2-1-6h`, type algorithm.

# Algorithm 7.2.1.6H (Learning a monotone Boolean function)

Determines an unknown monotone Boolean function from at most two evaluations per Christmas-tree row, by binary search on each row's threshold using the relative complements (Hansel 1966), which lie in earlier rows; worst-case optimal.

- **Record**: `algorithm-7-2-1-6h` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-1-6h.toml))
- **Type**: algorithm
- **Aliases**: Algorithm H (7.2.1.6), Hansel's algorithm

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **contract** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf4a/7.2.1.6/), p. 20 (draft pagination); observed): Given oracle access to a monotone f, computes the row thresholds t(1)...t(M_n) with f(sigma) = 1 iff nu(sigma) \>= t(r(sigma)), evaluating f at most twice per row.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc4a-ps-gz) p.20; eq. (43)

### How it works

- **method** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf4a/7.2.1.6/), p. 20 (draft pagination); observed): Rows in order m = 1..M_n: binary-search the row's column interval \[a, z\] using known thresholds of earlier rows at the relative complements (44), then evaluate f at chi(m,a) and if needed chi(m,z).
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc4a-ps-gz) p.20; steps H2-H4
- **method** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf4a/7.2.1.6/), p. 20 (draft pagination); observed): Operative form: rows m = 1..M_n in the order produced by growth rule (36), chi(m,k) the entry of row m in column k (k = number of 1s). For each row: a \<- (n+1-s(m))/2, z \<- (n-1+s(m))/2; while z \> a+1: k \<- floor((a+z)/2), sigma \<- chi(m,k-1) XOR chi(m,k) XOR chi(m,k+1); if k \>= t(r(sigma)) then z \<- k else a \<- k. Then if f(chi(m,a)) = 1, t(m) \<- a; else if a = z, t(m) \<- a+1; else t(m) \<- z + 1 - f(chi(m,z)).
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc4a-ps-gz) p.20; steps H1-H4, eq. (44); readback R2

### Results

- **theorem** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf4a/7.2.1.6/), p. 20 (draft pagination); observed): Hansel's observation: for three consecutive entries of a row, sigma'_j = sigma_{j-1} XOR sigma_j XOR sigma_{j+1} (the relative complement of sigma_j in the interval) lies in an earlier row, in sigma_j's column, with sigma_{j-1} \<= sigma'_j \<= sigma_{j+1}; so the known value f(sigma'_j) settles f(sigma_{j-1}) or f(sigma_{j+1}).
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc4a-ps-gz) p.20; eqs. (41)-(42); R: n <= 10
- **theorem** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf4a/7.2.1.6/), p. 21 (draft pagination); observed): Optimal in the worst case: for f = \[nu(sigma) \> n/2\] any learner must evaluate f at every row's middle column(s) (Korobkov 1965, Theorem 5).
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc4a-ps-gz) p.21; eq. (45)

### Cost and measurements

- **cost** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf4a/) [§7.2.1.6, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf4a/7.2.1.6/exercises/), p. 40 (draft pagination); observed): Exercise 82: M_n \<= E(f) \<= M_{n+1} evaluations, equality for constant f.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc4a-ps-gz) p.40; exercise 82 p.40

## Where it is treated

| How | Section |
|---|---|
| defined | pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf4a/7.2.1.6/) |
| defined | `v4f4:7.2.1.6:alg-H` (no unit record yet) |
| defined | `v4a:7.2.1.6:alg-H` (no unit record yet) |
| defines (unit record) | v4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/v4a/7.2.1.6/) |
| defines (unit record) | v4f4 [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/v4f4/7.2.1.6/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Monotone Boolean functions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/concepts/monotone-boolean-function/) | (observed) | pf4a p.20 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc4a-ps-gz)) |
| → requires | [Christmas tree pattern](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/concepts/christmas-tree-pattern/) | (observed) | pf4a p.20 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc4a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf4a-facets-confirm: second reading of the pf4a (7.2.1.6) facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/research/crosswalk/pf4a-facets-confirm/) | `research/crosswalk/pf4a-facets-confirm/` | 3 observation, 1 obstruction | 1 |
| [printed-v4f4-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/research/inventory/printed-v4f4-concept-locators/) | `research/inventory/printed-v4f4-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/classifications/msc2020/) | [`68Q32`](https://zbmath.org/classification/?q=cc%3A68Q32) Computational learning theory | broader external class | (observed) | code and label 'Computational learning theory' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: code and label re-read in the pinned file (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/classifications/msc2020/) | [`06E30`](https://zbmath.org/classification/?q=cc%3A06E30) Boolean functions | related | (observed) | code and label 'Boolean functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: code and label re-read in the pinned file (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/classifications/acm-ccs-2012/) | `10003752.10010070.10010071.10010073` | broader external class | (observed) | concept 'Theory of computation → Theory and algorithms for application domains → Machine learning theory → Boolean function learning' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: concept id and prefLabel path re-read in the pinned file (ACM CCS 2012 SKOS sha256 49f791172553…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
