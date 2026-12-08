# Coupling

> Redefining random variables from different probability spaces on one common space without changing their individual distributions, so they can be compared directly; the product space always works, but cleverer couplings use fewer events, make X <= Y whenever X is stochastically smaller, or maximise 

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-121/concepts/coupling-of-random-variables/

Concept `coupling-of-random-variables`, type technique.

# Coupling

Redefining random variables from different probability spaces on one common space without changing their individual distributions, so they can be compared directly; the product space always works, but cleverer couplings use fewer events, make X <= Y whenever X is stochastically smaller, or maximise Pr(X = Y).

- **Record**: `coupling-of-random-variables` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/coupling-of-random-variables.toml))
- **Type**: technique
- **Aliases**: coupling from the past

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-121/works/pf5a/) [§mpr, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-121/works/pf5a/mpr/exercises/), p. 22 (draft pagination); observed): X on Omega' and Y on Omega'' are coupled on Omega when Pr(X = x) = Pr'(X = x) and Pr(Y = y) = Pr''(Y = y) for all x, y; the product Omega' x Omega'' with product probabilities always works.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-121/sources/#src-fasc5a-ps-gz) p.22 (exercise 107)

### How it works

- **method** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-121/works/pf5a/) p. 42 (draft pagination); observed): 'Coupling from the past' is named in answer 103 as the technique of its part (f), in a monotone Monte Carlo setting.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-121/sources/#src-fasc5a-ps-gz) p.42 (answer 103)

### Results

- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-121/works/pf5a/) [§mpr, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-121/works/pf5a/mpr/exercises/), p. 22 (draft pagination); observed): If Pr'(X \>= n) \<= Pr''(Y \>= n) for all integers n, X and Y can be coupled so that X \<= Y always.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-121/sources/#src-fasc5a-ps-gz) p.22 (exercise 108)
- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-121/works/pf5a/) [§mpr, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-121/works/pf5a/mpr/exercises/), p. 22 (draft pagination); observed): With rk = min(pk, qk) and r = r1 + ... + rn, every coupling has Pr(X = Y) \<= r, and some coupling achieves r.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-121/sources/#src-fasc5a-ps-gz) p.22 (exercise 110, part (a) on p.23)

### Examples

- **example** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-121/works/pf5a/) [§mpr, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-121/works/pf5a/mpr/exercises/), p. 22 (draft pagination); observed): Two two-event spaces with probabilities p and q can be coupled with three events when p differs from q, and with two when p = q; three-event distributions can always be coupled with five events, and some need five.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-121/sources/#src-fasc5a-ps-gz) p.22 (exercise 107)

## Where it is treated

| How | Section |
|---|---|
| defined | pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-121/works/pf5a/mpr/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Probability space (discrete)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-121/concepts/probability-space/) | (observed) | pf5a:mpr p.22 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-121/sources/#src-fasc5a-ps-gz)): constructs a common probability space |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

No external classifications recorded yet.
