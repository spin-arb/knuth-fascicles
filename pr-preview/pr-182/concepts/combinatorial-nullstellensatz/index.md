# Combinatorial nullstellensatz

> If a polynomial has a nonzero coefficient on a monomial x1^d1...xn^dn of top total degree, and each variable ranges over a set larger than its exponent, then the polynomial is nonzero at some point of the grid; MPR states it as a lower bound on the probability that a random grid point is a non-root.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/concepts/combinatorial-nullstellensatz/

Concept `combinatorial-nullstellensatz`, type theorem.

# Combinatorial nullstellensatz

If a polynomial has a nonzero coefficient on a monomial x1^d1...xn^dn of top total degree, and each variable ranges over a set larger than its exponent, then the polynomial is nonzero at some point of the grid; MPR states it as a lower bound on the probability that a random grid point is a non-root.

- **Record**: `combinatorial-nullstellensatz` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/combinatorial-nullstellensatz.toml))
- **Type**: theorem
- **Aliases**: Nullstellensatz, combinatorial

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf5a/) [§mpr, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf5a/mpr/exercises/), p. 23 (draft pagination); observed): If the coefficient of x1^d1 ... xn^dn in f is nonzero, every term has degree \<= d1 + ... + dn, and |Sj| \> dj, then for independent uniform Xj in Sj, Pr(f(X1, ..., Xn) != 0) \>= (|S1| + ... + |Sn| - (d1 + ... + dn + n) + 1)/(|S1| ... |Sn|).
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc5a-ps-gz) p.23 (exercise 114 (M28), hint exercise 4.6.1-16)

### Examples

- **example** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf5a/) [§mpr, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf5a/mpr/exercises/), p. 23 (draft pagination); observed): Applied to covering an m x n grid by horizontal, vertical and diagonal lines (exercise 115), and, on p.24, to show that for prime p a multigraph on n vertices with more than (p - 1)n edges has a nonempty subgraph with every degree a multiple of p (exercise 116).
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc5a-ps-gz) p.23 (exercises 115-116)

## Where it is treated

| How | Section |
|---|---|
| defined | pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf5a/mpr/) |
| defined | v4f5 [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/v4f5/mpr/) |
| defined | v4b [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/v4b/mpr/) |

## Neighbourhood

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/classifications/msc2020/) | [`05D40`](https://zbmath.org/classification/?q=cc%3A05D40) Probabilistic methods in extremal combinatorics, including polynomial methods (combinatorial Nullstellensatz, etc.) | broader external class | (observed) | code and label 'Probabilistic methods in extremal combinatorics, including polynomial methods (combinatorial Nullstellensatz, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); placement is a classification judgement: MSC2020's own label names the combinatorial Nullstellensatz; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) code and label 'Probabilistic methods in extremal combinatorics, including polynomial methods (combinatorial Nullstellensatz, etc.)' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.23: exercise 114 states the 'combinatorial nullstellensatz' for a polynomial with a nonzero top-degree coefficient over grid sets Sj; match judged agree (match strength remains a classification judgement) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/classifications/msc2020/) | [`05E40`](https://zbmath.org/classification/?q=cc%3A05E40) Combinatorial aspects of commutative algebra | related | (observed) | code and label 'Combinatorial aspects of commutative algebra' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); placement is a classification judgement: combinatorial aspects of commutative algebra; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) code and label 'Combinatorial aspects of commutative algebra' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.23: exercise 114 states the 'combinatorial nullstellensatz' for a polynomial with a nonzero top-degree coefficient over grid sets Sj; match judged agree (match strength remains a classification judgement) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/classifications/msc2020/) | [`11C08`](https://zbmath.org/classification/?q=cc%3A11C08) Polynomials in number theory | related | (provisional) | code and label 'Polynomials in number theory' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); placement is a classification judgement: polynomials in number theory, where it proves Cauchy–Davenport-type results; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) code and label 'Polynomials in number theory' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.23: the first reader's basis (Cauchy-Davenport-type applications) is not on pp.23-24 or answers pp.44-45, whose application (answer 116, p.45) is a graph theorem mod p; not raised: the placement's basis is not on the pages read (match strength is a classification judgement) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/classifications/acm-ccs-2012/) | `10002950.10003624.10003625` | broader external class | (observed) | concept 'Mathematics of computing → Discrete mathematics → Combinatorics' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-08); match strength is a classification judgement: a combinatorial theorem; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) concept 'Mathematics of computing → Discrete mathematics → Combinatorics' re-read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, fetched afresh, digest checked); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.23: exercise 114 states the 'combinatorial nullstellensatz' for a polynomial with a nonzero top-degree coefficient over grid sets Sj; match judged agree (match strength remains a classification judgement) |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
