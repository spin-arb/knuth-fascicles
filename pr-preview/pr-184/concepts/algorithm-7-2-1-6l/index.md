# Algorithm 7.2.1.6L (Linked binary trees by rotations)

> Generates all n-node binary trees (equivalently forests) so that each is obtained from its predecessor by one rotation, changing three links, at about 9 memory references per tree; node n roams back and forth over each (n-1)-node listing.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/concepts/algorithm-7-2-1-6l/

Concept `algorithm-7-2-1-6l`, type algorithm.

# Algorithm 7.2.1.6L (Linked binary trees by rotations)

Generates all n-node binary trees (equivalently forests) so that each is obtained from its predecessor by one rotation, changing three links, at about 9 memory references per tree; node n roams back and forth over each (n-1)-node listing.

- **Record**: `algorithm-7-2-1-6l` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-1-6l.toml))
- **Type**: algorithm
- **Aliases**: Algorithm L (7.2.1.6), Lucas-Roelants van Baronaigien-Ruskey rotation Gray code

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **contract** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf4a/7.2.1.6/), p. 8 (draft pagination); observed): Visits all link tables l0 l1...ln, r1...rn of n-node binary trees in symmetric-order labelling (l0 = root), equivalently left-child/right-sibling links of forests in postorder; consecutive outputs differ by one rotation.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc4a-ps-gz) p.8; R: n <= 8, at most three links change

### How it works

- **method** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf4a/7.2.1.6/), p. 7 (draft pagination); observed): Plain-changes style recursion: given a forest on n-1 nodes with k roots, the k+1 forests with node n last in postorder arise by successively rotating the roots left under n; at the extremes (n rightmost or on top) any rotation of the other nodes is possible, so node n sweeps back and forth. Backpointers k_j and directions o_j drive the sweep.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc4a-ps-gz) p.7
- **method** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf4a/7.2.1.6/), p. 8 (draft pagination); observed): Operative form: arrays l_0..l_n, r_1..r_n, k_1..k_n, o_0..o_n. Start l_j = 0, r_j = j+1, k_j = j-1, o_j = -1 (1 \<= j \< n), l_0 = o_0 = 1, l_n = r_n = 0, k_n = n-1, o_n = -1. After each visit set j \<- n, p \<- 0 and repeat: if o_j \> 0, m \<- l_j and if m != 0 rotate right: stop if j = 0, else l_j \<- r_m, r_m \<- j, k_j \<- m, x \<- k_m, then l_p \<- m if x = 0 else r_x \<- m, and visit. If o_j \< 0, m \<- k_j and if m != 0 rotate left: r_m \<- l_j, l_j \<- m, x \<- k_m, k_j \<- x, then l_p \<- j if x = 0 else r_x \<- j, and visit; if m = 0 here set p \<- j. Whenever m = 0: o_j \<- -o_j, j \<- j-1.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc4a-ps-gz) p.8; steps L1-L5; readback R2

### Cost and measurements

- **cost** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf4a/7.2.1.6/), p. 8 (draft pagination); observed): Total mems: 4n+2 for initialisation, 2C_n + 3(C_{n-1} + ... + C_0) in step L3, and 6C_n - 6 in the rotations, i.e. 9 + O(n^{-1/2}) per tree (exercise 38); two per step could be saved by keeping o_n, l_n, k_n in registers.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc4a-ps-gz) p.8; exercise 38 p.36; answer 38
- **data** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf4a/7.2.1.6/), p. 9 (draft pagination); observed): Table 3 shows the 14 trees for n = 4 with k_j, the preorder permutation q (inverse of Table 1's p), the coforest, its scope coordinates u and the dual forest.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc4a-ps-gz) p.9; Table 3

### Examples

- **example** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf4a/7.2.1.6/), p. 9 (draft pagination); observed): n = 4 (Table 3): (l0..l4; r1..r4) runs 10000;2340, 10003;2400, 10002;4300, 40001;2300, 40021;3000, ..., ending 40102;0300.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc4a-ps-gz) p.9; Table 3; readback R2

### Limitations

- **limitation** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf4a/7.2.1.6/), p. 8 (draft pagination); observed): Its links are not comparable with Algorithm B's: L preserves inorder/postorder labelling, B preorder; exercise 25's Algorithm M achieves two link changes per step in preorder convention.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc4a-ps-gz) p.8

## Where it is treated

| How | Section |
|---|---|
| defined | pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf4a/7.2.1.6/) |
| defined | `v4f4:7.2.1.6:alg-L` (no unit record yet) |
| defined | `v4a:7.2.1.6:alg-L` (no unit record yet) |
| defines (unit record) | v4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/v4a/7.2.1.6/) |
| defines (unit record) | v4f4 [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/v4f4/7.2.1.6/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → implements | [Rotation of binary trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/concepts/tree-rotation/) | (observed) | pf4a p.7-8 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc4a-ps-gz)) |
| → implements | [Plain changes](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/concepts/plain-changes/) | (observed) | pf4a p.7: analogous to Algorithm 7.2.1.2P ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc4a-ps-gz)) |
| → solves | [Strings of nested parentheses and their encodings](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/concepts/nested-parentheses/) | (observed) | pf4a p.8: all n-node forests ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc4a-ps-gz)) |
| ← has variant | [Algorithm 7.2.1.6M (Pruning and grafting, answer 25)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/concepts/algorithm-7-2-1-6m/) | (observed) | pf4a p.8-9 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc4a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f4.textxt:47`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/errata/#err4f4-textxt-47) | [v4f4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/v4f4/) | p. 80, line 1 of answer 25 | cross-ref | Answer 25 says Algorithms N and L, not N and R (draft page 49). | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf4a-facets-confirm: second reading of the pf4a (7.2.1.6) facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/research/crosswalk/pf4a-facets-confirm/) | `research/crosswalk/pf4a-facets-confirm/` | 3 observation, 1 obstruction | 1 |
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [wikidata-7-2-1-generation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/research/crosswalk/wikidata-7-2-1-generation/) | `research/crosswalk/wikidata-7-2-1-generation/` | 3 observation | 4 |
| [printed-v4f4-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/research/inventory/printed-v4f4-concept-locators/) | `research/inventory/printed-v4f4-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) Combinatorics in computer science | broader external class | (observed) | code and label 'Combinatorics in computer science' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: code and label re-read in the pinned file (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/classifications/msc2020/) | [`05C05`](https://zbmath.org/classification/?q=cc%3A05C05) Trees | related | (observed) | code and label 'Trees' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: code and label re-read in the pinned file (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/classifications/acm-ccs-2012/) | `10002950.10003624.10003625.10003628` | broader external class | (observed) | concept 'Mathematics of computing → Discrete mathematics → Combinatorics → Combinatorial algorithms' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: concept id and prefLabel path re-read in the pinned file (ACM CCS 2012 SKOS sha256 49f791172553…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/classifications/wikidata/) | [`Q541347`](https://www.wikidata.org/wiki/Q541347) | related | (observed) | Wikidata item 'tree rotation' (operation that rebalances a binary tree without changing the inorder sequence of its nodes), enwiki sitelink en:Tree_rotation, fetched from the Wikidata Query Service 2026-12-07T21:21:15Z ([`research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json)); match strength is a classification judgement: the record's summary: each tree obtained from its predecessor by one rotation; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): item 'tree rotation' (operation that rebalances a binary tree without changing the inorder sequence of its nodes), enwiki sitelink Tree rotation, not a redirect, re-read through the Wikidata Query Service 2026-12-08 ([`research/crosswalk/prefascicle-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/classifications/wikipedia/) | [`en:Tree_rotation`](https://en.wikipedia.org/wiki/Tree_rotation) | related | (observed) | enwiki sitelink of Wikidata Q541347 ([`research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json)); same match as the item: the record's summary: each tree obtained from its predecessor by one rotation; match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): page 'Tree rotation' is an article, not a redirect, with wikibase_item=Q541347 (Wikipedia pageprops 2026-12-08, [`research/crosswalk/prefascicle-facets-second-reader/data/wp-1.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wp-1.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
