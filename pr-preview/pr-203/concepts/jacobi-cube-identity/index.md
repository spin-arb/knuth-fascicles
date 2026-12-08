# Jacobi's identity for prod (1 - z^k)^3

> prod_{k>=1} (1 - z^k)^3 = 1 - 3z + 5z^3 - 7z^6 + 9z^10 - ... = sum_n (-1)^n (2n+1) z^(n(n+1)/2), another formula of Jacobi's, derived from the triple product identity.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/jacobi-cube-identity/

Concept `jacobi-cube-identity`, type theorem.

# Jacobi's identity for prod (1 - z^k)^3

prod_{k>=1} (1 - z^k)^3 = 1 - 3z + 5z^3 - 7z^6 + 9z^10 - ... = sum_n (-1)^n (2n+1) z^(n(n+1)/2), another formula of Jacobi's, derived from the triple product identity.

- **Record**: `jacobi-cube-identity` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/jacobi-cube-identity.toml))
- **Type**: theorem
- **Aliases**: Jacobi's cube identity

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **formula** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/) [§7.2.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/), p. 20 (draft pagination); observed): Exercise 23: prod (1 - z^k)^3 = sum_{n\>=0} (-1)^n (2n+1) z^(n(n+1)/2).
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3b-ps-gz) p.20
- **proof** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/) [§7.2.1.4, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/exercises/), p. 54 (draft pagination); observed): Answer 23: set u = w, v = z/w in (19), divide by 1 - w, and let w tend to 1 (legitimate for |z| \< 1 and w near 1).
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3b-ps-gz) p.54

## Where it is treated

| How | Section |
|---|---|
| occurs | pf3b [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/) |
| occurs | v4f3 [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f3/7.2.1.4/) |
| occurs | v4a [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Jacobi's triple product identity](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/jacobi-triple-product/) | (observed) | pf3b:7.2.1.4 p.20 ([fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3b-ps-gz)): derived from (19) |
| ← required by | [Ramanujan's congruences for p(n)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/ramanujan-congruences/) | (observed) | pf3b:7.2.1.4 p.55 ([fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3b-ps-gz)): used in part (a) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Exercises

Exercises that the inventory's exercise-semantics records link to this concept, with what each asks. Problems and results are summarised on the exercise pages, in the inventory's own words.

| Exercise | Link | Task | Standing |
|---|---|---|---|
| pf3b [§7.2.1.4 exercise 23](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/exercises/#ex-23-about) | establishes | prove | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-pf3b-pf0a-v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/) | `research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/` | 4 observation | 12 |
| [printed-mcr-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/printed-mcr-concept-locators/) | `research/inventory/printed-mcr-concept-locators/` | 5  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`11P84`](https://zbmath.org/classification/?q=cc%3A11P84) Partition identities; identities of Rogers-Ramanujan type | broader external class | (observed) | code and label 'Partition identities; identities of Rogers-Ramanujan type' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); placement is a classification judgement, one reader ([`research/inventory/missing-concept-records`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records)); basis: a partition identity; second reading 2026-12-08, [`research/crosswalk/mcr-msc-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mcr-msc-second-reader:) code and label 'Partition identities; identities of Rogers-Ramanujan type' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3b-ps-gz) p.20 (sha256 27406c17…, fetched afresh, digest checked): exercise 23 derives the identity from the triple product identity; match judged agree (match strength remains a classification judgement) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`11F20`](https://zbmath.org/classification/?q=cc%3A11F20) Dedekind eta function, Dedekind sums | related | (observed) | code and label 'Dedekind eta function, Dedekind sums' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); placement is a classification judgement, one reader ([`research/inventory/missing-concept-records`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records)); basis: the product is the cube of the Dedekind eta function up to a power of z; second reading 2026-12-08, [`research/crosswalk/mcr-msc-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mcr-msc-second-reader:) code and label 'Dedekind eta function, Dedekind sums' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3b-ps-gz) p.8 (sha256 27406c17…, fetched afresh, digest checked), [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3b-ps-gz) p.20 (sha256 27406c17…, fetched afresh, digest checked): p.8 records Dedekind's eta(tau) as z^(1/24)/P(z), i.e. z^(1/24) times prod (1 - z^k); exercise 23's product is the cube of that product; match judged agree (match strength remains a classification judgement) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikidata/) | [`Q507393`](https://www.wikidata.org/wiki/Q507393) | related | (provisional) | Wikidata item 'Jacobi triple product' (mathematical identity found by Jacobi in 1829), enwiki sitelink en:Jacobi_triple_product, fetched from Special:EntityData rev 2306475166 2026-12-08T13:16:53Z ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); match strength is a classification judgement: derived from the triple product identity |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikipedia/) | [`en:Jacobi_triple_product`](https://en.wikipedia.org/wiki/Jacobi_triple_product) | related | (provisional) | enwiki sitelink of Wikidata Q507393 ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); same match as the item: derived from the triple product identity |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/oeis/) | [`A010816`](https://oeis.org/A010816) | related | (provisional) | OEIS A010816 'Expansion of Product_{k>=1} (1 - x^k)^3.' (revision 116, fetched 2026-12-08T13:05:56Z, [`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/oeis-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/oeis-20261208.json)); terms compared by tools/compare_oeis.py against tools/terms.py's computation from the record's own definition, n=0..30 31 terms agree; match strength is a classification judgement: the coefficient sequence of prod (1-z^k)^3, the left side of the record's identity |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
