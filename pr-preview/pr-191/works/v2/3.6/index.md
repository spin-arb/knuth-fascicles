# §3.6 Summary · v2

> Section 3.6, Summary, in Volume 2 (v2) of The Art of Computer Programming: its recorded locators, with sources and standing.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/v2/3.6/

Citation: Donald E. Knuth, The Art of Computer Programming, Volume 2, §3.6, pp. 184-193. Inventory record v2:3.6: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/v2/3.6/

- **Record**: `v2:3.6` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/v2/3.6.toml))
- **Pages**: pp. 184–193
- **Edition**: Volume 2, third edition, 2002 ninth-printing generator revision; historical author code mirrored by TestU01
- **Parent**: v2 [§3 Random Numbers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/v2/3/)
- **Standing**: (provisional)
- **Evidence**: [testu01-uknuth.c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-testu01-uknuth-c) lines 404-412,443,588-596,626; [testu01-uknuth.tex](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-testu01-uknuth-tex) lines 28-85; [v2-contents-scan](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-v2-contents-scan)

The freely accessible historical author-program copies explicitly name section 3.6 and exercise 3.6-15. They establish the program connection, not the section title, span, complete list of algorithms or exercises. The concept records condense the routines and clearly label editorial invariants, counts and verification. Historical mirrored programs require seeding; the current author copies add a default seed. Unknown page locators are deliberate. Update 8 December 2026: Title, parent and printed span from the Volume 2 contents pages (scan pinned as v2-contents-scan, research/errata/v1-v3-contents-units); a span that ends on the start page of the next section shares that page with it. Items not listed by this source stay unknown.

## Concepts

- **Defines**: [Subtractive lagged Fibonacci generator (lags 100 and 37)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/concepts/subtractive-lagged-fibonacci-generator/), [Buffered ran_array and ranf_array generators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/concepts/ran-array-generator/), [Initialization and separation of lagged-generator streams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/concepts/lagged-generator-stream-separation/)

## Knuth's cross-references

| Reference as printed | Inventoried candidates (by edition) |
|---|---|
| exercise 3.6-15 | not inventoried |

Knuth cites by section number, not by edition; every inventoried edition carrying the number is offered.

## Errata

| Erratum | Kind | Date | Item | Nature | Summary | Standing |
|---|---|---|---|---|---|---|
| [`all2-pre.ps.gz:39`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/errata/#all2-pre-ps-gz-39) Page 185 and possibly 186 (27 Sep 2019) | improvement | 2019-09-27 | v2:p185 | wording | The C code on p.185 (and possibly p.186) is introduced with a colon-ended sentence and followed by a note that X has type long. | (observed) |
| [`all2-pre.ps.gz:40`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/errata/#all2-pre-ps-gz-40) Page 188 lines 2 and 5 of the displayed program (14 Sep 2019) | amendment | 2019-09-14 | v2:p188 | program | In the displayed C program, ran_start(310952) becomes ran_start(310952L) twice. | (observed) |
| [`all2-pre.ps.gz:41`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/errata/#all2-pre-ps-gz-41) Page 189 a new quotation to insert before the exercises (06 Feb 2013) | amendment | 2013-02-06 | v2:p189 | history | A Knuth quotation from the 1969 first edition (almost all good programs contain a random-number generator) is inserted before Section 3.6's exercises. | (observed) |
| [`err2.textxt:22`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/errata/#err2-textxt-22) 2.184 line $-9$ (26.03.30) | improvement | 2026-03-30 | v2:p184:l-9 | wording | Ensures high potency becomes "maximizes the potency". | (provisional) |
| [`err2.textxt:23`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/errata/#err2-textxt-23) 2.185 line 2 of point {(v)} (24.06.30) | improvement | 2024-06-30 | v2:p185:l2 | wording | Drops the qualifier "when m is the computer's word size" from a gcd-with-m recommendation. | (observed) |
| [`err2.textxt:24`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/errata/#err2-textxt-24) 2.190 new rating for exercise 5 (23.11.15) | amendment | 2023-11-15 | v2:3.6:ex-5 | exercise | The difficulty rating of exercise 5 is lowered from 46 (research problem) to 45, as a solution is now known. | (observed) |

← [§3.5 What Is a Random Sequence?](@works/v2/3.5/) · [v2 contents](@works/v2/#contents) · [§4 Arithmetic](@works/v2/4/) →
