# MMIX MOR and MXOR (8x8 Boolean matrix multiplication)

> MMIX instructions that multiply 8x8 bit matrices over (OR, AND) or GF(2), giving one-instruction byte tests, bit and byte permutations, fast shuffles and GF(2^k) arithmetic.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/mor-mxor-instructions/

Concept `mor-mxor-instructions`, type machine.

# MMIX MOR and MXOR (8x8 Boolean matrix multiplication)

MMIX instructions that multiply 8x8 bit matrices over (OR, AND) or GF(2), giving one-instruction byte tests, bit and byte permutations, fast shuffles and GF(2^k) arithmetic.

- **Record**: `mor-mxor-instructions` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/mor-mxor-instructions.toml))
- **Type**: machine
- **Aliases**: MOR, MXOR, Boolean matrix multiplication instruction

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/), p. 50 (draft pagination); observed): MMIX instructions treating an octabyte as an 8x8 bit matrix (pf1a p.50): for a byte a, MOR t,x,a sets t to the OR of the bytes x_j with a_j = 1, MXOR to their XOR; for a general octabyte y, byte t_j is that result for y_j, i.e. a Boolean (OR-AND) or GF(2) (XOR-AND) matrix product.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz) p.50

### How it works

- **method** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/), p. 20 (draft pagination); observed): Uses in the section: with x = -1, MOR flags nonzero bytes in one instruction (replacing seven operations of (92)); two MORs reverse a word (eq. (66)); with permutation-matrix constants, MOR permutes bytes (t_j = x_{j pi}) or the bits inside every byte; four MORs and a MUX do a perfect shuffle in six cycles (eqs. (175)-(178)); XOR and MXOR implement addition and multiplication in GF(2^k), k \<= 8 (exercise 1.3.1-37); MXOR carries the matrix steps of fast CRC computation (eq. (183)).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz) p.20, p.12, p.50, p.51

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/) |
| defined | v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f1/7.1.3/) |
| defined | v4a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.1.3/) |
| occurs | v1f1 [§1.3.1´ Description of MMIX](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.3.1-prime/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Perfect shuffle and the zipper function x zip y](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/perfect-shuffle/) | (observed) | pf1a p.50 eq. (178) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz)) |
| → applied-to | [Bit reversal x^R](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/bit-reversal/) | (observed) | pf1a p.12 eq. (66) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz)) |
| → applied-to | [Cyclic redundancy check (CRC-16) by MXOR](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/cyclic-redundancy-check/) | (observed) | pf1a p.51 eq. (183) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz)) |
| ← implemented by | [Cyclic redundancy check (CRC-16) by MXOR](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/cyclic-redundancy-check/) | (observed) | pf1a p.51 eq. (183) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all4a-pre.ps.gz:312`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all4a-pre-ps-gz-312) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/) | p. 589, append new paragraph to answer 38 | program | Answer 38 adds J. Dallos's 5-instruction MMIX solution using MOR, SRU and ANDN, and a 2-instruction way to extract leading bits per byte. | (observed) |
| [`all4a-pre.ps.gz:319`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all4a-pre-ps-gz-319) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/) | p. 597, end of answer 87 | program | Answer 87 adds J. Dallos's MMIX solution saving one instruction. | (observed) |
| [`all4a-pre.ps.gz:341`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all4a-pre-ps-gz-341) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/) | p. 619, line 1 of answer 203 | program | In answer 203 the constant b changes from 0f0f... to 0804020108040201, matching the MOR-based revision of exercise 203. | (observed) |
| [`all4a-pre.ps.gz:342`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all4a-pre-ps-gz-342) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/) | p. 620, replacement for answer 214 | answer | Answer 214 is replaced by Adam P. Goucher's solution: a 28-instruction MMIX sequence based on an addition chain inverts a nonsingular 8x8 bit matrix X using MXOR. | (observed) |
| [`all4a-pre.ps.gz:122`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all4a-pre-ps-gz-122) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/) | p. 201, in exercise 203 | exercise | Exercise 203 credits Jozsef Dallos (2018) and replaces a two-instruction XOR/AND sequence by a single MOR instruction. | (observed) |
| [`err1f1.textxt:24`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-24) | [v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/) | p. 12, near the top | notation | The MOR and MXOR formulas near the top of the page use the new OR symbols (four changes and three more in the matrix-product notation). | (observed) |
| [`err1f1.textxt:25`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-25) | [v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/) | p. 12, line 20 | cross-ref | A cross-reference to the exercises about MOR and MXOR is widened from exercises 33-37 to 31-37. | (observed) |
| [`err1f1.textxt:36`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-36) | [v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/) | p. 23, lines $-12$ and $-11$ | wording | The remark that commercial machines lack MOR and MXOR is softened (they 'rarely' have them, and the situation is improving). | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-1-boolean](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/crosswalk/wikidata-oeis-7-1-boolean/) | `research/crosswalk/wikidata-oeis-7-1-boolean/` | 4 observation | 10 |
| [wikidata-oeis-7-1-boolean-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/) | `research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/` | 6 observation, 1 obstruction | 4 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`68M07`](https://zbmath.org/classification/?q=cc%3A68M07) Mathematical problems of computer architecture | related | (observed) | code and label 'Mathematical problems of computer architecture' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.50: MMIX's MOR and MXOR, 8x8 Boolean matrix multiplication instructions; XOR and MXOR implement addition and multiplication in a finite field of 2^k elements, k <= 8; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: code and label 'Mathematical problems of computer architecture' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`12E20`](https://zbmath.org/classification/?q=cc%3A12E20) Finite fields (field-theoretic aspects) | related | (observed) | code and label 'Finite fields (field-theoretic aspects)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.50: XOR and MXOR directly implement addition and multiplication in a finite field of 2^k elements, k <= 8 (exercise 1.3.1-37); match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: code and label 'Finite fields (field-theoretic aspects)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikidata/) | [`Q1322057`](https://www.wikidata.org/wiki/Q1322057) | related | (observed) | Wikidata item 'MMIX' (hypothetical RISC architecture designed by Donald Knuth), enwiki sitelink en:MMIX, fetched from Special:EntityData rev 2498131275 2026-12-08T05:24:30Z ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); match strength is a classification judgement: MOR and MXOR are MMIX instructions; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): item Q1322057 label 'MMIX' re-read in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf1a p.50 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikipedia/) | [`en:MMIX`](https://en.wikipedia.org/wiki/MMIX) | related | (observed) | enwiki sitelink of Wikidata Q1322057 ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); same match as the item: MOR and MXOR are MMIX instructions; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): title en:MMIX re-read as the enwiki sitelink of the paired item in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf1a p.50 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikidata/) | [`Q1994977`](https://www.wikidata.org/wiki/Q1994977) | related | (observed) | Wikidata item 'logical matrix' (matrix with entries from the Boolean domain B = {0, 1}), enwiki sitelink en:Logical_matrix, fetched from Special:EntityData rev 2564111986 2026-12-08T05:24:30Z ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); match strength is a classification judgement: the instructions multiply 8x8 Boolean (logical) matrices; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): item Q1994977 label 'logical matrix' re-read in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf1a p.50 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikipedia/) | [`en:Logical_matrix`](https://en.wikipedia.org/wiki/Logical_matrix) | related | (observed) | enwiki sitelink of Wikidata Q1994977 ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); same match as the item: the instructions multiply 8x8 Boolean (logical) matrices; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): title en:Logical_matrix re-read as the enwiki sitelink of the paired item in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf1a p.50 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
