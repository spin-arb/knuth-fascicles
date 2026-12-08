# Commafree codes

> A set of n-letter codewords such that in any concatenation of codewords no codeword occurs out of phase: equivalently, for codewords x1x2x3x4 and x5x6x7x8 none of the overlapping windows x2..x5, x3..x6, x4..x7 is a codeword. Section 7.2.2 uses the four-letter case as its main vehicle for lookahead, 

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/concepts/commafree-code/

Concept `commafree-code`, type mathematical-object.

# Commafree codes

A set of n-letter codewords such that in any concatenation of codewords no codeword occurs out of phase: equivalently, for codewords x1x2x3x4 and x5x6x7x8 none of the overlapping windows x2..x5, x3..x6, x4..x7 is a codeword. Section 7.2.2 uses the four-letter case as its main vehicle for lookahead, dynamic ordering, sequential lists and reversible memory.

- **Record**: `commafree-code` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/commafree-code.toml))
- **Type**: mathematical-object
- **Aliases**: comma-free code, self-synchronizing block code

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf5b/7.2.2/), p. 9 (draft pagination); observed): Block length n = 4 over an m-letter alphabet: the code is commafree iff for any codewords x1x2x3x4 and x5x6x7x8, the words x2x3x4x5, x3x4x5x6, x4x5x6x7 are not codewords; equivalently any 7 consecutive letters of a coded message contain exactly one codeword among their four 4-letter windows.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc5b-ps-gz) p.9

### How it works

- **construction** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf5b/) [§7.2.2, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf5b/7.2.2/exercises/), p. 29 (draft pagination); observed): Eastman (IEEE Trans. IT-11, 1965): for any odd block length n and any alphabet, choosing from each aperiodic cyclic class the shift found by repeatedly factoring the periodic sequence into dips (z1 \>= ... \>= z(k-1) \< zk) and keeping only boundaries before odd-length dips gives a commafree code with one word per class, hence of maximum size. Each round at least triples substring length, so at most floor(log3 n) rounds; the bound is attained by binary words built as a(e+1) = a(e)a(e)b(e), b(e+1) = a(e)b(e)b(e). The answer implements it as Algorithm O; Scholtz (IT-15, 1969) characterised the same codewords differently.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc5b-ps-gz) exercise 37 p.29; answer p.41

### Results

- **theorem** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf5b/7.2.2/), p. 10 (draft pagination); observed): Codewords are aperiodic (a periodic word such as 'dodo' occurs inside two copies of itself), and at most one word from each cyclic class can be used (a cyclic shift of x occurs inside xx). Hence a four-letter commafree code has at most L = (m^4 - m^2)/4 words, one per aperiodic cyclic class.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc5b-ps-gz) p.10
- **theorem** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf5b/) [§7.2.2, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf5b/7.2.2/exercises/), p. 29 (draft pagination); observed): Block length 2: a code over m letters is a digraph with an arc a -\> b per codeword ab, and it is commafree iff the digraph has no oriented path of length 3. The most arcs in an m-vertex digraph without oriented paths of length r come from layering vertices into r classes as equally as possible; for r = 3 the maximum is floor(m^2/3).
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc5b-ps-gz) exercise 36 p.29; answer p.41

### Cost and measurements

- **data** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf5b/7.2.2/), p. 17 (draft pagination); observed): m = 4 (L = 60): no commafree code reaches 60, 59 or 58 words; there are 1152 codes of 57 words that contain 0001 or 0010 (Algorithm 7.2.2C). Lee Laxdal's early program had found that 60 is impossible, reportedly that at least three classes must be omitted, and several 57-word codes (Jiggs, Canad. J. Math. 15, 1963).
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc5b-ps-gz) pp.17-18
- **data** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf5b/) [§7.2.2, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf5b/7.2.2/exercises/), p. 30 (draft pagination); observed): Binary commafree codes with one codeword per aperiodic cyclic class exist for all odd n (Eastman) and for n = 2, 4, 6, 8, 10 (Niho 1973 for 10), but not for n = 12: encoded in CNF (4020 variables, 175 million clauses), split into seven subproblems and refuted by Algorithm 7.2.2.2C in about 86 teramems (n = 10: 990 variables, 8.6 million clauses, 10.5 gigamems). The maximum size for n = 12 is unknown.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc5b-ps-gz) exercise 46 p.30; answer p.43
- **data** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf5b/) [§7.2.2, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf5b/7.2.2/exercises/), p. 30 (draft pagination); observed): Maximum four-letter commafree codes up to permuting letters and left-right reflection: m = 2, 28 codes of size 3 in 8 classes; m = 3, 144 codes of size 18 in 12 classes; m = 4, 2304 codes of size 57 in 48 classes. Algorithm 7.2.2C finds half of each count (those containing 0001 or 0010).
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc5b-ps-gz) exercise 47 p.30; answer p.43

### Examples

- **example** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf5b/7.2.2/), p. 10 (draft pagination); observed): m = 2: L = 3 and taking the least word of each class, {0001, 0011, 0111}, works (least rotations are the prime strings of 7.2.1.1). m = 3: L = 18 and the least-word choice fails: 1112 is excluded once 0001 and 0011 are chosen; no commafree code contains both 0001 and 0011 except when m = 2.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc5b-ps-gz) pp.10-11

### Limitations

- **limitation** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf5b/) [§7.2.2, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf5b/7.2.2/exercises/), p. 30 (draft pagination); observed): Open: the maximum size of a four-letter commafree code on 5 letters (Algorithm 7.2.2C too slow on one machine), and of a six-letter code on 3 letters, where a SAT solver shows the class bound of 116 is not attained.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc5b-ps-gz) exercise 48 p.30; answer p.44

### History

- **history** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf5b/7.2.2/), p. 9 (draft pagination); observed): Introduced by Crick, Griffith and Orgel (PNAS 43, 1957) in a genetic-coding context; Golomb, Gordon and Welch (Canad. J. Math. 10, 1958) treated m-letter alphabets and n-letter words and found optimum codes for all m when n = 2, 3, 5, 7, ..., 15; optimum codes for all m are now known for every odd n (exercise 37). The case n = 4 remains far from resolved.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc5b-ps-gz) p.9

## Where it is treated

| How | Section |
|---|---|
| defined | pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf5b/7.2.2/) |
| defined | v4f5 [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/v4f5/7.2.2/) |
| defined | v4b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/v4b/7.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → exemplifies | [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/concepts/backtracking/) | (observed) | pf5b:7.2.2 pp.9-18 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc5b-ps-gz)) |
| → reduces-to | [Satisfiability (SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/concepts/satisfiability-problem/) | (observed) | pf5b:7.2.2 exercise 46, answer p.43: the one-word-per-class question is encoded in CNF and given to Algorithm 7.2.2.2C ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc5b-ps-gz)) |
| ← solved by | [Algorithm 7.2.2C (Four-letter commafree codes)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/concepts/algorithm-7-2-2c/) | (observed) | pf5b:7.2.2 p.17 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc5b-ps-gz)) |
| ← approached by | [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/concepts/backtracking/) | (observed) | pf5b:7.2.2 pp.9-18 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc5b-ps-gz)) |
| ← approached by | [Dynamic ordering of choices](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/concepts/dynamic-variable-ordering/) | (observed) | pf5b:7.2.2 pp.10-11 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc5b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f5.textxt:102`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/errata/#err4f5-textxt-102) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/v4f5/) | p. 211, line 7 of answer 37 | math | Answer 37, line 7: corrects the recurrence for b_{e+1} (b_e a_e b_e). | (observed) |
| [`err4f5.textxt:103`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/errata/#err4f5-textxt-103) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/v4f5/) | p. 211, line 1 of step O3 | typo | Answer 37, step O3: removes a stray space in less(j-1). | (observed) |
| [`err4f5.textxt:104`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/errata/#err4f5-textxt-104) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/v4f5/) | p. 211, in step O4 | algorithm | Answer 37, step O4: index j becomes i in two assignments. | (observed) |
| [`err4f5.textxt:105`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/errata/#err4f5-textxt-105) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/v4f5/) | p. 211, line 3 of step O5 | algorithm | Answer 37, step O5: the loop bound n becomes 2n. | (observed) |
| [`err4f5.textxt:106`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/errata/#err4f5-textxt-106) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/v4f5/) | p. 212, line 2 of answer 38 | math | Answer 38, line 2: z_2 becomes z_{k-1}. | (observed) |
| [`err4f5.textxt:107`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/errata/#err4f5-textxt-107) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/v4f5/) | p. 212, line 1 of answer 44 | algorithm | Answer 44, line 1: an initial value m+1 becomes 5. | (observed) |
| [`err4f5.textxt:108`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/errata/#err4f5-textxt-108) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/v4f5/) | p. 213, line $-5$ of answer 45 | algorithm | Answer 45, line -5: a jump target C6 becomes C5. | (observed) |
| [`err4f5.textxt:109`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/errata/#err4f5-textxt-109) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/v4f5/) | p. 213, replacement for last paragraph of answer 46 | history | Answer 46: new last paragraph reporting Windsor's 2021 SAT-solver binary commafree code for n=12 missing one cycle class. | (observed) |
| [`err4f5.textxt:110`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/errata/#err4f5-textxt-110) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/v4f5/) | p. 213, line 8 of answer 47 | math | Answer 47, line 8: corrects one codeword in a listed code (2201 becomes 1102). | (observed) |
| [`err4f5.textxt:111`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/errata/#err4f5-textxt-111) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/v4f5/) | p. 214, replacement for answer 48 | answer | Replaces answer 48: Algorithm C is too slow, but Windsor's 2021 SAT computation found a size-139 code and ruled out 140 (and an optimum ternary n=6 code of 113). | (observed) |
| [`err4f5.textxt:20`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/errata/#err4f5-textxt-20) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/v4f5/) | p. 35, lines $-19$ and $-17$ | wording | Commafree codes: 'words' becomes 'codewords' and 'words of the set' becomes 'strings of the set' (lines -19 and -17). | (observed) |
| [`err4f5.textxt:21`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/errata/#err4f5-textxt-21) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/v4f5/) | p. 36, lines 2 and 3 | wording | Commafree codes: 'word(s)' becomes 'string(s)' on lines 2-3, including 'aperiodic strings'. | (observed) |
| [`err4f5.textxt:22`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/errata/#err4f5-textxt-22) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/v4f5/) | p. 37, line 15 | math | Qualifies a nonexistence statement: no commafree code of length (m^4-m^2)/4, i.e. of maximum size. | (observed) |
| [`err4f5.textxt:23`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/errata/#err4f5-textxt-23) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/v4f5/) | p. 39, new copy for two lines after {\eq(23)} | bibliography | After equation (23): adds that the data-structuring technique is called a sparse-set representation, citing Briggs and Torczon (1993). | (observed) |
| [`err4f5.textxt:24`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/errata/#err4f5-textxt-24) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/v4f5/) | p. 39, line 10 | wording | Qualifies a statement to commafree codes 'of maximum length'. | (observed) |
| [`err4f5.textxt:25`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/errata/#err4f5-textxt-25) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/v4f5/) | p. 40, line 5 after the table | math | Line 5 after the table of memory offsets: adds an S3OFF term and corrects the CLOFF formula to include a factor 4. | (observed) |
| [`err4f5.textxt:26`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/errata/#err4f5-textxt-26) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/v4f5/) | p. 43, line 2 | algorithm | Corrects the stated consequence: we mustn't proceed, rather than we must backtrack. | (observed) |
| [`err4f5.textxt:27`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/errata/#err4f5-textxt-27) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/v4f5/) | p. 44, line 2 of step C6 | algorithm | Algorithm C step C6: the update of f is an increment, not a decrement. | (observed) |
| [`err4f5.textxt:36`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/errata/#err4f5-textxt-36) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/v4f5/) | p. 56, new rating for exercise 46 | exercise | Exercise 46: rating raised from M30 to M35. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-2-2-backtracking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/research/crosswalk/wikidata-oeis-7-2-2-backtracking/) | `research/crosswalk/wikidata-oeis-7-2-2-backtracking/` | 5 observation, 1 obstruction | 7 |
| [concepts-backtracking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/research/inventory/concepts-backtracking/) | `research/inventory/concepts-backtracking/` | 2 observation, 1 operation, 1 obstruction, 1 conjecture | – |
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/classifications/msc2020/) | [`94A45`](https://zbmath.org/classification/?q=cc%3A94A45) Prefix, length-variable, comma-free codes | broader external class | (observed) | MSC2020 'Prefix, length-variable, comma-free codes'; code and label verified in [`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv) (msc2020); match strength is our judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/classifications/msc2020/) | [`94B50`](https://zbmath.org/classification/?q=cc%3A94B50) Synchronization error-correcting codes | related | (observed) | MSC2020 'Synchronization error-correcting codes'; code and label verified in authorities.tsv (msc2020); match strength is our judgement (Knuth's alias 'self-synchronizing block code') |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/classifications/wikidata/) | [`Q16769588`](https://www.wikidata.org/wiki/Q16769588) | exact match | (observed) | item Q16769588, comma-free code: block code in which no concatenation of two codewords contains a valid codeword that overlaps both (enwiki 'Comma-free code', rev 2393742624), in the saved Special:EntityData answer ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); basis read on pf5b ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc5b-ps-gz), sha256 0e8695be…) p.9: a set of codewords such that no codeword occurs out of phase in a concatenation, also called a self-synchronizing block code; Crick-Griffith-Orgel and Golomb-Gordon-Welch's general m-letter, n-letter case; the item's description is the same condition; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5b-pf9c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5b-pf9c-facets-second-reader)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/classifications/wikipedia/) | [`en:Comma-free_code`](https://en.wikipedia.org/wiki/Comma-free_code) | exact match | (observed) | article title is the enwiki sitelink of Q16769588 in the saved Special:EntityData answer ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); basis read on pf5b ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc5b-ps-gz), sha256 0e8695be…) p.9: as for the Wikidata facet; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5b-pf9c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5b-pf9c-facets-second-reader)) |
