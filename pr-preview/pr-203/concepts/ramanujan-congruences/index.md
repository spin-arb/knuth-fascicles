# Ramanujan's congruences for p(n)

> p(n) is a multiple of 5 when n mod 5 = 4 and of 7 when n mod 7 = 5 (Ramanujan 1919); the proof in exercise 24 uses Jacobi's cube identity and B(z)^p = B(z^p) mod p.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/ramanujan-congruences/

Concept `ramanujan-congruences`, type theorem.

# Ramanujan's congruences for p(n)

p(n) is a multiple of 5 when n mod 5 = 4 and of 7 when n mod 7 = 5 (Ramanujan 1919); the proof in exercise 24 uses Jacobi's cube identity and B(z)^p = B(z^p) mod p.

- **Record**: `ramanujan-congruences` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/ramanujan-congruences.toml))
- **Type**: theorem
- **Aliases**: p(5n+4) = 0 (mod 5), p(7n+5) = 0 (mod 7)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/) [§7.2.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/), p. 20 (draft pagination); observed): Exercise 24: with A(z) = prod (1 - z^k)^4, \[z^n\] A(z) and \[z^n\] A(z) B(z)^5 are multiples of 5 when n mod 5 = 4, hence so is p(n).
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3b-ps-gz) p.20
- **formula** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/) [§7.2.1.4, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/exercises/), p. 55 (draft pagination); observed): Answer 24: Ramanujan's formulas p(5n+4)/5 = \[z^n\] P(z)^6/P(z^5) and an analogous one for p(7n+5)/7.
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3b-ps-gz) p.55

### History

- **history** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/) [§7.2.1.4, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/exercises/), p. 55 (draft pagination); observed): Proc. Cambridge Philos. Soc. 19 (1919); Atkin and Swinnerton-Dyer (1953) proved Dyson's rank conjecture.
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3b-ps-gz) p.55

## Where it is treated

| How | Section |
|---|---|
| occurs | pf3b [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/) |
| occurs | v4f3 [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f3/7.2.1.4/) |
| occurs | v4a [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Jacobi's identity for prod (1 - z^k)^3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/jacobi-cube-identity/) | (observed) | pf3b:7.2.1.4 p.55 ([fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3b-ps-gz)): used in part (a) |
| ← required by | [Dyson's rank of a partition](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/dyson-rank/) | (observed) | pf3b:7.2.1.4 p.55 ([fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3b-ps-gz)): it explains them |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Exercises

Exercises that the inventory's exercise-semantics records link to this concept, with what each asks. Problems and results are summarised on the exercise pages, in the inventory's own words.

| Exercise | Link | Task | Standing |
|---|---|---|---|
| pf3b [§7.2.1.4 exercise 24](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/exercises/#ex-24-about) | establishes | prove | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-pf3b-pf0a-v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/) | `research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/` | 4 observation | 12 |
| [printed-mcr-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/printed-mcr-concept-locators/) | `research/inventory/printed-mcr-concept-locators/` | 5  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`11P83`](https://zbmath.org/classification/?q=cc%3A11P83) Partitions; congruences and congruential restrictions | broader external class | (observed) | code and label 'Partitions; congruences and congruential restrictions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); placement is a classification judgement, one reader ([`research/inventory/missing-concept-records`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records)); basis: partition congruences; second reading 2026-12-08, [`research/crosswalk/mcr-msc-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mcr-msc-second-reader:) code and label 'Partitions; congruences and congruential restrictions' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3b-ps-gz) p.20 (sha256 27406c17…, fetched afresh, digest checked), [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3b-ps-gz) p.55 (sha256 27406c17…, fetched afresh, digest checked): exercise 24: p(n) is a multiple of 5 when n mod 5 = 4; match judged agree (match strength remains a classification judgement) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikidata/) | [`Q7288989`](https://www.wikidata.org/wiki/Q7288989) | exact match | (provisional) | Wikidata item 'Ramanujan's congruences' (some remarkable congruences for the partition function), enwiki sitelink en:Ramanujan's_congruences, fetched from Special:EntityData rev 2532770989 2026-12-08T13:16:53Z ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); match strength is a classification judgement: same concept |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikipedia/) | [`en:Ramanujan's_congruences`](https://en.wikipedia.org/wiki/Ramanujan's_congruences) | exact match | (provisional) | enwiki sitelink of Wikidata Q7288989 ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); same match as the item: same concept |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
