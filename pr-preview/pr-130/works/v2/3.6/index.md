# §3.6 · v2

> Section 3.6 in Volume 2 (v2) of The Art of Computer Programming: its recorded locators, with sources and standing.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-130/works/v2/3.6/

Citation: Donald E. Knuth, The Art of Computer Programming, Volume 2, §3.6. Inventory record v2:3.6: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-130/works/v2/3.6/

- **Record**: `v2:3.6` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/v2/3.6.toml))
- **Pages**: unknown
- **Edition**: Volume 2, third edition, 2002 ninth-printing generator revision; historical author code mirrored by TestU01
- **Parent**: `unknown` (no unit record yet)
- **Standing**: (provisional)
- **Evidence**: [testu01-uknuth.c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-130/sources/#src-testu01-uknuth-c) lines 404-412,443,588-596,626; [testu01-uknuth.tex](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-130/sources/#src-testu01-uknuth-tex) lines 28-85

The freely accessible historical author-program copies explicitly name section 3.6 and exercise 3.6-15. They establish the program connection, not the section title, span, complete list of algorithms or exercises. The concept records condense the routines and clearly label editorial invariants, counts and verification. Historical mirrored programs require seeding; the current author copies add a default seed. Unknown page locators are deliberate.

## Concepts

- **Defines**: [Subtractive lagged Fibonacci generator (lags 100 and 37)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-130/concepts/subtractive-lagged-fibonacci-generator/), [Buffered ran_array and ranf_array generators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-130/concepts/ran-array-generator/), [Initialization and separation of lagged-generator streams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-130/concepts/lagged-generator-stream-separation/)

## Knuth's cross-references

| Reference as printed | Inventoried candidates (by edition) |
|---|---|
| exercise 3.6-15 | not inventoried |

Knuth cites by section number, not by edition; every inventoried edition carrying the number is offered.

## Errata

| Erratum | Kind | Date | Item | Nature | Summary | Standing |
|---|---|---|---|---|---|---|
| [`err2.textxt:22`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-130/errata/#err2-textxt-22) 2.184 line $-9$ (26.03.30) | improvement | 2026-03-30 | v2:p184:l-9 | wording | Ensures high potency becomes "maximizes the potency". | (provisional) |
| [`err2.textxt:23`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-130/errata/#err2-textxt-23) 2.185 line 2 of point {(v)} (24.06.30) | improvement | 2024-06-30 | v2:p185:l2 | wording | Drops the qualifier "when m is the computer's word size" from a gcd-with-m recommendation. | (provisional) |

← [§3.5](@works/v2/3.5/) · [v2 contents](@works/v2/#contents) · [§4.1](@works/v2/4.1/) →
