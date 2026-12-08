# Almost surely (a.s.)

> An event An depending on n holds almost surely when Pr(An) tends to 1 as n tends to infinity; MPR's asymptotic convention, abbreviated a.s. Finitely many a.s. events hold together a.s.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/almost-surely/

Concept `almost-surely`, type notation.

# Almost surely (a.s.)

An event An depending on n holds almost surely when Pr(An) tends to 1 as n tends to infinity; MPR's asymptotic convention, abbreviated a.s. Finitely many a.s. events hold together a.s.

- **Record**: `almost-surely` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/almost-surely.toml))
- **Type**: notation
- **Aliases**: a.s.

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/works/pf5a/mpr/), p. 11 (draft pagination); observed): 'An a.s.' means lim Pr(An) = 1 as n -\> infinity, equivalently Pr(not An) -\> 0; n is understood to be large.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/sources/#src-fasc5a-ps-gz) p.11

### Results

- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/works/pf5a/mpr/), p. 11 (draft pagination); observed): If An and Bn are both a.s., so is An intersect Bn, independent or not, since Pr(not Cn) \<= Pr(not An) + Pr(not Bn).
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/sources/#src-fasc5a-ps-gz) p.11

### Examples

- **example** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/works/pf5a/mpr/), p. 11 (draft pagination); observed): In n fair coin tosses, .49n \< X1 + ... + Xn \< .51n a.s.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/sources/#src-fasc5a-ps-gz) p.11

## Where it is treated

| How | Section |
|---|---|
| defined | pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/works/pf5a/mpr/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Union inequality](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/union-inequality/) | (observed) | pf5a:mpr p.11 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/sources/#src-fasc5a-ps-gz)): the combination argument is a union bound |
| ← specialised by | [Quite surely (q.s.)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/quite-surely/) | (observed) | pf5a:mpr p.12 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/sources/#src-fasc5a-ps-gz)): q.s. is a stronger form of a.s. |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [mpr-first-placements: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/research/crosswalk/mpr-first-placements/) | `research/crosswalk/mpr-first-placements/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/classifications/msc2020/) | [`05D40`](https://zbmath.org/classification/?q=cc%3A05D40) Probabilistic methods in extremal combinatorics, including polynomial methods (combinatorial Nullstellensatz, etc.) | related | (provisional) | code and label 'Probabilistic methods in extremal combinatorics, including polynomial methods (combinatorial Nullstellensatz, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); placement is a classification judgement: MPR's a.s. is the asymptotic 'with probability tending to 1' of probabilistic combinatorics |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/classifications/msc2020/) | [`60A05`](https://zbmath.org/classification/?q=cc%3A60A05) Axioms; other general questions in probability | broader external class | (provisional) | code and label 'Axioms; other general questions in probability' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); placement is a classification judgement: a general convention of probability |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/classifications/acm-ccs-2012/) | `10002950.10003648` | broader external class | (provisional) | concept 'Mathematics of computing → Probability and statistics' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-08); match strength is a classification judgement: a probabilistic convention |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/classifications/wikidata/) | [`Q19600404`](https://www.wikidata.org/wiki/Q19600404) | close match | (provisional) | Wikidata Query Service 2026-12-08: the English Wikipedia article 'With high probability' is about Q19600404 ('with high probability') ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: MPR's a.s. (Pr(An) -> 1 as n -> infinity) is what the article calls 'with high probability' in the weak sense |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/classifications/wikipedia/) | `en:With high probability` | close match | (provisional) | article title confirmed as the enwiki sitelink of Q19600404 by the Wikidata Query Service, 2026-12-08 ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: as for the Wikidata facet |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/classifications/wikidata/) | [`Q1434353`](https://www.wikidata.org/wiki/Q1434353) | related | (provisional) | Wikidata Query Service 2026-12-08: the English Wikipedia article 'Almost surely' is about Q1434353 ('almost surely') ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: measure-theoretic almost surely (probability 1), a different notion with the same name; the article notes the asymptotic usage |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/classifications/wikipedia/) | `en:Almost surely` | related | (provisional) | article title confirmed as the enwiki sitelink of Q1434353 by the Wikidata Query Service, 2026-12-08 ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: as for the Wikidata facet |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
