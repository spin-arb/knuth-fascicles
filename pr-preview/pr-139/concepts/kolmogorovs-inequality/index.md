# Kolmogorov's inequality

> For sums of independent zero-mean variables with total variance sigma^2, all partial sums stay below t sigma in absolute value with probability at least 1 - 1/t^2; the maximal inequality applied to the squared partial-sum martingale, strengthening Chebyshev.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/concepts/kolmogorovs-inequality/

Concept `kolmogorovs-inequality`, type theorem.

# Kolmogorov's inequality

For sums of independent zero-mean variables with total variance sigma^2, all partial sums stay below t sigma in absolute value with probability at least 1 - 1/t^2; the maximal inequality applied to the squared partial-sum martingale, strengthening Chebyshev.

- **Record**: `kolmogorovs-inequality` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/kolmogorovs-inequality.toml))
- **Type**: theorem

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/pf5a/mpr/), p. 9 (draft pagination); observed): If Zn = X1 + ... + Xn with independent Xk, E Xk = 0, var Xk = sigma_k^2 and sigma^2 = sigma_1^2 + ... + sigma_n^2, then Pr(|X1| \< t sigma, |X1 + X2| \< t sigma, ..., |X1 + ... + Xn| \< t sigma) \>= 1 - 1/t^2.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc5a-ps-gz) p.9

### History

- **history** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/pf5a/mpr/), p. 9 (draft pagination); observed): A. N. Kolmogorov, Math. Annalen 99 (1928), 309-311.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc5a-ps-gz) p.9

## Where it is treated

| How | Section |
|---|---|
| defined | pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/pf5a/mpr/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → specialises | [Maximal inequality](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/concepts/maximal-inequality/) | (observed) | pf5a:mpr p.9 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc5a-ps-gz)): the squared-martingale case of the maximal inequality |
| → generalises | [Chebyshev's inequality (Bienaymé-Chebyshev)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/concepts/chebyshevs-inequality/) | (observed) | pf5a:mpr p.9 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc5a-ps-gz)): bounds every partial sum, not just the last |
| → attributed-to | `person:a-n-kolmogorov` (no concept record yet) | (observed) | pf5a:mpr p.9 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc5a-ps-gz)): Kolmogorov 1928 |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

No external classifications recorded yet.
