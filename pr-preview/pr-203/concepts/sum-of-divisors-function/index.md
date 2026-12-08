# Sum of divisors sigma(n)

> sigma(n), the sum of the positive divisors of n; despite its irregular growth it satisfies almost the same pentagonal recurrence as p(n) (Euler), with n itself taking the place of p(0) in the exceptional terms.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/sum-of-divisors-function/

Concept `sum-of-divisors-function`, type sequence.

# Sum of divisors sigma(n)

sigma(n), the sum of the positive divisors of n; despite its irregular growth it satisfies almost the same pentagonal recurrence as p(n) (Euler), with n itself taking the place of p(0) in the exceptional terms.

- **Record**: `sum-of-divisors-function` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/sum-of-divisors-function.toml))
- **Type**: sequence
- **Aliases**: sigma(n), divisor sum

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/) [§7.2.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/), p. 19 (draft pagination); observed): Exercise 22: sigma(n) = n + 1 when n is prime and can be much larger than n when n is highly composite.
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3b-ps-gz) p.19

### Results

- **formula** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/) [§7.2.1.4, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/exercises/), p. 54 (draft pagination); observed): Answer 22: sum sigma(n) z^n = z d/dz ln P(z) = (z + 2z^2 - 5z^5 - 7z^7 + ...)/(1 - z - z^2 + z^5 + z^7 - ...), whence the recurrence sigma(n) = sigma(n-1) + sigma(n-2) - sigma(n-5) - sigma(n-7) + ...
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3b-ps-gz) p.54

### History

- **history** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/) [§7.2.1.4, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/exercises/), p. 54 (draft pagination); observed): Euler, Bibliotheque Impartiale 3 (1751).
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
| → requires | [Euler's pentagonal number theorem](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/pentagonal-number-theorem/) | (observed) | pf3b:7.2.1.4 p.54 ([fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3b-ps-gz)): the recurrence comes from Euler's product |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Exercises

Exercises that the inventory's exercise-semantics records link to this concept, with what each asks. Problems and results are summarised on the exercise pages, in the inventory's own words.

| Exercise | Link | Task | Standing |
|---|---|---|---|
| pf3b [§7.2.1.4 exercise 22](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/exercises/#ex-22-about) | concerns | prove | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-pf3b-pf0a-v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/) | `research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/` | 4 observation | 12 |
| [printed-mcr-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/printed-mcr-concept-locators/) | `research/inventory/printed-mcr-concept-locators/` | 5  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`11A25`](https://zbmath.org/classification/?q=cc%3A11A25) Arithmetic functions; related numbers; inversion formulas | broader external class | (observed) | code and label 'Arithmetic functions; related numbers; inversion formulas' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); placement is a classification judgement, one reader ([`research/inventory/missing-concept-records`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records)); basis: an arithmetic function; second reading 2026-12-08, [`research/crosswalk/mcr-msc-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mcr-msc-second-reader:) code and label 'Arithmetic functions; related numbers; inversion formulas' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3b-ps-gz) p.19 (sha256 27406c17…, fetched afresh, digest checked): exercise 22 defines sigma(n), the sum of the positive divisors of n; match judged agree (match strength remains a classification judgement) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikidata/) | [`Q915474`](https://www.wikidata.org/wiki/Q915474) | broader external class | (provisional) | Wikidata item 'divisor function' (arithmetic function related to the divisors of an integer), enwiki sitelink en:Divisor_function, fetched from Special:EntityData rev 2548026771 2026-12-08T13:16:53Z ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); match strength is a classification judgement: sigma(n) is the divisor function sigma_1 |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikipedia/) | [`en:Divisor_function`](https://en.wikipedia.org/wiki/Divisor_function) | broader external class | (provisional) | enwiki sitelink of Wikidata Q915474 ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); same match as the item: sigma(n) is the divisor function sigma_1 |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/oeis/) | [`A000203`](https://oeis.org/A000203) | exact match | (provisional) | OEIS A000203 'a(n) = sigma(n), the sum of the divisors of n. Also called sigma_1(n).' (revision 651, fetched 2026-12-08T13:05:56Z, [`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/oeis-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/oeis-20261208.json)); terms compared by tools/compare_oeis.py against tools/terms.py's computation from the record's own definition, n=1..30 30 terms agree; match strength is a classification judgement: the concept is the arithmetic function sigma(n) itself |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
