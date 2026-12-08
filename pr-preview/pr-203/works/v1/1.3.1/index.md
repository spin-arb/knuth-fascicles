# §1.3.1 Description of MIX · v1

> Section 1.3.1, Description of MIX, in Volume 1 (v1) of The Art of Computer Programming: its recorded locators, with sources and standing.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1/1.3.1/

Citation: Donald E. Knuth, The Art of Computer Programming, Volume 1, §1.3.1, pp. 124-144. Inventory record v1:1.3.1: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1/1.3.1/

- **Record**: `v1:1.3.1` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/v1/1.3.1.toml))
- **Pages**: pp. 124–144
- **Edition**: unknown
- **Parent**: v1 [§1.3 MIX](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1/1.3/)
- **Incorporated into**: none (a hardcover volume)
- **Standing**: (provisional)
- **Evidence**: [`research/errata/err1/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err1/README.md); [v1-contents-scan](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-v1-contents-scan)

Stub created so that errata rows of err1.textxt have a unit to point at. Title from the publisher section list (informit.com), which gives no pages. Span and contents unknown; no text is free. Update 8 December 2026: Title, parent and printed span from the Volume 1 contents pages (scan pinned as v1-contents-scan, research/errata/v1-v3-contents-units); a span that ends on the start page of the next section shares that page with it. Items not listed by this source stay unknown.

## Cited from

| Section | Reference as printed |
|---|---|
| pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/) | exercise 1.3.1-37 |
| pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/) | table 1.3.1-1 |

## Errata

| Erratum | Kind | Date | Item | Nature | Summary | Standing |
|---|---|---|---|---|---|---|
| [`all1-pre.ps.gz:90`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all1-pre-ps-gz-90) Page 144 line 2 (29 Nov 2011) | amendment | 2011-11-29 | v1:p144:l2 | wording | Line 2 of p.144 adds that the overflow toggle is cleared when the machine is started. | (provisional) |
| [`all1-pre.ps.gz:155`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all1-pre-ps-gz-155) Page 509 new answer 23 (28 Feb 2018) | amendment | 2018-02-28 | v1:1.3.1:ans-23 | program | A new answer 23 gives two short MIX programs, by R. D. Dixon and George Wahid. | (provisional) |
| [`all1-prepre.ps.gz:131`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all1-prepre-ps-gz-131) Page 125 line 1 (17 Sep 2004) | improvement | 2004-09-17 | v1:p125:l1 | wording | The basic unit of information in MIX is called the basic unit of MIX data. | (observed) |
| [`all1-prepre.ps.gz:132`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all1-prepre-ps-gz-132) Page 125 footnote (03 Dec 1997) | improvement | 1997-12-03 | v1:p125 | wording | A footnote speaks of binary digits rather than binary bits. | (observed) |
| [`all1-prepre.ps.gz:133`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all1-prepre-ps-gz-133) Page 126 replacement for bottom of Fig. 13 (15 Jul 1998) | bug | 1998-07-15 | v1:1.3.1:fig-13 | figure | The bottom of Fig. 13 (MIX's input-output units) is redrawn: tape units U0-U7, disks and drums U8-U15, card reader, punch, line printer, typewriter and paper tape U16-U20. | (observed) |
| [`all1-prepre.ps.gz:134`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all1-prepre-ps-gz-134) Page 130 line 6 (14 Feb 1999) | bug | 1999-02-14 | v1:p130:l6 | wording | A missing word is supplied: the right-hand portion of a register. | (observed) |
| [`all1-prepre.ps.gz:135`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all1-prepre-ps-gz-135) Page 130 line -15 (14 Feb 1999) | bug | 1999-02-14 | v1:p130:l-15 | typo | A comma after (store X) becomes a period, starting a new sentence. | (observed) |
| [`all1-prepre.ps.gz:136`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all1-prepre-ps-gz-136) Page 131 line 13 (03 Aug 1997) | improvement | 1997-08-03 | v1:p131:l13 | notation | A register is named rA rather than A. | (observed) |
| [`all1-prepre.ps.gz:137`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all1-prepre-ps-gz-137) Page 131 line -6 (28 Sep 1997) | amendment | 1997-09-28 | v1:p131:l-6 | notation | The 10-byte number in the division instruction is identified as rAX. | (observed) |
| [`all1-prepre.ps.gz:138`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all1-prepre-ps-gz-138) Page 131 line -2 (28 Sep 1997) | bug | 1997-09-28 | v1:p131:l-2 | math | The quotient and remainder of the MIX division instruction are defined from rAX rather than rA. | (observed) |
| [`all1-prepre.ps.gz:139`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all1-prepre-ps-gz-139) Page 133 line -3 (22 Aug 2005) | improvement | 2005-08-22 | v1:p133:l-3 | typo | The C in C = 48 + i is set in roman type. | (observed) |
| [`all1-prepre.ps.gz:140`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all1-prepre-ps-gz-140) Page 134 line 14 (03 Aug 1997) | improvement | 1997-08-03 | v1:p134:l14 | notation | The register is named rA in a field reference. | (observed) |
| [`all1-prepre.ps.gz:141`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all1-prepre-ps-gz-141) Page 135 line 14 (18 Aug 2010) | improvement | 2010-08-18 | v1:p135:l14 | wording | The text specifies that the comparison instructions are 42 in number. | (observed) |
| [`all1-prepre.ps.gz:142`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all1-prepre-ps-gz-142) Page 135 line -7 (24 Jan 2003) | improvement | 2003-01-24 | v1:p135:l-7 | wording | The F field of a MIX instruction is said to be normally 1. | (observed) |
| [`all1-prepre.ps.gz:143`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all1-prepre-ps-gz-143) Page 135 line -2 (03 Sep 1997) | improvement | 1997-09-03 | v1:p135:l-2 | wording | A clause about overlapping groups of locations in MOVE is reworded. | (observed) |
| [`all1-prepre.ps.gz:144`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all1-prepre-ps-gz-144) Page 138 line 17 (04 Apr 2003) | improvement | 2003-04-04 | v1:p138:l17 | typo | Spacing in a list of codes ending in 40 is corrected. | (observed) |
| [`all1-prepre.ps.gz:145`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all1-prepre-ps-gz-145) Page 138 line 23 (03 Aug 1997) | improvement | 1997-08-03 | v1:p138:l23 | typo | A plural is restored: registers A and X. | (observed) |
| [`all1-prepre.ps.gz:146`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all1-prepre-ps-gz-146) Page 138 line -5 (11 Oct 1998) | bug | 1998-10-11 | v1:p138:l-5 | cross-ref | A statement that something is unspecified is replaced by a reference to Section 4.2.1. | (observed) |
| [`all1-prepre.ps.gz:147`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all1-prepre-ps-gz-147) Page 139 line -4 in 1st or 2nd printing (17 Apr 1998) | improvement | 1998-04-17 | v1:p139 | cross-ref | A page reference on p.139 is reworded (on page 133); the list notes this concerns the 1st or 2nd printing. | (observed) |
| [`all1-prepre.ps.gz:148`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all1-prepre-ps-gz-148) Page 139 line -4 in 3rd, 4th, 5th printings (10 Jan 1999) | bug | 1999-01-10 | v1:p139 | cross-ref | An unresolved page reference (??) is set to page 133; the list notes this concerns the 3rd to 5th printings. | (observed) |
| [`all1-prepre.ps.gz:149`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all1-prepre-ps-gz-149) Page 142 line 3 of exercise 13 (27 Feb 2000) | bug | 2000-02-27 | v1:1.3.1:ex-13 | typo | A closing quotation mark is supplied in exercise 13 after JNOV 1001. | (observed) |
| [`all1-prepre.ps.gz:150`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all1-prepre-ps-gz-150) Page 143 line 6 of exercise 23 (19 Jul 1997) | bug | 1997-07-19 | v1:1.3.1:ex-23 | wording | A missing word is supplied in exercise 23: the ability to load. | (observed) |
| [`all1-prepre.ps.gz:151`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all1-prepre-ps-gz-151) Page 144 last line of the exercise (03 Sep 1997) | bug | 1997-09-03 | v1:p144 | wording | The last line of the last exercise of Section 1.3.1 says that certain instructions cannot be used. | (observed) |
| [`all1-prepre.ps.gz:464`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all1-prepre-ps-gz-464) Page 507 line 2 of answer 6 (20 Apr 1998) | improvement | 1998-04-20 | v1:1.3.1:ans-6 | typo | An extra space in line 2 of answer 6 is removed. | (provisional) |
| [`all1-prepre.ps.gz:465`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all1-prepre-ps-gz-465) Page 507 line 2 of answer 7 (28 Sep 2002) | bug | 2002-09-28 | v1:1.3.1:ans-7 | notation | The size notation in answer 7 is set with a different symbol. | (provisional) |
| [`all1-prepre.ps.gz:466`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all1-prepre-ps-gz-466) Page 508 line 4 of answer 14 (25 Mar 2003) | amendment | 2003-03-25 | v1:1.3.1:ans-14 | program | Answer 14 adds store instructions (STJ, STZ) before the JSJ. | (provisional) |
| [`all1-prepre.ps.gz:467`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all1-prepre-ps-gz-467) Page 508 line 2 of answer 21 (20 Apr 1998) | improvement | 1998-04-20 | v1:1.3.1:ans-21 | typo | An extra space in line 2 of answer 21 is removed. | (provisional) |
| [`all1-prepre.ps.gz:468`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all1-prepre-ps-gz-468) Page 509 line 3 (03 May 1999) | bug | 1999-05-03 | v1:p509:l3 | wording | "a sign" becomes "the sign" on p.509 line 3. | (provisional) |
| [`all1-prepre.ps.gz:469`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all1-prepre-ps-gz-469) Page 509 line 18 (28 Sep 1997) | improvement | 1997-09-28 | v1:p509:l18 | program | A running time on p.509 is stated as not counting the HLT instruction. | (provisional) |
| [`all1-prepre.ps.gz:470`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all1-prepre-ps-gz-470) Page 509 lines -12 through -9 (17 Nov 2007) | improvement | 2007-11-17 | v1:p509:l-12 | program | Lines -12 to -9 of p.509 are replaced by table lines, two of them marked as needed only when b > 65. | (provisional) |
| [`err1.textxt:71`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1-textxt-71) 1.135 line 15 (23.12.20) | improvement | 2023-12-20 | v1:p135 | wording | Clarifies that the instructions in question are those for rX and the index registers. | (observed) |
| [`err1.textxt:72`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err1-textxt-72) 1.142 line 2 of exercise 18 (23.12.16) | improvement | 2023-12-16 | v1:1.3.1:ex-18 | exercise | Exercise 18 now lists registers, memory and other aspects of MIX's state instead of registers, toggles and memory. | (observed) |

← [§1.3 MIX](@works/v1/1.3/) · [v1 contents](@works/v1/#contents) · [§1.3.2 The MIX Assembly Language](@works/v1/1.3.2/) →
