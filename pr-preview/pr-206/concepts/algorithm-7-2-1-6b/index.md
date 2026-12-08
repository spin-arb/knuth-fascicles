# Algorithm 7.2.1.6B (Binary trees)

> Generates all n-node binary trees directly as preorder link tables l1..ln, r1..rn (root always node 1), with fewer than 9 memory references per tree on average (W. Skarbek 1988; step B3 from J. Korsh).

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/algorithm-7-2-1-6b/

Concept `algorithm-7-2-1-6b`, type algorithm.

# Algorithm 7.2.1.6B (Binary trees)

Generates all n-node binary trees directly as preorder link tables l1..ln, r1..rn (root always node 1), with fewer than 9 memory references per tree on average (W. Skarbek 1988; step B3 from J. Korsh).

- **Record**: `algorithm-7-2-1-6b` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-1-6b.toml))
- **Type**: algorithm
- **Aliases**: Algorithm B (7.2.1.6), Skarbek's algorithm

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **contract** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf4a/7.2.1.6/), p. 4 (draft pagination); observed): Input n \>= 1; visits all C_n binary trees with nodes labelled in preorder, as left links l_k (either k+1 or 0) and right links r_k.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc4a-ps-gz) p.4; R: n <= 8

### How it works

- **method** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf4a/7.2.1.6/), p. 4 (draft pagination); observed): Find the smallest j with l_j != 0 (resetting the nodes before it to a left-going chain); follow right links from y = l_j to the end of its right spine; detach that last node y from its parent (or clear l_j) and splice it in as j's new right child, keeping j's old right subtree as y's right subtree ('promote y').
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc4a-ps-gz) p.4; steps B3-B5
- **method** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf4a/7.2.1.6/), p. 4 (draft pagination); observed): Operative form: arrays l_1..l_{n+1}, r_1..r_n; start l_k = k+1, r_k = 0 (k \< n), l_n = r_n = 0 and sentinel l_{n+1} = 1. After each visit: j \<- 1; while l_j = 0 do (r_j \<- 0, l_j \<- j+1, j \<- j+1); stop if j \> n. Then y \<- l_j, k \<- 0; while r_y != 0 do (k \<- y, y \<- r_y). If k != 0 then r_k \<- 0 else l_j \<- 0. Finally r_y \<- r_j and r_j \<- y.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc4a-ps-gz) p.4; steps B1-B5; readback R2

### Cost and measurements

- **cost** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf4a/7.2.1.6/), p. 4 (draft pagination); observed): Mems between visits are 3j-2 in B3, h+1 in B4 and 4 in B5; summing with ballot numbers gives 8 2/3 + O(1/n) memory references per tree (exercise 44).
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc4a-ps-gz) p.4; exercise 44 p.36; answer 44

### Examples

- **example** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf4a/7.2.1.6/), p. 5 (draft pagination); observed): n = 4 (Table 2): (l1..l4; r1..r4) runs 2340;0000, then 0340;2000, then 2040;0300, then 2040;3000, then 0040;2300, ..., ending 0000;2340 (the right-going chain).
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc4a-ps-gz) p.5; Table 2; readback R2

### History

- **history** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf4a/7.2.1.6/), p. 4 (draft pagination); observed): W. Skarbek, Theoretical Computer Science 57 (1988); Table 2 shows its 14 outputs for n = 4 with the child counts e_k and scope s_k.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc4a-ps-gz) p.4; Table 2 p.5

## Where it is treated

| How | Section |
|---|---|
| defined | pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf4a/7.2.1.6/) |
| defined | `v4f4:7.2.1.6:alg-B` (no unit record yet) |
| defined | `v4a:7.2.1.6:alg-B` (no unit record yet) |
| defines (unit record) | v4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4a/7.2.1.6/) |
| defines (unit record) | v4f4 [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f4/7.2.1.6/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Natural correspondence between forests and binary trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/forest-binary-tree-correspondence/) | (observed) | pf4a p.4-5 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc4a-ps-gz)) |
| → analyses | [Catalan numbers C_n](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/catalan-number/) | (observed) | pf4a answer 44 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc4a-ps-gz)) |
| ← has variant | [Algorithm 7.2.1.6K (Korsh's colex binary trees, answer 22)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/algorithm-7-2-1-6k/) | (observed) | pf4a exercise 22 p.33 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc4a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f4.textxt:51`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/errata/#err4f4-textxt-51) | [v4f4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f4/) | p. 88, new sentence for the end of answer 45 | new-text | Appends a pointer from answer 45 to the addendum on page 105 (Skarbek's improvement, entry 66). | (observed) |
| [`err4f4.textxt:66`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/errata/#err4f4-textxt-66) | [v4f4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f4/) | p. 105, new copy for bottom of page | new-text | Adds Skarbek's improved Algorithm B* (generates binary trees in reverse order with an auxiliary table) with its mem count and citation to Fundamenta Informaticae 75 (2007). | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf4a-facets-confirm: second reading of the pf4a (7.2.1.6) facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/research/crosswalk/pf4a-facets-confirm/) | `research/crosswalk/pf4a-facets-confirm/` | 3 observation, 1 obstruction | 1 |
| [printed-v4f4-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/research/inventory/printed-v4f4-concept-locators/) | `research/inventory/printed-v4f4-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) Combinatorics in computer science | broader external class | (observed) | code and label 'Combinatorics in computer science' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: code and label re-read in the pinned file (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/msc2020/) | [`05C05`](https://zbmath.org/classification/?q=cc%3A05C05) Trees | related | (observed) | code and label 'Trees' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: code and label re-read in the pinned file (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/acm-ccs-2012/) | `10002950.10003624.10003625.10003628` | broader external class | (observed) | concept 'Mathematics of computing → Discrete mathematics → Combinatorics → Combinatorial algorithms' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: concept id and prefLabel path re-read in the pinned file (ACM CCS 2012 SKOS sha256 49f791172553…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
