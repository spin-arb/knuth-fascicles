# FKG inequality

> For a distribution mu on subsets with mu(S) mu(T) <= mu(S union T) mu(S intersect T), any two set functions that both increase (or both decrease) under inclusion are nonnegatively correlated, and one increasing with one decreasing are nonpositively correlated. MPR names it the most significant expec

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/fkg-inequality/

Concept `fkg-inequality`, type theorem.

# FKG inequality

For a distribution mu on subsets with mu(S) mu(T) <= mu(S union T) mu(S intersect T), any two set functions that both increase (or both decrease) under inclusion are nonnegatively correlated, and one increasing with one decreasing are nonpositively correlated. MPR names it the most significant expectation inequality for the book and proves it from the four functions theorem.

- **Record**: `fkg-inequality` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/fkg-inequality.toml))
- **Type**: theorem
- **Aliases**: Fortuin-Kasteleyn-Ginibre inequality, positive correlation of monotone set functions, multivariate total positivity

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### How it works

- **method** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf6a/7.2.2.2/), p. 89 (draft pagination); observed): Applied to Algorithm M: events in one layer of an empilement that share variables but are not lopsidependent are positively correlated, so the FKG inequality of exercise MPR-61, valid for the algorithm's Bernoulli-distributed variables, keeps the product of their bounds an upper bound on the empilement's probability; the draft's index lists 'FKG inequality, 89'.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc6a-ps-gz) p.89; index p.299

### Results

- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf5a/) [§mpr, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf5a/mpr/exercises/), p. 17 (draft pagination); observed): If mu(S) \>= 0, mu(S) mu(T) \<= mu(S union T) mu(S intersect T) for all S, T, and the union of the supported sets is finite, then f and g both monotone increasing under inclusion imply E(fg) \>= (E f)(E g); both decreasing gives the same; one increasing and one decreasing reverses it.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc5a-ps-gz) p.17 (exercise 61(a),(b))
- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf5a/) [§mpr, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf5a/mpr/exercises/), p. 17 (draft pagination); observed): The lattice condition need only be checked on neighbouring sets R + s, R + t, provided the supported sets are closed under union and intersection and connected by single-element chains.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc5a-ps-gz) p.17 (exercise 61(c), continuing on p.18)
- **proof** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf5a/) p. 36 (draft pagination); observed): Apply the four functions theorem with alpha = f mu, beta = g mu, gamma = f g mu, delta = mu for nonnegative f, g, then shift f and g by their values at the empty set.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc5a-ps-gz) p.36 (answer 61(a))

### Examples

- **example** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf5a/) [§mpr, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf5a/mpr/exercises/), p. 18 (draft pagination); observed): The multivariate Bernoulli distribution (each element j included independently with probability pj) satisfies the condition, with equality.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc5a-ps-gz) p.18 (exercise 61(d); answer p.36)
- **example** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf5a/) p. 36 (draft pagination); observed): Further distributions satisfying the condition: products of increasing weights, chains of initial segments (where the inequality becomes Chebyshev's monotonic inequality, exercise 1.2.3-31), products over subuniverses, and mu = c e^(-f) for submodular f.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc5a-ps-gz) p.36 (answer 61(e))
- **example** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf5a/mpr/), p. 5 (draft pagination); observed): Used to show that certain events are correlated (exercise 62).
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc5a-ps-gz) p.5

### History

- **history** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf5a/) p. 36 (draft pagination); observed): Named for C. M. Fortuin, P. W. Kasteleyn and J. Ginibre; Commun. Math. Physics 22 (1971), 89-103.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc5a-ps-gz) p.36 (name on p.17, citation in answer 61)

## Where it is treated

| How | Section |
|---|---|
| defined | pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf5a/mpr/) |
| defined | v4f5 [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v4f5/mpr/) |
| defined | v4b [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v4b/mpr/) |
| occurs | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf6a/7.2.2.2/) |
| occurs | v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v4f6/7.2.2.2/) |
| occurs | v4b [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v4b/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Four functions theorem](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/four-functions-theorem/) | (observed) | pf5a:mpr p.36 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc5a-ps-gz)): answer 61 derives it from the four functions theorem |
| → attributed-to | `person:c-m-fortuin` (no concept record yet) | (observed) | pf5a:mpr p.17 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc5a-ps-gz)): exercise 61(a) |
| → attributed-to | `person:p-w-kasteleyn` (no concept record yet) | (observed) | pf5a:mpr p.17 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc5a-ps-gz)): exercise 61(a) |
| → attributed-to | `person:j-ginibre` (no concept record yet) | (observed) | pf5a:mpr p.17 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc5a-ps-gz)): exercise 61(a) |
| ← required by | [Algorithm 7.2.2.2M (Local resampling)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/algorithm-7-2-2-2m/) | (observed) | pf6a p.89 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc6a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [mpr-facets-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/research/crosswalk/mpr-facets-second-reader/) | `research/crosswalk/mpr-facets-second-reader/` | 3 observation | 4 |
| [mpr-first-placements: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/research/crosswalk/mpr-first-placements/) | `research/crosswalk/mpr-first-placements/` | – | 1 |
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |
| [printed-pf5-pf6-draft-unknowns](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/research/inventory/printed-pf5-pf6-draft-unknowns/) | `research/inventory/printed-pf5-pf6-draft-unknowns/` | 4  | 4 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/msc2020/) | [`60E15`](https://zbmath.org/classification/?q=cc%3A60E15) Inequalities; stochastic orderings | broader external class | (observed) | code and label 'Inequalities; stochastic orderings' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); placement is a classification judgement: a correlation inequality; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) code and label 'Inequalities; stochastic orderings' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.5: named among expectation inequalities, 'the most significant' for the book; match judged agree (match strength remains a classification judgement) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/msc2020/) | [`06D99`](https://zbmath.org/classification/?q=cc%3A06D99) Distributive lattices | related | (observed) | code and label 'Distributive lattices' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); placement is a classification judgement: stated on the distributive lattice of subsets; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) code and label 'Distributive lattices' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.17: the FKG inequality (Fortuin, Kasteleyn, Ginibre) for set functions, from the four functions theorem; p.5 calls it the book's most significant expectation inequality; match judged agree (match strength remains a classification judgement) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/msc2020/) | [`05D40`](https://zbmath.org/classification/?q=cc%3A05D40) Probabilistic methods in extremal combinatorics, including polynomial methods (combinatorial Nullstellensatz, etc.) | related | (observed) | code and label 'Probabilistic methods in extremal combinatorics, including polynomial methods (combinatorial Nullstellensatz, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); placement is a classification judgement: a standard tool of the probabilistic method; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) code and label 'Probabilistic methods in extremal combinatorics, including polynomial methods (combinatorial Nullstellensatz, etc.)' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.17: the FKG inequality (Fortuin, Kasteleyn, Ginibre) for set functions, from the four functions theorem; p.5 calls it the book's most significant expectation inequality; match judged agree (match strength remains a classification judgement) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/acm-ccs-2012/) | `10002950.10003624.10003625` | related | (observed) | concept 'Mathematics of computing → Discrete mathematics → Combinatorics' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-08); match strength is a classification judgement: a combinatorial correlation inequality; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) concept 'Mathematics of computing → Discrete mathematics → Combinatorics' re-read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, fetched afresh, digest checked); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.17: the FKG inequality (Fortuin, Kasteleyn, Ginibre) for set functions, from the four functions theorem; p.5 calls it the book's most significant expectation inequality; match judged agree (match strength remains a classification judgement) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/wikidata/) | [`Q1784730`](https://www.wikidata.org/wiki/Q1784730) | exact match | (observed) | Wikidata Query Service 2026-12-08: the English Wikipedia article 'FKG inequality' is about Q1784730 ('FKG inequality') ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: the same inequality; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) item Q1784730 returned as FKG inequality (enwiki 'FKG inequality'; [`research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json)) in this reader's Wikidata Query Service answer ([`research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json)); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.17: the FKG inequality (Fortuin, Kasteleyn, Ginibre) for set functions, from the four functions theorem; p.5 calls it the book's most significant expectation inequality; match judged agree (match strength remains a classification judgement) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/wikipedia/) | `en:FKG inequality` | exact match | (observed) | article title confirmed as the enwiki sitelink of Q1784730 by the Wikidata Query Service, 2026-12-08 ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: as for the Wikidata facet; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) title confirmed as the enwiki sitelink of Q1784730 in this reader's Wikidata Query Service answer ([`research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json)); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.17: the FKG inequality (Fortuin, Kasteleyn, Ginibre) for set functions, from the four functions theorem; p.5 calls it the book's most significant expectation inequality; match judged agree (match strength remains a classification judgement) |
