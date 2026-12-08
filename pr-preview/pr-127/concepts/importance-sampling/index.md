# Importance sampling

> Estimating E f(Y) by sampling X from a convenient distribution x and averaging rho(Xj) f(Xj), where rho = y/x weights each sample by its importance; MPR shows that about 2^D(y||x) samples are needed: c^4 2^D(y||x) samples with c > 1 give a relatively accurate estimate, and fewer than 2^D(y||x) a poo

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-127/concepts/importance-sampling/

Concept `importance-sampling`, type technique.

# Importance sampling

Estimating E f(Y) by sampling X from a convenient distribution x and averaging rho(Xj) f(Xj), where rho = y/x weights each sample by its importance; MPR shows that about 2^D(y||x) samples are needed: c^4 2^D(y||x) samples with c > 1 give a relatively accurate estimate, and fewer than 2^D(y||x) a poor one.

- **Record**: `importance-sampling` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/importance-sampling.toml))
- **Type**: technique

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-127/works/pf5a/) [§mpr, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-127/works/pf5a/mpr/exercises/), p. 25 (draft pagination); observed): With n = c^4 2^D(y||x) and c \> 1, |E(f) - En(f)| \<= ||f|| (1/c + 2 sqrt(Delta_c)), where ||f|| = (E f(Y)^2)^(1/2) and Delta_c = Pr(rho(Y) \> c^2 2^D(y||x)); with c \< 1, Pr(En(1) \>= a) \<= c^2 + (1 - Delta_c)/a for 0 \< a \< 1.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-127/sources/#src-fasc5a-ps-gz) p.25 (exercise 124; read on a 250 dpi page render)
- **formula** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-127/works/pf5a/) [§mpr, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-127/works/pf5a/mpr/exercises/), p. 25 (draft pagination); observed): E f(Y) = E(rho(X) f(X)); the estimator is En(f) = (rho(X1) f(X1) + ... + rho(Xn) f(Xn))/n with independent Xj distributed as x.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-127/sources/#src-fasc5a-ps-gz) p.25 (exercise 124 (HM22))

### Examples

- **example** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-127/works/pf5a/) [§mpr, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-127/works/pf5a/mpr/exercises/), p. 25 (draft pagination); observed): Its 'importance' rho(t) measures the X-value t relative to the Y-value t; useful when x is easy to sample and y is not.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-127/sources/#src-fasc5a-ps-gz) p.25 (exercise 124)

## Where it is treated

| How | Section |
|---|---|
| defined | pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-127/works/pf5a/mpr/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Relative entropy (Kullback-Leibler divergence)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-127/concepts/relative-entropy/) | (observed) | pf5a:mpr p.25 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-127/sources/#src-fasc5a-ps-gz)): the sample size is governed by D(y\|\|x) |
| ← specialised by | [Monte Carlo estimation of backtrack cost](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-127/concepts/backtrack-cost-estimation/) | (observed) | pf5b:7.2.2 p.26: 'special cases of so-called importance sampling' ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-127/sources/#src-fasc5b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

No external classifications recorded yet.
