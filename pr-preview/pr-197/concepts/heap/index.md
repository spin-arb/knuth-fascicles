# Heap (heap-ordered array)

> An array a[1..n] kept so that each entry is at least as large as its two children, a[floor(j/2)] >= a[j], giving an implicit binary tree with the maximum at the root; Knuth refers to Section 5.2.3 and Algorithm 5.2.3H for it and reuses it as a cost cutoff in Algorithm 7.2.2.1C$.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/concepts/heap/

Concept `heap`, type data-structure.

# Heap (heap-ordered array)

An array a[1..n] kept so that each entry is at least as large as its two children, a[floor(j/2)] >= a[j], giving an implicit binary tree with the maximum at the root; Knuth refers to Section 5.2.3 and Algorithm 5.2.3H for it and reuses it as a cost cutoff in Algorithm 7.2.2.1C$.

- **Record**: `heap` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/heap.toml))
- **Type**: data-structure
- **Aliases**: heap ordered array, binary heap

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf5c/7.2.2.1/), p. 53 (draft pagination); observed): Heap order: BEST\[floor(j/2)\] \>= BEST\[j\] for 1 \<= floor(j/2) \< j \<= K (citing Eq. 5.2.3); BEST\[1\] is then the largest of the K least costs, and a new smaller cost is sifted in as in Algorithm 5.2.3H.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc5c-ps-gz) p.53
- **definition** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf1a/7.1.3/), p. 32 (draft pagination); observed): An example of an implicit data structure: node j's parent is node floor(j/2), so no pointers are stored; the heap with n = 1 is rooted at node 1, in contrast with the sideways heap whose leaves are the odd numbers.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc1a-ps-gz) p.32

## Where it is treated

| How | Section |
|---|---|
| occurs | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf1a/7.1.3/) |
| occurs | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf5c/7.2.2.1/) |
| occurs | v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/v4f1/7.1.3/) |
| occurs | v4a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/v4a/7.1.3/) |
| occurs | v4f5 [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/v4f5/7.2.2.1/) |
| occurs | v4b [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/v4b/7.2.2.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| ← required by | [Algorithm 7.2.2.1C$ (min-cost covers)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/concepts/algorithm-7-2-2-1c-dollar/) | (observed) | pf5c:7.2.2.1 p.53 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc5c-ps-gz)): BEST table heap-ordered as in Eq. 5.2.3, sifted as in Algorithm 5.2.3H |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all3-prepre.ps.gz:106`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/errata/#all3-prepre-ps-gz-106) | [v3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/v3/) | p. 152, line 9 | bibliography | A CACM volume number in the heap history is corrected from 12 to 21. | (observed) |
| [`all3-prepre.ps.gz:107`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/errata/#all3-prepre-ps-gz-107) | [v3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/v3/) | p. 152, line 14 | bibliography | A citation of M. L. Fredman, JACM 46 (1999), is added to the heap discussion. | (observed) |
| [`all3-prepre.ps.gz:404`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/errata/#all3-prepre-ps-gz-404) | [v3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/v3/) | p. 642, answer 16 | algorithm | Answer 16's algorithm steps are labeled I1-I4 with bracketed names (make a new leaf, find parent, done?, sift up). | (observed) |
| [`all3-prepre.ps.gz:409`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/errata/#all3-prepre-ps-gz-409) | [v3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/v3/) | p. 644, line -7 | math | A sum's upper limit changes from t-1 to t-2 (t-ary heaps). | (observed) |
| [`err3-1e.ps.gz:129`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/errata/#err3-1e-ps-gz-129) | v3e1 | p. 153, line 4 below the tree | math | A condition becomes if and only if at least one. | (observed) |
| [`err3-1e.ps.gz:130`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/errata/#err3-1e-ps-gz-130) | v3e1 | p. 153, to precede line -3 | bibliography | Plan: newer priority-queue methods to be discussed (binomial queues, pagodas, pairing, skew, Fibonacci and relaxed heaps, calendar queues, Fishspear), with references; leftist trees called obsolete. | (observed) |
| [`err3-1e.ps.gz:131`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/errata/#err3-1e-ps-gz-131) | v3e1 | p. 156, replacement for bottom two lines | math | The asymptotic formulas for two heapsort statistics are replaced by sharper ones. | (observed) |
| [`err3-1e.ps.gz:132`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/errata/#err3-1e-ps-gz-132) | v3e1 | p. 157, replacement for lines 1--4 | history | The heapsort constants are said to lack theoretical explanation except leading terms, established by Schaffer and Sedgewick, with Schaffer's min and max. | (observed) |
| [`err3-1e.ps.gz:136`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/errata/#err3-1e-ps-gz-136) | v3e1 | p. 158, replacement for exercise 30 | exercise | Exercise 30 is replaced by Schaffer and Sedgewick's count of heaps with a given number of promotions, giving heapsort's average promotions. | (observed) |
| [`err3-1e.ps.gz:137`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/errata/#err3-1e-ps-gz-137) | v3e1 | p. 159, exercise 34 | exercise | Exercise 34 is rerated and its open question replaced by terms of the sequence and an asymptotic form to be shown. | (observed) |
| [`err3-1e.ps.gz:138`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/errata/#err3-1e-ps-gz-138) | v3e1 | p. 159, line 4 of exercise 35 | algorithm | A step in exercise 35 may swap left and right subtrees. | (observed) |
| [`err3-1e.ps.gz:139`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/errata/#err3-1e-ps-gz-139) | v3e1 | p. 159, new exercise | new-exercise | New exercise 38: heapsort's promotions are at least half N lg N. | (observed) |
| [`err3-1e.ps.gz:140`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/errata/#err3-1e-ps-gz-140) | v3e1 | p. 159, new exercise | new-exercise | New exercise 39: the expected distance of the kth-largest element from the root of a random heap. | (observed) |
| [`err3-1e.ps.gz:257`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/errata/#err3-1e-ps-gz-257) | v3e1 | p. 381, table entries for Heapsort | table | The summary table's heapsort entries are corrected (average and maximum). | (observed) |
| [`err3-1e.ps.gz:547`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/errata/#err3-1e-ps-gz-547) | v3e1 | p. 619, new answer | answer | New answer 30: the Schaffer-Sedgewick proof on heaps by number of promotions. | (observed) |
| [`err3-1e.ps.gz:548`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/errata/#err3-1e-ps-gz-548) | v3e1 | p. 619, answer 31 | history | Answer 31 credits J. Edighoffer (1981) and defines the twin heap. | (observed) |
| [`err3-1e.ps.gz:549`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/errata/#err3-1e-ps-gz-549) | v3e1 | p. 619, last line of answer 31 | history | Answer 31 notes van Leeuwen and Wood's interval heap. | (observed) |
| [`err3-1e.ps.gz:551`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/errata/#err3-1e-ps-gz-551) | v3e1 | p. 620, new answer | answer | New answer 38: proof of the heapsort promotion lower bound, with references to near-extremal permutations. | (observed) |
| [`err3-1e.ps.gz:552`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/errata/#err3-1e-ps-gz-552) | v3e1 | p. 620, new answer | answer | New answer 39: expected depth of the kth-largest element via digital search tree theory (Poblete). | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-mcr-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/research/inventory/printed-mcr-concept-locators/) | `research/inventory/printed-mcr-concept-locators/` | 5  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/classifications/msc2020/) | [`68P05`](https://zbmath.org/classification/?q=cc%3A68P05) Data structures | broader external class | (observed) | code and label 'Data structures' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); placement is a classification judgement, one reader ([`research/inventory/missing-concept-records`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records)); basis: an implicit tree data structure (pf1a p.32); second reading 2026-12-08, [`research/crosswalk/mcr-msc-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mcr-msc-second-reader:) code and label 'Data structures' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc1a-ps-gz) p.32 (sha256 9c86bfde…, fetched afresh, digest checked): heaps are cited as an implicit data structure with a binary tree structure; match judged agree (match strength remains a classification judgement) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/classifications/msc2020/) | [`68P10`](https://zbmath.org/classification/?q=cc%3A68P10) Searching and sorting | related | (observed) | code and label 'Searching and sorting' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); placement is a classification judgement, one reader ([`research/inventory/missing-concept-records`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records)); basis: the structure of heapsort and of priority selection (pf5c p.53 cites Algorithm 5.2.3H); second reading 2026-12-08, [`research/crosswalk/mcr-msc-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mcr-msc-second-reader:) code and label 'Searching and sorting' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc5c-ps-gz) p.53 (sha256 1d0cb9e9…, fetched afresh, digest checked): the heap-ordered BEST table is sifted as in Algorithm 5.2.3H (sorting by selection); match judged agree (match strength remains a classification judgement) |
