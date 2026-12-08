# §1.4.1´ Subroutines · v1f1

> Section 1.4.1´, Subroutines, in Volume 1, Fascicle 1 (v1f1) of The Art of Computer Programming: 16 exercises, with sources and standing.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.4.1-prime/

Citation: Donald E. Knuth, The Art of Computer Programming, Volume 1, Fascicle 1, §1.4.1´, pp. 52-66. Inventory record v1f1:1.4.1´: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.4.1-prime/

- **Record**: `v1f1:1.4.1´` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/v1f1/1.4.1´.toml))
- **Pages**: pp. 52–66 (draft pagination)
- **Exercises**: pp. 65–66 (draft pagination)
- **Answers**: pp. 113–115 (draft pagination)
- **Edition**: v1f1 zeroth printing (revision 15), 15 Feb 2004 draft (fasc1.ps.gz)
- **Parent**: v1f1 [§1.4´ Some Fundamental Programming Techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.4-prime/)
- **Incorporated into**: pending (announced, not yet published) — observed: taocp.html (sources/registry.tsv, sha256 bf8700b1): 'MMIX will also take the place of MIX in all subsequent editions of Volumes 1, 2, and 3'; no such edition is published; was unknown before 2026-12-08 (research/ontology/unit-lineage)
- **Standing**: (observed)
- **Evidence**: [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1-ps-gz); [`research/inventory/v1f1-mmix-draft/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v1f1-mmix-draft/LOG.md)

Subroutine linkage on MMIX: GO-type linkage (illustrated with a main program and subroutines A, B, C on p.57 to show why recursion breaks it), then memory-stack and register-stack (PUSHJ/POP) linkage, MMIXAL features for subroutines (PREFIX), and an iterative procedure for developing a program and its subroutines (bold heads Step 0 to Step 4, pp.63-64). Program displays here are unlabelled.

## Subsections

| Page | Heading | Evidence |
|---|---|---|
| 57 | Using a memory stack  | – |
| 58 | Using the register stack  | – |
| 61 | ‡ Assembly language features (starred)  | – |
| 62 | Strategic considerations  | – |
| 65 | Exercises  | – |

‡ marks a heading Knuth stars (material that can be skipped on a first reading).

## Exercises

- **Count**: 16
- **Ranges**: 1-16
- **Recommended (Knuth's ▸ marks)**: 6
- **Numbering gaps**: 0

Every exercise is listed with its page, rating and answer page on [the exercises page](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.4.1-prime/exercises/).

## Concepts

- **Defines**: [Subroutine (and subroutine linkage)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/subroutine/), [MMIX register stack (PUSHJ/POP linkage, local register ring)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/mmix-register-stack/)
- **Uses**: [MMIX (Knuth's 64-bit RISC computer)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/mmix-computer/), [MMIXAL (the MMIX assembly language)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/mmixal/), [MMIX running-time model (mems and oops)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/mmix-timing-model/)

## Knuth's cross-references

| Reference as printed | Inventoried candidates (by edition) |
|---|---|
| algorithm 1.2.10M | v1 [Algorithm M](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1/1.2.10/#alg-M) in §1.2.10 |
| chapter 1 | not inventoried |
| chapter 11 | not inventoried |
| chapter 8 | not inventoried |
| exercise 1.3.2´-3 | v1f1 [Exercise 3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.3.2-prime/exercises/#ex-3) in §1.3.2´ |
| program 1.3.2´H | v1f1 [Program H](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.3.2-prime/#prog-H) in §1.3.2´ |
| section 1.3.1´ | v1f1 [§1.3.1´ Description of MMIX](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.3.1-prime/) |
| section 1.3.2´ | v1f1 [§1.3.2´ The MMIX Assembly Language](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.3.2-prime/) |
| section 1.4.3´ | v1f1 [§1.4.3´ Interpretive Routines](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.4.3-prime/) |
| section 2.2.1 | v1 [§2.2.1 Stacks, Queues, and Deques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1/2.2.1/) |
| section 2.3 | v1 [§2.3 Trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1/2.3/) |
| table 1.3.1´-1 | not inventoried |

Knuth cites by section number, not by edition; every inventoried edition carrying the number is offered.

## Cited from

| Section | Reference as printed |
|---|---|
| v1f1 [§1.4.2´ Coroutines](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.4.2-prime/) | section 1.4.1´ |
| v1f1 [§1.4.3´ Interpretive Routines](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.4.3-prime/) | section 1.4.1´ |

## Errata

| Erratum | Kind | Date | Item | Nature | Summary | Standing |
|---|---|---|---|---|---|---|
| [`err1f1.textxt:55`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-55) 1f1.52 line 14 (05.09.17) | improvement | 2005-09-17 | v1f1:p52:l14 | wording | 'having less space' becomes 'occupying less space' in the motivation for subroutines. | (observed) |
| [`err1f1.textxt:56`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-56) 1f1.53 line 8 (05.09.17) | improvement | 2005-09-17 | v1f1:p53:l8 | wording | 'These MMIX instructions' becomes 'We'll see shortly that these MMIX instructions' (a forward reference). | (observed) |
| [`err1f1.textxt:57`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-57) 1f1.54 line $-8$ (23.03.29) | bug | 2023-03-29 | v1f1:p54:l-8 | notation | In the operand pattern '$,n' the n is set as a variable (italic) instead of as literal text. | (observed) |
| [`err1f1.textxt:58`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-58) 1f1.60 line 6 (18.12.17) | bug | 2018-12-17 | v1f1:p60:l6 | wording | 'a PUSHJ subroutine' becomes 'a PUSHJ instruction'. | (observed) |
| [`err1f1.textxt:59`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-59) 1f1.60 line $-3$ of {\eq(16)} (05.06.08) | bug | 2005-06-08 | v1f1:1.4.1´:eq-16 | program | Line 3 from the end of the listing (16) uses BN, not BNZ. | (observed) |
| [`err1f1.textxt:60`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-60) 1f1.66 line 2 of exercise 13 (23.03.29) | amendment | 2023-03-29 | v1f1:1.4.1´:ex-13 | math | Exercise 13 requires n to be nonnegative. | (observed) |
| [`err1f1.textxt:61`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-61) 1f1.65 the rating of exercise 9 (07.01.10) | amendment | 2007-01-10 | v1f1:1.4.1´:ex-9 | exercise | The rating of exercise 9 changes from 20 to 28. | (observed) |
| [`err1f1.textxt:107`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-107) 1f1.114 lines 2 and 3 of answer 9 (07.01.07) | bug | 2007-01-07 | v1f1:1.4.1´:ans-9 | program | Answer 9 adds an instruction PUT rJ,$255 before the GET and RESUME pair after the PUSHJ. | (observed) |
| [`err1f1.textxt:108`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-108) 1f1.115 last line of answer 16 (09.01.11) | improvement | 2009-01-11 | v1f1:1.4.1´:ans-16 | cross-ref | A reference to equation (15) becomes a reference to exercise 15. | (observed) |

← [§1.3´ MMIX](@works/v1f1/1.3-prime/) · [v1f1 contents](@works/v1f1/#contents) · [§1.4.2´ Coroutines](@works/v1f1/1.4.2-prime/) →
