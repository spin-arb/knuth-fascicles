# Euler's summation formula

> Approximates sum f(k) by the integral of f plus correction terms involving Bernoulli numbers and derivatives of f (Section 1.2.11.2); Knuth uses it, or Mellin transforms, to sharpen the estimate of ln P(e^-t).

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/concepts/euler-summation-formula/

Concept `euler-summation-formula`, type theorem.

# Euler's summation formula

Approximates sum f(k) by the integral of f plus correction terms involving Bernoulli numbers and derivatives of f (Section 1.2.11.2); Knuth uses it, or Mellin transforms, to sharpen the estimate of ln P(e^-t).

- **Record**: `euler-summation-formula` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/euler-summation-formula.toml))
- **Type**: theorem
- **Aliases**: Euler-Maclaurin summation formula

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **formula** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/pf3b/) [§7.2.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/pf3b/7.2.1.4/), p. 6 (draft pagination); observed): Better estimates of ln P(e^-t) follow from Euler's summation formula (Section 1.2.11.2) or Mellin transforms (Section 5.2.2), exercise 25.
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/sources/#src-fasc3b-ps-gz) p.6
- **formula** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/pf3b/) [§7.2.1.4, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/pf3b/7.2.1.4/exercises/), p. 55 (draft pagination); observed): Answer 25(a): it gives Li2(e^-t)/t + (1/2) ln(1/(1 - e^-t)) + O(1) for the relevant sum.
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/sources/#src-fasc3b-ps-gz) p.55

## Where it is treated

| How | Section |
|---|---|
| occurs | pf3b [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/pf3b/7.2.1.4/) |

## Neighbourhood

## Exercises

Exercises that the inventory's exercise-semantics records link to this concept, with what each asks. Problems and results are summarised on the exercise pages, in the inventory's own words.

| Exercise | Link | Task | Standing |
|---|---|---|---|
| pf3b [§7.2.1.4 exercise 25](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/pf3b/7.2.1.4/exercises/#ex-25-about) | uses | estimate | (observed) |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/classifications/msc2020/) | [`65B15`](https://zbmath.org/classification/?q=cc%3A65B15) Euler-Maclaurin formula in numerical analysis | broader external class | (provisional) | code and label 'Euler-Maclaurin formula in numerical analysis' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); placement is a classification judgement, one reader ([`research/inventory/missing-concept-records`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records)); basis: the authority's label names it |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/classifications/msc2020/) | [`41A60`](https://zbmath.org/classification/?q=cc%3A41A60) Asymptotic approximations, asymptotic expansions (steepest descent, etc.) | related | (provisional) | code and label 'Asymptotic approximations, asymptotic expansions (steepest descent, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); placement is a classification judgement, one reader ([`research/inventory/missing-concept-records`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records)); basis: used for asymptotics |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
