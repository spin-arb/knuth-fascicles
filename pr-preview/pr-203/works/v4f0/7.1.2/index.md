# §7.1.2 Boolean evaluation · v4f0

> Section 7.1.2, Boolean evaluation, in Volume 4, Fascicle 0 (v4f0) of The Art of Computer Programming: its recorded locators, with sources and standing.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f0/7.1.2/

Citation: Donald E. Knuth, The Art of Computer Programming, Volume 4, Fascicle 0, §7.1.2, pp. 97-126. Inventory record v4f0:7.1.2: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f0/7.1.2/

- **Record**: `v4f0:7.1.2` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/v4f0/7.1.2.toml))
- **Pages**: pp. 97–126
- **Exercises**: pp. 127–134
- **Answers**: pp. 181–200
- **Edition**: v4f0 printed fascicle 2008 (err4f0 page keys, final errata 2010-11)
- **Incorporated into**: v4a [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.1.2/) — provisional; section-number match
- **Drafted in**: pf0c [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0c/7.1.2/) (provisional)
- **Standing**: (provisional)
- **Evidence**: [err4f0.textxt](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-err4f0-textxt); [`research/inventory/v4f0-published-unit-records/data/page-zones.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f0-published-unit-records/data/page-zones.tsv)

Printed zone from pf0c offset 96 (text) and 143 (answers); the text/exercise boundary is the draft's, shifted, and unestablished in print; 8 errata entries on pages 102-131 and 26 on answers pages 181-199.

Same section number in other works: pf0c [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0c/7.1.2/), v4a [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.1.2/). A shared number is a navigation aid, not an established correspondence of pages or items.

## Concepts

- **Defines**: [Algorithm L (Find normal lengths)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-1-2l/), [n-to-2^n binary decoder (all minterms)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/binary-decoder/), [Boolean chain (straight-line Boolean computation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/boolean-chain/), [Lower bounds on combinational complexity](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/boolean-complexity-lower-bounds/), [4 x 4-bit S-boxes whose coordinates all have cost 7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/cost-seven-s-box/), [Footprint heuristic (upper bounds U(f) and footprints phi(f))](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/footprint-heuristic/), [Full adder, half adder and sideways addition chains](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/full-adder/), [Functional (Ashenhurst-Curtis) decomposition](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/functional-decomposition/), [Minimum-memory evaluation Cm(f)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/minimum-memory-computation/), [Partial Boolean function (don't-cares)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/partial-boolean-function/), [Theorem L (Shannon-Lupanov: C(n) ~ 2^n/n)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-1-2l/), [Theorem S (almost every Boolean function costs more than 2^n/n)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-1-2s/), [Tic-tac-toe as a Boolean chain](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/tic-tac-toe-boolean-player/), [Exact minimum cost via top-down, bottom-up and special chains](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/top-down-bottom-up-chain-search/)

Basis of the list: derived from and checked against the concept records (research/inventory/unit-concept-backfill/)

## Knuth's cross-references

| Reference as printed | Inventoried candidates (by edition) |
|---|---|
| pf0c:7.1.2 | not inventoried |

Knuth cites by section number, not by edition; every inventoried edition carrying the number is offered.

## Cited from

| Section | Reference as printed |
|---|---|
| pf0a [§7 Introduction to combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/7/) | section 7.1.2 |
| pf0b [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0b/7.1.1/) | section 7.1.2 |
| pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/) | section 7.1.2 |
| pf1b [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/7.1.4/) | section 7.1.2 |
| pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/) | section 7.1.2 |
| v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f6/7.2.2.2/) | section 7.1.2 |

## Errata

| Erratum | Kind | Date | Item | Nature | Summary | Standing |
|---|---|---|---|---|---|---|
| [`err4f0.textxt:73`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f0-textxt-73) 4f0.181 final line of answer 4 (10.11.25) | amendment | 2010-11-25 | v4f0:7.1.2:ans-4 | history | Closing bracket of answer 4 now cites Doerr's improvement of an exponent to -1/lg(sqrt3-1). | (observed) |
| [`err4f0.textxt:74`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f0-textxt-74) 4f0.182 line 1 (09.03.05) | improvement | 2009-03-05 | v4f0:p182:l1 | wording | Appropriate bit vector of weight 1 becomes the function's unique footprint vector. | (observed) |
| [`err4f0.textxt:75`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f0-textxt-75) 4f0.182 replacement for step U6 (09.03.04) | bug | 2009-03-04 | v4f0:7.1.2:alg-U | algorithm | Step U6 of Algorithm U is replaced, now treating a missing, larger or equal footprint value separately. | (observed) |
| [`err4f0.textxt:76`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f0-textxt-76) 4f0.182 answer 12 (10.05.02) | bug | 2010-05-02 | v4f0:7.1.2:ans-12 | math | One chain equation is corrected (x5 uses x4, not x2). | (observed) |
| [`err4f0.textxt:77`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f0-textxt-77) 4f0.184 addendum to answer 21 (10.08.09) | amendment | 2010-08-09 | v4f0:7.1.2:ans-21 | history | Adds an addendum: a vacuum-tube variant of the footprint method shows the hardest 4-variable function has cost at most 18, with a printed circuit. | (observed) |
| [`err4f0.textxt:78`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f0-textxt-78) 4f0.185 answer 36 (09.05.15) | improvement | 2009-05-15 | v4f0:7.1.2:ans-36 | math | Restates the depth claim and proof in terms of per-output depths D(y_j) and removes a proof sentence. | (observed) |
| [`err4f0.textxt:79`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f0-textxt-79) 4f0.186 lines $-6$ and $-5$ of answer 36 (09.05.15) | improvement | 2009-05-15 | v4f0:7.1.2:ans-36 | algorithm | Rewrites the construction for n=2^m+1: Q_(2n+1) is built from Q_(2n) plus one conjunction. | (observed) |
| [`err4f0.textxt:80`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f0-textxt-80) 4f0.186 in answer 37{(c)} (09.05.15) | improvement | 2009-05-15 | v4f0:7.1.2:ans-37 | math | Part (c): adds the condition n>2 and says the minimum has minimal cost. | (observed) |
| [`err4f0.textxt:81`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f0-textxt-81) 4f0.186 last line of answer 37{(c)} (09.05.15) | bug | 2009-05-15 | v4f0:7.1.2:ans-37 | math | Final formula of part (c): the logarithm now covers the floor expression. | (observed) |
| [`err4f0.textxt:82`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f0-textxt-82) 4f0.189 line 3 of answer 43 (10.04.28) | bug | 2010-04-28 | v4f0:7.1.2:ans-43 | math | Index shift in the transducer recurrence is corrected in two formulas. | (observed) |
| [`err4f0.textxt:83`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f0-textxt-83) 4f0.189 line 13 of answer 43 (10.03.08) | amendment | 2010-03-08 | v4f0:7.1.2:ans-43 | math | Base case b_1=a_1 added to the recurrence for b_j. | (observed) |
| [`err4f0.textxt:84`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f0-textxt-84) 4f0.189 last line of answer 43 (10.04.04) | amendment | 2010-04-04 | v4f0:7.1.2:ans-43 | math | Last line replaced: correct count 6p_(n-1)+(n-1)=28 and depth 4 rather than 5, with remark that a simple chain solves part (a) at lower cost but greater depth. | (observed) |
| [`err4f0.textxt:85`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f0-textxt-85) 4f0.189 in answer 44 (10.04.04) | bug | 2010-04-04 | v4f0:7.1.2:ans-44 | math | Corrects cost and depth statement (depth 6, occurring at z_3) and notes the conditional-sum comparison has depth 2m+1. | (observed) |
| [`err4f0.textxt:86`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f0-textxt-86) 4f0.190 replacement for last line of answer 52 (10.07.05) | amendment | 2010-07-05 | v4f0:7.1.2:ans-52 | math | Last line replaced by exact small values of C(n) for n=1..5 and the bound C(n+1)<=2C(n)+2 giving C(6)<=26, C(7)<=54. | (observed) |
| [`err4f0.textxt:87`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f0-textxt-87) 4f0.191 replacement for last line of answer 57 (09.08.17) | bug | 2009-08-17 | v4f0:7.1.2:ans-57 | figure | Last line replaced: the mapping from four-bit inputs 1010..1111 to digit images 0..5 is reprinted with figures. | (observed) |
| [`err4f0.textxt:88`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f0-textxt-88) 4f0.191 replacement for first six lines of answer 54 (10.10.02) | amendment | 2010-10-02 | v4f0:7.1.2:ans-54 | algorithm | First six lines replaced by a greedy-footprint chain of length 14 printed in full. | (observed) |
| [`err4f0.textxt:89`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f0-textxt-89) 4f0.191 in answer 55 (10.07.05) | amendment | 2010-07-05 | v4f0:7.1.2:ans-55 | math | Two small fixes: a count 30 becomes 29 and an operand index in one equation is corrected. | (observed) |
| [`err4f0.textxt:90`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f0-textxt-90) 4f0.191 additional material for answer 57 (10.07.05) | amendment | 2010-07-05 | v4f0:7.1.2:ans-57 | algorithm | Adds Stevenson's alternative 13-step chain with its truth tables, and an open question about 16 distinct outputs; the file says this change appears only in the hardcover. | (observed) |
| [`err4f0.textxt:91`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f0-textxt-91) 4f0.192 replacement for lines 2--6 of answer 59 (10.10.02) | amendment | 2010-10-02 | v4f0:7.1.2:ans-59 | algorithm | Lines 2-6 of answer 59 replaced by a new printed chain. | (observed) |
| [`err4f0.textxt:92`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f0-textxt-92) 4f0.192 new solution to exercise 61 (10.06.07) | amendment | 2010-06-07 | v4f0:7.1.2:ans-61 | new-text | New solution to exercise 61: a 17-gate circuit (Stevenson) generalising to 8m+1 gates for addition mod 2^m+1, plus Lee's alternative. | (observed) |
| [`err4f0.textxt:93`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f0-textxt-93) 4f0.193 line 5 of answer 66 (10.03.06) | amendment | 2010-03-06 | v4f0:7.1.2:ans-66 | figure | A printed board position is corrected (to either of two given variants). | (observed) |
| [`err4f0.textxt:94`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f0-textxt-94) 4f0.194 replacement for the first paragraph of answer 67 (10.03.07) | amendment | 2010-03-07 | v4f0:7.1.2:ans-67 | history | First paragraph replaced: best known solution is Stevenson's 818-gate circuit (2010), with the online source and an outline of how its special positions are combined. | (observed) |
| [`err4f0.textxt:95`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f0-textxt-95) 4f0.194 line 2 of answer 68 (10.07.05) | bug | 2010-07-05 | v4f0:7.1.2:ans-68 | math | A stated cost is corrected from 2^n times a polynomial to Omega(n 2^n). | (observed) |
| [`err4f0.textxt:96`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f0-textxt-96) 4f0.195 line 5 of answer 76 (10.05.08) | amendment | 2010-05-08 | v4f0:7.1.2:ans-76 | math | A sign is flipped in an asymptotic term (2^m+O(m) becomes 2^m-O(m)). | (observed) |
| [`err4f0.textxt:97`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f0-textxt-97) 4f0.197 answer 80 (09.03.20) | improvement | 2009-03-20 | v4f0:7.1.2:ans-80 | wording | Editorial: part label (a) is inserted and the journal citation moved to the end. | (observed) |
| [`err4f0.textxt:98`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f0-textxt-98) 4f0.199 line $-3$ (09.03.22) | bug | 2009-03-22 | v4f0:p199:l-3 | typo | fewer then corrected to "fewer than". | (observed) |
| [`err4f0.textxt:47`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f0-textxt-47) 4f0.102 line $-17$ (09.02.14) | improvement | 2009-02-14 | v4f0:p102:l-17 | cross-ref | Adds a pointer to Section 7.1.3, formula (83), where the text introduces the bitwise formulas computing u and v from t. | (observed) |
| [`err4f0.textxt:48`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f0-textxt-48) 4f0.104 replacement for lines 18--34 (10.08.09) | bug | 2010-08-09 | v4f0:p104:l18 | history | Rewrites the account of the Harvard vacuum-tube cost model: four gate kinds with their costs, why a function and its complement can differ in cost, 402 equivalence classes of 4-variable functions instead of 222, and the hardest class evaluated with 20 control grids. | (observed) |
| [`err4f0.textxt:49`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f0-textxt-49) 4f0.113 replacement for {\eq(43)} and the preceding line (10.07.05) | amendment | 2010-07-05 | v4f0:7.1.2:eq-43 | algorithm | Replaces formula (43) and the line before it: the seven-segment-style chain of 22 steps is now said to improve to 21 steps when one variable is chosen non-greedily (David Stevenson), with the new chain printed. | (observed) |
| [`err4f0.textxt:50`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f0-textxt-50) 4f0.127 in exercise 37 (09.05.15) | bug | 2009-05-15 | v4f0:7.1.2:ex-37 | math | Adds two missing hypotheses: part (b) fixes the parameter m and part (c) requires n>1. | (observed) |
| [`err4f0.textxt:51`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f0-textxt-51) 4f0.128 line 3 of exercise 42 (10.04.06) | bug | 2010-04-06 | v4f0:7.1.2:ex-42 | math | Swaps subscripts in one conjunction (u/v roles interchanged) in line 3. | (observed) |
| [`err4f0.textxt:52`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f0-textxt-52) 4f0.128 in exercise 43 (10.03.08) | amendment | 2010-03-08 | v4f0:7.1.2:ex-43 | math | Sharpens two hypotheses: k>=1 odd in part (a); transducer with two states in part (b). | (observed) |
| [`err4f0.textxt:53`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f0-textxt-53) 4f0.130 line 4 of exercise 67 (10.03.07) | amendment | 2010-03-07 | v4f0:7.1.2:ex-67 | wording | The goal of the player is restated: legal and minimising the opponent's worst-case outcome. | (observed) |
| [`err4f0.textxt:54`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f0-textxt-54) 4f0.131 line 1 of exercise 76{(c)} (10.05.08) | bug | 2010-05-08 | v4f0:7.1.2:ex-76 | math | An Iverson-bracket comparison in part (c) is reversed (j>l becomes j<l). | (observed) |

← [§7.1.1 Boolean basics (with the opening of Section 7.1)](@works/v4f0/7.1.1/) · [v4f0 contents](@works/v4f0/#contents)
