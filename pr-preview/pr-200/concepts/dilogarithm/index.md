# Dilogarithm Li2(x)

> Li2(x) = x/1^2 + x^2/2^2 + x^3/3^2 + ...; it appears in the asymptotics of ln P(e^-t) and in Vershik's limit shapes, with the reflection identity Li2(x) + Li2(1-x) = zeta(2) - ln x ln(1-x).

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/dilogarithm/

Concept `dilogarithm`, type mathematical-object.

# Dilogarithm Li2(x)

Li2(x) = x/1^2 + x^2/2^2 + x^3/3^2 + ...; it appears in the asymptotics of ln P(e^-t) and in Vershik's limit shapes, with the reflection identity Li2(x) + Li2(1-x) = zeta(2) - ln x ln(1-x).

- **Record**: `dilogarithm` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/dilogarithm.toml))
- **Type**: mathematical-object
- **Aliases**: Li2, Euler's dilogarithm

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf3b/) [§7.2.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf3b/7.2.1.4/), p. 20 (draft pagination); observed): Exercise 25 hint: Li2(x) = sum x^k/k^2 satisfies Li2(x) + Li2(1-x) = zeta(2) - (ln x) ln(1-x).
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc3b-ps-gz) p.20

### Results

- **formula** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf3b/) [§7.2.1.4, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf3b/7.2.1.4/exercises/), p. 55 (draft pagination); observed): Answer 25: Euler's summation formula leaves the sum as Li2(e^-t)/t plus lower-order terms.
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc3b-ps-gz) p.55
- **formula** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf3b/) [§7.2.1.4, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf3b/7.2.1.4/exercises/), p. 58 (draft pagination); observed): Answer 42: Vershik's limit-shape constant c involves sqrt(Li2(t)).
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc3b-ps-gz) p.58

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
| pf3b [§7.2.1.4 exercise 25](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf3b/7.2.1.4/exercises/#ex-25-about) | uses | estimate | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-mcr-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/research/inventory/printed-mcr-concept-locators/) | `research/inventory/printed-mcr-concept-locators/` | 5  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/msc2020/) | [`33B30`](https://zbmath.org/classification/?q=cc%3A33B30) Higher logarithm functions | broader external class | (observed) | code and label 'Higher logarithm functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); placement is a classification judgement, one reader ([`research/inventory/missing-concept-records`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records)); basis: higher logarithm functions; second reading 2026-12-08, [`research/crosswalk/mcr-msc-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mcr-msc-second-reader:) code and label 'Higher logarithm functions' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc3b-ps-gz) p.20 (sha256 27406c17…, fetched afresh, digest checked): exercise 25's hint defines Li2(x) = sum x^k/k^2, a higher logarithm; match judged agree (match strength remains a classification judgement) |
