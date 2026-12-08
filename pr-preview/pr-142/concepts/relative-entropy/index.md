# Relative entropy (Kullback-Leibler divergence)

> For distributions x and y with density rho = y/x, D(y||x) = sum y(t) lg(y(t)/x(t)): the bits of information lost when X is used to approximate Y. Nonnegative; mutual information and conditional entropy are built from it, and it sets the sample size of importance sampling.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-142/concepts/relative-entropy/

Concept `relative-entropy`, type mathematical-object.

# Relative entropy (Kullback-Leibler divergence)

For distributions x and y with density rho = y/x, D(y||x) = sum y(t) lg(y(t)/x(t)): the bits of information lost when X is used to approximate Y. Nonnegative; mutual information and conditional entropy are built from it, and it sets the sample size of importance sampling.

- **Record**: `relative-entropy` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/relative-entropy.toml))
- **Type**: mathematical-object
- **Aliases**: Kullback-Leibler divergence, D(y||x), mutual information, joint entropy

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-142/works/pf5a/) [§mpr, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-142/works/pf5a/mpr/exercises/), p. 24 (draft pagination); observed): With Pr(X = t) = x(t), Pr(Y = t) = y(t) and rho(t) = y(t)/x(t), D(y||x) = E(rho(X) lg rho(X)) = E lg rho(Y) = sum_t y(t) lg(y(t)/x(t)), with 0 lg 0 and 0 lg(0/0) taken as 0.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-142/sources/#src-fasc5a-ps-gz) p.24 (exercise 121)

### Results

- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-142/works/pf5a/) [§mpr, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-142/works/pf5a/mpr/exercises/), p. 24 (draft pagination); observed): D(y||x) \>= 0 (part b); for x uniform on an m-set it is expressed through the entropy of Y (part d); mutual information I(X,Y) = D(z||w) for the joint z and the independent product w satisfies I = H_W - H_Z, so H(X,Y) \<= H(X) + H(Y); conditioning on more variables does not increase conditional entropy (part f).
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-142/sources/#src-fasc5a-ps-gz) p.24 (exercise 121, continuing on p.25)

### Examples

- **example** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-142/works/pf5a/) [§mpr, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-142/works/pf5a/mpr/exercises/), p. 24 (draft pagination); observed): A loaded die compared with a fair die (exercise 121(a)); D(y||x) as the expected information gained by Bayesian updating between two hypotheses (exercise 123, p.25).
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-142/sources/#src-fasc5a-ps-gz) p.24 (exercises 121(a), 123)

## Where it is treated

| How | Section |
|---|---|
| defined | pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-142/works/pf5a/mpr/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Random variable](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-142/concepts/random-variable/) | (observed) | pf5a:mpr p.24 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-142/sources/#src-fasc5a-ps-gz)): defined for pairs of distributions |
| ← required by | [Importance sampling](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-142/concepts/importance-sampling/) | (observed) | pf5a:mpr p.25 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-142/sources/#src-fasc5a-ps-gz)): the sample size is governed by D(y\|\|x) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

No external classifications recorded yet.
