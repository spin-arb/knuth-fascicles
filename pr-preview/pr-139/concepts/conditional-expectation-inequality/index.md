# Conditional expectation inequality (Ross)

> For X a sum of binary random variables Xj, Pr(X > 0) >= sum over j of E Xj / E(X | Xj = 1); always at least the second moment bound, and often easier to evaluate, for example to bound reliability polynomials of monotone Boolean functions from their prime implicants.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/concepts/conditional-expectation-inequality/

Concept `conditional-expectation-inequality`, type theorem.

# Conditional expectation inequality (Ross)

For X a sum of binary random variables Xj, Pr(X > 0) >= sum over j of E Xj / E(X | Xj = 1); always at least the second moment bound, and often easier to evaluate, for example to bound reliability polynomials of monotone Boolean functions from their prime implicants.

- **Record**: `conditional-expectation-inequality` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/conditional-expectation-inequality.toml))
- **Type**: theorem
- **Aliases**: Ross's conditional expectation inequality

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/pf5a/mpr/), p. 5 (draft pagination); observed): If X = X1 + ... + Xm with binary Xj, then Pr(X \> 0) \>= sum_j E Xj / E(X | Xj = 1); the right side is never smaller than (E X)^2/E(X^2) (exercise 50).
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc5a-ps-gz) p.5

### Examples

- **example** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/pf5a/mpr/), p. 5 (draft pagination); observed): Reliability of f = x1x2x3 or x2x3x4 or x4x5: with X counting the satisfied prime implicants under independent Yj with E Yj = pj, Pr(X \> 0) = f(p1, ..., p5); at every pj = 0.9 the bound is about 0.848, the second moment bound about 0.847, the true value 0.9558.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc5a-ps-gz) p.5

### History

- **history** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/pf5a/mpr/), p. 5 (draft pagination); observed): S. M. Ross, Probability, Statistics, and Optimization (Wiley, 1994), 185-190, who named it.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc5a-ps-gz) p.5

## Where it is treated

| How | Section |
|---|---|
| defined | pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/pf5a/mpr/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Reliability polynomial (multilinear representation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/concepts/reliability-polynomial/) | (observed) | pf5a:mpr p.5 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc5a-ps-gz)): approximating reliability polynomials of monotone Boolean functions |
| → attributed-to | `person:s-m-ross` (no concept record yet) | (observed) | pf5a:mpr p.5 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc5a-ps-gz)): Ross 1994 |
| → requires | [Conditional expectation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/concepts/conditional-expectation/) | (observed) | pf5a:mpr p.5 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc5a-ps-gz)): stated with E(X \| Xj = 1) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

No external classifications recorded yet.
