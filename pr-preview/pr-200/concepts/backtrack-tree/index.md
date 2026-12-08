# Backtrack tree (search tree) and its profile

> The tree whose nodes are the prefixes x1...xl for which every cutoff Pk (k <= l) holds, with root the empty prefix and edges labelled by the value appended; its nodes are exactly the times a backtrack program enters a level, so its size and per-node cost determine the running time. The profile (p0, 

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/backtrack-tree/

Concept `backtrack-tree`, type mathematical-object.

# Backtrack tree (search tree) and its profile

The tree whose nodes are the prefixes x1...xl for which every cutoff Pk (k <= l) holds, with root the empty prefix and edges labelled by the value appended; its nodes are exactly the times a backtrack program enters a level, so its size and per-node cost determine the running time. The profile (p0, p1, ..., pn) counts nodes per level, and pn is the number of solutions.

- **Record**: `backtrack-tree` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/backtrack-tree.toml))
- **Type**: mathematical-object
- **Aliases**: search tree, profile of a backtrack tree

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf5b/7.2.2/), p. 3 (draft pagination); observed): Node at tree level l-1 \<-\> prefix x1...xl-1 entered in step B2 at algorithm level l; edge from level l-1 to l labelled xl. Profile pk = number of nodes at tree level k; the leaves at level n are the solutions.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc5b-ps-gz) p.3

### Results

- **theorem** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf5b/7.2.2/), p. 27 (draft pagination); observed): Every finite tree is the backtrack tree of some choice of domains and cutoff properties: take Dk = {1, ..., maximum degree at level k-1} and let Pl hold exactly when x1.x2....xl is a node label in the tree's Dewey decimal notation.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc5b-ps-gz) exercise 3 p.27; answer p.36
- **formula** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf5b/7.2.2/), p. 20 (draft pagination); observed): Subtree cost: C(x1..xl) = c(x1..xl) + sum over children y of C(x1..xl y); C() is the program's total cost, the quantity Theorem 7.2.2E estimates.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc5b-ps-gz) p.20
- **formula** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf5b/7.2.2/), p. 24 (draft pagination); observed): Factoring: if the property splits as G(x1..xk) AND H(xk+1..xn), the backtrack tree's size is essentially the product of the trees for G and H, whereas solving them separately costs the sum.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc5b-ps-gz) p.24

### Cost and measurements

- **data** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf5b/7.2.2/), p. 4 (draft pagination); observed): Typical shape: the profile peaks well before the bottom level (8 queens near level 5, 16 queens near level 12; commafree m = 4 at levels 30 +- 10).
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc5b-ps-gz) pp.4, 18

### Examples

- **example** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf5b/7.2.2/), p. 21 (draft pagination); observed): For Pl = 'x1 \> x2 \> ... \> xl' on domains {1..n} the backtrack tree is the binomial tree Tn of 7.2.1.3, with C(n,l) nodes on level l+1 and 2^n nodes in all.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc5b-ps-gz) p.21

## Where it is treated

| How | Section |
|---|---|
| defined | pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf5b/7.2.2/) |
| defined | v4f5 [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/v4f5/7.2.2/) |
| defined | v4b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/v4b/7.2.2/) |
| occurs | pf9c [§7.2.2.9 Estimating backtrack costs](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf9c/7.2.2.9/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/backtracking/) | (observed) | pf5b:7.2.2 p.3 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc5b-ps-gz)) |
| ← required by | [Algorithm 7.2.2.9P (Path sampling)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/algorithm-7-2-2-9p/) | (observed) | pf9c:7.2.2.9 pp.1-2 ([fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc9c-ps-gz)) |
| ← required by | [Algorithm 7.2.2B (Basic backtrack)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/algorithm-7-2-2b/) | (observed) | pf5b:7.2.2 p.3: the tree is the trace of step B2 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc5b-ps-gz)) |
| ← required by | [Monte Carlo estimation of backtrack cost](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/backtrack-cost-estimation/) | (observed) | pf5b:7.2.2 pp.19-20 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc5b-ps-gz)) |
| ← required by | [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/backtracking/) | (observed) | pf5b:7.2.2 p.3 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc5b-ps-gz)) |
| ← generalised by | [Stratified tree and Chen subsets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/stratified-tree/) | (provisional) | pf9c:7.2.2.9 p.5: a search tree enriched with a stratum function (our reading of the relation; [fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc9c-ps-gz)) |
| ← required by | [Theorem 7.2.2E and Corollary 7.2.2E (unbiased Monte Carlo cost of a backtrack tree)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/theorem-7-2-2e/) | (observed) | pf5b:7.2.2 pp.19-20 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc5b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f5.textxt:19`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/errata/#err4f5-textxt-19) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/v4f5/) | p. 30, line 2 | wording | Backtrack tree discussion: specifies 'level 5 below the root'. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-2-2-backtracking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/research/crosswalk/wikidata-oeis-7-2-2-backtracking/) | `research/crosswalk/wikidata-oeis-7-2-2-backtracking/` | 5 observation, 1 obstruction | 7 |
| [concepts-backtracking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/research/inventory/concepts-backtracking/) | `research/inventory/concepts-backtracking/` | 2 observation, 1 operation, 1 obstruction, 1 conjecture | – |
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/oeis/) | [`A319283`](https://oeis.org/A319283) | related | (observed) | number of nodes of the n-queens backtrack tree; pinned in [`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv) (oeis) |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/oeis/) | [`A319284`](https://oeis.org/A319284) | related | (observed) | profiles of the n-queens backtrack tree; pinned in authorities.tsv (oeis) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) Combinatorics in computer science | broader external class | (observed) | MSC2020 'Combinatorics in computer science'; code and label verified in [`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv) (msc2020); match strength is our judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/wikidata/) | [`Q798554`](https://www.wikidata.org/wiki/Q798554) | related | (observed) | item Q798554, backtracking: class of algorithm (enwiki 'Backtracking', rev 2530029124), in the saved Special:EntityData answer ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); basis read on pf5b ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc5b-ps-gz), sha256 0e8695be…) p.3: the behaviour of Algorithm B is visualised as a tree called a search tree or backtrack tree; the structure a backtrack program traverses, not the method; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5b-pf9c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5b-pf9c-facets-second-reader)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/wikipedia/) | [`en:Backtracking`](https://en.wikipedia.org/wiki/Backtracking) | related | (observed) | article title is the enwiki sitelink of Q798554 in the saved Special:EntityData answer ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); basis read on pf5b ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc5b-ps-gz), sha256 0e8695be…) p.3: as for the Wikidata facet; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5b-pf9c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5b-pf9c-facets-second-reader)) |
