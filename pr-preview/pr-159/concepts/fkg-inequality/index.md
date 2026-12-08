# FKG inequality

> For a distribution mu on subsets with mu(S) mu(T) <= mu(S union T) mu(S intersect T), any two set functions that both increase (or both decrease) under inclusion are nonnegatively correlated, and one increasing with one decreasing are nonpositively correlated. MPR names it the most significant expec

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-159/concepts/fkg-inequality/

Concept `fkg-inequality`, type theorem.

# FKG inequality

For a distribution mu on subsets with mu(S) mu(T) <= mu(S union T) mu(S intersect T), any two set functions that both increase (or both decrease) under inclusion are nonnegatively correlated, and one increasing with one decreasing are nonpositively correlated. MPR names it the most significant expectation inequality for the book and proves it from the four functions theorem.

- **Record**: `fkg-inequality` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/fkg-inequality.toml))
- **Type**: theorem
- **Aliases**: Fortuin-Kasteleyn-Ginibre inequality, positive correlation of monotone set functions, multivariate total positivity

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-159/works/pf5a/) [§mpr, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-159/works/pf5a/mpr/exercises/), p. 17 (draft pagination); observed): If mu(S) \>= 0, mu(S) mu(T) \<= mu(S union T) mu(S intersect T) for all S, T, and the union of the supported sets is finite, then f and g both monotone increasing under inclusion imply E(fg) \>= (E f)(E g); both decreasing gives the same; one increasing and one decreasing reverses it.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-159/sources/#src-fasc5a-ps-gz) p.17 (exercise 61(a),(b))
- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-159/works/pf5a/) [§mpr, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-159/works/pf5a/mpr/exercises/), p. 17 (draft pagination); observed): The lattice condition need only be checked on neighbouring sets R + s, R + t, provided the supported sets are closed under union and intersection and connected by single-element chains.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-159/sources/#src-fasc5a-ps-gz) p.17 (exercise 61(c), continuing on p.18)
- **proof** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-159/works/pf5a/) p. 36 (draft pagination); observed): Apply the four functions theorem with alpha = f mu, beta = g mu, gamma = f g mu, delta = mu for nonnegative f, g, then shift f and g by their values at the empty set.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-159/sources/#src-fasc5a-ps-gz) p.36 (answer 61(a))

### Examples

- **example** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-159/works/pf5a/) [§mpr, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-159/works/pf5a/mpr/exercises/), p. 18 (draft pagination); observed): The multivariate Bernoulli distribution (each element j included independently with probability pj) satisfies the condition, with equality.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-159/sources/#src-fasc5a-ps-gz) p.18 (exercise 61(d); answer p.36)
- **example** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-159/works/pf5a/) p. 36 (draft pagination); observed): Further distributions satisfying the condition: products of increasing weights, chains of initial segments (where the inequality becomes Chebyshev's monotonic inequality, exercise 1.2.3-31), products over subuniverses, and mu = c e^(-f) for submodular f.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-159/sources/#src-fasc5a-ps-gz) p.36 (answer 61(e))
- **example** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-159/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-159/works/pf5a/mpr/), p. 5 (draft pagination); observed): Used to show that certain events are correlated (exercise 62).
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-159/sources/#src-fasc5a-ps-gz) p.5

### History

- **history** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-159/works/pf5a/) p. 36 (draft pagination); observed): Named for C. M. Fortuin, P. W. Kasteleyn and J. Ginibre; Commun. Math. Physics 22 (1971), 89-103.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-159/sources/#src-fasc5a-ps-gz) p.36 (name on p.17, citation in answer 61)

## Where it is treated

| How | Section |
|---|---|
| defined | pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-159/works/pf5a/mpr/) |
| uses (unit record) | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-159/works/pf6a/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Four functions theorem](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-159/concepts/four-functions-theorem/) | (observed) | pf5a:mpr p.36 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-159/sources/#src-fasc5a-ps-gz)): answer 61 derives it from the four functions theorem |
| → attributed-to | `person:c-m-fortuin` (no concept record yet) | (observed) | pf5a:mpr p.17 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-159/sources/#src-fasc5a-ps-gz)): exercise 61(a) |
| → attributed-to | `person:p-w-kasteleyn` (no concept record yet) | (observed) | pf5a:mpr p.17 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-159/sources/#src-fasc5a-ps-gz)): exercise 61(a) |
| → attributed-to | `person:j-ginibre` (no concept record yet) | (observed) | pf5a:mpr p.17 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-159/sources/#src-fasc5a-ps-gz)): exercise 61(a) |
| ← required by | [Algorithm 7.2.2.2M (Local resampling)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-159/concepts/algorithm-7-2-2-2m/) | (observed) | pf6a p.89 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-159/sources/#src-fasc6a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [mpr-first-placements: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-159/research/crosswalk/mpr-first-placements/) | `research/crosswalk/mpr-first-placements/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-159/classifications/msc2020/) | [`60E15`](https://zbmath.org/classification/?q=cc%3A60E15) Inequalities; stochastic orderings | broader external class | (provisional) | code and label 'Inequalities; stochastic orderings' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); placement is a classification judgement: a correlation inequality |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-159/classifications/msc2020/) | [`06D99`](https://zbmath.org/classification/?q=cc%3A06D99) Distributive lattices | related | (provisional) | code and label 'Distributive lattices' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); placement is a classification judgement: stated on the distributive lattice of subsets |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-159/classifications/msc2020/) | [`05D40`](https://zbmath.org/classification/?q=cc%3A05D40) Probabilistic methods in extremal combinatorics, including polynomial methods (combinatorial Nullstellensatz, etc.) | related | (provisional) | code and label 'Probabilistic methods in extremal combinatorics, including polynomial methods (combinatorial Nullstellensatz, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); placement is a classification judgement: a standard tool of the probabilistic method |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-159/classifications/acm-ccs-2012/) | `10002950.10003624.10003625` | related | (provisional) | concept 'Mathematics of computing → Discrete mathematics → Combinatorics' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-08); match strength is a classification judgement: a combinatorial correlation inequality |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-159/classifications/wikidata/) | [`Q1784730`](https://www.wikidata.org/wiki/Q1784730) | exact match | (provisional) | Wikidata Query Service 2026-12-08: the English Wikipedia article 'FKG inequality' is about Q1784730 ('FKG inequality') ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: the same inequality |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-159/classifications/wikipedia/) | `en:FKG inequality` | exact match | (provisional) | article title confirmed as the enwiki sitelink of Q1784730 by the Wikidata Query Service, 2026-12-08 ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: as for the Wikidata facet |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
