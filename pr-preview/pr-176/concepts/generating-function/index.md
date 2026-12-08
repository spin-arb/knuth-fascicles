# Generating function

> Encode a sequence a_0, a_1, ... as the power series sum a_n z^n and count by manipulating series; the chief tool of 7.2.1.4, from Euler's P(z) = prod 1/(1 - z^k) to the multivariate series of the exercises. Knuth treats the technique itself in Section 1.2.9.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/concepts/generating-function/

Concept `generating-function`, type technique.

# Generating function

Encode a sequence a_0, a_1, ... as the power series sum a_n z^n and count by manipulating series; the chief tool of 7.2.1.4, from Euler's P(z) = prod 1/(1 - z^k) to the multivariate series of the exercises. Knuth treats the technique itself in Section 1.2.9.

- **Record**: `generating-function` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/generating-function.toml))
- **Type**: technique
- **Aliases**: ordinary generating function, power series generating function

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **formula** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/pf3b/) [§7.2.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/pf3b/7.2.1.4/), p. 5 (draft pagination); observed): Partitions of n: sum p(n) z^n = 1/((1-z)(1-z^2)(1-z^3)...) = P(z), equation (17).
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/sources/#src-fasc3b-ps-gz) p.5

### Examples

- **example** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/pf3b/) [§7.2.1.4, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/pf3b/7.2.1.4/exercises/), p. 52 (draft pagination); observed): Answer 12 proves Euler's distinct-parts/odd-parts theorem by cancelling factors in (1+z)(1+z^2)(1+z^3)... = 1/((1-z)(1-z^3)(1-z^5)...).
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/sources/#src-fasc3b-ps-gz) p.52

### History

- **history** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/pf3b/) [§7.2.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/pf3b/7.2.1.4/), p. 5 (draft pagination); observed): Euler counted partitions of various kinds through their generating functions in papers of 1741 and later.
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/sources/#src-fasc3b-ps-gz) p.5

## Where it is treated

| How | Section |
|---|---|
| occurs | pf3b [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/pf3b/7.2.1.4/) |

## Neighbourhood

## Exercises

Exercises that the inventory's exercise-semantics records link to this concept, with what each asks. Problems and results are summarised on the exercise pages, in the inventory's own words.

| Exercise | Link | Task | Standing |
|---|---|---|---|
| pf3b [§7.2.1.4 exercise 11](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/pf3b/7.2.1.4/exercises/#ex-11-about) | uses | compute | (observed) |
| pf3b [§7.2.1.4 exercise 12](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/pf3b/7.2.1.4/exercises/#ex-12-about) | uses | prove | (observed) |
| pf3b [§7.2.1.4 exercise 16](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/pf3b/7.2.1.4/exercises/#ex-16-about) | uses | derive | (observed) |
| pf3b [§7.2.1.4 exercise 29](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/pf3b/7.2.1.4/exercises/#ex-29-about) | uses | derive | (observed) |
| pf3b [§7.2.1.4 exercise 49](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/pf3b/7.2.1.4/exercises/#ex-49-about) | uses | derive, estimate | (observed) |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/classifications/msc2020/) | [`05A15`](https://zbmath.org/classification/?q=cc%3A05A15) Exact enumeration problems, generating functions | broader external class | (provisional) | code and label 'Exact enumeration problems, generating functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); placement is a classification judgement, one reader ([`research/inventory/missing-concept-records`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records)); basis: the authority's label names generating functions |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
