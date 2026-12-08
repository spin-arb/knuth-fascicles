# Stirling's approximation

> n! ~ sqrt(2 pi n) (n/e)^n (1 + 1/(12n) + 1/(288n^2) - ...), derived in Section 1.2.11.2; used in 7.2.1.4 to turn a composition bound into a lower bound on p(n) and in 7.2.1.5 in the asymptotics of Bell numbers.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/stirling-approximation/

Concept `stirling-approximation`, type theorem.

# Stirling's approximation

n! ~ sqrt(2 pi n) (n/e)^n (1 + 1/(12n) + 1/(288n^2) - ...), derived in Section 1.2.11.2; used in 7.2.1.4 to turn a composition bound into a lower bound on p(n) and in 7.2.1.5 in the asymptotics of Bell numbers.

- **Record**: `stirling-approximation` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/stirling-approximation.toml))
- **Type**: theorem
- **Aliases**: Stirling's formula

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Examples

- **example** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/) [§7.2.1.4, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/exercises/), p. 56 (draft pagination); observed): Answer 33: with m = floor(sqrt(n)) Stirling's approximation turns the composition bound into ln p(n) \>= 2 sqrt(n) - ln n - 1/2 ln 2 approximately.
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3b-ps-gz) p.56
- **example** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/) [§7.2.1.5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.5/), p. 31 (draft pagination); observed): 7.2.1.5 equation (21): an asymptotic series obtained by the saddle point method agrees with Stirling's approximation, derived differently in 1.2.11.2-(19).
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3b-ps-gz) p.31

## Where it is treated

| How | Section |
|---|---|
| occurs | pf3b [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/) |
| occurs | pf3b [§7.2.1.5 Generating all set partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.5/) |
| occurs | v4f3 [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f3/7.2.1.4/) |
| occurs | v4a [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1.4/) |
| occurs | v4f3 [§7.2.1.5 Generating all set partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f3/7.2.1.5/) |
| occurs | v4a [§7.2.1.5 Generating all set partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1.5/) |

## Neighbourhood

## Exercises

Exercises that the inventory's exercise-semantics records link to this concept, with what each asks. Problems and results are summarised on the exercise pages, in the inventory's own words.

| Exercise | Link | Task | Standing |
|---|---|---|---|
| pf3b [§7.2.1.4 exercise 33](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/exercises/#ex-33-about) | uses | prove, estimate | (observed) |

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err1-2e.ps.gz:56`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1-2e-ps-gz-56) | v1e2 | p. 51, new exercise | new-exercise | New exercise 24: simple bounds on n! between powers of n over e. | (observed) |
| [`err1-2e.ps.gz:131`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1-2e-ps-gz-131) | v1e2 | p. 112, new exercise | new-exercise | New exercise 8: the central binomial coefficient asymptotically, in two ways. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-pf3b-pf0a-v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/) | `research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/` | 4 observation | 12 |
| [printed-mcr-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/printed-mcr-concept-locators/) | `research/inventory/printed-mcr-concept-locators/` | 5  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`41A60`](https://zbmath.org/classification/?q=cc%3A41A60) Asymptotic approximations, asymptotic expansions (steepest descent, etc.) | broader external class | (observed) | code and label 'Asymptotic approximations, asymptotic expansions (steepest descent, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); placement is a classification judgement, one reader ([`research/inventory/missing-concept-records`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records)); basis: an asymptotic expansion; second reading 2026-12-08, [`research/crosswalk/mcr-msc-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mcr-msc-second-reader:) code and label 'Asymptotic approximations, asymptotic expansions (steepest descent, etc.)' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3b-ps-gz) p.31 (sha256 27406c17…, fetched afresh, digest checked), [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3b-ps-gz) p.56 (sha256 27406c17…, fetched afresh, digest checked): Stirling's approximation is an asymptotic estimate of the factorial, used for a lower bound on ln p(n); match judged agree (match strength remains a classification judgement) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`33B15`](https://zbmath.org/classification/?q=cc%3A33B15) Gamma, beta and polygamma functions | related | (observed) | code and label 'Gamma, beta and polygamma functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); placement is a classification judgement, one reader ([`research/inventory/missing-concept-records`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records)); basis: of the gamma function; second reading 2026-12-08, [`research/crosswalk/mcr-msc-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mcr-msc-second-reader:) code and label 'Gamma, beta and polygamma functions' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3b-ps-gz) p.31 (sha256 27406c17…, fetched afresh, digest checked): (21) approximates 1/(n-1)! and agrees with Stirling's approximation; the factorial is the gamma function at integers; match judged agree (match strength remains a classification judgement) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikidata/) | [`Q470877`](https://www.wikidata.org/wiki/Q470877) | exact match | (provisional) | Wikidata item 'Stirling's approximation' (approximation for factorials), enwiki sitelink en:Stirling's_approximation, fetched from Special:EntityData rev 2574035714 2026-12-08T13:16:53Z ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); match strength is a classification judgement: same concept |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikipedia/) | [`en:Stirling's_approximation`](https://en.wikipedia.org/wiki/Stirling's_approximation) | exact match | (provisional) | enwiki sitelink of Wikidata Q470877 ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); same match as the item: same concept |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
