# §1.3.1´ Description of MMIX · v1f1

> Section 1.3.1´, Description of MMIX, in Volume 1, Fascicle 1 (v1f1) of The Art of Computer Programming: 1 figure, 2 tables, 58 exercises, with sources and standing.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.3.1-prime/

Citation: Donald E. Knuth, The Art of Computer Programming, Volume 1, Fascicle 1, §1.3.1´, pp. 2-28. Inventory record v1f1:1.3.1´: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.3.1-prime/

- **Record**: `v1f1:1.3.1´` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/v1f1/1.3.1´.toml))
- **Pages**: pp. 2–28 (draft pagination)
- **Exercises**: pp. 24–28 (draft pagination)
- **Answers**: pp. 94–98 (draft pagination)
- **Edition**: v1f1 zeroth printing (revision 15), 15 Feb 2004 draft (fasc1.ps.gz)
- **Parent**: v1f1 [§1.3´ MMIX](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.3-prime/)
- **Incorporated into**: pending (announced, not yet published) — observed: taocp.html (sources/registry.tsv, sha256 bf8700b1): 'MMIX will also take the place of MIX in all subsequent editions of Volumes 1, 2, and 3'; no such edition is published; was unknown before 2026-12-08 (research/ontology/unit-lineage)
- **Standing**: (observed)
- **Evidence**: [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1-ps-gz); [`research/inventory/v1f1-mmix-draft/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v1f1-mmix-draft/LOG.md)

The description of the MMIX machine: data units, registers and memory, then the instruction set by family, interrupts, the full opcode table (Table 1, which the text says is also repeated in the endpapers) and special-register table (Table 2), timing conventions. Subsection heads are Knuth's bold run-in heads, located from the font switches of the pinned PostScript; starred heads mark material Knuth flags as skippable on first reading. The draft prints no answer heads for exercises 45 and 58 (45 checked on the rendered page).

## Subsections

| Page | Heading | Evidence |
|---|---|---|
| 2 | Bits and bytes  | – |
| 4 | Memory and registers  | – |
| 5 | Instructions  | – |
| 6 | Loading and storing  | – |
| 8 | Arithmetic operators  | – |
| 10 | Conditional instructions  | – |
| 10 | Bitwise operations  | – |
| 11 | Bytewise operations  | – |
| 12 | Floating point operators  | – |
| 13 | Immediate constants  | – |
| 15 | Jumps and branches  | – |
| 16 | ‡ Subroutine calls (starred)  | – |
| 17 | ‡ System considerations (starred)  | – |
| 18 | ‡ Interrupts (starred)  | – |
| 19 | The complete instruction set  | – |
| 21 | Timing  | – |
| 23 | MMIX versus reality  | – |
| 24 | Summary  | – |
| 24 | Exercises  | – |

‡ marks a heading Knuth stars (material that can be skipped on a first reading).

## Figures

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Fig. 13](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.3.1-prime/#fig-13) | The MMIX computer as seen by a programmer (registers and memory) | 5 | – | – |

## Tables

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Table 1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.3.1-prime/#table-1) | The opcodes of MMIX | 20 | – | – |
| [Table 2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.3.1-prime/#table-2) | Special registers of MMIX | 21 | – | – |

## Exercises

- **Count**: 58
- **Ranges**: 1-58
- **Recommended (Knuth's ▸ marks)**: 19
- **Numbering gaps**: 0

Every exercise is listed with its page, rating and answer page on [the exercises page](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.3.1-prime/exercises/).

## Concepts

- **Defines**: [MMIX (Knuth's 64-bit RISC computer)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/mmix-computer/), [MMIX running-time model (mems and oops)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/mmix-timing-model/), [MMIX trips and traps (interrupts)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/mmix-interrupts/)
- **Uses**: [MMIX register stack (PUSHJ/POP linkage, local register ring)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/mmix-register-stack/), [MMIX MOR and MXOR (8x8 Boolean matrix multiplication)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/mor-mxor-instructions/), [MMIXAL (the MMIX assembly language)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/mmixal/)

## Knuth's cross-references

| Reference as printed | Inventoried candidates (by edition) |
|---|---|
| equation 1.2.4-1 | not inventoried |
| exercise 1.4.3´-14 | v1f1 [Exercise 14](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.4.3-prime/exercises/#ex-14) in §1.4.3´ |
| section 1.2.4 | v1 [§1.2.4 Integer Functions and Elementary Number Theory](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1/1.2.4/) |
| section 1.3.2´ | v1f1 [§1.3.2´ The MMIX Assembly Language](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.3.2-prime/) |
| section 1.4´ | v1f1 [§1.4´ Some Fundamental Programming Techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.4-prime/) |
| section 4.2 | v2 [§4.2 Floating Point Arithmetic](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v2/4.2/) |

Knuth cites by section number, not by edition; every inventoried edition carrying the number is offered.

## Cited from

| Section | Reference as printed |
|---|---|
| v1f1 [§1.3.2´ The MMIX Assembly Language](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.3.2-prime/) | equation 1.3.1´-7 |
| v1f1 [§1.3.2´ The MMIX Assembly Language](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.3.2-prime/) | section 1.3.1´ |
| v1f1 [§1.4.1´ Subroutines](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.4.1-prime/) | section 1.3.1´ |
| v1f1 [§1.4.1´ Subroutines](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.4.1-prime/) | table 1.3.1´-1 |
| v1f1 [§1.4.3´ Interpretive Routines](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.4.3-prime/) | section 1.3.1´ |
| v1f1 [§1.4.3´ Interpretive Routines](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.4.3-prime/) | table 1.3.1´-1 |
| v1f1 [§1.4.3´ Interpretive Routines](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.4.3-prime/) | table 1.3.1´-2 |

## Errata

| Erratum | Kind | Date | Item | Nature | Summary | Standing |
|---|---|---|---|---|---|---|
| [`err1f1.textxt:86`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-86) 1f1.94 line 3 of answer 4 (23.03.29) | amendment | 2023-03-29 | v1f1:1.3.1´:ans-4 | history | Answer 4 adds the SI prefixes ronna- and quetta- (1000 YB = 1 RB; 1000 RB = 1 QB), citing the 2022 General Conference on Weights and Measures. | (observed) |
| [`err1f1.textxt:87`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-87) 1f1.94 answer 4: {\it not\/} an error! (06.03.17) | amendment | 2006-03-17 | v1f1:1.3.1´:ans-4 | new-text | A note says the binary-prefix standard is deliberately not discussed, with a pointer to Knuth's web comments. | (observed) |
| [`err1f1.textxt:88`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-88) 1f1.94 answer 4, end of second paragraph (23.03.29) | amendment | 2023-03-29 | v1f1:1.3.1´:ans-4 | wording | The parenthetical on the binary nature of memory sizes is extended to say the usage stays friendly to the English language. | (observed) |
| [`err1f1.textxt:89`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-89) 1f1.94 new sentence at end of answer 9 (11.12.02) | amendment | 2011-12-02 | v1f1:1.3.1´:ans-9 | new-text | A sentence is added explaining the convention that X=Y compares register names while $X=$Y compares contents. | (observed) |
| [`err1f1.textxt:90`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-90) 1f1.95 first two lines of answer 15 (16.07.02) | amendment | 2016-07-02 | v1f1:1.3.1´:ans-15 | math | The first lines of answer 15 are rewritten to relate signed and unsigned values explicitly in the double-length product. | (observed) |
| [`err1f1.textxt:91`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-91) 1f1.95 line 5 of answer 19 (06.10.26) | bug | 2006-10-26 | v1f1:1.3.1´:ans-19 | math | An inequality bound on epsilon becomes non-strict at zero. | (observed) |
| [`err1f1.textxt:92`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-92) 1f1.95 last line of answer 19 (21.05.02) | amendment | 2021-05-02 | v1f1:1.3.1´:ans-19 | bibliography | A reference to Granlund and Montgomery's SIGPLAN Notices paper (1994) on division by invariant integers is added. | (observed) |
| [`err1f1.textxt:93`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-93) 1f1.95 line 1 of answer 29 (23.03.29) | amendment | 2023-03-29 | v1f1:1.3.1´:ans-29 | program | The NOR/BDIF/NOR sequence in answer 29 is rewritten to write directly to $X rather than via $0. | (observed) |
| [`err1f1.textxt:94`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-94) 1f1.96 line 4 of answer 37 (06.05.29) | amendment | 2006-05-29 | v1f1:1.3.1´:ans-37 | math | A sentence is added saying the construction works because the polynomial used is primitive modulo 2, referring to Section 3.2.2. | (observed) |
| [`err1f1.textxt:95`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-95) 1f1.97 answer 42 (06.12.08) | bug | 2006-12-08 | v1f1:1.3.1´:ans-42 | program | An instruction in answer 42 is changed from NEGU to NEG. | (observed) |
| [`err1f1.textxt:96`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-96) 1f1.97 line $-2$ (09.01.10) | improvement | 2009-01-10 | v1f1:p97:l-2 | typo | A missing dollar sign is added so the marginal register is written $X. | (observed) |
| [`err1f1.textxt:12`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-12) 1f1.2 line 24 (06.12.14) | improvement | 2006-12-14 | v1f1:p2:l24 | wording | An adjective is added to the description of MMIX as a natural computer. | (observed) |
| [`err1f1.textxt:13`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-13) 1f1.3 top line of Heller quote (24.04.27) | bug | 2024-04-27 | v1f1:p3:l1 | typo | The unit name in the epigraph attribution gets a capital letter (Squadron). | (observed) |
| [`err1f1.textxt:14`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-14) 1f1.3 lines $-11$, $-10$, and $-9$ (07.02.22) | bug | 2007-02-22 | v1f1:p3:l-11 | history | The sentence on the origin of the 16-bit character code is reworded to say it 'has also been developed', naming it Unicode. | (observed) |
| [`err1f1.textxt:15`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-15) 1f1.3 line $-1$ (07.02.22) | amendment | 2007-02-22 | v1f1:p3:l-1 | history | A bracketed note says the mature Unicode standard has outgrown 16 bits, with encodings in 8, 16 or 32 bits (referring to Section 7.1.3), though its 16-bit basic plane covers most common characters. | (observed) |
| [`err1f1.textxt:16`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-16) 1f1.4 line 2 (07.02.22) | amendment | 2007-02-22 | v1f1:p4:l2 | wording | 'Unicode' becomes 'Unicode's basic plane' where wydes are motivated. | (observed) |
| [`err1f1.textxt:17`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-17) 1f1.6 line 13 (09.05.07) | improvement | 2009-05-07 | v1f1:p6:l13 | wording | The condition for an assignment to fail is restated in terms of the representation needing too many bits. | (observed) |
| [`err1f1.textxt:18`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-18) 1f1.7 line $-7$ (18.11.09) | improvement | 2018-11-09 | v1f1:p7:l-7 | wording | 'Overflow is possible if' becomes 'Overflow occurs if' in the store-instruction examples. | (observed) |
| [`err1f1.textxt:19`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-19) 1f1.9 line 5 (07.09.23) | improvement | 2007-09-23 | v1f1:p9:l5 | typo | The divisor is named as register $Z rather than left unnamed in the division discussion. | (observed) |
| [`err1f1.textxt:20`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-20) 1f1.10 lines 6, 10, 17, 21 (06.06.01) | improvement | 2006-06-01 | v1f1:p10:l6 | notation | In four lines of the conditional-set list, the parity condition is written with the register contents rather than as a signed value (s($Y) mod 2 becomes $Y mod 2). | (observed) |
| [`err1f1.textxt:21`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-21) 1f1.10 lines $-17$ through $-4$ (05.05.19) | amendment | 2005-05-19 | v1f1:p10:l-17 | notation | Sixteen occurrences of the bitwise AND and OR symbols are changed to new dedicated symbols. | (observed) |
| [`err1f1.textxt:22`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-22) 1f1.11 near the top (06.09.11) | amendment | 2006-09-11 | v1f1:p11 | notation | The formulas for MUX and SADD use the new bitwise symbols, and the sum in the SADD formula is rewritten with the one-bit count function nu. | (observed) |
| [`err1f1.textxt:23`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-23) 1f1.11 line 15 (06.07.09) | amendment | 2006-07-09 | v1f1:p11:l15 | wording | Saturating subtraction is also named 'dot minus' and 'monus'. | (observed) |
| [`err1f1.textxt:24`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-24) 1f1.12 near the top (05.05.19) | amendment | 2005-05-19 | v1f1:p12 | notation | The MOR and MXOR formulas near the top of the page use the new OR symbols (four changes and three more in the matrix-product notation). | (observed) |
| [`err1f1.textxt:25`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-25) 1f1.12 line 20 (08.03.04) | amendment | 2008-03-04 | v1f1:p12:l20 | cross-ref | A cross-reference to the exercises about MOR and MXOR is widened from exercises 33-37 to 31-37. | (observed) |
| [`err1f1.textxt:26`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-26) 1f1.12 line $-11$ (06.07.16) | amendment | 2006-07-16 | v1f1:p12:l-11 | wording | 'denormal' becomes 'subnormal' in the floating point format description. | (observed) |
| [`err1f1.textxt:27`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-27) 1f1.14 line 2 in the first printing (05.09.17) | improvement | 2005-09-17 | v1f1:p14:l2 | wording | The immediate operand Z is described as a nonnegative number (first printing). | (observed) |
| [`err1f1.textxt:28`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-28) 1f1.14 line 5 in the first printing (05.09.17) | improvement | 2005-09-17 | v1f1:p14:l5 | new-text | A second example is added to the immediate-operand discussion: NEG with an immediate Z (first printing). | (observed) |
| [`err1f1.textxt:29`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-29) 1f1.14 lines $-18$ through $-7$ (05.05.19) | amendment | 2005-05-19 | v1f1:p14:l-18 | notation | Eight occurrences of the bitwise AND and OR symbols are changed to the new symbols. | (observed) |
| [`err1f1.textxt:30`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-30) 1f1.15 lines $-14$, $-10$, $-2$ (06.07.15) | improvement | 2006-07-15 | v1f1:p15:l-14 | notation | Three branch descriptions write the parity condition on the register contents rather than as a signed value. | (observed) |
| [`err1f1.textxt:31`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-31) 1f1.16 line 3 (06.07.15) | improvement | 2006-07-15 | v1f1:p16:l3 | notation | One probable-branch description writes the parity condition on the register contents rather than as a signed value. | (observed) |
| [`err1f1.textxt:32`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-32) 1f1.19 line 5 (05.05.19) | amendment | 2005-05-19 | v1f1:p19:l5 | notation | The interrupt condition 'rK and rQ nonzero' uses the new bitwise AND symbol. | (observed) |
| [`err1f1.textxt:33`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-33) 1f1.19 lines $-4$ and $-3$ (11.06.03) | amendment | 2011-06-03 | v1f1:p19:l-4 | new-text | The list of special registers drops the clock register and names a continuation register rC (for stack overflow) and a failure register rF (for hardware error diagnosis). | (observed) |
| [`err1f1.textxt:34`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-34) 1f1.20 line $-10$ (05.11.11) | bug | 2005-11-11 | v1f1:p20:l-10 | typo | The usage counter is said to 'increase' rather than 'increase by 1' when specified opcodes execute. | (observed) |
| [`err1f1.textxt:35`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-35) 1f1.21 line 6 (11.06.03) | amendment | 2011-06-03 | v1f1:p21:l6 | table | The name of special register rC in Table 2 changes from cycle counter to continuation register. | (observed) |
| [`err1f1.textxt:36`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-36) 1f1.23 lines $-12$ and $-11$ (20.01.24) | amendment | 2020-01-24 | v1f1:p23:l-12 | wording | The remark that commercial machines lack MOR and MXOR is softened (they 'rarely' have them, and the situation is improving). | (observed) |
| [`err1f1.textxt:37`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-37) 1f1.25 line $-2$ (05.05.19) | amendment | 2005-05-19 | v1f1:p25:l-2 | notation | An exercise on set operations uses the new bitwise AND and OR symbols. | (observed) |

← [§index Index](@works/v1f1/index/) · [v1f1 contents](@works/v1f1/#contents) · [§1.3.2´ The MMIX Assembly Language](@works/v1f1/1.3.2-prime/) →
