# Theorem S (characterisation of sweet functions)

> A function depending on x1 is sweet iff its prime implicants are P union (x1 join Q) with P and Q sweet and independent of x1 and every member of P absorbed by some member of Q.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-71/concepts/theorem-7-1-4s/

Concept `theorem-7-1-4s`, type theorem.

# Theorem S (characterisation of sweet functions)

A function depending on x1 is sweet iff its prime implicants are P union (x1 join Q) with P and Q sweet and independent of x1 and every member of P absorbed by some member of Q.

- **Record**: `theorem-7-1-4s` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/theorem-7-1-4s.toml))
- **Type**: theorem

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-71/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-71/works/pf1b/7.1.4/), p. 54 (draft pagination); observed): A Boolean function that depends on x1 is sweet iff PI(f) = P union (x1 join Q), where P and Q are sweet families independent of x1 and every member of P is absorbed by some member of Q.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-71/sources/#src-fasc1b-ps-gz) p.54
- **proof** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-71/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-71/works/pf1b/7.1.4/), p. 54 (draft pagination); observed): Exercise 246 (via the recursion (137) for PI and the BDD recursion (136)).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-71/sources/#src-fasc1b-ps-gz) p.54

## Where it is treated

| How | Section |
|---|---|
| defined | pf1b [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-71/works/pf1b/7.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → proves | [Sweet Boolean function](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-71/concepts/sweet-boolean-function/) | (observed) | pf1b p.54 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-71/sources/#src-fasc1b-ps-gz)) |
| → requires | [Prime implicants as a ZDD family](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-71/concepts/prime-implicant/) | (observed) | pf1b p.54 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-71/sources/#src-fasc1b-ps-gz)) |
| ← required by | [Corollary S (graph connectedness functions are sweet)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-71/concepts/corollary-7-1-4s/) | (observed) | pf1b p.54 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-71/sources/#src-fasc1b-ps-gz)) |
| ← required by | [Sweet Boolean function](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-71/concepts/sweet-boolean-function/) | (observed) | pf1b p.54 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-71/sources/#src-fasc1b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-71/classifications/msc2020/) | [`06E30`](https://zbmath.org/classification/?q=cc%3A06E30) Boolean functions | related | (provisional) | code and label 'Boolean functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
