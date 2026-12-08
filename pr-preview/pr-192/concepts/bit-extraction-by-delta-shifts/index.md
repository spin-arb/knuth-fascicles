# Bit extraction (compress) by delta-shifts

> Gathering the bits selected by a mask into a contiguous field with d delta-shifts whose masks depend only on the selection mask (Steele).

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/bit-extraction-by-delta-shifts/

Concept `bit-extraction-by-delta-shifts`, type technique.

# Bit extraction (compress) by delta-shifts

Gathering the bits selected by a mask into a contiguous field with d delta-shifts whose masks depend only on the selection mask (Steele).

- **Record**: `bit-extraction-by-delta-shifts` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/bit-extraction-by-delta-shifts.toml))
- **Type**: technique
- **Aliases**: compress, delta-shift, bit gather, Steele's extraction

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **contract** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf1a/7.1.3/), p. 16 (draft pagination); observed): Problem (pf1a p.16, eq. (78)): given a 2^d-bit word z and a mask chi with s 1s at positions j_{s-1} \> ... \> j_0, form y = (z_{j_{s-1}} ... z_{j_0})_2, the selected bits packed at the right in order.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc1a-ps-gz) p.16

### How it works

- **method** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf1a/7.1.3/), p. 16 (draft pagination); observed): Delta-shift with mask theta (eq. (79)): x = x ^ ((x ^ (x \>\> delta)) & theta) copies bit x_{j+delta} into x_j wherever theta_j = 1. Steele: there are masks theta_0..theta_{d-1} such that 2^k-shifts for k = 0..d-1 with final y = x (eq. (80)); a bit that must travel l = (l_{d-1}..l_0)_2 places to the right moves in exactly the stages k with l_k = 1, and travelling bits never collide (exercise 69). Masks can be computed from chi in O(d^2) steps (exercise 70). Data only moves right, so shifts replace the swaps of (71).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc1a-ps-gz) p.16, p.13

### Examples

- **example** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf1a/7.1.3/), p. 17 (draft pagination); observed): Worked example d = 3, chi = (10110010)_2 (p.17). The case chi = mu0 is extraction of y from x zip y.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc1a-ps-gz) p.17

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf1a/7.1.3/) |
| defined | v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/v4f1/7.1.3/) |
| defined | v4a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/v4a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → generalises | [Perfect shuffle and the zipper function x zip y](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/perfect-shuffle/) | (observed) | pf1a p.16 (unshuffle as special case) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc1a-ps-gz)) |
| → requires | [Bitwise Boolean operations on integers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/bitwise-boolean-operations/) | (observed) | pf1a p.16 eq. (79) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc1a-ps-gz)) |
| ← specialised by | [Perfect shuffle and the zipper function x zip y](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/perfect-shuffle/) | (observed) | pf1a p.16 (extracting y is the case chi = mu0) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc1a-ps-gz)) |
| ← generalised by | [Sheep-and-goats operation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/sheep-and-goats-operation/) | (observed) | pf1a p.17 (extends (78)) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f1.textxt:74`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/errata/#err4f1-textxt-74) | [v4f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/v4f1/) | p. 161, replacement for lines 6--$\infty$ of answer 70 | new-text | Replaces the end of answer 70: when the mask computation stops, minimal masks, and historical notes on compress (Hacker's Delight, a US patent, the BESM-6 instructions). | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/classifications/msc2020/) | [`68W01`](https://zbmath.org/classification/?q=cc%3A68W01) General topics in the theory of algorithms | broader external class | (observed) | code and label 'General topics in the theory of algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.16, p.17: extracting and compressing the bits selected by a mask with delta-shifts, a word-level bit-manipulation method; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: code and label 'General topics in the theory of algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
