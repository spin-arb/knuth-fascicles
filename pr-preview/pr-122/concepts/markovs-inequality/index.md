# Markov's inequality

> If f is nonnegative and at least s > 0 on a set S, then Pr(X in S) <= E f(X)/s; the general form of the basic tail bound of Section 1.2.10, from which Chebyshev's inequality and exponential (f = e^(ax)) bounds follow by choosing f.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/concepts/markovs-inequality/

Concept `markovs-inequality`, type theorem.

# Markov's inequality

If f is nonnegative and at least s > 0 on a set S, then Pr(X in S) <= E f(X)/s; the general form of the basic tail bound of Section 1.2.10, from which Chebyshev's inequality and exponential (f = e^(ax)) bounds follow by choosing f.

- **Record**: `markovs-inequality` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/markovs-inequality.toml))
- **Type**: theorem
- **Aliases**: Pr(X in S) <= E f(X)/s

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/works/pf5a/mpr/), p. 4 (draft pagination); observed): Pr(X in S) \<= E f(X)/s whenever f \>= 0 everywhere and f(x) \>= s \> 0 on S (both sides existing); with f(x) = |x|, Pr(|X| \>= m) \<= E|X|/m for m \> 0.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/sources/#src-fasc5a-ps-gz) p.4
- **proof** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/works/pf5a/mpr/), p. 4 (draft pagination); observed): E f(X) \>= Pr(X in S) s + Pr(X not in S) 0.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/sources/#src-fasc5a-ps-gz) p.4

### History

- **history** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/works/pf5a/mpr/), p. 4 (draft pagination); observed): Named because A. A. Markov treated f(x) = |x|^a in Izvestiya Imp. Akad. Nauk (6) 1 (1907), 707-716.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/sources/#src-fasc5a-ps-gz) p.4

## Where it is treated

| How | Section |
|---|---|
| defined | pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/works/pf5a/mpr/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → attributed-to | `person:a-a-markov` (no concept record yet) | (observed) | pf5a:mpr p.4 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/sources/#src-fasc5a-ps-gz)): Markov 1907 |
| ← specialised by | [Chebyshev's inequality (Bienaymé-Chebyshev)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/concepts/chebyshevs-inequality/) | (observed) | pf5a:mpr p.4 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/sources/#src-fasc5a-ps-gz)): the case f(x) = (x - E X)^2 |
| ← specialised by | [First moment principle](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/concepts/first-moment-principle/) | (observed) | pf5a:mpr p.4 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/sources/#src-fasc5a-ps-gz)): the integer-valued case of the general tail bound |
| ← required by | [Hoeffding-Azuma inequality](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/concepts/hoeffding-azuma-inequality/) | (observed) | pf5a:mpr p.20 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/sources/#src-fasc5a-ps-gz)): exercise 90(a) is Markov's inequality with f = e^(tx) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

No external classifications recorded yet.
