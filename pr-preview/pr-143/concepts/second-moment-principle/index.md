# Second moment principle

> Pr(X > 0) >= (E X)^2/E(X^2): a lower bound on the probability that a count is positive, valid for real nonnegative X and even for X with negative values provided E X >= 0. It yields Cantelli's one-sided inequality and the Paley-Zygmund inequality.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-143/concepts/second-moment-principle/

Concept `second-moment-principle`, type theorem.

# Second moment principle

Pr(X > 0) >= (E X)^2/E(X^2): a lower bound on the probability that a count is positive, valid for real nonnegative X and even for X with negative values provided E X >= 0. It yields Cantelli's one-sided inequality and the Paley-Zygmund inequality.

- **Record**: `second-moment-principle` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/second-moment-principle.toml))
- **Type**: theorem
- **Aliases**: Pr(X > 0) >= (E X)^2 / E X^2

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-143/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-143/works/pf5a/mpr/), p. 4 (draft pagination); observed): Pr(X \> 0) \>= (E X)^2/E(X^2) for nonnegative integer-valued X.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-143/sources/#src-fasc5a-ps-gz) p.4
- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-143/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-143/works/pf5a/mpr/), p. 5 (draft pagination); observed): The bound holds for nonnegative real X (exercise 46), and for X with arbitrary negative values provided E X \>= 0 (exercise 47); see also exercise 118.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-143/sources/#src-fasc5a-ps-gz) p.5
- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-143/works/pf5a/) [§mpr, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-143/works/pf5a/mpr/exercises/), p. 16 (draft pagination); observed): For independent zero-mean X1..Xn with variances sigma_k^2 it gives the one-sided estimate Pr(X1 + ... + Xn \>= a) \<= (sum sigma_k^2)/(a^2 + sum sigma_k^2) for a \>= 0, better than Chebyshev's.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-143/sources/#src-fasc5a-ps-gz) p.16 (exercise 48)
- **proof** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-143/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-143/works/pf5a/mpr/), p. 5 (draft pagination); observed): E X^2 = E(X^2 | X \> 0) Pr(X \> 0) \>= (E(X | X \> 0))^2 Pr(X \> 0) = (E X)^2/Pr(X \> 0).
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-143/sources/#src-fasc5a-ps-gz) p.5

## Where it is treated

| How | Section |
|---|---|
| defined | pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-143/works/pf5a/mpr/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Conditional expectation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-143/concepts/conditional-expectation/) | (observed) | pf5a:mpr p.5 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-143/sources/#src-fasc5a-ps-gz)): proof by conditioning on X > 0 |
| ← required by | [Cantelli's inequality](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-143/concepts/cantelli-inequality/) | (observed) | pf5a:mpr p.34 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-143/sources/#src-fasc5a-ps-gz)): answer 48 derives it from exercise 47 |
| ← required by | [Paley-Zygmund inequality](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-143/concepts/paley-zygmund-inequality/) | (observed) | pf5a:mpr p.24 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-143/sources/#src-fasc5a-ps-gz)): exercise 118 asks for a proof from it |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

No external classifications recorded yet.
