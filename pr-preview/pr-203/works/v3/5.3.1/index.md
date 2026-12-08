# §5.3.1 Minimum-Comparison Sorting · v3

> Section 5.3.1, Minimum-Comparison Sorting, in Volume 3 (v3) of The Art of Computer Programming: its recorded locators, with sources and standing.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v3/5.3.1/

Citation: Donald E. Knuth, The Art of Computer Programming, Volume 3, §5.3.1, pp. 180-197. Inventory record v3:5.3.1: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v3/5.3.1/

- **Record**: `v3:5.3.1` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/v3/5.3.1.toml))
- **Pages**: pp. 180–197
- **Edition**: v3 2nd ed. (1998), pagination as in the scanned contents
- **Parent**: v3 [§5.3 Optimum Sorting](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v3/5.3/)
- **Incorporated into**: none (a hardcover volume)
- **Standing**: (observed)
- **Evidence**: [v3-contents-scan](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-v3-contents-scan)

Title, parent and printed span from the Volume 3 contents pages (scan pinned as v3-contents-scan, research/errata/v1-v3-contents-units); a span that ends on the start page of the next section shares that page with it. Items not listed by this source stay unknown.

## Cited from

| Section | Reference as printed |
|---|---|
| pf12a [§7.4.1.2 Depth-first search](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf12a/7.4.1.2/) | section 5.3.1 |

## Errata

| Erratum | Kind | Date | Item | Nature | Summary | Standing |
|---|---|---|---|---|---|---|
| [`all3-pre.ps.gz:31`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all3-pre-ps-gz-31) Page 192 new paragraph to follow line 13 (16 Jan 2022) | amendment | 2022-01-16 | v3:p192 | new-text | A new paragraph records that bounds on the minimum number of comparisons S(n) had reached lg n! plus a linear term, and that Sergeev (2021) proved lg n! plus a sublinear term, an asymptotic breakthrough. | (observed) |
| [`all3-prepre.ps.gz:120`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all3-prepre-ps-gz-120) Page 183 line 23 (09 Aug 1998) | bug | 1998-08-09 | v3:p183:l23 | math | The information-theoretic bound is ceiling(lg n!), not ceiling(ln n!). | (observed) |
| [`all3-prepre.ps.gz:121`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all3-prepre-ps-gz-121) Page 183 line 3 before (5) (10 Apr 2009) | amendment | 2009-04-10 | v3:p183 | wording | A description of how a sorting method begins is simplified (no comparison with merging four elements). | (observed) |
| [`all3-prepre.ps.gz:122`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all3-prepre-ps-gz-122) Page 184 line 2 after (6) (05 Feb 2009) | improvement | 2009-02-05 | v3:p184 | math | "two more" becomes "one or two more" comparisons. | (observed) |
| [`all3-prepre.ps.gz:123`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all3-prepre-ps-gz-123) Page 188 row b and column e of (24) (16 Jun 1998) | bug | 1998-06-16 | v3:5.3.1:eq-24 | table | An entry of matrix (24) in row b, column e changes from 9 to 7. | (observed) |
| [`all3-prepre.ps.gz:124`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all3-prepre-ps-gz-124) Page 189 in Eq. (26) (28 Oct 2000) | bug | 2000-10-28 | v3:5.3.1:eq-26 | math | Eq. (26) has its primes on the factorials and graphs corrected. | (observed) |
| [`all3-prepre.ps.gz:125`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all3-prepre-ps-gz-125) Page 192 lines 3--5 (02 Jan 2007) | amendment | 2007-01-02 | v3:p192:l3 | new-text | The open question about S(13) is replaced by Peczarski's results (S(13)=34, S(14)=38, S(15)=42, S(22)=71), so merge insertion is optimal there too, with a remark about S(16). | (observed) |
| [`all3-prepre.ps.gz:126`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all3-prepre-ps-gz-126) Page 193 lines 2 and 3 after the figure (14 Apr 2006) | amendment | 2006-04-14 | v3:p193 | history | The attribution is made precise: the result was first obtained by A. Gleason in an internal IBM memorandum (1956). | (observed) |
| [`all3-prepre.ps.gz:127`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all3-prepre-ps-gz-127) Page 194 line 1 (22 Sep 2007) | amendment | 2007-09-22 | v3:p194:l1 | new-text | A paragraph is headed "(Weak orderings.)". | (observed) |
| [`all3-prepre.ps.gz:128`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all3-prepre-ps-gz-128) Page 197 exercise 35 (20 Aug 2002) | amendment | 2002-08-20 | v3:5.3.1:ex-35 | exercise | Exercise 35 asks about S(14) rather than S(13) (exercises close 5.3.1). | (observed) |
| [`all3-prepre.ps.gz:416`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all3-prepre-ps-gz-416) Page 653 line 3 of answer 3 (05 Oct 1999) | bug | 1999-10-05 | v3:5.3.1:ans-3 | typo | A parenthesis is removed after Eq. 1.2.9-(10) in answer 3. | (provisional) |
| [`all3-prepre.ps.gz:417`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all3-prepre-ps-gz-417) Page 653 line 13 of answer 3 (16 Aug 2001) | amendment | 2001-08-16 | v3:5.3.1:ans-3 | bibliography | A citation in answer 3 becomes Phil. Mag. (4) 18. | (provisional) |
| [`all3-prepre.ps.gz:418`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all3-prepre-ps-gz-418) Page 655 line 2 of answer 7 (05 Oct 1999) | improvement | 1999-10-05 | v3:5.3.1:ans-7 | math | A 6 is written as 2 times 3 in answer 7. | (provisional) |
| [`all3-prepre.ps.gz:419`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all3-prepre-ps-gz-419) Page 657 line -5 (05 Oct 1999) | bug | 1999-10-05 | v3:p657:l-5 | typo | A comma after "noninteger" becomes a period. | (provisional) |
| [`all3-prepre.ps.gz:420`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all3-prepre-ps-gz-420) Page 658 answer 35 (20 Aug 2002) | amendment | 2002-08-20 | v3:5.3.1:ans-35 | answer | Answer 35 is to be deleted, since exercise 35 has changed (paired with exercise 35's change on p.197, same day). | (observed) |
| [`err3.textxt:12`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err3-textxt-12) 3.192 line 16 (22.08.12) | amendment | 2022-08-12 | v3:p192:l16 | bibliography | The volume number of a Russian computational-mathematics journal citation changes from 62 to 61. | (observed) |
| [`err3.textxt:13`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err3-textxt-13) 3.197 new exercise (23.12.20) | amendment | 2023-12-20 | v3:5.3.1:ex-37 | new-exercise | New exercise 37 (rating HM39, Stanley 1981): a log-concavity inequality for entries of a graph matrix defined after equation (33); its answer is added on page 658 (entry 47). | (observed) |
| [`err3.textxt:44`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err3-textxt-44) 3.657 line 2 of answer 28 (23.11.11) | improvement | 2023-11-11 | v3:5.3.1:ans-28 | wording | The word optimal is changed to optimum in line 2 of the answer. | (provisional) |
| [`err3.textxt:45`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err3-textxt-45) 3.657 replacement for lines 4 and following of answer 31 (23.11.12) | bug | 2023-11-12 | v3:5.3.1:ans-31 | answer | Replacement for the answer's tail: a 2023 comparison-exchange tree by Filip Stappers achieves the stated bound, with average 7 comparison-exchanges. | (provisional) |
| [`err3.textxt:46`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err3-textxt-46) 3.657 new answer (23.11.11) | amendment | 2023-11-11 | v3:5.3.1:ans-32 | new-text | New answer 32: Stappers showed S_e(n)=S(n) for n=6 and 7. | (provisional) |
| [`err3.textxt:47`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err3-textxt-47) 3.658 new answer (23.12.20) | amendment | 2023-12-20 | v3:5.3.1:ans-37 | new-text | New answer to exercise 37 (added on page 197): the log-concavity has an algebraic proof (JCT A31, 1981) but no combinatorial one is known. | (observed) |

← [§5.3 Optimum Sorting](@works/v3/5.3/) · [v3 contents](@works/v3/#contents) · [§5.3.2 Minimum-Comparison Merging](@works/v3/5.3.2/) →
