# Ramanujan's 1psi1 summation

> Ramanujan's bilateral identity expressing sum_n w^n prod_k (1 - b z^(k+n))/(1 - a z^(k+n)) as a ratio of infinite products; Knuth quotes it in his own words from Hardy's Ramanujan (12.12.2) as reachable by extending Zeilberger's bijection. The name 1psi1 is our classification.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/ramanujan-1psi1-summation/

Concept `ramanujan-1psi1-summation`, type theorem.

# Ramanujan's 1psi1 summation

Ramanujan's bilateral identity expressing sum_n w^n prod_k (1 - b z^(k+n))/(1 - a z^(k+n)) as a ratio of infinite products; Knuth quotes it in his own words from Hardy's Ramanujan (12.12.2) as reachable by extending Zeilberger's bijection. The name 1psi1 is our classification.

- **Record**: `ramanujan-1psi1-summation` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/ramanujan-1psi1-summation.toml))
- **Type**: theorem
- **Aliases**: Ramanujan's remarkable formula with many parameters

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf3b/) [§7.2.1.4, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf3b/7.2.1.4/exercises/), p. 54 (draft pagination); observed): Answer 18: extensions of the bijection give a combinatorial proof of the identity in the form Hardy gives as Eq. (12.12.2) of Ramanujan (1940).
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc3b-ps-gz) p.54

### History

- **history** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf3b/) [§7.2.1.4, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf3b/7.2.1.4/exercises/), p. 54 (draft pagination); observed): References: G. H. Hardy, Ramanujan (1940); D. Zeilberger, European J. Combinatorics 8 (1987); A. J. Yee.
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc3b-ps-gz) p.54

## Where it is treated

| How | Section |
|---|---|
| occurs | pf3b [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf3b/7.2.1.4/) |
| occurs | v4f3 [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/v4f3/7.2.1.4/) |
| occurs | v4a [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/v4a/7.2.1.4/) |

## Neighbourhood

## Exercises

Exercises that the inventory's exercise-semantics records link to this concept, with what each asks. Problems and results are summarised on the exercise pages, in the inventory's own words.

| Exercise | Link | Task | Standing |
|---|---|---|---|
| pf3b [§7.2.1.4 exercise 18](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf3b/7.2.1.4/exercises/#ex-18-about) | concerns | construct, prove | (provisional) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-mcr-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/research/inventory/printed-mcr-concept-locators/) | `research/inventory/printed-mcr-concept-locators/` | 5  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/msc2020/) | [`33D15`](https://zbmath.org/classification/?q=cc%3A33D15) Basic hypergeometric functions in one variable, \({}_r\phi_s\) | broader external class | (observed) | code and label 'Basic hypergeometric functions in one variable, \({}_r\phi_s\)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); placement is a classification judgement, one reader ([`research/inventory/missing-concept-records`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records)); basis: a basic hypergeometric series identity; second reading 2026-12-08, [`research/crosswalk/mcr-msc-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mcr-msc-second-reader:) code and label 'Basic hypergeometric functions in one variable, \({}_r\phi_s\)' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc3b-ps-gz) p.54 (sha256 27406c17…, fetched afresh, digest checked): answer 17 quotes Ramanujan's identity for a bilateral sum over n of w^n times ratios of products in z^(k+n), a basic hypergeometric series; match judged agree (match strength remains a classification judgement) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/msc2020/) | [`05A30`](https://zbmath.org/classification/?q=cc%3A05A30) \(q\)-calculus and related topics | related | (observed) | code and label '\(q\)-calculus and related topics' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); placement is a classification judgement, one reader ([`research/inventory/missing-concept-records`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records)); basis: q-calculus; second reading 2026-12-08, [`research/crosswalk/mcr-msc-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mcr-msc-second-reader:) code and label '\(q\)-calculus and related topics' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc3b-ps-gz) p.54 (sha256 27406c17…, fetched afresh, digest checked): the identity is a q-series identity in z; match judged agree (match strength remains a classification judgement) |
