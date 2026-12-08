# Method of bounded differences

> If changing any one independent input of a function Q changes Q by at most cn, the Doob martingale of Q has bounded increments, so Hoeffding-Azuma gives Pr(Q - E Q >= x) <= exp(-2x^2/sum cn^2). It proves concentration even when E Q is unknown, as for bin packing.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-127/concepts/method-of-bounded-differences/

Concept `method-of-bounded-differences`, type technique.

# Method of bounded differences

If changing any one independent input of a function Q changes Q by at most cn, the Doob martingale of Q has bounded increments, so Hoeffding-Azuma gives Pr(Q - E Q >= x) <= exp(-2x^2/sum cn^2). It proves concentration even when E Q is unknown, as for bin packing.

- **Record**: `method-of-bounded-differences` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/method-of-bounded-differences.toml))
- **Type**: technique
- **Aliases**: Lipschitz condition in a coordinate

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-127/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-127/works/pf5a/mpr/), p. 10 (draft pagination); observed): If Q(x1, ..., xt) satisfies a Lipschitz condition in each coordinate n, |change in Q when xn alone changes| \<= cn, and the Xn are independent, then for the Doob martingale Pr(Y1 + ... + Yt \>= x) \<= exp(-2x^2/(c1^2 + ... + ct^2)).
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-127/sources/#src-fasc5a-ps-gz) p.10

### Examples

- **example** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-127/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-127/works/pf5a/mpr/), p. 10 (draft pagination); observed): Empty lists after hashing t objects into m lists change by at most 1 per object, so the number of empty lists exceeds (m - 1)^t/m^(t-1) + sqrt(t ln f(t)) with probability at most 1/f(t)^2, and likewise below.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-127/sources/#src-fasc5a-ps-gz) p.10
- **example** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-127/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-127/works/pf5a/mpr/), p. 11 (draft pagination); observed): Bin packing (NP-complete to evaluate; Garey and Johnson, SICOMP 4 (1975)) of t independent sizes into bins of capacity m satisfies the condition with cn = 1, so the optimum is tightly concentrated around its unknown mean; for identically distributed sizes the means are subadditive, so beta_t/t tends to a limit (answer 2.5-39).
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-127/sources/#src-fasc5a-ps-gz) p.11 (the example begins p.10)

### History

- **history** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-127/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-127/works/pf5a/mpr/), p. 10 (draft pagination); observed): The bin-packing example is due to C. McDiarmid, London Math. Soc. Lecture Notes 141 (1989), 148-188, section 8(a); the Lipschitz name echoes R. Lipschitz, Crelle 63 (1864), 296-308.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-127/sources/#src-fasc5a-ps-gz) p.10

## Where it is treated

| How | Section |
|---|---|
| defined | pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-127/works/pf5a/mpr/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Hoeffding-Azuma inequality](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-127/concepts/hoeffding-azuma-inequality/) | (observed) | pf5a:mpr p.10 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-127/sources/#src-fasc5a-ps-gz)): the bound is Hoeffding-Azuma applied to the Doob martingale |
| → requires | [Doob martingale](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-127/concepts/doob-martingale/) | (observed) | pf5a:mpr p.10 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-127/sources/#src-fasc5a-ps-gz)): uses the Doob martingale of Q |
| → attributed-to | `person:c-mcdiarmid` (no concept record yet) | (observed) | pf5a:mpr p.10 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-127/sources/#src-fasc5a-ps-gz)): McDiarmid 1989 |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

No external classifications recorded yet.
