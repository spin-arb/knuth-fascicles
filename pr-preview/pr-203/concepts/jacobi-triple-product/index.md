# Jacobi's triple product identity

> prod_k (1 - u^k v^(k-1))(1 - u^(k-1) v^k)(1 - u^k v^k) = sum_n (-1)^n u^C(n,2) v^C(n+1,2) (equation (19)); setting u = z, v = z^2 gives Euler's pentagonal number theorem.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/jacobi-triple-product/

Concept `jacobi-triple-product`, type theorem.

# Jacobi's triple product identity

prod_k (1 - u^k v^(k-1))(1 - u^(k-1) v^k)(1 - u^k v^k) = sum_n (-1)^n u^C(n,2) v^C(n+1,2) (equation (19)); setting u = z, v = z^2 gives Euler's pentagonal number theorem.

- **Record**: `jacobi-triple-product` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/jacobi-triple-product.toml))
- **Type**: theorem
- **Aliases**: triple product identity

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **formula** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/) [§7.2.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/), p. 6 (draft pagination); observed): Equation (19), summed over all integers n; with u = z and v = z^2 the left side becomes prod (1 - z^(3k-2))(1 - z^(3k-1))(1 - z^(3k)), see exercise 5.1.1-20.
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3b-ps-gz) p.6

### History

- **history** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/) [§7.2.1.4, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/exercises/), p. 54 (draft pagination); observed): Jacobi's proof is in section 66 of Fundamenta Nova Theoriae Functionum Ellipticarum (1829).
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
| → generalises | [Euler's pentagonal number theorem](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/pentagonal-number-theorem/) | (observed) | pf3b:7.2.1.4 p.6 ([fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3b-ps-gz)): Euler's identity is the case u = z, v = z^2 |
| ← required by | [Jacobi's identity for prod (1 - z^k)^3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/jacobi-cube-identity/) | (observed) | pf3b:7.2.1.4 p.20 ([fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3b-ps-gz)): derived from (19) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Exercises

Exercises that the inventory's exercise-semantics records link to this concept, with what each asks. Problems and results are summarised on the exercise pages, in the inventory's own words.

| Exercise | Link | Task | Standing |
|---|---|---|---|
| pf3b [§7.2.1.4 exercise 23](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/exercises/#ex-23-about) | uses | prove | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-pf3b-pf0a-v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/) | `research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/` | 4 observation | 12 |
| [printed-mcr-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/printed-mcr-concept-locators/) | `research/inventory/printed-mcr-concept-locators/` | 5  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`11P84`](https://zbmath.org/classification/?q=cc%3A11P84) Partition identities; identities of Rogers-Ramanujan type | broader external class | (observed) | code and label 'Partition identities; identities of Rogers-Ramanujan type' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); placement is a classification judgement, one reader ([`research/inventory/missing-concept-records`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records)); basis: a partition identity; second reading 2026-12-08, [`research/crosswalk/mcr-msc-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mcr-msc-second-reader:) code and label 'Partition identities; identities of Rogers-Ramanujan type' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3b-ps-gz) p.6 (sha256 27406c17…, fetched afresh, digest checked): identity (19) specialises to Euler's pentagonal identity and the recurrence for p(n); match judged agree (match strength remains a classification judgement) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`11F27`](https://zbmath.org/classification/?q=cc%3A11F27) Theta series; Weil representation; theta correspondences | related | (provisional) | code and label 'Theta series; Weil representation; theta correspondences' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); placement is a classification judgement, one reader ([`research/inventory/missing-concept-records`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records)); basis: theta series; second reading 2026-12-08, [`research/crosswalk/mcr-msc-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mcr-msc-second-reader:) code and label 'Theta series; Weil representation; theta correspondences' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3b-ps-gz) p.6 (sha256 27406c17…, fetched afresh, digest checked): the pages read never mention theta series; the placement rests on knowledge not on the page; not raised: the placement's basis is not on the pages read (match strength is a classification judgement) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`05A30`](https://zbmath.org/classification/?q=cc%3A05A30) \(q\)-calculus and related topics | related | (observed) | code and label '\(q\)-calculus and related topics' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); placement is a classification judgement, one reader ([`research/inventory/missing-concept-records`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records)); basis: q-calculus; second reading 2026-12-08, [`research/crosswalk/mcr-msc-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mcr-msc-second-reader:) code and label '\(q\)-calculus and related topics' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3b-ps-gz) p.6 (sha256 27406c17…, fetched afresh, digest checked): identity (19) is a product-sum identity in powers of u and v, a q-series identity; match judged agree (match strength remains a classification judgement) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikidata/) | [`Q507393`](https://www.wikidata.org/wiki/Q507393) | exact match | (provisional) | Wikidata item 'Jacobi triple product' (mathematical identity found by Jacobi in 1829), enwiki sitelink en:Jacobi_triple_product, fetched from Special:EntityData rev 2306475166 2026-12-08T13:16:53Z ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); match strength is a classification judgement: same concept |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikipedia/) | [`en:Jacobi_triple_product`](https://en.wikipedia.org/wiki/Jacobi_triple_product) | exact match | (provisional) | enwiki sitelink of Wikidata Q507393 ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); same match as the item: same concept |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
