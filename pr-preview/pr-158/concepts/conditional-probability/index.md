# Conditional probability

> Pr(A | B) = Pr(A and B)/Pr(B), taken to be Pr(A) when Pr(B) = 0; it gives the probabilities in the world where B is true, and is what lets an analysis follow an algorithm into states with different probabilities.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/concepts/conditional-probability/

Concept `conditional-probability`, type mathematical-object.

# Conditional probability

Pr(A | B) = Pr(A and B)/Pr(B), taken to be Pr(A) when Pr(B) = 0; it gives the probabilities in the world where B is true, and is what lets an analysis follow an algorithm into states with different probabilities.

- **Record**: `conditional-probability` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/conditional-probability.toml))
- **Type**: mathematical-object
- **Aliases**: chain rule for conditional probability

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/works/pf5a/mpr/), p. 1 (draft pagination); observed): Pr(A | B) = Pr(A intersect B)/Pr(B) when Pr(B) \> 0, otherwise Pr(A).
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/sources/#src-fasc5a-ps-gz) p.1 (definition begins p.1 and ends p.2)

### Results

- **formula** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/works/pf5a/mpr/), p. 2 (draft pagination); observed): Pr(A) = Pr(A | B) Pr(B) + Pr(A | not-B) Pr(not-B).
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/sources/#src-fasc5a-ps-gz) p.2
- **formula** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/works/pf5a/) [§mpr, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/works/pf5a/mpr/exercises/), p. 14 (draft pagination); observed): Chain rule: Pr(A1 intersect ... intersect An) = Pr(A1) Pr(A2 | A1) ... Pr(An | A1 intersect ... intersect A(n-1)).
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/sources/#src-fasc5a-ps-gz) p.14 (exercise 14, headed with Thomas Bayes, 1763)

## Where it is treated

| How | Section |
|---|---|
| defined | pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/works/pf5a/mpr/) |
| uses (unit record) | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/works/pf6a/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Probability space (discrete)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/concepts/probability-space/) | (observed) | pf5a:mpr p.2 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/sources/#src-fasc5a-ps-gz)): conditioning rescales a probability space |
| ← required by | [Conditional expectation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/concepts/conditional-expectation/) | (observed) | pf5a:mpr p.2 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/sources/#src-fasc5a-ps-gz)): built from conditional probabilities |
| ← required by | [Independence and k-wise independence of random variables](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/concepts/k-wise-independence/) | (observed) | pf5a:mpr p.2 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/sources/#src-fasc5a-ps-gz)): characterised through Pr(A \| B) |
| ← required by | [Lemma 7.2.2.2L (the Local Lemma)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/concepts/lemma-7-2-2-2l/) | (observed) | pf6a p.82 (eq. (133)) ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/sources/#src-fasc6a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [mpr-first-placements: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/research/crosswalk/mpr-first-placements/) | `research/crosswalk/mpr-first-placements/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/classifications/msc2020/) | [`60A05`](https://zbmath.org/classification/?q=cc%3A60A05) Axioms; other general questions in probability | broader external class | (provisional) | code and label 'Axioms; other general questions in probability' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); placement is a classification judgement: a foundational definition of probability theory |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/classifications/acm-ccs-2012/) | `10002950.10003648` | broader external class | (provisional) | concept 'Mathematics of computing → Probability and statistics' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-08); match strength is a classification judgement: basic notion in the CCS probability subtree |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/classifications/wikidata/) | [`Q327069`](https://www.wikidata.org/wiki/Q327069) | exact match | (provisional) | Wikidata Query Service 2026-12-08: the English Wikipedia article 'Conditional probability' is about Q327069 ('conditional probability') ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: the same definition Pr(A\|B) = Pr(A and B)/Pr(B) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/classifications/wikipedia/) | `en:Conditional probability` | exact match | (provisional) | article title confirmed as the enwiki sitelink of Q327069 by the Wikidata Query Service, 2026-12-08 ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: as for the Wikidata facet |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
