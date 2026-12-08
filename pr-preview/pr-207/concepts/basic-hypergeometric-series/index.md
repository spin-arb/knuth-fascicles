# Basic hypergeometric series (Heine's identity)

> Series whose term ratio is a rational function of z^k; in 7.2.1.4 Knuth meets one through Heine's four-parameter identity (1847), exercise 19, which contains the Durfee-square identity of answer 16 as the case x = y = 0. Knuth does not use the series' name; it is our classification.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/basic-hypergeometric-series/

Concept `basic-hypergeometric-series`, type mathematical-object.

# Basic hypergeometric series (Heine's identity)

Series whose term ratio is a rational function of z^k; in 7.2.1.4 Knuth meets one through Heine's four-parameter identity (1847), exercise 19, which contains the Durfee-square identity of answer 16 as the case x = y = 0. Knuth does not use the series' name; it is our classification.

- **Record**: `basic-hypergeometric-series` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/basic-hypergeometric-series.toml))
- **Type**: mathematical-object
- **Aliases**: q-hypergeometric series, Heine's four-parameter identity

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **formula** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf3b/) [§7.2.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf3b/7.2.1.4/), p. 19 (draft pagination); observed): Exercise 19 (Heine 1847): prod_m (1 - wxz^m)(1 - wyz^m)/((1 - wz^m)(1 - wxyz^m)) = sum_k w^k (x-1)(x-z)...(x-z^(k-1)) (y-1)(y-z)...(y-z^(k-1)) z^k / ((1-z)...(1-z^k)(1-wz)...(1-wz^k)).
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc3b-ps-gz) p.19
- **proof** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf3b/) [§7.2.1.4, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf3b/7.2.1.4/exercises/), p. 54 (draft pagination); observed): Answer 19: sum a two-index series once over k with exercise 17(c) and once over l, then specialise the parameters (Crelle 34, 1847).
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc3b-ps-gz) p.54

## Where it is treated

| How | Section |
|---|---|
| occurs | pf3b [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf3b/7.2.1.4/) |
| occurs | v4f3 [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f3/7.2.1.4/) |
| occurs | v4a [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4a/7.2.1.4/) |

## Neighbourhood

## Exercises

Exercises that the inventory's exercise-semantics records link to this concept, with what each asks. Problems and results are summarised on the exercise pages, in the inventory's own words.

| Exercise | Link | Task | Standing |
|---|---|---|---|
| pf3b [§7.2.1.4 exercise 19](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf3b/7.2.1.4/exercises/#ex-19-about) | concerns | prove | (provisional) |

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err1-2e.ps.gz:324`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err1-2e-ps-gz-324) | v1e2 | p. 488, replacement for lines 4--7 of answer 58 | answer | Answer 58 is extended with q-nomial coefficient facts, Gauss's introduction of them, the q-nomial theorem and the Cauchy-Heine formula. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-pf3b-pf0a-v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/) | `research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/` | 4 observation | 12 |
| [printed-mcr-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/inventory/printed-mcr-concept-locators/) | `research/inventory/printed-mcr-concept-locators/` | 5  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/msc2020/) | [`33D15`](https://zbmath.org/classification/?q=cc%3A33D15) Basic hypergeometric functions in one variable, \({}_r\phi_s\) | broader external class | (observed) | code and label 'Basic hypergeometric functions in one variable, \({}_r\phi_s\)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); placement is a classification judgement, one reader ([`research/inventory/missing-concept-records`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records)); basis: the authority's label names basic hypergeometric functions; second reading 2026-12-08, [`research/crosswalk/mcr-msc-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mcr-msc-second-reader:) code and label 'Basic hypergeometric functions in one variable, \({}_r\phi_s\)' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc3b-ps-gz) p.19 (sha256 27406c17…, fetched afresh, digest checked), [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc3b-ps-gz) p.54 (sha256 27406c17…, fetched afresh, digest checked): Heine's four-parameter identity, exercise 19, is a sum whose term ratio is rational in z^k; the authority's label names basic hypergeometric functions; match judged agree (match strength remains a classification judgement) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikidata/) | [`Q1062958`](https://www.wikidata.org/wiki/Q1062958) | exact match | (provisional) | Wikidata item 'basic hypergeometric series' (q-analog of hypergeometric series), enwiki sitelink en:Basic_hypergeometric_series, fetched from Special:EntityData rev 2541643444 2026-12-08T13:16:53Z ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); match strength is a classification judgement: same concept |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikipedia/) | [`en:Basic_hypergeometric_series`](https://en.wikipedia.org/wiki/Basic_hypergeometric_series) | exact match | (provisional) | enwiki sitelink of Wikidata Q1062958 ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); same match as the item: same concept |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
