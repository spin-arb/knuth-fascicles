# Stirling's approximation

> n! ~ sqrt(2 pi n) (n/e)^n (1 + 1/(12n) + 1/(288n^2) - ...), derived in Section 1.2.11.2; used in 7.2.1.4 to turn a composition bound into a lower bound on p(n) and in 7.2.1.5 in the asymptotics of Bell numbers.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/concepts/stirling-approximation/

Concept `stirling-approximation`, type theorem.

# Stirling's approximation

n! ~ sqrt(2 pi n) (n/e)^n (1 + 1/(12n) + 1/(288n^2) - ...), derived in Section 1.2.11.2; used in 7.2.1.4 to turn a composition bound into a lower bound on p(n) and in 7.2.1.5 in the asymptotics of Bell numbers.

- **Record**: `stirling-approximation` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/stirling-approximation.toml))
- **Type**: theorem
- **Aliases**: Stirling's formula

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Examples

- **example** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf3b/) [§7.2.1.4, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf3b/7.2.1.4/exercises/), p. 56 (draft pagination); observed): Answer 33: with m = floor(sqrt(n)) Stirling's approximation turns the composition bound into ln p(n) \>= 2 sqrt(n) - ln n - 1/2 ln 2 approximately.
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc3b-ps-gz) p.56
- **example** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf3b/) [§7.2.1.5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf3b/7.2.1.5/), p. 31 (draft pagination); observed): 7.2.1.5 equation (21): an asymptotic series obtained by the saddle point method agrees with Stirling's approximation, derived differently in 1.2.11.2-(19).
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc3b-ps-gz) p.31

## Where it is treated

| How | Section |
|---|---|
| occurs | pf3b [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf3b/7.2.1.4/) |
| occurs | pf3b [§7.2.1.5 Generating all set partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf3b/7.2.1.5/) |

## Neighbourhood

## Exercises

Exercises that the inventory's exercise-semantics records link to this concept, with what each asks. Problems and results are summarised on the exercise pages, in the inventory's own words.

| Exercise | Link | Task | Standing |
|---|---|---|---|
| pf3b [§7.2.1.4 exercise 33](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf3b/7.2.1.4/exercises/#ex-33-about) | uses | prove, estimate | (observed) |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/classifications/msc2020/) | [`41A60`](https://zbmath.org/classification/?q=cc%3A41A60) Asymptotic approximations, asymptotic expansions (steepest descent, etc.) | broader external class | (provisional) | code and label 'Asymptotic approximations, asymptotic expansions (steepest descent, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); placement is a classification judgement, one reader ([`research/inventory/missing-concept-records`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records)); basis: an asymptotic expansion |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/classifications/msc2020/) | [`33B15`](https://zbmath.org/classification/?q=cc%3A33B15) Gamma, beta and polygamma functions | related | (provisional) | code and label 'Gamma, beta and polygamma functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); placement is a classification judgement, one reader ([`research/inventory/missing-concept-records`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records)); basis: of the gamma function |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
