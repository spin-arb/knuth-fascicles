# Heap (heap-ordered array)

> An array a[1..n] kept so that each entry is at least as large as its two children, a[floor(j/2)] >= a[j], giving an implicit binary tree with the maximum at the root; Knuth refers to Section 5.2.3 and Algorithm 5.2.3H for it and reuses it as a cost cutoff in Algorithm 7.2.2.1C$.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/heap/

Concept `heap`, type data-structure.

# Heap (heap-ordered array)

An array a[1..n] kept so that each entry is at least as large as its two children, a[floor(j/2)] >= a[j], giving an implicit binary tree with the maximum at the root; Knuth refers to Section 5.2.3 and Algorithm 5.2.3H for it and reuses it as a cost cutoff in Algorithm 7.2.2.1C$.

- **Record**: `heap` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/heap.toml))
- **Type**: data-structure
- **Aliases**: heap ordered array, binary heap

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf5c/7.2.2.1/), p. 53 (draft pagination); observed): Heap order: BEST\[floor(j/2)\] \>= BEST\[j\] for 1 \<= floor(j/2) \< j \<= K (citing Eq. 5.2.3); BEST\[1\] is then the largest of the K least costs, and a new smaller cost is sifted in as in Algorithm 5.2.3H.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc5c-ps-gz) p.53
- **definition** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf1a/7.1.3/), p. 32 (draft pagination); observed): An example of an implicit data structure: node j's parent is node floor(j/2), so no pointers are stored; the heap with n = 1 is rooted at node 1, in contrast with the sideways heap whose leaves are the odd numbers.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc1a-ps-gz) p.32

## Where it is treated

| How | Section |
|---|---|
| occurs | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf1a/7.1.3/) |
| occurs | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf5c/7.2.2.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| ← required by | [Algorithm 7.2.2.1C$ (min-cost covers)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/algorithm-7-2-2-1c-dollar/) | (observed) | pf5c:7.2.2.1 p.53 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc5c-ps-gz)): BEST table heap-ordered as in Eq. 5.2.3, sifted as in Algorithm 5.2.3H |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/classifications/msc2020/) | [`68P05`](https://zbmath.org/classification/?q=cc%3A68P05) Data structures | broader external class | (observed) | code and label 'Data structures' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); placement is a classification judgement, one reader ([`research/inventory/missing-concept-records`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records)); basis: an implicit tree data structure (pf1a p.32); second reading 2026-12-08, [`research/crosswalk/mcr-msc-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mcr-msc-second-reader:) code and label 'Data structures' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc1a-ps-gz) p.32 (sha256 9c86bfde…, fetched afresh, digest checked): heaps are cited as an implicit data structure with a binary tree structure; match judged agree (match strength remains a classification judgement) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/classifications/msc2020/) | [`68P10`](https://zbmath.org/classification/?q=cc%3A68P10) Searching and sorting | related | (observed) | code and label 'Searching and sorting' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); placement is a classification judgement, one reader ([`research/inventory/missing-concept-records`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records)); basis: the structure of heapsort and of priority selection (pf5c p.53 cites Algorithm 5.2.3H); second reading 2026-12-08, [`research/crosswalk/mcr-msc-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mcr-msc-second-reader:) code and label 'Searching and sorting' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc5c-ps-gz) p.53 (sha256 1d0cb9e9…, fetched afresh, digest checked): the heap-ordered BEST table is sifted as in Algorithm 5.2.3H (sorting by selection); match judged agree (match strength remains a classification judgement) |
