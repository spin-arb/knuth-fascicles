# Cantelli's inequality

> Pr(X >= E X + a) <= var(X)/(var(X) + a^2) for a >= 0: the one-sided sharpening of Chebyshev's bound, obtained from the second moment principle and known to Chebyshev in the sum form.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/concepts/cantelli-inequality/

Concept `cantelli-inequality`, type theorem.

# Cantelli's inequality

Pr(X >= E X + a) <= var(X)/(var(X) + a^2) for a >= 0: the one-sided sharpening of Chebyshev's bound, obtained from the second moment principle and known to Chebyshev in the sum form.

- **Record**: `cantelli-inequality` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/cantelli-inequality.toml))
- **Type**: theorem
- **Aliases**: one-sided estimate

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/works/pf5a/) p. 34 (draft pagination); observed): Pr(X \>= E X + a) \<= var(X)/(var(X) + a^2) for a \>= 0; the single-variable case of the one-sided estimate of exercise 48.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/sources/#src-fasc5a-ps-gz) p.34 (answer 48)
- **proof** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/works/pf5a/) p. 34 (draft pagination); observed): Apply the extended second moment principle (exercise 47) to a - X1 - ... - Xn.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/sources/#src-fasc5a-ps-gz) p.34 (answer 48)

### History

- **history** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/works/pf5a/) p. 34 (draft pagination); observed): Cantelli, Atti del Congresso Internazionale dei Matematici 6 (Bologna, 1928), 47-59, sections 6-7; the sum form was already known to Chebyshev, J. Math. Pures et Appl. (2) 19 (1874), 157-160.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/sources/#src-fasc5a-ps-gz) p.34 (answer 48)

## Where it is treated

| How | Section |
|---|---|
| defined | pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/works/pf5a/mpr/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Second moment principle](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/concepts/second-moment-principle/) | (observed) | pf5a:mpr p.34 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/sources/#src-fasc5a-ps-gz)): answer 48 derives it from exercise 47 |
| → generalises | [Chebyshev's inequality (Bienaymé-Chebyshev)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/concepts/chebyshevs-inequality/) | (observed) | pf5a:mpr p.16 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/sources/#src-fasc5a-ps-gz)): exercise 48 calls it a better one-sided estimate than Chebyshev's |
| → attributed-to | `person:f-p-cantelli` (no concept record yet) | (observed) | pf5a:mpr p.34 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/sources/#src-fasc5a-ps-gz)): answer 48 |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

No external classifications recorded yet.
