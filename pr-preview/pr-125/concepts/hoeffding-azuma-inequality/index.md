# Hoeffding-Azuma inequality

> If a fair sequence has each term confined to an interval [an, bn] given the past, then Pr(Y1 + ... + Yn >= x) <= exp(-2x^2 / sum (bk - ak)^2), and twice that for the absolute value; the exponential tail bound for martingales with bounded increments.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/concepts/hoeffding-azuma-inequality/

Concept `hoeffding-azuma-inequality`, type theorem.

# Hoeffding-Azuma inequality

If a fair sequence has each term confined to an interval [an, bn] given the past, then Pr(Y1 + ... + Yn >= x) <= exp(-2x^2 / sum (bk - ak)^2), and twice that for the absolute value; the exponential tail bound for martingales with bounded increments.

- **Record**: `hoeffding-azuma-inequality` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/hoeffding-azuma-inequality.toml))
- **Type**: theorem

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/works/pf5a/mpr/), p. 9 (draft pagination); observed): If Yn is fair with an \<= Yn \<= bn given Y0..Y(n-1), then Pr(Y1 + ... + Yn \>= x) \<= exp(-2x^2/((b1 - a1)^2 + ... + (bn - an)^2)); the same bound holds for \<= -x, so Pr(|Y1 + ... + Yn| \>= x) \<= 2 exp(-2x^2/sum (bk - ak)^2). The an and bn may depend on Y0..Y(n-1).
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/sources/#src-fasc5a-ps-gz) p.9
- **proof** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/works/pf5a/) [§mpr, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/works/pf5a/mpr/exercises/), p. 20 (draft pagination); observed): Exponential moment: Pr(sum \>= x) \<= E e^(t sum)/e^(tx); bound e^(yt) for y in \[-p, q\] by e^f(t) + y e^g(t), show the resulting f(t) \<= t^2/8 by Taylor's formula, multiply through the fair sequence, and optimise t.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/sources/#src-fasc5a-ps-gz) p.20 (exercise 90(a)-(f))

### History

- **history** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/works/pf5a/mpr/), p. 9 (draft pagination); observed): W. Hoeffding, J. Amer. Statistical Association 58 (1963), 13-30; K. Azuma, Tohoku Math. Journal (2) 19 (1967), 357-367.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/sources/#src-fasc5a-ps-gz) p.9

## Where it is treated

| How | Section |
|---|---|
| defined | pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/works/pf5a/mpr/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Fair sequence](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/concepts/fair-sequence/) | (observed) | pf5a:mpr p.9 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/sources/#src-fasc5a-ps-gz)): stated for fair sequences |
| → requires | [Markov's inequality](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/concepts/markovs-inequality/) | (observed) | pf5a:mpr p.20 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/sources/#src-fasc5a-ps-gz)): exercise 90(a) is Markov's inequality with f = e^(tx) |
| → attributed-to | `person:w-hoeffding` (no concept record yet) | (observed) | pf5a:mpr p.9 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/sources/#src-fasc5a-ps-gz)): Hoeffding 1963 |
| → attributed-to | `person:k-azuma` (no concept record yet) | (observed) | pf5a:mpr p.9 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/sources/#src-fasc5a-ps-gz)): Azuma 1967 |
| ← required by | [Method of bounded differences](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/concepts/method-of-bounded-differences/) | (observed) | pf5a:mpr p.10 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/sources/#src-fasc5a-ps-gz)): the bound is Hoeffding-Azuma applied to the Doob martingale |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

No external classifications recorded yet.
