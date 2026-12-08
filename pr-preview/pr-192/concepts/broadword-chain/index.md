# 2-adic chains and n-bit broadword chains

> Straight-line programs of bitwise, additive and constant-shift steps on 2-adic or n-bit numbers, with shift sets and bounds that track how information can move; the model for the section's lower bounds.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/broadword-chain/

Concept `broadword-chain`, type mathematical-object.

# 2-adic chains and n-bit broadword chains

Straight-line programs of bitwise, additive and constant-shift steps on 2-adic or n-bit numbers, with shift sets and bounds that track how information can move; the model for the section's lower bounds.

- **Record**: `broadword-chain` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/broadword-chain.toml))
- **Type**: mathematical-object
- **Aliases**: 2-adic chain, broadword chain of width n, shift sets, bounds B_i

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf1a/7.1.3/), p. 23 (draft pagination); observed): A 2-adic chain is a sequence (x0, x1, ..., xr) of 2-adic integers in which each x_i (i \> 0) is x_j op x_k, c op x_k or x_j op c for earlier elements and constants, op among +, -, &, |, ^, the other bitwise Boolean operators, left and right shifts (pf1a p.23, eq. (99)); shift amounts must be positive constants, since variable shifts would make every 0-1 function of x computable in two steps ((c \>\> x) & 1). An n-bit broadword chain has the same rules with all values taken mod 2^n; information lost at the left makes it subtly different (exercise 113). Both compute f(x) = x_r from x0 = x; the question is the shortest chain for f.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc1a-ps-gz) p.23
- **definition** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf1a/7.1.3/), p. 24 (draft pagination); observed): Shift sets and bounds (eq. (100)): S0 = {0}, B0 = 1; a binary step takes S_i = S_j U S_k and B_i = M_i B_j B_k with M_i = 2 for + and -, 1 otherwise; a step with a constant keeps one operand's S and multiplies B by M_i; shifting by c translates S_i by -c or +c and keeps B. Example (eq. (101)): a 7-step 8-bit chain computing floor(x/10) for 0 \<= x \< 160 (exercise 4.4-9) with its S and B columns.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc1a-ps-gz) p.24

### How it works

- **method** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf1a/7.1.3/), p. 23 (draft pagination); observed): These quantities drive Lemma A, Lemma B and the lower bounds. mn-bit chains simulate m n-bit chains in parallel (exercise 114).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc1a-ps-gz) p.23

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf1a/7.1.3/) |
| defined | v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/v4f1/7.1.3/) |
| defined | v4a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/v4a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Bitwise Boolean operations on integers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/bitwise-boolean-operations/) | (observed) | pf1a p.23 eq. (99) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc1a-ps-gz)) |
| ← generalised by | [Basic RAM (abstract reduced-instruction-set computer)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/basic-ram/) | (observed) | pf1a p.26 (goes beyond chains: branches, tables) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Lemma 7.1.3A (bit dependence through shifts)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/lemma-7-1-3a/) | (observed) | pf1a p.24 (S_i, B_i of eq. (100)) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Lemma 7.1.3B (few output patterns when input windows are zero)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/lemma-7-1-3b/) | (observed) | pf1a p.25 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/classifications/msc2020/) | [`68Q06`](https://zbmath.org/classification/?q=cc%3A68Q06) Networks and circuits as models of computation; circuit complexity | related | (observed) | code and label 'Networks and circuits as models of computation; circuit complexity' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.23, p.24: 2-adic chains and n-bit broadword chains, straight-line programs of bitwise and arithmetic steps, the model in which the section proves its lower bounds; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: code and label 'Networks and circuits as models of computation; circuit complexity' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/classifications/msc2020/) | [`68Q17`](https://zbmath.org/classification/?q=cc%3A68Q17) Computational difficulty of problems (lower bounds, completeness, difficulty of approximation, etc.) | related | (observed) | code and label 'Computational difficulty of problems (lower bounds, completeness, difficulty of approximation, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.23, p.24: 2-adic chains and n-bit broadword chains, straight-line programs of bitwise and arithmetic steps, the model in which the section proves its lower bounds; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: code and label 'Computational difficulty of problems (lower bounds, completeness, difficulty of approximation, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/classifications/acm-ccs-2012/) | `10003752.10003777.10003781` | related | (observed) | concept 'Theory of computation → Computational complexity and cryptography → Circuit complexity' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.23, p.24: 2-adic chains and n-bit broadword chains, straight-line programs of bitwise and arithmetic steps, the model in which the section proves its lower bounds; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: concept 'Theory of computation → Computational complexity and cryptography → Circuit complexity' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement |
