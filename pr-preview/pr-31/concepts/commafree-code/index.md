# Commafree codes

> A set of n-letter codewords such that in any concatenation of codewords no codeword occurs out of phase: equivalently, for codewords x1x2x3x4 and x5x6x7x8 none of the overlapping windows x2..x5, x3..x6, x4..x7 is a codeword. Section 7.2.2 uses the four-letter case as its main vehicle for lookahead, 

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/concepts/commafree-code/

Concept `commafree-code`, type mathematical-object.

# Commafree codes

A set of n-letter codewords such that in any concatenation of codewords no codeword occurs out of phase: equivalently, for codewords x1x2x3x4 and x5x6x7x8 none of the overlapping windows x2..x5, x3..x6, x4..x7 is a codeword. Section 7.2.2 uses the four-letter case as its main vehicle for lookahead, dynamic ordering, sequential lists and reversible memory.

- **Record**: `commafree-code` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/commafree-code.toml))
- **Type**: mathematical-object
- **Aliases**: comma-free code, self-synchronizing block code

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/works/pf5b/7.2.2/), p. 9 (draft pagination); observed): Block length n = 4 over an m-letter alphabet: the code is commafree iff for any codewords x1x2x3x4 and x5x6x7x8, the words x2x3x4x5, x3x4x5x6, x4x5x6x7 are not codewords; equivalently any 7 consecutive letters of a coded message contain exactly one codeword among their four 4-letter windows.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/sources/#src-fasc5b-ps-gz) p.9

### Results

- **theorem** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/works/pf5b/7.2.2/), p. 10 (draft pagination); observed): Codewords are aperiodic (a periodic word such as 'dodo' occurs inside two copies of itself), and at most one word from each cyclic class can be used (a cyclic shift of x occurs inside xx). Hence a four-letter commafree code has at most L = (m^4 - m^2)/4 words, one per aperiodic cyclic class.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/sources/#src-fasc5b-ps-gz) p.10

### Cost and measurements

- **data** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/works/pf5b/7.2.2/), p. 17 (draft pagination); observed): m = 4 (L = 60): no commafree code reaches 60, 59 or 58 words; there are 1152 codes of 57 words that contain 0001 or 0010 (Algorithm 7.2.2C). Lee Laxdal's early program had found that 60 is impossible, reportedly that at least three classes must be omitted, and several 57-word codes (Jiggs, Canad. J. Math. 15, 1963).
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/sources/#src-fasc5b-ps-gz) pp.17-18

### Examples

- **example** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/works/pf5b/7.2.2/), p. 10 (draft pagination); observed): m = 2: L = 3 and taking the least word of each class, {0001, 0011, 0111}, works (least rotations are the prime strings of 7.2.1.1). m = 3: L = 18 and the least-word choice fails: 1112 is excluded once 0001 and 0011 are chosen; no commafree code contains both 0001 and 0011 except when m = 2.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/sources/#src-fasc5b-ps-gz) pp.10-11

### History

- **history** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/works/pf5b/7.2.2/), p. 9 (draft pagination); observed): Introduced by Crick, Griffith and Orgel (PNAS 43, 1957) in a genetic-coding context; Golomb, Gordon and Welch (Canad. J. Math. 10, 1958) treated m-letter alphabets and n-letter words and found optimum codes for all m when n = 2, 3, 5, 7, ..., 15; optimum codes for all m are now known for every odd n (exercise 37). The case n = 4 remains far from resolved.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/sources/#src-fasc5b-ps-gz) p.9

## Where it is treated

| How | Section |
|---|---|
| defined | pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/works/pf5b/7.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → exemplifies | [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/concepts/backtracking/) | (observed) | pf5b:7.2.2 pp.9-18 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/sources/#src-fasc5b-ps-gz)) |
| ← solved by | [Algorithm 7.2.2C (Four-letter commafree codes)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/concepts/algorithm-7-2-2c/) | (observed) | pf5b:7.2.2 p.17 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/sources/#src-fasc5b-ps-gz)) |
| ← approached by | [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/concepts/backtracking/) | (observed) | pf5b:7.2.2 pp.9-18 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/sources/#src-fasc5b-ps-gz)) |
| ← approached by | [Dynamic ordering of choices (minimum remaining values)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/concepts/dynamic-variable-ordering/) | (observed) | pf5b:7.2.2 pp.10-11 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/sources/#src-fasc5b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/classifications/msc2020/) | [`94A45`](https://zbmath.org/classification/?q=cc%3A94A45) | broader external class | (observed) | MSC2020 'Prefix, length-variable, comma-free codes'; code and label verified in [`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv) (msc2020); match strength is our judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/classifications/msc2020/) | [`94B50`](https://zbmath.org/classification/?q=cc%3A94B50) | related | (observed) | MSC2020 'Synchronization error-correcting codes'; code and label verified in authorities.tsv (msc2020); match strength is our judgement (Knuth's alias 'self-synchronizing block code') |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/classifications/wikidata/) | [`Q16769588`](https://www.wikidata.org/wiki/Q16769588) | exact match | (provisional) | Wikidata search API 2026-12-04: 'comma-free code', 'block code in which no concatenation of two codewords...' ([`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv)); entity not pinned |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/classifications/wikipedia/) | [`en:Comma-free_code`](https://en.wikipedia.org/wiki/Comma-free_code) | exact match | (provisional) | title judgement; verify the article exists and matches |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
