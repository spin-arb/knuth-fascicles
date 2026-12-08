# Equal sum and product equation

> Solve x1 + ... + xn = x1 x2 ... xn in positive integers x1 >= ... >= xn; (n, 2, 1, ..., 1) always works, and exercise 69 finds every n < 10^9 for which it is the only solution: 2, 3, 4, 6, 24, 114, 174 and 444.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/sum-product-equation/

Concept `sum-product-equation`, type problem.

# Equal sum and product equation

Solve x1 + ... + xn = x1 x2 ... xn in positive integers x1 >= ... >= xn; (n, 2, 1, ..., 1) always works, and exercise 69 finds every n < 10^9 for which it is the only solution: 2, 3, 4, 6, 24, 114, 174 and 444.

- **Record**: `sum-product-equation` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/sum-product-equation.toml))
- **Type**: problem
- **Aliases**: x1 + ... + xn = x1...xn

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/) [§7.2.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/), p. 25 (draft pagination); observed): Exercise 69: n = 5 has the three solutions 5,2,1,1,1; 3,3,1,1,1; 2,2,2,1,1.
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3b-ps-gz) p.25

### Cost and measurements

- **data** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/) [§7.2.1.4, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/exercises/), p. 64 (draft pagination); observed): Answer 69: a sieve with a bound N = 2^30 leaves exactly 2, 3, 4, 6, 24, 114, 174 and 444, after trying 32766, 1486539, 254887, 1511, 937, 478 and 4 candidate sequences in successive groups (citing E. Trost).
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3b-ps-gz) p.64

## Where it is treated

| How | Section |
|---|---|
| occurs | pf3b [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/) |
| occurs | v4f3 [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f3/7.2.1.4/) |
| occurs | v4a [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1.4/) |

## Neighbourhood

## Exercises

Exercises that the inventory's exercise-semantics records link to this concept, with what each asks. Problems and results are summarised on the exercise pages, in the inventory's own words.

| Exercise | Link | Task | Standing |
|---|---|---|---|
| pf3b [§7.2.1.4 exercise 69](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/exercises/#ex-69-about) | concerns | compute | (provisional) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-pf3b-pf0a-v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/) | `research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/` | 4 observation | 12 |
| [printed-mcr-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/printed-mcr-concept-locators/) | `research/inventory/printed-mcr-concept-locators/` | 5  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`11D72`](https://zbmath.org/classification/?q=cc%3A11D72) Diophantine equations in many variables | broader external class | (observed) | code and label 'Diophantine equations in many variables' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); placement is a classification judgement, one reader ([`research/inventory/missing-concept-records`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records)); basis: a Diophantine equation in many variables; second reading 2026-12-08, [`research/crosswalk/mcr-msc-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mcr-msc-second-reader:) code and label 'Diophantine equations in many variables' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3b-ps-gz) p.25 (sha256 27406c17…, fetched afresh, digest checked): exercise 69 asks for positive-integer solutions of x1 + ... + xn = x1 x2 ... xn, an equation in n variables; match judged agree (match strength remains a classification judgement) |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/oeis/) | [`A033179`](https://oeis.org/A033179) | related | (provisional) | OEIS A033179 'Numbers k such that exactly one multiset of k positive integers has equal sum and product.' (revision 56, fetched 2026-12-08T13:05:56Z, [`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/oeis-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/oeis-20261208.json)); terms compared by tools/compare_oeis.py against the values stated in the record, n=1..8 8 terms agree; match strength is a classification judgement: the record's answer-69 list 2, 3, 4, 6, 24, 114, 174, 444 of n < 10^9 with only the trivial solution |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
