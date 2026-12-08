# Quite surely (q.s.)

> An event holds quite surely when the probability that it fails is superpolynomially small, O(n^-K) for every fixed K; Knuth's abbreviation q.s. Any polynomial number of q.s. events hold together q.s.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-130/concepts/quite-surely/

Concept `quite-surely`, type notation.

# Quite surely (q.s.)

An event holds quite surely when the probability that it fails is superpolynomially small, O(n^-K) for every fixed K; Knuth's abbreviation q.s. Any polynomial number of q.s. events hold together q.s.

- **Record**: `quite-surely` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/quite-surely.toml))
- **Type**: notation
- **Aliases**: q.s., superpolynomially small probability

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-130/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-130/works/pf5a/mpr/), p. 12 (draft pagination); observed): pn is superpolynomially small if pn = O(n^-K) for all fixed K; An holds quite surely (q.s.) when Pr(not An) is superpolynomially small.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-130/sources/#src-fasc5a-ps-gz) p.12

### Examples

- **example** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-130/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-130/works/pf5a/mpr/), p. 12 (draft pagination); observed): For n fair coins, Pr(heads \<= .49n) \<= e^(-.0001n) (exercise 1.2.10-21), so .49n \< X1 + ... + Xn \< .51n q.s.; if n^4 people each toss n coins, all of them land between .49n and .51n heads q.s.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-130/sources/#src-fasc5a-ps-gz) p.12

### Limitations

- **limitation** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-130/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-130/works/pf5a/mpr/), p. 12 (draft pagination); observed): Such asymptotic statements can be empty in practice: the failure bound 2 n^4 e^(-.0001n) becomes negligible only for n beyond about 700,000.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-130/sources/#src-fasc5a-ps-gz) p.12

## Where it is treated

| How | Section |
|---|---|
| defined | pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-130/works/pf5a/mpr/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → specialises | [Almost surely (a.s.)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-130/concepts/almost-surely/) | (observed) | pf5a:mpr p.12 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-130/sources/#src-fasc5a-ps-gz)): q.s. is a stronger form of a.s. |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

No external classifications recorded yet.
