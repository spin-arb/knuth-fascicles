# Rotation of binary trees

> The local restructuring (A(alpha,beta),gamma) <-> (alpha,B(beta,gamma)) of a binary tree, which changes three links, preserves symmetric order (forest postorder), corresponds to one application of the associative law, and is the step of Algorithm L's Gray code and the covering relation of the Tamari

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/tree-rotation/

Concept `tree-rotation`, type technique.

# Rotation of binary trees

The local restructuring (A(alpha,beta),gamma) <-> (alpha,B(beta,gamma)) of a binary tree, which changes three links, preserves symmetric order (forest postorder), corresponds to one application of the associative law, and is the step of Algorithm L's Gray code and the covering relation of the Tamari lattice.

- **Record**: `tree-rotation` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/tree-rotation.toml))
- **Type**: technique
- **Aliases**: left rotation, right rotation

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/), p. 7 (draft pagination); observed): Left rotation at A, whose right child is B: B takes A's place, A becomes B's left child and B's former left subtree beta becomes A's right subtree; in the forest, node A becomes the leftmost child of its right sibling. Right rotation is the inverse: the leftmost child of B becomes its left sibling.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4a-ps-gz) p.7; eqs. (12)-(13)

### How it works

- **invariant** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/), p. 7 (draft pagination); observed): Only three links change (A's right link, B's left link, and the pointer from above); symmetric order of the binary tree and postorder of the forest are preserved; the move is the associative law (alpha beta) gamma = alpha (beta gamma) inside a formula.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4a-ps-gz) p.7; eq. (14)

### Results

- **theorem** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/) [§7.2.1.6, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/exercises/), p. 52 (draft pagination); observed): Exercise 27(b): F' covers F in the Tamari lattice iff F arises from F' by one rotation (in the left-sibling/right-child representation a left rotation lowers exactly one scope coordinate by the least possible amount).
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4a-ps-gz) p.52; answer 27 p.52

### History

- **history** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/), p. 7 (draft pagination); observed): The balanced-search-tree rotations of Section 6.2.3; the Gray code by rotations is due to J. M. Lucas, D. Roelants van Baronaigien and F. Ruskey, J. Algorithms 15 (1993).
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4a-ps-gz) p.7

## Where it is treated

| How | Section |
|---|---|
| defined | pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/) |
| defined | v4f4 [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f4/7.2.1.6/) |
| defined | v4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1.6/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Tamari lattice of forests (and the associahedron)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/tamari-lattice/) | (observed) | pf4a answer 27(b) p.52: covering = rotation ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4a-ps-gz)) |
| ← implemented by | [Algorithm 7.2.1.6L (Linked binary trees by rotations)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-6l/) | (observed) | pf4a p.7-8 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4a-ps-gz)) |
| ← required by | [Tamari lattice of forests (and the associahedron)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/tamari-lattice/) | (observed) | pf4a answer 27 p.52 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf4a-facets-confirm: second reading of the pf4a (7.2.1.6) facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/crosswalk/pf4a-facets-confirm/) | `research/crosswalk/pf4a-facets-confirm/` | 3 observation, 1 obstruction | 1 |
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [pf4a-trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/pf4a-trees/) | `research/inventory/pf4a-trees/` | 9 observation, 4 next, 2 gap | 6 |
| [printed-v4f4-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/printed-v4f4-concept-locators/) | `research/inventory/printed-v4f4-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`68P05`](https://zbmath.org/classification/?q=cc%3A68P05) Data structures | broader external class | (observed) | code and label 'Data structures' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: code and label re-read in the pinned file (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`05C05`](https://zbmath.org/classification/?q=cc%3A05C05) Trees | related | (observed) | code and label 'Trees' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: code and label re-read in the pinned file (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/acm-ccs-2012/) | `10003752.10003809.10010031` | related | (observed) | concept 'Theory of computation → Design and analysis of algorithms → Data structures design and analysis' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: concept id and prefLabel path re-read in the pinned file (ACM CCS 2012 SKOS sha256 49f791172553…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikidata/) | [`Q541347`](https://www.wikidata.org/wiki/Q541347) | exact match | (observed) | Wikidata item for the English Wikipedia article 'Tree rotation' (Wikidata Query Service, [`research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json)); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): item 'tree rotation' (operation that rebalances a binary tree without changing the inorder sequence of its nodes), enwiki sitelink Tree rotation, not a redirect, re-read through the Wikidata Query Service 2026-12-08 ([`research/crosswalk/prefascicle-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikipedia/) | `en:Tree rotation` | exact match | (observed) | article title confirmed as a sitelink of Q541347 in [`research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): page 'Tree rotation' is an article, not a redirect, with wikibase_item=Q541347 (Wikipedia pageprops 2026-12-08, [`research/crosswalk/prefascicle-facets-second-reader/data/wp-1.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wp-1.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
