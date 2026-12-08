# Chebyshev's inequality (Bienaymé-Chebyshev)

> Pr(|X - E X| >= r) <= var(X)/r^2: Markov's inequality with f(x) = (x - E X)^2. Kolmogorov's maximal inequality strengthens it for partial sums.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-143/concepts/chebyshevs-inequality/

Concept `chebyshevs-inequality`, type theorem.

# Chebyshev's inequality (Bienaymé-Chebyshev)

Pr(|X - E X| >= r) <= var(X)/r^2: Markov's inequality with f(x) = (x - E X)^2. Kolmogorov's maximal inequality strengthens it for partial sums.

- **Record**: `chebyshevs-inequality` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/chebyshevs-inequality.toml))
- **Type**: theorem
- **Aliases**: Bienaymé-Chebyshev inequality

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-143/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-143/works/pf5a/mpr/), p. 4 (draft pagination); observed): Pr(|X - E X| \>= r) \<= var(X)/r^2, the 19th-century inequality of Bienaymé and Chebyshev, obtained from Markov's inequality with f(x) = (x - E X)^2.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-143/sources/#src-fasc5a-ps-gz) p.4

### Limitations

- **limitation** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-143/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-143/works/pf5a/mpr/), p. 9 (draft pagination); observed): For a sum of independent zero-mean variables it bounds only the final partial sum; Kolmogorov's inequality gives the same bound 1 - 1/t^2 for all partial sums simultaneously.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-143/sources/#src-fasc5a-ps-gz) p.9

## Where it is treated

| How | Section |
|---|---|
| defined | pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-143/works/pf5a/mpr/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → specialises | [Markov's inequality](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-143/concepts/markovs-inequality/) | (observed) | pf5a:mpr p.4 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-143/sources/#src-fasc5a-ps-gz)): the case f(x) = (x - E X)^2 |
| → attributed-to | `person:i-j-bienayme` (no concept record yet) | (observed) | pf5a:mpr p.4 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-143/sources/#src-fasc5a-ps-gz)): Bienaymé and Chebyshev |
| → attributed-to | `person:p-l-chebyshev` (no concept record yet) | (observed) | pf5a:mpr p.4 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-143/sources/#src-fasc5a-ps-gz)): Bienaymé and Chebyshev |
| ← generalised by | [Cantelli's inequality](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-143/concepts/cantelli-inequality/) | (observed) | pf5a:mpr p.16 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-143/sources/#src-fasc5a-ps-gz)): exercise 48 calls it a better one-sided estimate than Chebyshev's |
| ← generalised by | [Kolmogorov's inequality](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-143/concepts/kolmogorovs-inequality/) | (observed) | pf5a:mpr p.9 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-143/sources/#src-fasc5a-ps-gz)): bounds every partial sum, not just the last |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

No external classifications recorded yet.
