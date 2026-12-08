# Combinatorial nullstellensatz

> If a polynomial has a nonzero coefficient on a monomial x1^d1...xn^dn of top total degree, and each variable ranges over a set larger than its exponent, then the polynomial is nonzero at some point of the grid; MPR states it as a lower bound on the probability that a random grid point is a non-root.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-133/concepts/combinatorial-nullstellensatz/

Concept `combinatorial-nullstellensatz`, type theorem.

# Combinatorial nullstellensatz

If a polynomial has a nonzero coefficient on a monomial x1^d1...xn^dn of top total degree, and each variable ranges over a set larger than its exponent, then the polynomial is nonzero at some point of the grid; MPR states it as a lower bound on the probability that a random grid point is a non-root.

- **Record**: `combinatorial-nullstellensatz` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/combinatorial-nullstellensatz.toml))
- **Type**: theorem
- **Aliases**: Nullstellensatz, combinatorial

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-133/works/pf5a/) [§mpr, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-133/works/pf5a/mpr/exercises/), p. 23 (draft pagination); observed): If the coefficient of x1^d1 ... xn^dn in f is nonzero, every term has degree \<= d1 + ... + dn, and |Sj| \> dj, then for independent uniform Xj in Sj, Pr(f(X1, ..., Xn) != 0) \>= (|S1| + ... + |Sn| - (d1 + ... + dn + n) + 1)/(|S1| ... |Sn|).
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-133/sources/#src-fasc5a-ps-gz) p.23 (exercise 114 (M28), hint exercise 4.6.1-16)

### Examples

- **example** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-133/works/pf5a/) [§mpr, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-133/works/pf5a/mpr/exercises/), p. 23 (draft pagination); observed): Applied to covering an m x n grid by horizontal, vertical and diagonal lines (exercise 115), and, on p.24, to show that for prime p a multigraph on n vertices with more than (p - 1)n edges has a nonempty subgraph with every degree a multiple of p (exercise 116).
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-133/sources/#src-fasc5a-ps-gz) p.23 (exercises 115-116)

## Where it is treated

| How | Section |
|---|---|
| defined | pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-133/works/pf5a/mpr/) |

## Neighbourhood

## Classifications

No external classifications recorded yet.
