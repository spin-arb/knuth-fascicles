# Poisson summation formula

> sum_n f(n) equals sum_m of the Fourier transform of f at m, under conditions on f; Knuth uses it to prove Dedekind's functional equation for P(z) (Theorem 7.2.1.4D) and in exercises 26-27.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/concepts/poisson-summation-formula/

Concept `poisson-summation-formula`, type theorem.

# Poisson summation formula

sum_n f(n) equals sum_m of the Fourier transform of f at m, under conditions on f; Knuth uses it to prove Dedekind's functional equation for P(z) (Theorem 7.2.1.4D) and in exercises 26-27.

- **Record**: `poisson-summation-formula` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/poisson-summation-formula.toml))
- **Type**: theorem
- **Aliases**: Poisson's formula

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf3b/) [§7.2.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf3b/7.2.1.4/), p. 7 (draft pagination); observed): Stated with two alternative sufficient conditions on f; the function (27) built from ln P(e^-t) satisfies both, which proves Theorem D.
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc3b-ps-gz) p.7

### Limitations

- **limitation** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf3b/) [§7.2.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf3b/7.2.1.4/), p. 7 (draft pagination); observed): Knuth notes it is not a panacea for every summation problem.
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc3b-ps-gz) p.7

### History

- **history** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf3b/) [§7.2.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf3b/7.2.1.4/), p. 7 (draft pagination); observed): S. D. Poisson, Journal de l'Ecole Royale Polytechnique 12 (1823).
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc3b-ps-gz) p.7

## Where it is treated

| How | Section |
|---|---|
| occurs | pf3b [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf3b/7.2.1.4/) |
| occurs | v4f3 [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/v4f3/7.2.1.4/) |
| occurs | v4a [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/v4a/7.2.1.4/) |

## Neighbourhood

## Exercises

Exercises that the inventory's exercise-semantics records link to this concept, with what each asks. Problems and results are summarised on the exercise pages, in the inventory's own words.

| Exercise | Link | Task | Standing |
|---|---|---|---|
| pf3b [§7.2.1.4 exercise 26](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf3b/7.2.1.4/exercises/#ex-26-about) | uses | estimate | (observed) |
| pf3b [§7.2.1.4 exercise 27](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf3b/7.2.1.4/exercises/#ex-27-about) | uses | derive | (provisional) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-mcr-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/research/inventory/printed-mcr-concept-locators/) | `research/inventory/printed-mcr-concept-locators/` | 5  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/classifications/msc2020/) | [`42A38`](https://zbmath.org/classification/?q=cc%3A42A38) Fourier and Fourier-Stieltjes transforms and other transforms of Fourier type | broader external class | (observed) | code and label 'Fourier and Fourier-Stieltjes transforms and other transforms of Fourier type' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); placement is a classification judgement, one reader ([`research/inventory/missing-concept-records`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records)); basis: a statement about Fourier transforms; second reading 2026-12-08, [`research/crosswalk/mcr-msc-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mcr-msc-second-reader:) code and label 'Fourier and Fourier-Stieltjes transforms and other transforms of Fourier type' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc3b-ps-gz) p.7 (sha256 27406c17…, fetched afresh, digest checked): formula (25) equates a sum of f(n+theta) with a sum of Fourier integrals of f; match judged agree (match strength remains a classification judgement) |
