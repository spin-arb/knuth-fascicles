# Partition with restricted parts

> A partition whose parts come from a prescribed set, possibly with a bound on each multiplicity; its generating function is the product of the corresponding factors, as in counting the ways to make change.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/restricted-partition/

Concept `restricted-partition`, type mathematical-object.

# Partition with restricted parts

A partition whose parts come from a prescribed set, possibly with a bound on each multiplicity; its generating function is the product of the corresponding factors, as in counting the ways to make change.

- **Record**: `restricted-partition` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/restricted-partition.toml))
- **Type**: mathematical-object
- **Aliases**: partition into parts from a given set, making change

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **formula** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf3b/) [§7.2.1.4, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf3b/7.2.1.4/exercises/), p. 52 (draft pagination); observed): In prod_k (1 + z^k + z^2k)(1 + z^2k + z^4k)(1 + z^5k + z^10k) the coefficient of z^(10n) is 2^(n+1) - 1 and that of z^(10n-1) is 2^n (citing Polya 1956).
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc3b-ps-gz) p.52

### Examples

- **example** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf3b/) [§7.2.1.4, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf3b/7.2.1.4/exercises/), p. 52 (draft pagination); observed): Answer 11: one euro can be paid with coins of 1, 2, 5, 10, 20, 50 and 100 cents in 4563 ways, the coefficient of z^100 in 1/((1-z)(1-z^2)(1-z^5)...(1-z^100)); with at most two of each coin, in 7 ways.
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc3b-ps-gz) p.52

## Where it is treated

| How | Section |
|---|---|
| occurs | pf3b [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf3b/7.2.1.4/) |
| occurs | v4f3 [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f3/7.2.1.4/) |
| occurs | v4a [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4a/7.2.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → specialises | [Partition of an integer](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/integer-partition/) | (provisional) | classification judgement: parts limited to a set |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Exercises

Exercises that the inventory's exercise-semantics records link to this concept, with what each asks. Problems and results are summarised on the exercise pages, in the inventory's own words.

| Exercise | Link | Task | Standing |
|---|---|---|---|
| pf3b [§7.2.1.4 exercise 11](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf3b/7.2.1.4/exercises/#ex-11-about) | concerns | compute | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-mcr-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/research/inventory/printed-mcr-concept-locators/) | `research/inventory/printed-mcr-concept-locators/` | 5  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/msc2020/) | [`05A17`](https://zbmath.org/classification/?q=cc%3A05A17) Combinatorial aspects of partitions of integers | broader external class | (observed) | code and label 'Combinatorial aspects of partitions of integers' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); placement is a classification judgement, one reader ([`research/inventory/missing-concept-records`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records)); basis: partitions of integers; second reading 2026-12-08, [`research/crosswalk/mcr-msc-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mcr-msc-second-reader:) code and label 'Combinatorial aspects of partitions of integers' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc3b-ps-gz) p.18 (sha256 27406c17…, fetched afresh, digest checked), [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc3b-ps-gz) p.52 (sha256 27406c17…, fetched afresh, digest checked): exercise 11 counts partitions with parts from a coin set, with and without a bound on each multiplicity; match judged agree (match strength remains a classification judgement) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/msc2020/) | [`11P81`](https://zbmath.org/classification/?q=cc%3A11P81) Elementary theory of partitions | related | (observed) | code and label 'Elementary theory of partitions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); placement is a classification judgement, one reader ([`research/inventory/missing-concept-records`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records)); basis: elementary partition theory; second reading 2026-12-08, [`research/crosswalk/mcr-msc-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mcr-msc-second-reader:) code and label 'Elementary theory of partitions' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc3b-ps-gz) p.52 (sha256 27406c17…, fetched afresh, digest checked): answer 11's generating functions are products of the allowed factors; match judged agree (match strength remains a classification judgement) |
