# §1.3.2´ The MMIX Assembly Language · v1f1

> Section 1.3.2´, The MMIX Assembly Language, in Volume 1, Fascicle 1 (v1f1) of The Art of Computer Programming: 2 algorithms, 3 programs, 6 figures, 35 exercises, with sources and standing.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.3.2-prime/

Citation: Donald E. Knuth, The Art of Computer Programming, Volume 1, Fascicle 1, §1.3.2´, pp. 28-51. Inventory record v1f1:1.3.2´: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.3.2-prime/

- **Record**: `v1f1:1.3.2´` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/v1f1/1.3.2´.toml))
- **Pages**: pp. 28–51 (draft pagination)
- **Exercises**: pp. 43–50 (draft pagination)
- **Answers**: pp. 99–113 (draft pagination)
- **Edition**: v1f1 zeroth printing (revision 15), 15 Feb 2004 draft (fasc1.ps.gz)
- **Parent**: v1f1 [§1.3´ MMIX](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.3-prime/)
- **Incorporated into**: pending (announced, not yet published) — observed: taocp.html (sources/registry.tsv, sha256 bf8700b1): 'MMIX will also take the place of MIX in all subsequent editions of Volumes 1, 2, and 3'; no such edition is published; was unknown before 2026-12-08 (research/ontology/unit-lineage)
- **Standing**: (observed)
- **Evidence**: [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1-ps-gz); [`research/inventory/v1f1-mmix-draft/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v1f1-mmix-draft/LOG.md)

MMIXAL, the assembly language, introduced through three example programs (M, H, P), with Algorithm P and its flow chart, a language summary, and the primitive input/output conventions (TRAP calls to the simple operating system). Two sets of exercises with continuous numbering: 1-16 from p.43, 17-35 from p.45. Exercise 30 contains an unlabelled four-step method with steps H1-H4 (p.49); exercise 32 states Algorithm E for the date of Easter. Figures 16-19 belong to exercises (18 and 19 to exercise 35). The draft prints no answer heads for exercises 16, 28 and 35 (by the text extractor; not checked on the page images).

## Subsections

| Page | Heading | Evidence |
|---|---|---|
| 37 | Language summary  | – |
| 40 | Primitive input and output  | – |
| 43 | Exercises: first set  | – |
| 45 | Exercises: second set  | – |

## Algorithms

| Item | Label | Page | Steps | Standing | Evidence |
|---|---|---|---|---|---|
| [Algorithm P](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.3.2-prime/#alg-P) | Print table of 500 primes | 32 | P1–P11 (11 steps) | (observed) | [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1-ps-gz) p.32 |
| [Algorithm E](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.3.2-prime/#alg-E) | Date of Easter | 49 | E1–E8 (8 steps) | (observed) | [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1-ps-gz) p.49 |

## Programs

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Program M](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.3.2-prime/#prog-M) | Find the maximum | 28 | (observed) | [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1-ps-gz) p.28 |
| [Program H](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.3.2-prime/#prog-H) | Hail the world | 30 | (observed) | [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1-ps-gz) p.30 |
| [Program P](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.3.2-prime/#prog-P) | Print table of 500 primes (implements v1f1:1.3.2´:alg-P) | 32 | (observed) | [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1-ps-gz) p.32 |

## Figures

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Fig. 14](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.3.2-prime/#fig-14) | Algorithm P (flow chart) | 33 | – | – |
| [Fig. 15](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.3.2-prime/#fig-15) | Program P as a computer file | 40 | – | – |
| [Fig. 16](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.3.2-prime/#fig-16) | A magic square | 48 | – | – |
| [Fig. 17](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.3.2-prime/#fig-17) | Josephus's problem, n = 8, m = 4 | 48 | – | – |
| [Fig. 18](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.3.2-prime/#fig-18) | Diagram corresponding to the matrix in exercise 35 | 50 | – | – |
| [Fig. 19](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.3.2-prime/#fig-19) | The METAPOST program that generated Fig. 18 | 51 | – | – |

## Exercises

- **Count**: 35
- **Ranges**: 1-35
- **Recommended (Knuth's ▸ marks)**: 12
- **Numbering gaps**: 0

Every exercise is listed with its page, rating and answer page on [the exercises page](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.3.2-prime/exercises/).

## Concepts

- **Defines**: [MMIXAL (the MMIX assembly language)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/mmixal/), [Algorithm 1.3.2´P (Print table of 500 primes)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-1-3-2p/), [Algorithm 1.3.2´E (Date of Easter)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-1-3-2e/)
- **Uses**: [MMIX (Knuth's 64-bit RISC computer)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/mmix-computer/), [MMIX running-time model (mems and oops)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/mmix-timing-model/), [MMIX trips and traps (interrupts)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/mmix-interrupts/), [Subroutine (and subroutine linkage)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/subroutine/), [MMIX register stack (PUSHJ/POP linkage, local register ring)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/mmix-register-stack/)

## Knuth's cross-references

| Reference as printed | Inventoried candidates (by edition) |
|---|---|
| algorithm 1.2.10M | v1 [Algorithm M](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1/1.2.10/#alg-M) in §1.2.10 |
| chapter 1 | not inventoried |
| chapter 15 | not inventoried |
| chapter 7 | not inventoried |
| equation 1.3.1´-7 | not inventoried |
| section 1.2.10 | v1 [§1.2.10 Analysis of an Algorithm](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1/1.2.10/) |
| section 1.2.7 | v1 [§1.2.7 Harmonic Numbers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1/1.2.7/) |
| section 1.3.1´ | v1f1 [§1.3.1´ Description of MMIX](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.3.1-prime/) |
| section 4.4 | v2 [§4.4 Radix Conversion](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v2/4.4/) |

Knuth cites by section number, not by edition; every inventoried edition carrying the number is offered.

## Cited from

| Section | Reference as printed |
|---|---|
| v1f1 [§1.3.1´ Description of MMIX](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.3.1-prime/) | section 1.3.2´ |
| v1f1 [§1.4.1´ Subroutines](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.4.1-prime/) | exercise 1.3.2´-3 |
| v1f1 [§1.4.1´ Subroutines](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.4.1-prime/) | program 1.3.2´H |
| v1f1 [§1.4.1´ Subroutines](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.4.1-prime/) | section 1.3.2´ |
| v1f1 [§1.4.3´ Interpretive Routines](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.4.3-prime/) | program 1.3.2´P |
| v1f1 [§1.4.3´ Interpretive Routines](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.4.3-prime/) | section 1.3.2´ |

## Errata

| Erratum | Kind | Date | Item | Nature | Summary | Standing |
|---|---|---|---|---|---|---|
| [`err1f1.textxt:97`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-97) 1f1.99 improvement to answer 8 (07.10.13) | amendment | 2007-10-13 | v1f1:1.3.2´:ans-8 | answer | Answer 8 gets more ways to align the location to a multiple of 16. | (observed) |
| [`err1f1.textxt:98`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-98) 1f1.100 line 1 of answer 12 (09.01.10) | bug | 2009-01-10 | v1f1:1.3.2´:ans-12 | typo | A symbol name in line 1 of answer 12 is corrected (Blank becomes Blanks). | (observed) |
| [`err1f1.textxt:99`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-99) 1f1.100 replacement for lines 6--9 of answer 13 (10.01.10) | bug | 2010-01-10 | v1f1:1.3.2´:ans-13 | answer | Lines 6-9 of answer 13 are replaced to show the Arabic title as printed bidirectionally versus the logical-order character sequence in the file. | (observed) |
| [`err1f1.textxt:100`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-100) 1f1.104 line 7 (12.05.26) | bug | 2012-05-26 | v1f1:p104:l7 | program | An instruction in a listing is changed from PBP to PBNN. | (observed) |
| [`err1f1.textxt:101`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-101) 1f1.105 line 2 (20.06.23) | amendment | 2020-06-23 | v1f1:p105:l2 | cross-ref | A reference to website information on page ii becomes a reference to page v. | (observed) |
| [`err1f1.textxt:102`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-102) 1f1.105 line $-3$ of answer 22 (23.03.29) | bug | 2023-03-29 | v1f1:1.3.2´:ans-22 | typo | The spelling of a French word in a citation is corrected (lower-case, one fewer letter). | (observed) |
| [`err1f1.textxt:103`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-103) 1f1.110 last line of answer 30 (23.03.29) | bug | 2023-03-29 | v1f1:1.3.2´:ans-30 | math | The last formula of answer 30 is rewritten in terms of reciprocals. | (observed) |
| [`err1f1.textxt:104`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-104) 1f1.111 line 10 (14.08.27) | amendment | 2014-08-27 | v1f1:p111:l10 | history | The Easter-date attribution corrects the spelling of Victorius's region (Aquitaine). | (observed) |
| [`err1f1.textxt:105`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-105) 1f1.111 replacement for answer 34 {(continues to page 113)} (11.06.04) | amendment | 2011-06-04 | v1f1:1.3.2´:ans-34 | program | Answer 34 (traffic signal problem) is replaced by a new program that uses the interval counter rI and a Delay subroutine. | (observed) |
| [`err1f1.textxt:106`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-106) 1f1.113 a correction to 3rd-last line of that program (24.03.15) | bug | 2024-03-15 | v1f1:1.3.2´:ans-34 | program | The third-last line of the replacement program uses register delta, not delay. | (observed) |
| [`err1f1.textxt:38`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-38) 1f1.29 line 7 (05.05.17) | bug | 2005-05-17 | v1f1:1.3.2´:prog-M | program | A hexadecimal word in the assembled listing of Program M is corrected (one byte). | (observed) |
| [`err1f1.textxt:39`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-39) 1f1.29 insert new paragraph as the bottom two lines (20.02.09) | amendment | 2020-02-09 | v1f1:p29 | new-text | A two-line bracketed note is added at the bottom explaining why programs start at location #100 (lower locations are used for trip handlers and other special purposes). | (observed) |
| [`err1f1.textxt:40`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-40) 1f1.30 line 20 (07.04.23) | improvement | 2007-04-23 | v1f1:p30:l20 | cross-ref | A forward reference is added: the setting of register 2 to 100 uses principles explained in Section 1.4.1´. | (observed) |
| [`err1f1.textxt:41`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-41) 1f1.32 lines 10--14 (23.03.29) | bug | 2023-03-29 | v1f1:p32:l10 | figure | Layout correction: lines of the printed table of primes are to be indented so that one column aligns. | (observed) |
| [`err1f1.textxt:42`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-42) 1f1.32 step P1 (05.05.21) | improvement | 2005-05-21 | v1f1:1.3.2´:alg-P | wording | The remark on the role of the variables in step P1's program is reworded to say n runs through the odd candidates and j tracks the primes found. | (observed) |
| [`err1f1.textxt:43`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-43) 1f1.34 line 7 (05.05.21) | improvement | 2005-05-21 | v1f1:p34:l7 | program | The comment on the initialisation of m in Program P now says m is set to -2. | (observed) |
| [`err1f1.textxt:44`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-44) 1f1.37 line $-17$ (10.01.22) | improvement | 2010-01-22 | v1f1:p37:l-17 | wording | The name of the # symbol becomes 'number sign or hash mark'. | (observed) |
| [`err1f1.textxt:45`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-45) 1f1.39 lines 12--15 from the bottom (06.09.21) | bug | 2006-09-21 | v1f1:p39:l-12 | math | The MMIXAL rule for GREG's expression is corrected: x names a global register that holds x at start; nonzero x is a base address and zero or a new base allocates a fresh register. | (observed) |
| [`err1f1.textxt:46`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-46) 141.40 line 11 (06.07.29) | improvement | 2006-07-29 | v1f1:p40:l11 | program | A semicolon is added after the TRAP 0,Halt,0 line of a program example. | (observed) |
| [`err1f1.textxt:47`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-47) 1f1.42 line 5 (07.02.22) | amendment | 2007-02-22 | v1f1:p42:l5 | wording | 'an error' becomes 'a serious error' in the description of a failed file operation. | (observed) |
| [`err1f1.textxt:48`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-48) 1f1.44 line 2 of exercise 12 (09.01.05) | bug | 2009-01-05 | v1f1:1.3.2´:ex-12 | typo | A symbol name in line 2 of exercise 12 is corrected (Blank becomes Blanks). | (observed) |
| [`err1f1.textxt:49`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-49) 1f1.44 replacement for line 2 of exercise 13 (10.01.10) | bug | 2010-01-10 | v1f1:1.3.2´:ex-13 | typo | Line 2 of exercise 13 is replaced by a new rendering of the Arabic title string. | (observed) |
| [`err1f1.textxt:50`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-50) 1f1.48 line 9 of exercise 30 (24.03.15) | improvement | 2024-03-15 | v1f1:1.3.2´:ex-30 | math | Exercise 30's formula is flagged as not valid for arbitrary x. | (observed) |
| [`err1f1.textxt:51`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-51) 1f1.50 line 7 (11.03.21) | amendment | 2011-03-21 | v1f1:p50:l7 | wording | In exercise 34 (traffic signals) 'two-bit codes' becomes 'individual codes'. | (observed) |
| [`err1f1.textxt:52`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-52) 1f1.50 lines 8 and 9 become like RGB codes (11.06.03) | amendment | 2011-06-03 | v1f1:p50:l8 | table | The bit patterns for amber and red in the traffic-light code are swapped to match RGB-style codes. | (observed) |
| [`err1f1.textxt:53`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-53) 1f1.50 next-to-last line of exercise 34 (11.06.04) | amendment | 2011-06-04 | v1f1:1.3.2´:ex-34 | wording | In exercise 34 the interrupting register is the interval counter rI, which decreases, not the clock register rC, which increases. | (observed) |

← [§1.3.1´ Description of MMIX](@works/v1f1/1.3.1-prime/) · [v1f1 contents](@works/v1f1/#contents) · [§1.3.3´ Applications to Permutations](@works/v1f1/1.3.3-prime/) →
