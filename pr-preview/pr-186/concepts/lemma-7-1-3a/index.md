# Lemma 7.1.3A (bit dependence through shifts)

> In a 2-adic or broadword chain an output bit can depend on input bit q only if q <= p + max S_i, so high bits reach low bits only through right shifts.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/concepts/lemma-7-1-3a/

Concept `lemma-7-1-3a`, type theorem.

# Lemma 7.1.3A (bit dependence through shifts)

In a 2-adic or broadword chain an output bit can depend on input bit q only if q <= p + max S_i, so high bits reach low bits only through right shifts.

- **Record**: `lemma-7-1-3a` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/lemma-7-1-3a.toml))
- **Type**: theorem
- **Aliases**: Lemma A (7.1.3)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### How it works

- **method** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf1a/7.1.3/), p. 24 (draft pagination); observed): Use: high-order input bits cannot influence low-order output bits without right shifts; source of Corollaries I and W.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc1a-ps-gz) p.24

### Results

- **theorem** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf1a/7.1.3/), p. 24 (draft pagination); observed): Statement (pf1a p.24): in a 2-adic or broadword chain, bit p of x_i can depend on bit q of the input x0 only if q \<= p + max S_i. Stronger form proved by induction: if B_i = 1, only if q - p is in S_i. Reason: + and - (which force B_i \> 1) let an operand bit influence all bits to its left in the result but none to its right; shifts translate the dependence.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc1a-ps-gz) p.24

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf1a/7.1.3/) |
| defined | `v4f1:7.1.3:lemma-A` (no unit record yet) |
| defined | `v4a:7.1.3:lemma-A` (no unit record yet) |
| defines (unit record) | v4a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/v4a/7.1.3/) |
| defines (unit record) | v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/v4f1/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → proves | [Corollary 7.1.3I (functions no 2-adic chain computes)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/concepts/corollary-7-1-3i/) | (observed) | pf1a p.24 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc1a-ps-gz)) |
| → proves | [Corollary 7.1.3W (shift-free broadword chains)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/concepts/corollary-7-1-3w/) | (observed) | pf1a p.24 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc1a-ps-gz)) |
| → requires | [2-adic chains and n-bit broadword chains](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/concepts/broadword-chain/) | (observed) | pf1a p.24 (S_i, B_i of eq. (100)) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Corollary 7.1.3I (functions no 2-adic chain computes)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/concepts/corollary-7-1-3i/) | (observed) | pf1a p.24 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Corollary 7.1.3W (shift-free broadword chains)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/concepts/corollary-7-1-3w/) | (observed) | pf1a p.24 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/classifications/msc2020/) | [`68Q17`](https://zbmath.org/classification/?q=cc%3A68Q17) Computational difficulty of problems (lower bounds, completeness, difficulty of approximation, etc.) | related | (observed) | code and label 'Computational difficulty of problems (lower bounds, completeness, difficulty of approximation, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.24: Lemma A: which input bits an output bit of a chain can depend on, the basis of the lower bounds; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: code and label 'Computational difficulty of problems (lower bounds, completeness, difficulty of approximation, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
