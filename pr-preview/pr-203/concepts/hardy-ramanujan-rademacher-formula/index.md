# Hardy-Ramanujan-Rademacher formula

> A convergent series for p(n) whose k-th term involves a modified Bessel function I_{3/2} and coefficients A_k(n); Hardy and Ramanujan found its asymptotic form (1918) and Rademacher made it convergent (1937). Equation (32) of 7.2.1.4.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/hardy-ramanujan-rademacher-formula/

Concept `hardy-ramanujan-rademacher-formula`, type theorem.

# Hardy-Ramanujan-Rademacher formula

A convergent series for p(n) whose k-th term involves a modified Bessel function I_{3/2} and coefficients A_k(n); Hardy and Ramanujan found its asymptotic form (1918) and Rademacher made it convergent (1937). Equation (32) of 7.2.1.4.

- **Record**: `hardy-ramanujan-rademacher-formula` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/hardy-ramanujan-rademacher-formula.toml))
- **Type**: theorem
- **Aliases**: Rademacher's series for p(n)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **formula** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/) [§7.2.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/), p. 8 (draft pagination); observed): p(n) = (2 pi / (24n - 1)^(3/4)) sum_{k\>=1} (A_k(n)/k) I_{3/2}((pi/k) sqrt((2/3)(n - 1/24))), equation (32), with A_k(n) given by (34).
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3b-ps-gz) p.8

### Cost and measurements

- **cost** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/) [§7.2.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/), p. 9 (draft pagination); observed): Odlyzko observed that for large n it is a near-optimal way to compute p(n) exactly.
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3b-ps-gz) p.9

### History

- **history** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/) [§7.2.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/), p. 8 (draft pagination); observed): G. H. Hardy and S. Ramanujan, Proc. London Math. Soc. (2) 17 (1918); H. Rademacher, 43 (1937).
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3b-ps-gz) p.8

## Where it is treated

| How | Section |
|---|---|
| occurs | pf3b [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/) |
| occurs | v4f3 [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f3/7.2.1.4/) |
| occurs | v4a [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Theorem 7.2.1.4D (Dedekind's functional equation for P(z))](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-2-1-4d/) | (observed) | pf3b:7.2.1.4 p.8 ([fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3b-ps-gz)): the asymptotics rest on the behaviour of P(z) near z = 1 |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Exercises

Exercises that the inventory's exercise-semantics records link to this concept, with what each asks. Problems and results are summarised on the exercise pages, in the inventory's own words.

| Exercise | Link | Task | Standing |
|---|---|---|---|
| pf3b [§7.2.1.4 exercise 28](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/exercises/#ex-28-about) | concerns | prove | (observed) |
| pf3b [§7.2.1.4 exercise 41](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/exercises/#ex-41-about) | extends | derive | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-pf3b-pf0a-v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/) | `research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/` | 4 observation | 12 |
| [printed-mcr-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/printed-mcr-concept-locators/) | `research/inventory/printed-mcr-concept-locators/` | 5  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`11P82`](https://zbmath.org/classification/?q=cc%3A11P82) Analytic theory of partitions | broader external class | (observed) | code and label 'Analytic theory of partitions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); placement is a classification judgement, one reader ([`research/inventory/missing-concept-records`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records)); basis: analytic theory of partitions; second reading 2026-12-08, [`research/crosswalk/mcr-msc-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mcr-msc-second-reader:) code and label 'Analytic theory of partitions' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3b-ps-gz) p.8 (sha256 27406c17…, fetched afresh, digest checked): formula (32) is a convergent series for p(n), extending Hardy and Ramanujan's asymptotics; match judged agree (match strength remains a classification judgement) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikidata/) | [`Q15846551`](https://www.wikidata.org/wiki/Q15846551) | related | (provisional) | Wikidata item 'partition function' (number of partitions of an integer, often used in number theory), enwiki sitelink en:Partition_function_(number_theory), fetched from Special:EntityData rev 2446794219 2026-12-08T13:16:53Z ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); match strength is a classification judgement: a formula for the partition function p(n) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikipedia/) | [`en:Partition_function_(number_theory)`](https://en.wikipedia.org/wiki/Partition_function_(number_theory)) | related | (provisional) | enwiki sitelink of Wikidata Q15846551 ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); same match as the item: a formula for the partition function p(n) |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
