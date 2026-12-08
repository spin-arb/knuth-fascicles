# Almost surely (a.s.)

> An event An depending on n holds almost surely when Pr(An) tends to 1 as n tends to infinity; MPR's asymptotic convention, abbreviated a.s. Finitely many a.s. events hold together a.s.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-121/concepts/almost-surely/

Concept `almost-surely`, type notation.

# Almost surely (a.s.)

An event An depending on n holds almost surely when Pr(An) tends to 1 as n tends to infinity; MPR's asymptotic convention, abbreviated a.s. Finitely many a.s. events hold together a.s.

- **Record**: `almost-surely` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/almost-surely.toml))
- **Type**: notation
- **Aliases**: a.s.

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-121/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-121/works/pf5a/mpr/), p. 11 (draft pagination); observed): 'An a.s.' means lim Pr(An) = 1 as n -\> infinity, equivalently Pr(not An) -\> 0; n is understood to be large.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-121/sources/#src-fasc5a-ps-gz) p.11

### Results

- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-121/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-121/works/pf5a/mpr/), p. 11 (draft pagination); observed): If An and Bn are both a.s., so is An intersect Bn, independent or not, since Pr(not Cn) \<= Pr(not An) + Pr(not Bn).
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-121/sources/#src-fasc5a-ps-gz) p.11

### Examples

- **example** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-121/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-121/works/pf5a/mpr/), p. 11 (draft pagination); observed): In n fair coin tosses, .49n \< X1 + ... + Xn \< .51n a.s.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-121/sources/#src-fasc5a-ps-gz) p.11

## Where it is treated

| How | Section |
|---|---|
| defined | pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-121/works/pf5a/mpr/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Union inequality](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-121/concepts/union-inequality/) | (observed) | pf5a:mpr p.11 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-121/sources/#src-fasc5a-ps-gz)): the combination argument is a union bound |
| ← specialised by | [Quite surely (q.s.)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-121/concepts/quite-surely/) | (observed) | pf5a:mpr p.12 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-121/sources/#src-fasc5a-ps-gz)): q.s. is a stronger form of a.s. |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

No external classifications recorded yet.
