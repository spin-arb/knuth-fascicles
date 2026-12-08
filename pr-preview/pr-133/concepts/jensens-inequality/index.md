# Jensen's inequality

> f(E X) <= E f(X) for f convex on an interval containing the values of X; it reduces to the definition of convexity for a two-valued X.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-133/concepts/jensens-inequality/

Concept `jensens-inequality`, type theorem.

# Jensen's inequality

f(E X) <= E f(X) for f convex on an interval containing the values of X; it reduces to the definition of convexity for a two-valued X.

- **Record**: `jensens-inequality` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/jensens-inequality.toml))
- **Type**: theorem
- **Aliases**: convex function, concave function

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-133/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-133/works/pf5a/mpr/), p. 4 (draft pagination); observed): f is convex on I (and -f concave) if f(px + qy) \<= p f(x) + q f(y) for x, y in I, p, q \>= 0, p + q = 1; equivalent to f'' \>= 0 on I when f'' exists. Examples: e^(ax) and x^(2n); for x \> 0 also x^n for every integer n (including 1/x), ln(1/x) and x ln x.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-133/sources/#src-fasc5a-ps-gz) p.4

### Results

- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-133/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-133/works/pf5a/mpr/), p. 4 (draft pagination); observed): f(E X) \<= E f(X) when f is convex on I and X takes values only in I (proof in exercise 42); hence 1/E X \<= E(1/X), ln E X \>= E ln X and (E X) ln E X \<= E(X ln X) for positive X.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-133/sources/#src-fasc5a-ps-gz) p.4

### History

- **history** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-133/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-133/works/pf5a/mpr/), p. 4 (draft pagination); observed): J. L. W. V. Jensen, Acta Mathematica 30 (1906), 175-193; earlier in TAOCP only as a hint to exercise 6.2.2-36.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-133/sources/#src-fasc5a-ps-gz) p.4

## Where it is treated

| How | Section |
|---|---|
| defined | pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-133/works/pf5a/mpr/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → attributed-to | `person:j-l-w-v-jensen` (no concept record yet) | (observed) | pf5a:mpr p.4 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-133/sources/#src-fasc5a-ps-gz)): Acta Mathematica 30 (1906) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

No external classifications recorded yet.
