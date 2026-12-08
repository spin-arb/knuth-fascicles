# §1.4.2´ Coroutines · v1f1

> Section 1.4.2´, Coroutines, in Volume 1, Fascicle 1 (v1f1) of The Art of Computer Programming: 1 program, 1 figure, 7 exercises, with sources and standing.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.4.2-prime/

Citation: Donald E. Knuth, The Art of Computer Programming, Volume 1, Fascicle 1, §1.4.2´, pp. 66-73. Inventory record v1f1:1.4.2´: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.4.2-prime/

- **Record**: `v1f1:1.4.2´` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/v1f1/1.4.2´.toml))
- **Pages**: pp. 66–73 (draft pagination)
- **Exercises**: pp. 72–73 (draft pagination)
- **Answers**: pp. 115–116 (draft pagination)
- **Edition**: v1f1 zeroth printing (revision 15), 15 Feb 2004 draft (fasc1.ps.gz)
- **Parent**: v1f1 [§1.4´ Some Fundamental Programming Techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.4-prime/)
- **Incorporated into**: pending (announced, not yet published) — observed: taocp.html (sources/registry.tsv, sha256 bf8700b1): 'MMIX will also take the place of MIX in all subsequent editions of Volumes 1, 2, and 3'; no such edition is published; was unknown before 2026-12-08 (research/ontology/unit-lineage)
- **Standing**: (observed)
- **Evidence**: [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1-ps-gz); [`research/inventory/v1f1-mmix-draft/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v1f1-mmix-draft/LOG.md)

Coroutine linkage on MMIX with a complete example program (lines 01-72) built from two coroutines and a subroutine, then multipass algorithms and their relation to coroutines (Fig. 22). Figure numbers 20 and 21 do not occur anywhere in the draft; the numbering goes from 19 to 22. The draft prints no answer head for exercise 7 (by the text extractor).

## Programs

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Unknown ](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.4.2-prime/#unknown) | Example of coroutines: two coroutines and a subroutine translating one character code into another | 68 | (observed) | [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1-ps-gz) p.68 |

## Figures

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Fig. 22](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.4.2-prime/#fig-22) | Passes: (a) a four-pass algorithm, and (b) a one-pass algorithm | 71 | – | – |

## Exercises

- **Count**: 7
- **Ranges**: 1-7
- **Recommended (Knuth's ▸ marks)**: 2
- **Numbering gaps**: 0

Every exercise is listed with its page, rating and answer page on [the exercises page](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.4.2-prime/exercises/).

## Concepts

- **Defines**: [Coroutine](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/coroutine/)
- **Uses**: [Subroutine (and subroutine linkage)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/subroutine/), [MMIX register stack (PUSHJ/POP linkage, local register ring)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/mmix-register-stack/), [MMIXAL (the MMIX assembly language)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/mmixal/), [MMIX (Knuth's 64-bit RISC computer)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/mmix-computer/), [MMIX running-time model (mems and oops)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/mmix-timing-model/)

## Knuth's cross-references

| Reference as printed | Inventoried candidates (by edition) |
|---|---|
| chapter 10 | not inventoried |
| chapter 8 | not inventoried |
| section 1.4.1´ | v1f1 [§1.4.1´ Subroutines](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.4.1-prime/) |
| section 2.2.5 | v1 [§2.2.5 Doubly Linked Lists](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1/2.2.5/) |

Knuth cites by section number, not by edition; every inventoried edition carrying the number is offered.

## Errata

| Erratum | Kind | Date | Item | Nature | Summary | Standing |
|---|---|---|---|---|---|---|
| [`err1f1.textxt:62`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-62) 1f1.67 line $-13$ (05.10.24) | improvement | 2005-10-24 | v1f1:p67:l-13 | wording | The explanation of the blank character is restated as the MMIXAL character constant for a space. | (observed) |
| [`err1f1.textxt:109`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-109) 1f1.116 answer 4 (23.03.29) | bug | 2023-03-29 | v1f1:1.4.2´:ans-4 | program | Layout: the code of answer 4 is to be indented properly with the GREG lines aligned. | (observed) |

← [§1.4.1´ Subroutines](@works/v1f1/1.4.1-prime/) · [v1f1 contents](@works/v1f1/#contents) · [§1.4.3´ Interpretive Routines](@works/v1f1/1.4.3-prime/) →
