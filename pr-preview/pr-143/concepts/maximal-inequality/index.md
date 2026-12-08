# Maximal inequality

> For a nonnegative submartingale, Pr(max(Z0, ..., Zn) >= x) <= E Zn/x; it bounds the whole path by its endpoint. Kolmogorov's inequality is a special case.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-143/concepts/maximal-inequality/

Concept `maximal-inequality`, type theorem.

# Maximal inequality

For a nonnegative submartingale, Pr(max(Z0, ..., Zn) >= x) <= E Zn/x; it bounds the whole path by its endpoint. Kolmogorov's inequality is a special case.

- **Record**: `maximal-inequality` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/maximal-inequality.toml))
- **Type**: theorem

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-143/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-143/works/pf5a/mpr/), p. 8 (draft pagination); observed): If Zn is a nonnegative submartingale, Pr(max(Z0, Z1, ..., Zn) \>= x) \<= E Zn/x for all x \> 0; proved in exercise 86 with a suitable stopping rule.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-143/sources/#src-fasc5a-ps-gz) p.8 (statement continues on p.9)
- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-143/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-143/works/pf5a/mpr/), p. 9 (draft pagination); observed): Special cases for a martingale: Pr(max |Zk| \>= x) \<= E|Zn|/x and Pr(max Zk^2 \>= x) \<= E Zn^2/x.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-143/sources/#src-fasc5a-ps-gz) p.9

## Where it is treated

| How | Section |
|---|---|
| defined | pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-143/works/pf5a/mpr/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Submartingale and supermartingale](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-143/concepts/submartingale/) | (observed) | pf5a:mpr p.8 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-143/sources/#src-fasc5a-ps-gz)): stated for nonnegative submartingales |
| → requires | [Optional stopping principle](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-143/concepts/optional-stopping-principle/) | (observed) | pf5a:mpr p.8 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-143/sources/#src-fasc5a-ps-gz)): proved by a stopping rule (exercise 86) |
| ← specialised by | [Kolmogorov's inequality](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-143/concepts/kolmogorovs-inequality/) | (observed) | pf5a:mpr p.9 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-143/sources/#src-fasc5a-ps-gz)): the squared-martingale case of the maximal inequality |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

No external classifications recorded yet.
