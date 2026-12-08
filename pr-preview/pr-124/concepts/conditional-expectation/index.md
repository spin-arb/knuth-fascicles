# Conditional expectation

> Expectation restricted to the world where an event holds, E(X | A); and, given another random variable Y, the random variable E(X | Y) whose value at w averages X over the atomic events where Y takes the value Y(w). The identity E X = E(E(X | Y)) is MPR's workhorse and the base of the martingale def

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/concepts/conditional-expectation/

Concept `conditional-expectation`, type mathematical-object.

# Conditional expectation

Expectation restricted to the world where an event holds, E(X | A); and, given another random variable Y, the random variable E(X | Y) whose value at w averages X over the atomic events where Y takes the value Y(w). The identity E X = E(E(X | Y)) is MPR's workhorse and the base of the martingale definitions.

- **Record**: `conditional-expectation` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/conditional-expectation.toml))
- **Type**: mathematical-object
- **Aliases**: E(X | Y), E(X | A)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/works/pf5a/mpr/), p. 2 (draft pagination); observed): E(X | A) = sum over w in A of X(w) Pr(w)/Pr(A) = sum over x of x Pr(X = x and A)/Pr(A); if Pr(A) = 0, E(X | A) is E X.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/sources/#src-fasc5a-ps-gz) p.2 (definition begins p.2, the Pr(A) = 0 convention p.3)
- **definition** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/works/pf5a/mpr/), p. 3 (draft pagination); observed): E(X | Y) is itself a random variable: at w it is the average of X(w') over the w' with Y(w') = Y(w); likewise for E(X | Y1, ..., Yr). For Boolean Y it does not mean E(X | Y = 1), a misreading the text warns against.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/sources/#src-fasc5a-ps-gz) p.3

### Results

- **formula** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/works/pf5a/mpr/), p. 3 (draft pagination); observed): E X = sum over y of E(X | Y = y) Pr(Y = y), written compactly as E X = E(E(X | Y)).
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/sources/#src-fasc5a-ps-gz) p.3

### Examples

- **example** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/works/pf5a/mpr/), p. 3 (draft pagination); observed): For a uniformly random bit vector X1...Xn of weight m: E(X2 | X1) = (m - X1)/(n - 1), and E(Xk | X1, ..., X(k-1)) = (m - nu(X1...X(k-1)))/(n + 1 - k) for 1 \<= k \<= n.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/sources/#src-fasc5a-ps-gz) p.3

## Where it is treated

| How | Section |
|---|---|
| defined | pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/works/pf5a/mpr/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Conditional probability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/concepts/conditional-probability/) | (observed) | pf5a:mpr p.2 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/sources/#src-fasc5a-ps-gz)): built from conditional probabilities |
| → requires | [Random variable](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/concepts/random-variable/) | (observed) | pf5a:mpr p.3 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/sources/#src-fasc5a-ps-gz)): E(X \| Y) is a random variable |
| ← required by | [Conditional expectation inequality (Ross)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/concepts/conditional-expectation-inequality/) | (observed) | pf5a:mpr p.5 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/sources/#src-fasc5a-ps-gz)): stated with E(X \| Xj = 1) |
| ← required by | [Doob martingale](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/concepts/doob-martingale/) | (observed) | pf5a:mpr p.9 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/sources/#src-fasc5a-ps-gz)): defined by E(Q \| X0, ..., Xn) |
| ← required by | [Martingale](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/concepts/martingale/) | (observed) | pf5a:mpr p.6 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/sources/#src-fasc5a-ps-gz)): defined by conditional expectations |
| ← required by | [Second moment principle](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/concepts/second-moment-principle/) | (observed) | pf5a:mpr p.5 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/sources/#src-fasc5a-ps-gz)): proof by conditioning on X > 0 |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

No external classifications recorded yet.
