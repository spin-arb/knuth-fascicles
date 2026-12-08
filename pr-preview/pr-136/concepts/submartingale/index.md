# Submartingale and supermartingale

> E(Z(n+1) | Z0, ..., Zn) >= Zn (sub) or <= Zn (super); a martingale is both. Convex functions of martingales are submartingales, which makes them common.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-136/concepts/submartingale/

Concept `submartingale`, type mathematical-object.

# Submartingale and supermartingale

E(Z(n+1) | Z0, ..., Zn) >= Zn (sub) or <= Zn (super); a martingale is both. Convex functions of martingales are submartingales, which makes them common.

- **Record**: `submartingale` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/submartingale.toml))
- **Type**: mathematical-object
- **Aliases**: supermartingale

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-136/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-136/works/pf5a/mpr/), p. 8 (draft pagination); observed): A submartingale satisfies E(Z(n+1) | Z0, ..., Zn) \>= Zn, a supermartingale the reverse; expectations increase (respectively decrease) with n. The names are the reverse of what one might expect.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-136/sources/#src-fasc5a-ps-gz) p.8

### Results

- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-136/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-136/works/pf5a/mpr/), p. 8 (draft pagination); observed): If Zn is a martingale and f is convex then f(Zn) is a submartingale (exercise 84): so are |Zn|, max(Zn, c), Zn^2 and e^Zn, and for positive Zn also Zn^3, 1/Zn, ln(1/Zn) and Zn ln Zn.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-136/sources/#src-fasc5a-ps-gz) p.8

## Where it is treated

| How | Section |
|---|---|
| defined | pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-136/works/pf5a/mpr/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → generalises | [Martingale](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-136/concepts/martingale/) | (observed) | pf5a:mpr p.8 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-136/sources/#src-fasc5a-ps-gz)): a martingale is both a sub- and a supermartingale |
| ← required by | [Maximal inequality](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-136/concepts/maximal-inequality/) | (observed) | pf5a:mpr p.8 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-136/sources/#src-fasc5a-ps-gz)): stated for nonnegative submartingales |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

No external classifications recorded yet.
