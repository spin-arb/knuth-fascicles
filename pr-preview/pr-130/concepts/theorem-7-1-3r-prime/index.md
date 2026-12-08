# Theorem 7.1.3R′ (ruler function on a basic RAM)

> A basic n-bit RAM with memory n^(1-2^-e) needs at least lg lg n - e steps for the ruler function, as n grows.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-130/concepts/theorem-7-1-3r-prime/

Concept `theorem-7-1-3r-prime`, type theorem.

# Theorem 7.1.3R′ (ruler function on a basic RAM)

A basic n-bit RAM with memory n^(1-2^-e) needs at least lg lg n - e steps for the ruler function, as n grows.

- **Record**: `theorem-7-1-3r-prime` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/theorem-7-1-3r-prime.toml))
- **Type**: theorem
- **Aliases**: Theorem R' (7.1.3)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-130/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-130/works/pf1a/7.1.3/), p. 26 (draft pagination); observed): Statement (pf1a p.26): let epsilon = 2^(-e). A basic n-bit RAM with memory parameter m \<= n^(1 - epsilon) requires at least lg lg n - e steps to evaluate the ruler function rho x, as n -\> infinity.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-130/sources/#src-fasc1a-ps-gz) p.26
- **proof** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-130/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-130/works/pf1a/7.1.3/), p. 26 (draft pagination); observed): Proof sketch: with n = 2^(2^(e+f)), an omniscient observer constructs, for a suitable class of inputs that all take the same branches, shift amounts and memory addresses, a broadword chain (exercise 124), whose length is at least f by the earlier methods. The text concedes lg lg n never exceeds 6 in practice.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-130/sources/#src-fasc1a-ps-gz) p.26

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-130/works/pf1a/7.1.3/) |
| defines (unit record) | v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-130/works/v4f1/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Basic RAM (abstract reduced-instruction-set computer)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-130/concepts/basic-ram/) | (observed) | pf1a p.26 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-130/sources/#src-fasc1a-ps-gz)) |
| → generalises | [Theorem 7.1.3R (ruler function needs Omega(log log n) steps)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-130/concepts/theorem-7-1-3r/) | (observed) | pf1a p.26 (from chains to the RAM) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-130/sources/#src-fasc1a-ps-gz)) |
| → analyses | [Ruler function rho x](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-130/concepts/ruler-function/) | (observed) | pf1a p.26 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-130/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-130/classifications/msc2020/) | [`68Q17`](https://zbmath.org/classification/?q=cc%3A68Q17) Computational difficulty of problems (lower bounds, completeness, difficulty of approximation, etc.) | related | (observed) | code and label 'Computational difficulty of problems (lower bounds, completeness, difficulty of approximation, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-130/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.26: Theorem R': a lower bound on the steps a basic RAM needs for the ruler function; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: code and label 'Computational difficulty of problems (lower bounds, completeness, difficulty of approximation, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
