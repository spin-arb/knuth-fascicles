# §7 Introduction to combinatorial searching · v4f0

> Section 7, Introduction to combinatorial searching, in Volume 4, Fascicle 0 (v4f0) of The Art of Computer Programming: its recorded locators, with sources and standing.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f0/7/

Citation: Donald E. Knuth, The Art of Computer Programming, Volume 4, Fascicle 0, §7, pp. 1-35. Inventory record v4f0:7: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f0/7/

- **Record**: `v4f0:7` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/v4f0/7.toml))
- **Pages**: pp. 1–35
- **Exercises**: pp. 36–46
- **Answers**: pp. 135–155
- **Edition**: v4f0 printed fascicle 2008 (err4f0 page keys, final errata 2010-11)
- **Incorporated into**: v4a [§7 Combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4a/7/) — provisional; section-number match
- **Drafted in**: pf0a [§7 Introduction to combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0a/7/) (provisional)
- **Standing**: (provisional)
- **Evidence**: [err4f0.textxt](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-err4f0-textxt); [`research/inventory/v4f0-published-unit-records/data/page-zones.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f0-published-unit-records/data/page-zones.tsv)

Printed pages from the pf0a zone offset 0; the introduction's own draft has no unit record, so this record states only the located span and the errata count (18 entries on pages 3-44). Contents unknown.

Same section number in other works: pf0a [§7 Introduction to combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0a/7/), v4a [§7 Combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4a/7/), v4f2 [§7 Chapter 7 opening page (page 0)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f2/7/), v4f3 [§7 Chapter 7 opening page (page 0)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f3/7/), v4f4 [§7 Chapter 7 note (page 1)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f4/7/). A shared number is a navigation aid, not an established correspondence of pages or items.

## Concepts

- **Defines**: [Algorithm 7B (Bipartiteness testing)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/algorithm-7b/), [Algorithm 7H (Graph generator for specified degrees)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/algorithm-7h/), [Bipartite graph](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/bipartite-graph/), [Corollary 7H (Algorithm H succeeds on every graphical sequence)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/corollary-7h/), [Directed graph (digraph)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/directed-graph/), [Graph (simple undirected graph)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/graph/), [Graph algebra: complements, line graphs, sums, joins and products](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/graph-algebra/), [Graph coloring](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/graph-coloring/), [Graphical degree sequence](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/graphical-degree-sequence/), [Hamiltonian path and cycle problems](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/hamiltonian-cycle-problem/), [Hypergraph](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/hypergraph/), [Independent sets, vertex covers and cliques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/independent-set/), [Lemma 7M (majorized degree sequences stay graphical)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/lemma-7m/), [Orthogonal latin squares](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/orthogonal-latin-squares/), [SGB five-letter words and the graphs words(n,l,t,s)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/sgb-word-graph/), [Stanford GraphBase (SGB) representation and generators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/stanford-graphbase/), [Theorem 7B (a graph is bipartite iff it has no odd cycle)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/theorem-7b/), [Langford pairs](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/langford-pairs/)
- **Uses**: [Depth-first search](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/depth-first-search/)

Basis of the list: derived from and checked against the concept records (research/inventory/unit-concept-backfill/)

## Cited from

| Section | Reference as printed |
|---|---|
| v1f1 [§1.3.2´ The MMIX Assembly Language](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/1.3.2-prime/) | chapter 7 |
| pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf1a/7.1.3/) | section 7 |
| pf1b [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf1b/7.1.4/) | section 7 |

## Errata

| Erratum | Kind | Date | Item | Nature | Summary | Standing |
|---|---|---|---|---|---|---|
| [`err4f0.textxt:55`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err4f0-textxt-55) 4f0.135 line 3 of answer 7 (09.07.19) | improvement | 2009-07-19 | v4f0:7:ans-7 | notation | The printed sequence in answer 7 is named as d_0..d_2n before its description. | (observed) |
| [`err4f0.textxt:56`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err4f0-textxt-56) 4f0.141 end of answer 43 (09.12.30) | bug | 2009-12-30 | v4f0:7:ans-43 | math | End of answer 43: girth 4 corrected to girth 3. | (observed) |
| [`err4f0.textxt:57`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err4f0-textxt-57) 4f0.142 first line of answer 60 (09.04.26) | improvement | 2009-04-26 | v4f0:7:ans-60 | wording | Set A becomes "Let A" at the start of the answer. | (observed) |
| [`err4f0.textxt:58`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err4f0-textxt-58) 4f0.144 line 7 of answer 78 (09.04.26) | bug | 2009-04-26 | v4f0:7:ans-78 | math | A stated divisibility condition is weakened from multiples of 4 to even numbers. | (observed) |
| [`err4f0.textxt:59`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err4f0-textxt-59) 4f0.147 line 2 of answer 104 (09.12.03) | improvement | 2009-12-03 | v4f0:7:ans-104 | wording | Describes the roles of variables i and r more accurately (they delimit the available rows). | (observed) |
| [`err4f0.textxt:60`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err4f0-textxt-60) 4f0.147 replacement for all but the first paragraph of answer 105 (10.01.04) | bug | 2010-01-04 | v4f0:7:ans-105 | math | Replaces all but the first paragraph of answer 105 with a corrected proof about Algorithm H. | (observed) |
| [`err4f0.textxt:61`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err4f0-textxt-61) 4f0.148 replacement for first paragraph of answer 108 (10.01.04) | bug | 2010-01-04 | v4f0:7:ans-108 | algorithm | Replaces the first paragraph of answer 108: the digraph version of Algorithm H is described as a list of changes to its steps. | (observed) |
| [`err4f0.textxt:62`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err4f0-textxt-62) 4f0.150 line 2 of answer 133 (09.04.28) | amendment | 2009-04-28 | v4f0:7:ans-133 | history | Open question replaced by a result: Chimani (2009, branch-and-cut) proved fewer than 12 crossings is impossible. | (observed) |
| [`err4f0.textxt:13`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err4f0-textxt-13) 4f0.3 line $-13$ (08.02.13) | amendment | 2008-02-13 | v4f0:p3:l-13 | history | New bracketed note on the epigraph's source explaining that the missing accents in the cited title are not an error (the 1770 edition first used them). | (observed) |
| [`err4f0.textxt:14`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err4f0-textxt-14) 4f0.8 line 20 (10.10.09) | amendment | 2010-10-09 | v4f0:p8:l20 | bibliography | Journal citation completed with its series number (Annals of Math., series 2). | (provisional) |
| [`err4f0.textxt:15`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err4f0-textxt-15) 4f0.8 line 22 (09.07.19) | amendment | 2009-07-19 | v4f0:p8:l22 | wording | A research field is renamed in the text (discrete geometry and error-correcting codes in place of coding and cryptography). | (observed) |
| [`err4f0.textxt:16`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err4f0-textxt-16) 4f0.13 replacement for lines $-8$ and $-7$ (09.12.03) | amendment | 2009-12-03 | v4f0:p13:l-8 | notation | Replaces the bullet defining the cycle graph C_n: its edges, valid for n>=1, a true graph only for n>=3, a multigraph for n=1,2. | (observed) |
| [`err4f0.textxt:17`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err4f0-textxt-17) 4f0.24 lines 5 and 6 (09.09.24) | bug | 2009-09-24 | v4f0:p24:l5 | math | Corrects the neighbourhood-graph criterion: the condition is that some circle through u and v encloses no other point, not that the smallest such circle does. | (observed) |
| [`err4f0.textxt:18`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err4f0-textxt-18) 4f0.28 in {\eq(51)} (09.03.25) | improvement | 2009-03-25 | v4f0:7:eq-51 | notation | In the hypercube-as-product formula, the factors K_2 are written P_2. | (observed) |
| [`err4f0.textxt:19`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err4f0-textxt-19) 4f0.30 use a more robust version of Algorithm H (10.01.04) | bug | 2010-01-04 | v4f0:7:alg-H | algorithm | Gives a corrected, more robust version of Algorithm H (realising a degree sequence as a graph): all four steps are reprinted. | (observed) |
| [`err4f0.textxt:20`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err4f0-textxt-20) 4f0.32 line 8 (10.04.06) | bug | 2010-04-06 | v4f0:p32:l8 | bibliography | A cited publication year is corrected (1993 to 1994). | (observed) |
| [`err4f0.textxt:21`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err4f0-textxt-21) 4f0.33 new {\eq(60)} to match {\eq(57)} better (09.12.09) | amendment | 2009-12-09 | v4f0:7:eq-60 | math | Adds a new displayed formula (60), a set of exclusive-or and clause constraints arranged to parallel the earlier formula (57). | (observed) |
| [`err4f0.textxt:22`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err4f0-textxt-22) 4f0.36 the rating of exercise 2 (09.03.30) | amendment | 2009-03-30 | v4f0:7:ex-2 | exercise | Difficulty rating of exercise 2 raised from 18 to 20. | (observed) |
| [`err4f0.textxt:23`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err4f0-textxt-23) 4f0.37 the rating of exercise 18 (09.07.09) | amendment | 2009-07-09 | v4f0:7:ex-18 | exercise | Difficulty rating of exercise 18 raised from M23 to M26. | (observed) |
| [`err4f0.textxt:24`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err4f0-textxt-24) 4f0.37 the rating of exercise 23 (09.07.09) | amendment | 2009-07-09 | v4f0:7:ex-23 | exercise | Difficulty rating of exercise 23 raised from M21 to M23. | (observed) |
| [`err4f0.textxt:25`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err4f0-textxt-25) 4f0.39 in exercise 43 (08.07.31) | bug | 2008-07-31 | v4f0:7:ex-43 | figure | Warns that some copies show a stray ink blot on the rightmost illustration of exercise 43. | (observed) |
| [`err4f0.textxt:26`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err4f0-textxt-26) 4f0.41 line 2 of exercise 72 (10.09.29) | amendment | 2010-09-29 | v4f0:7:ex-72 | wording | Ancestors become inclusive ancestors (a node counts as its own ancestor). | (observed) |
| [`err4f0.textxt:27`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err4f0-textxt-27) 4f0.41 line 5 of exercise 75 (08.06.09) | bug | 2008-06-09 | v4f0:7:ex-75 | notation | An assignment is written with the assignment arrow instead of an equals sign. | (observed) |
| [`err4f0.textxt:28`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err4f0-textxt-28) 4f0.42 new rating for exercise 78 (09.04.28) | amendment | 2009-04-28 | v4f0:7:ex-78 | exercise | Difficulty rating of exercise 78 raised from M26 to M27. | (observed) |
| [`err4f0.textxt:29`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err4f0-textxt-29) 4f0.43 new rating for exercise 105 (09.12.07) | amendment | 2009-12-07 | v4f0:7:ex-105 | exercise | Difficulty rating of exercise 105 raised from M34 to M38. | (observed) |
| [`err4f0.textxt:30`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err4f0-textxt-30) 4f0.44 in exercise 119 because of the new {\eq(60)} (09.12.09) | amendment | 2009-12-09 | v4f0:7:ex-119 | math | A literal in the exercise's clause is changed (x3 to x4) to agree with the new formula (60). | (observed) |

← [§preface Preface](@works/v4f0/preface/) · [v4f0 contents](@works/v4f0/#contents) · [§7.1.1 Boolean basics (with the opening of Section 7.1)](@works/v4f0/7.1.1/) →
