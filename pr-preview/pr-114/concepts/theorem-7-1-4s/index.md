# Theorem S (characterisation of sweet functions)

> A function depending on x1 is sweet iff its prime implicants are P union (x1 join Q) with P and Q sweet and independent of x1 and every member of P absorbed by some member of Q.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/concepts/theorem-7-1-4s/

Concept `theorem-7-1-4s`, type theorem.

# Theorem S (characterisation of sweet functions)

A function depending on x1 is sweet iff its prime implicants are P union (x1 join Q) with P and Q sweet and independent of x1 and every member of P absorbed by some member of Q.

- **Record**: `theorem-7-1-4s` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/theorem-7-1-4s.toml))
- **Type**: theorem

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/works/pf1b/7.1.4/), p. 54 (draft pagination); observed): A Boolean function that depends on x1 is sweet iff PI(f) = P union (x1 join Q), where P and Q are sweet families independent of x1 and every member of P is absorbed by some member of Q.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/sources/#src-fasc1b-ps-gz) p.54
- **proof** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/works/pf1b/7.1.4/), p. 54 (draft pagination); observed): Exercise 246 (via the recursion (137) for PI and the BDD recursion (136)).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/sources/#src-fasc1b-ps-gz) p.54

## Where it is treated

| How | Section |
|---|---|
| defined | pf1b [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/works/pf1b/7.1.4/) |
| defines (unit record) | v4f1 [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/works/v4f1/7.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → proves | [Sweet Boolean function](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/concepts/sweet-boolean-function/) | (observed) | pf1b p.54 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/sources/#src-fasc1b-ps-gz)) |
| → requires | [Prime implicants as a ZDD family](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/concepts/prime-implicant/) | (observed) | pf1b p.54 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/sources/#src-fasc1b-ps-gz)) |
| ← required by | [Corollary S (graph connectedness functions are sweet)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/concepts/corollary-7-1-4s/) | (observed) | pf1b p.54 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/sources/#src-fasc1b-ps-gz)) |
| ← required by | [Sweet Boolean function](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/concepts/sweet-boolean-function/) | (observed) | pf1b p.54 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/sources/#src-fasc1b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all4a-pre.ps.gz:138`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/errata/#all4a-pre-ps-gz-138) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/works/v4a/) | p. 256, line 2 of Theorem S | math | In Theorem S, x_1 is corrected to e_1 in a set-union formula. | (observed) |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/classifications/msc2020/) | [`06E30`](https://zbmath.org/classification/?q=cc%3A06E30) Boolean functions | related | (observed) | code and label 'Boolean functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07 ([`research/crosswalk/pf1b-msc-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1b-msc-second-reader)): code and label re-read in MSC_2020.csv (sha256 f7c889354c20…); class scope, parent headings and cross-references checked against the record's located content; placement agreed |
