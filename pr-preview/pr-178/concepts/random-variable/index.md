# Random variable

> A function assigning a value to every atomic event of a probability space; written in uppercase, its values in lowercase, with Pr(X = x) the total probability of the atomic events mapped to x.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/concepts/random-variable/

Concept `random-variable`, type mathematical-object.

# Random variable

A function assigning a value to every atomic event of a probability space; written in uppercase, its values in lowercase, with Pr(X = x) the total probability of the atomic events mapped to x.

- **Record**: `random-variable` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/random-variable.toml))
- **Type**: mathematical-object

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/pf5a/mpr/), p. 1 (draft pagination); observed): Pr(X = x) = sum over w in Omega of Pr(w)\[X(w) = x\].
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/sources/#src-fasc5a-ps-gz) p.1
- **definition** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/pf5a/mpr/), p. 2 (draft pagination); observed): A binary random variable \[A\] records the truth of an event A, and E\[A\] = Pr(A).
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/sources/#src-fasc5a-ps-gz) p.2

### Examples

- **example** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/pf5a/mpr/), p. 1 (draft pagination); observed): The top card T of a shuffled pack, with Pr(T = Q-spades) = 1/52; its face value and suit are independent random variables.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/sources/#src-fasc5a-ps-gz) p.1

## Where it is treated

| How | Section |
|---|---|
| defined | pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/pf5a/mpr/) |
| defined | v4f5 [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/v4f5/mpr/) |
| defined | v4b [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/v4b/mpr/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Probability space (discrete)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/concepts/probability-space/) | (observed) | pf5a:mpr p.1 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/sources/#src-fasc5a-ps-gz)): random variables are functions on the atomic events |
| ← required by | [Conditional expectation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/concepts/conditional-expectation/) | (observed) | pf5a:mpr p.3 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/sources/#src-fasc5a-ps-gz)): E(X \| Y) is a random variable |
| ← required by | [Independence and k-wise independence of random variables](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/concepts/k-wise-independence/) | (observed) | pf5a:mpr p.1 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/sources/#src-fasc5a-ps-gz)): defined on random variables |
| ← required by | [Relative entropy (Kullback-Leibler divergence)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/concepts/relative-entropy/) | (observed) | pf5a:mpr p.24 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/sources/#src-fasc5a-ps-gz)): defined for pairs of distributions |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [mpr-facets-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/research/crosswalk/mpr-facets-second-reader/) | `research/crosswalk/mpr-facets-second-reader/` | 3 observation | 4 |
| [mpr-first-placements: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/research/crosswalk/mpr-first-placements/) | `research/crosswalk/mpr-first-placements/` | – | 1 |
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/classifications/msc2020/) | [`60A05`](https://zbmath.org/classification/?q=cc%3A60A05) Axioms; other general questions in probability | broader external class | (observed) | code and label 'Axioms; other general questions in probability' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); placement is a classification judgement: a basic notion of probability's foundations; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) code and label 'Axioms; other general questions in probability' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.1: 'A random variable is a function that assigns a value to every atomic event'; match judged agree (match strength remains a classification judgement) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/classifications/acm-ccs-2012/) | `10002950.10003648` | broader external class | (observed) | concept 'Mathematics of computing → Probability and statistics' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-08); match strength is a classification judgement: basic notion in the CCS probability subtree; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) concept 'Mathematics of computing → Probability and statistics' re-read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, fetched afresh, digest checked); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.1: 'A random variable is a function that assigns a value to every atomic event'; match judged agree (match strength remains a classification judgement) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/classifications/wikidata/) | [`Q176623`](https://www.wikidata.org/wiki/Q176623) | close match | (observed) | Wikidata Query Service 2026-12-08: the English Wikipedia article 'Random variable' is about Q176623 ('random variable') ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: same notion; MPR's is a function on a discrete space; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) item Q176623 returned as random variable (enwiki 'Random variable'; [`research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json)) in this reader's Wikidata Query Service answer ([`research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json)); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.1: 'A random variable is a function that assigns a value to every atomic event'; match judged agree (match strength remains a classification judgement) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/classifications/wikipedia/) | `en:Random variable` | close match | (observed) | article title confirmed as the enwiki sitelink of Q176623 by the Wikidata Query Service, 2026-12-08 ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: as for the Wikidata facet; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) title confirmed as the enwiki sitelink of Q176623 in this reader's Wikidata Query Service answer ([`research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json)); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.1: 'A random variable is a function that assigns a value to every atomic event'; match judged agree (match strength remains a classification judgement) |
