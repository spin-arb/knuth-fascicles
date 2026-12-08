# First moment principle

> For a random variable with nonnegative integer values, Pr(X > 0) <= E X: an expected count below 1 bounds the chance that anything is counted at all.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/concepts/first-moment-principle/

Concept `first-moment-principle`, type theorem.

# First moment principle

For a random variable with nonnegative integer values, Pr(X > 0) <= E X: an expected count below 1 bounds the chance that anything is counted at all.

- **Record**: `first-moment-principle` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/first-moment-principle.toml))
- **Type**: theorem
- **Aliases**: Pr(X > 0) <= E X

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/works/pf5a/mpr/), p. 4 (draft pagination); observed): Pr(X \> 0) \<= E X when X takes only nonnegative integer values.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/sources/#src-fasc5a-ps-gz) p.4
- **proof** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/works/pf5a/mpr/), p. 4 (draft pagination); observed): With pk = Pr(X = k), the left side is p1 + p2 + p3 + ... and the right side p1 + 2p2 + 3p3 + ....
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/sources/#src-fasc5a-ps-gz) p.4

### Examples

- **example** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/works/pf5a/mpr/), p. 5 (draft pagination); observed): Exercise 54 applies the first and second moment principles to random graphs.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/sources/#src-fasc5a-ps-gz) p.5

## Where it is treated

| How | Section |
|---|---|
| defined | pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/works/pf5a/mpr/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → specialises | [Markov's inequality](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/concepts/markovs-inequality/) | (observed) | pf5a:mpr p.4 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/sources/#src-fasc5a-ps-gz)): the integer-valued case of the general tail bound |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [mpr-first-placements: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/research/crosswalk/mpr-first-placements/) | `research/crosswalk/mpr-first-placements/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/classifications/msc2020/) | [`05D40`](https://zbmath.org/classification/?q=cc%3A05D40) Probabilistic methods in extremal combinatorics, including polynomial methods (combinatorial Nullstellensatz, etc.) | broader external class | (provisional) | code and label 'Probabilistic methods in extremal combinatorics, including polynomial methods (combinatorial Nullstellensatz, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); placement is a classification judgement: the first moment method of the probabilistic method |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/classifications/msc2020/) | [`60E15`](https://zbmath.org/classification/?q=cc%3A60E15) Inequalities; stochastic orderings | related | (provisional) | code and label 'Inequalities; stochastic orderings' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); placement is a classification judgement: it is Markov's inequality at s = 1 for integer-valued X |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/classifications/acm-ccs-2012/) | `10002950.10003624.10003625` | related | (provisional) | concept 'Mathematics of computing → Discrete mathematics → Combinatorics' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-08); match strength is a classification judgement: used to bound combinatorial counts |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/classifications/wikidata/) | [`Q3333679`](https://www.wikidata.org/wiki/Q3333679) | broader external class | (provisional) | Wikidata Query Service 2026-12-08: the English Wikipedia article 'Probabilistic method' is about Q3333679 ('probabilistic method') ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: the probabilistic method, of which the first moment method is a basic tool; no item for the first moment method was found by title |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/classifications/wikipedia/) | `en:Probabilistic method` | broader external class | (provisional) | article title confirmed as the enwiki sitelink of Q3333679 by the Wikidata Query Service, 2026-12-08 ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: as for the Wikidata facet |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
