# Natural correspondence between forests and binary trees

> The bijection of Section 2.3.2 between n-node ordered forests and n-node binary trees (left link = leftmost child, right link = right sibling) on which 7.2.1.6 builds; the section adds conjugate, transpose and dual operations and alternative link conventions that make different generators natural.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/forest-binary-tree-correspondence/

Concept `forest-binary-tree-correspondence`, type technique.

# Natural correspondence between forests and binary trees

The bijection of Section 2.3.2 between n-node ordered forests and n-node binary trees (left link = leftmost child, right link = right sibling) on which 7.2.1.6 builds; the section adds conjugate, transpose and dual operations and alternative link conventions that make different generators natural.

- **Record**: `forest-binary-tree-correspondence` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/forest-binary-tree-correspondence.toml))
- **Type**: technique
- **Aliases**: left-child/right-sibling representation, rotation correspondence

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf4a/7.2.1.6/), p. 1 (draft pagination); observed): Binary tree of a forest: node x's left subtree is its leftmost child (or an external node if childless), its right subtree its right sibling (external if rightmost); the forest's roots are siblings and the leftmost root is the binary tree's root. Forest preorder = binary-tree preorder, forest postorder = binary-tree symmetric order (inorder).
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc4a-ps-gz) p.1; eq. (4)
- **definition** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf4a/7.2.1.6/), p. 31 (draft pagination); observed): Exercises 11-12: the conjugate F^R mirrors the forest left-to-right; the transpose F^T swaps left and right links of its binary tree; repeated conjugation/transposition partitions forests into cognate classes (exercise 18).
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc4a-ps-gz) p.31; exercises 11, 12, 18 p.31-32

### How it works

- **construction** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf4a/7.2.1.6/), p. 5 (draft pagination); observed): Alternative linking by left sibling and rightmost child (exercise 2.3.2-5) turns forest preorder into binary-tree inorder; in that view the scope coordinates s_j are right-subtree sizes and the colex forest of Algorithm P corresponds to Algorithm B's preorder links, which explains B's validity (Table 2 last column; exercise 19).
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc4a-ps-gz) p.5; Table 2; exercise 19 p.32
- **construction** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf4a/) [§7.2.1.6, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf4a/7.2.1.6/exercises/), p. 36 (draft pagination); observed): Exercise 33: a single permutation sigma of {1..n} encodes both link fields of a binary tree in symmetric order (left link = sigma k when sigma k \< k, right link = sigma k when sigma k \> k); for left-sibling/right-child form its cycles are the families of the forest.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc4a-ps-gz) p.36; exercise 33 p.36; answer 33

### Results

- **formula** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf4a/7.2.1.6/), p. 4 (draft pagination); observed): Per-node encodings used with preorder labelling: e_k = number of children, s_k = number of descendants (size of k's left binary subtree); s_k + 1 is the SCOPE link length of 2.3.3-(5); c_k = depth. Exercise 9: c_k = \[s1 \>= k-1\] + \[s2 \>= k-2\] + ... + \[s_{k-1} \>= 1\].
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc4a-ps-gz) p.4; Table 2; exercise 9 p.31

## Where it is treated

| How | Section |
|---|---|
| defined | pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf4a/7.2.1.6/) |
| defined | v4f4 [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v4f4/7.2.1.6/) |
| defined | v4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v4a/7.2.1.6/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Strings of nested parentheses and their encodings](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/nested-parentheses/) | (observed) | pf4a pp.0-2: (1) -> (2) -> (4) ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc4a-ps-gz)) |
| ← required by | [Algorithm 7.2.1.6B (Binary trees)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/algorithm-7-2-1-6b/) | (observed) | pf4a p.4-5 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc4a-ps-gz)) |
| ← required by | [Strings of nested parentheses and their encodings](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/nested-parentheses/) | (observed) | pf4a pp.1-2 eqs. (2), (4) ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc4a-ps-gz)) |
| ← specialised by | [Schroder trees and Schroder numbers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/schroder-tree/) | (observed) | pf4a exercise 66 p.39 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc4a-ps-gz)) |
| ← required by | [Tamari lattice of forests (and the associahedron)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/tamari-lattice/) | (observed) | pf4a exercise 27 p.34 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc4a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all1-prepre.ps.gz:288`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/errata/#all1-prepre-ps-gz-288) | [v1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v1/) | p. 335, line 1 | wording | The rotation turning the forest diagram into the binary tree diagram is specified as 45 degrees clockwise. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf4a-facets-confirm: second reading of the pf4a (7.2.1.6) facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/research/crosswalk/pf4a-facets-confirm/) | `research/crosswalk/pf4a-facets-confirm/` | 3 observation, 1 obstruction | 1 |
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [pf4a-trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/research/inventory/pf4a-trees/) | `research/inventory/pf4a-trees/` | 9 observation, 4 next, 2 gap | 6 |
| [printed-v4f4-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/research/inventory/printed-v4f4-concept-locators/) | `research/inventory/printed-v4f4-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/msc2020/) | [`05C05`](https://zbmath.org/classification/?q=cc%3A05C05) Trees | broader external class | (observed) | code and label 'Trees' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: code and label re-read in the pinned file (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/msc2020/) | [`68P05`](https://zbmath.org/classification/?q=cc%3A68P05) Data structures | related | (observed) | code and label 'Data structures' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: code and label re-read in the pinned file (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/acm-ccs-2012/) | `10002950.10003624.10003633.10003634` | broader external class | (observed) | concept 'Mathematics of computing → Discrete mathematics → Graph theory → Trees' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: concept id and prefLabel path re-read in the pinned file (ACM CCS 2012 SKOS sha256 49f791172553…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/wikidata/) | [`Q10854318`](https://www.wikidata.org/wiki/Q10854318) | close match | (observed) | Wikidata item for the English Wikipedia article 'Left-child right-sibling binary tree' (Wikidata Query Service, [`research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json)); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): item 'left-child right-sibling binary tree' (type of binary tree), enwiki sitelink Left-child right-sibling binary tree, not a redirect, re-read through the Wikidata Query Service 2026-12-08 ([`research/crosswalk/prefascicle-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wqs.json)); match judged agree with a note: the item is the representation, the record the bijection it realises; closeMatch holds ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/wikipedia/) | `en:Left-child right-sibling binary tree` | close match | (observed) | article title confirmed as a sitelink of Q10854318 in [`research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): page 'Left-child right-sibling binary tree' is an article, not a redirect, with wikibase_item=Q10854318 (Wikipedia pageprops 2026-12-08, [`research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json)); match judged agree with a note: the article is the representation, the record the bijection it realises; closeMatch holds ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/wikidata/) | [`Q380172`](https://www.wikidata.org/wiki/Q380172) | related | (observed) | Wikidata item for the English Wikipedia article 'Binary tree' (Wikidata Query Service, [`research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json)); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): item 'binary tree' (tree data structure in which each node has at most two children), enwiki sitelink Binary tree, not a redirect, re-read through the Wikidata Query Service 2026-12-08 ([`research/crosswalk/prefascicle-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/wikipedia/) | `en:Binary tree` | related | (observed) | article title confirmed as a sitelink of Q380172 in [`research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): page 'Binary tree' is an article, not a redirect, with wikibase_item=Q380172 (Wikipedia pageprops 2026-12-08, [`research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
