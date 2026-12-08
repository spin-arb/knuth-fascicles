# z-nomial (Gaussian binomial) coefficient

> The polynomial (n choose k)_z = (1-z^n)...(1-z^(n-k+1)) / ((1-z)...(1-z^k)), the generating function of partitions fitting in a k x (n-k) box; it reduces to the binomial coefficient at z = 1.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/gaussian-binomial-coefficient/

Concept `gaussian-binomial-coefficient`, type mathematical-object.

# z-nomial (Gaussian binomial) coefficient

The polynomial (n choose k)_z = (1-z^n)...(1-z^(n-k+1)) / ((1-z)...(1-z^k)), the generating function of partitions fitting in a k x (n-k) box; it reduces to the binomial coefficient at z = 1.

- **Record**: `gaussian-binomial-coefficient` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/gaussian-binomial-coefficient.toml))
- **Type**: mathematical-object
- **Aliases**: q-nomial coefficient, Gaussian polynomial, q-binomial coefficient

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **formula** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf3b/) [§7.2.1.4, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf3b/7.2.1.4/exercises/), p. 57 (draft pagination); observed): Answer 38: partitions with exactly m parts and largest part l have generating function z^(l+m-1) times the z-nomial coefficient (l+m-2 choose m-1)_z.
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc3b-ps-gz) p.57
- **formula** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf3b/) [§7.2.1.5, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf3b/7.2.1.5/exercises/), p. 73 (draft pagination); observed): In 7.2.1.5 (answer on rook placements) q-nomial coefficients in y count free cells, giving y^((m-r)(n-r)) m!_y n!_y / ((m-r)!_y (n-r)!_y r!_y).
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc3b-ps-gz) p.73

## Where it is treated

| How | Section |
|---|---|
| occurs | pf3b [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf3b/7.2.1.4/) |
| occurs | pf3b [§7.2.1.5 Generating all set partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf3b/7.2.1.5/) |
| occurs | v4f3 [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f3/7.2.1.4/) |
| occurs | v4a [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4a/7.2.1.4/) |
| occurs | v4f3 [§7.2.1.5 Generating all set partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f3/7.2.1.5/) |
| occurs | v4a [§7.2.1.5 Generating all set partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4a/7.2.1.5/) |

## Neighbourhood

## Exercises

Exercises that the inventory's exercise-semantics records link to this concept, with what each asks. Problems and results are summarised on the exercise pages, in the inventory's own words.

| Exercise | Link | Task | Standing |
|---|---|---|---|
| pf3b [§7.2.1.4 exercise 38](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf3b/7.2.1.4/exercises/#ex-38-about) | uses | derive | (observed) |
| pf3b [§7.2.1.4 exercise 40](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf3b/7.2.1.4/exercises/#ex-40-about) | uses | derive | (observed) |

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
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/msc2020/) | [`05A30`](https://zbmath.org/classification/?q=cc%3A05A30) \(q\)-calculus and related topics | broader external class | (observed) | code and label '\(q\)-calculus and related topics' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); placement is a classification judgement, one reader ([`research/inventory/missing-concept-records`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records)); basis: q-calculus; second reading 2026-12-08, [`research/crosswalk/mcr-msc-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mcr-msc-second-reader:) code and label '\(q\)-calculus and related topics' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc3b-ps-gz) p.57 (sha256 27406c17…, fetched afresh, digest checked), [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc3b-ps-gz) p.73 (sha256 27406c17…, fetched afresh, digest checked): the z-nomial coefficients are z-analogues of binomial coefficients, as in answer 40 and Theorem C's sums; match judged agree (match strength remains a classification judgement) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/msc2020/) | [`11B65`](https://zbmath.org/classification/?q=cc%3A11B65) Binomial coefficients; factorials; \(q\)-identities | related | (observed) | code and label 'Binomial coefficients; factorials; \(q\)-identities' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); placement is a classification judgement, one reader ([`research/inventory/missing-concept-records`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records)); basis: binomial coefficients and q-identities; second reading 2026-12-08, [`research/crosswalk/mcr-msc-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mcr-msc-second-reader:) code and label 'Binomial coefficients; factorials; \(q\)-identities' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc3b-ps-gz) p.57 (sha256 27406c17…, fetched afresh, digest checked), [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc3b-ps-gz) p.73 (sha256 27406c17…, fetched afresh, digest checked): the authority's label names binomial coefficients and q-identities; answer 40 relates them to the z-nomial theorem; match judged agree (match strength remains a classification judgement) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikidata/) | [`Q5527834`](https://www.wikidata.org/wiki/Q5527834) | exact match | (provisional) | Wikidata item 'Gaussian binomial coefficient' (family of polynomials), enwiki sitelink en:Gaussian_binomial_coefficient, fetched from Special:EntityData rev 2541722380 2026-12-08T13:16:53Z ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); match strength is a classification judgement: same concept |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikipedia/) | [`en:Gaussian_binomial_coefficient`](https://en.wikipedia.org/wiki/Gaussian_binomial_coefficient) | exact match | (provisional) | enwiki sitelink of Wikidata Q5527834 ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); same match as the item: same concept |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
