# §1.4.3´ Interpretive Routines · v1f1

> Section 1.4.3´, Interpretive Routines, in Volume 1, Fascicle 1 (v1f1) of The Art of Computer Programming: 1 program, 1 table, 22 exercises, with sources and standing.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.4.3-prime/

Citation: Donald E. Knuth, The Art of Computer Programming, Volume 1, Fascicle 1, §1.4.3´, pp. 73-93. Inventory record v1f1:1.4.3´: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.4.3-prime/

- **Record**: `v1f1:1.4.3´` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/v1f1/1.4.3´.toml))
- **Pages**: pp. 73–93 (draft pagination)
- **Exercises**: pp. 91–93 (draft pagination)
- **Answers**: pp. 116–126 (draft pagination)
- **Edition**: v1f1 zeroth printing (revision 15), 15 Feb 2004 draft (fasc1.ps.gz)
- **Parent**: v1f1 [§1.4´ Some Fundamental Programming Techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.4-prime/)
- **Incorporated into**: pending (announced, not yet published) — observed: taocp.html (sources/registry.tsv, sha256 bf8700b1): 'MMIX will also take the place of MIX in all subsequent editions of Volumes 1, 2, and 3'; no such edition is published; was unknown before 2026-12-08 (research/ontology/unit-lineage)
- **Standing**: (observed)
- **Evidence**: [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1-ps-gz); [`research/inventory/v1f1-mmix-draft/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v1f1-mmix-draft/LOG.md)

Interpreters and why they are used, then a starred subsection building a simplified MMIX simulator written in MMIX: listing lines 001-309 (pp.77-87) and 500-594 (pp.89-90), driven by the master information table of p.88 (numbered Table 1 within this section). Errata locators naming program lines (062, 068, 142, 158, 227, 254, 505, 580) fall on the same pages in the draft.

## Subsections

| Page | Heading | Evidence |
|---|---|---|
| 75 | ‡ An MMIX simulator (starred)  | – |
| 91 | Exercises  | – |

‡ marks a heading Knuth stars (material that can be skipped on a first reading).

## Programs

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Unknown ](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.4.3-prime/#unknown) | MMIX Simulator (Simplified), an MMIX program that interprets MMIX programs | 77 | (observed) | [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1-ps-gz) p.77 |

## Tables

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Table 1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.4.3-prime/#table-1) | Master information table for simulator control | 88 | – | – |

## Exercises

- **Count**: 22
- **Ranges**: 1-22
- **Recommended (Knuth's ▸ marks)**: 9
- **Numbering gaps**: 0

Every exercise is listed with its page, rating and answer page on [the exercises page](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.4.3-prime/exercises/).

## Concepts

- **Defines**: [Interpretive routine (interpreter)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/interpretive-routine/), [The MMIX simulator written in MMIX (Section 1.4.3´)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/mmix-simulator/)
- **Uses**: [MMIX (Knuth's 64-bit RISC computer)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/mmix-computer/), [MMIX register stack (PUSHJ/POP linkage, local register ring)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/mmix-register-stack/), [MMIX trips and traps (interrupts)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/mmix-interrupts/), [MMIX running-time model (mems and oops)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/mmix-timing-model/), [Subroutine (and subroutine linkage)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/subroutine/), [MMIXAL (the MMIX assembly language)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/mmixal/), [Algorithm 1.3.2´P (Print table of 500 primes)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-1-3-2p/), [Coroutine](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/coroutine/)

## Knuth's cross-references

| Reference as printed | Inventoried candidates (by edition) |
|---|---|
| chapter 10 | not inventoried |
| chapter 8 | not inventoried |
| program 1.3.2´P | v1f1 [Program P](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.3.2-prime/#prog-P) in §1.3.2´ |
| section 1.3.1´ | v1f1 [§1.3.1´ Description of MMIX](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.3.1-prime/) |
| section 1.3.2´ | v1f1 [§1.3.2´ The MMIX Assembly Language](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.3.2-prime/) |
| section 1.4.1´ | v1f1 [§1.4.1´ Subroutines](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.4.1-prime/) |
| section 2.2.5 | v1 [§2.2.5 Doubly Linked Lists](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1/2.2.5/) |
| section 6.1 | v3 [§6.1 Sequential Searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v3/6.1/) |
| table 1.3.1´-1 | not inventoried |
| table 1.3.1´-2 | not inventoried |

Knuth cites by section number, not by edition; every inventoried edition carrying the number is offered.

## Cited from

| Section | Reference as printed |
|---|---|
| v1f1 [§1.3.1´ Description of MMIX](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.3.1-prime/) | exercise 1.4.3´-14 |
| v1f1 [§1.4.1´ Subroutines](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.4.1-prime/) | section 1.4.3´ |

## Errata

| Erratum | Kind | Date | Item | Nature | Summary | Standing |
|---|---|---|---|---|---|---|
| [`err1f1.textxt:63`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-63) 141.74 line 22 (23.03.29) | improvement | 2023-03-29 | v1f1:p74:l22 | typo | A hyphen is dropped from 'type-(b) interpreter'. | (observed) |
| [`err1f1.textxt:64`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-64) 1f1.74 line 26 (10.04.06) | improvement | 2010-04-06 | v1f1:p74:l26 | typo | 'multiple precision' arithmetic gets a hyphen as a compound modifier. | (observed) |
| [`err1f1.textxt:65`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-65) 1f1.75 line 14 (05.11.08) | improvement | 2005-11-08 | v1f1:p75:l14 | typo | The words simulator and emulator change from slanted to italic type. | (observed) |
| [`err1f1.textxt:66`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-66) 1f1.76 line $-17$ (11.06.03) | amendment | 2011-06-03 | v1f1:p76:l-17 | wording | The sentence saying one simulated special register is the clock rC is dropped. | (observed) |
| [`err1f1.textxt:67`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-67) 1f1.76 lines $-15$ and $-14$ (11.06.03) | amendment | 2011-06-03 | v1f1:p76:l-15 | wording | 'simulated rC' becomes 'simulated clock' in two places. | (observed) |
| [`err1f1.textxt:68`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-68) 1f1.80 line {\it062\/} of the program (11.06.03) | amendment | 2011-06-03 | v1f1:p80 | program | The comment at program line 062 of the MMIX simulator reads 'clock' instead of 'cycle counter, rC'. | (observed) |
| [`err1f1.textxt:69`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-69) 1f1.79 line $-9$ (19.02.15) | bug | 2019-02-15 | v1f1:p79:l-9 | math | A count is corrected from eight to seven. | (observed) |
| [`err1f1.textxt:70`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-70) 1f1.80 line {\it068\/} of the program (09.04.19) | bug | 2009-04-19 | v1f1:p80 | program | The comment at program line 068 of the MMIX simulator is reworded as a plain sentence about setting t negative for a local register. | (observed) |
| [`err1f1.textxt:71`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-71) 1f1.82 line 6 (05.05.19) | amendment | 2005-05-19 | v1f1:p82:l6 | notation | A flag test uses the new bitwise AND symbol. | (observed) |
| [`err1f1.textxt:72`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-72) 1f1.82 lines {\it142--144\/} of the program (05.05.19) | amendment | 2005-05-19 | v1f1:p82 | notation | At program lines 142-144 the AND with #ff uses the new symbol. | (observed) |
| [`err1f1.textxt:73`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-73) 1f1.83 entire page (17.06.20) | bug | 2017-06-20 | v1f1:p83 | figure | Layout: the whole page is to be shifted right so the page number aligns with the others. | (provisional) |
| [`err1f1.textxt:74`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-74) 1f1.83 line {\it158\/} of the program (05.05.19) | amendment | 2005-05-19 | v1f1:p83 | notation | At program line 158 the AND with #ffffff uses the new symbol. | (observed) |
| [`err1f1.textxt:75`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-75) 1f1.84 lines {\it227--228\/} of the program (09.04.19) | bug | 2009-04-19 | v1f1:p84 | program | The comment on program line 227 is removed and line 228 is to say it branches if op is a load instruction. | (observed) |
| [`err1f1.textxt:76`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-76) 1f1.85 lines {\it254--255\/} of the program (11.06.03) | amendment | 2011-06-03 | v1f1:p85 | wording | The comments on program lines 254-255 say 'the clock' instead of rC (twice). | (observed) |
| [`err1f1.textxt:77`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-77) 1f1.88 line 2 from the bottom (08.01.15) | improvement | 2008-01-15 | v1f1:p88:l-2 | wording | 'easily deduced' becomes 'easy to infer'. | (observed) |
| [`err1f1.textxt:78`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-78) 1f1.89 line {\it505\/} of the program (05.05.19) | amendment | 2005-05-19 | v1f1:p89 | notation | At program line 505 the exception-flag OR uses the new symbol. | (observed) |
| [`err1f1.textxt:79`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-79) 1f1.89 line $-6$ (06.07.16) | amendment | 2006-07-16 | v1f1:p89:l-6 | wording | 'denormal' becomes 'subnormal'. | (observed) |
| [`err1f1.textxt:80`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-80) 1f1.89 line $-4$ (20.06.29) | improvement | 2020-06-29 | v1f1:p89:l-4 | wording | 'clocks' becomes 'clocks and counters'. | (observed) |
| [`err1f1.textxt:81`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-81) 1f1.90 line 1 (11.06.03) | amendment | 2011-06-03 | v1f1:p90:l1 | wording | 'clock, rC' becomes 'clock'. | (observed) |
| [`err1f1.textxt:82`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-82) 1f1.90 line 5 (23.03.29) | bug | 2023-03-29 | v1f1:p90:l5 | math | The sign convention in the description of setting t is corrected to use the magnitude of t. | (observed) |
| [`err1f1.textxt:83`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-83) 1f1.90 lines {\it580--584\/} of the program (11.06.04) | amendment | 2011-06-04 | v1f1:p90 | program | At program lines 580-584 the constant #90 becomes #f0 in four places. | (observed) |
| [`err1f1.textxt:84`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-84) 1f1.91 line 4 (11.06.04) | amendment | 2011-06-04 | v1f1:p91:l4 | program | The constant #90 becomes #f0 in the text. | (observed) |
| [`err1f1.textxt:85`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-85) 1f1.92 last line of exercise 12 (20.06.29) | improvement | 2020-06-29 | v1f1:1.4.3´:ex-12 | wording | The final line of exercise 12 says 'clocks and counters' for 'clocks'. | (observed) |
| [`err1f1.textxt:110`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-110) 1f1.118 line 1 (18.12.14) | bug | 2018-12-14 | v1f1:p118:l1 | cross-ref | 'line 309 of the text' becomes 'line 309 of the code'. | (observed) |
| [`err1f1.textxt:111`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-111) 1f1.118 line 7 of answer 8 (11.06.03) | amendment | 2011-06-03 | v1f1:1.4.3´:ans-8 | program | A STOU line in the answer's program is to be deleted. | (observed) |
| [`err1f1.textxt:112`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-112) 1f1.119 line $-5$ of answer 9 (24.03.15) | bug | 2024-03-15 | v1f1:1.4.3´:ans-9 | math | A comparison in a branch comment is reversed (G greater than z instead of less than). | (observed) |
| [`err1f1.textxt:113`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1f1-textxt-113) 1f1.125 line 2 of answer 19 (05.05.19) | amendment | 2005-05-19 | v1f1:1.4.3´:ans-19 | notation | The bitwise AND in the ring-buffer address expression uses the new symbol. | (observed) |

← [§1.4.2´ Coroutines](@works/v1f1/1.4.2-prime/) · [v1f1 contents](@works/v1f1/#contents) · [§1.4´ Some Fundamental Programming Techniques](@works/v1f1/1.4-prime/) →
