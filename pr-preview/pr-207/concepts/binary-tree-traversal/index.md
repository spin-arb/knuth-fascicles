# Tree traversal order (preorder of a binary tree)

> Visiting the nodes of a binary tree in a fixed order (preorder, inorder, postorder) as in Section 2.3.1; in 7.2.1.4 two binary trees contain all partitions, and preorder of the second gives lexicographic order.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/binary-tree-traversal/

Concept `binary-tree-traversal`, type technique.

# Tree traversal order (preorder of a binary tree)

Visiting the nodes of a binary tree in a fixed order (preorder, inorder, postorder) as in Section 2.3.1; in 7.2.1.4 two binary trees contain all partitions, and preorder of the second gives lexicographic order.

- **Record**: `binary-tree-traversal` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/binary-tree-traversal.toml))
- **Type**: technique
- **Aliases**: preorder, tree traversal

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### How it works

- **construction** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf3b/) [§7.2.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf3b/7.2.1.4/), p. 18 (draft pagination); observed): Exercise 10: (a) a binary tree containing every partition of every integer and (b) one containing all partitions of a given n.
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc3b-ps-gz) p.18

### Results

- **theorem** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf3b/) [§7.2.1.4, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf3b/7.2.1.4/exercises/), p. 52 (draft pagination); observed): Answer 10: in (b) the partitions into m parts sit on level n - m in lexicographic order, and preorder of the whole tree gives lexicographic order.
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc3b-ps-gz) p.52

## Where it is treated

| How | Section |
|---|---|
| occurs | pf3b [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf3b/7.2.1.4/) |
| occurs | v4f3 [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f3/7.2.1.4/) |
| occurs | v4a [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4a/7.2.1.4/) |

## Neighbourhood

## Exercises

Exercises that the inventory's exercise-semantics records link to this concept, with what each asks. Problems and results are summarised on the exercise pages, in the inventory's own words.

| Exercise | Link | Task | Standing |
|---|---|---|---|
| pf3b [§7.2.1.4 exercise 10](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf3b/7.2.1.4/exercises/#ex-10-about) | concerns | characterise | (provisional) |

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err1-2e.ps.gz:437`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err1-2e-ps-gz-437) | v1e2 | p. 560, better answer to exercise 13 | answer | A better answer to exercise 13 (Araujo) gives postorder traversal with a last-visited pointer. | (observed) |
| [`err1-2e.ps.gz:438`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err1-2e-ps-gz-438) | v1e2 | p. 562, replacement for answer 21 | answer | Answer 21 is replaced by Morris's stackless traversal, Robson's method and Lindstrom-Dwyer triple-order traversal, with a pointer to prepostorder. | (observed) |
| [`err1-2e.ps.gz:439`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err1-2e-ps-gz-439) | v1e2 | p. 562, replacement for answer 22 (extends to page 563) | program | Answer 22 is replaced by a MIX program for Morris's traversal with its running time. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-pf3b-pf0a-v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/) | `research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/` | 4 observation | 12 |
| [printed-mcr-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/inventory/printed-mcr-concept-locators/) | `research/inventory/printed-mcr-concept-locators/` | 5  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/msc2020/) | [`05C05`](https://zbmath.org/classification/?q=cc%3A05C05) Trees | related | (provisional) | code and label 'Trees' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); placement is a classification judgement, one reader ([`research/inventory/missing-concept-records`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records)); basis: trees; second reading 2026-12-08, [`research/crosswalk/mcr-msc-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mcr-msc-second-reader:) code and label 'Trees' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc3b-ps-gz) p.18 (sha256 27406c17…, fetched afresh, digest checked), [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc3b-ps-gz) p.52 (sha256 27406c17…, fetched afresh, digest checked): the concept is a visiting order (Section 2.3.1), not trees as graphs; the trees of exercise 10 are walked in preorder, so 05C05 is secondary and 68P05 primary; match corrected from broadMatch to relatedMatch, so a further reader is needed (match strength is a classification judgement) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/msc2020/) | [`68P05`](https://zbmath.org/classification/?q=cc%3A68P05) Data structures | broader external class | (provisional) | code and label 'Data structures' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); placement is a classification judgement, one reader ([`research/inventory/missing-concept-records`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records)); basis: tree structures; second reading 2026-12-08, [`research/crosswalk/mcr-msc-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mcr-msc-second-reader:) code and label 'Data structures' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc3b-ps-gz) p.18 (sha256 27406c17…, fetched afresh, digest checked), [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc3b-ps-gz) p.52 (sha256 27406c17…, fetched afresh, digest checked): preorder of the binary tree of exercise 10 lists partitions lexicographically; tree traversal is a data-structure technique, so 68P05 is the primary (broader) class; match corrected from relatedMatch to broadMatch, so a further reader is needed (match strength is a classification judgement) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikidata/) | [`Q1210082`](https://www.wikidata.org/wiki/Q1210082) | broader external class | (provisional) | Wikidata item 'tree traversal' (class of algorithms), enwiki sitelink en:Tree_traversal, fetched from Special:EntityData rev 2334850842 2026-12-08T13:16:53Z ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); match strength is a classification judgement: preorder is one tree traversal |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikipedia/) | [`en:Tree_traversal`](https://en.wikipedia.org/wiki/Tree_traversal) | broader external class | (provisional) | enwiki sitelink of Wikidata Q1210082 ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); same match as the item: preorder is one tree traversal |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikidata/) | [`Q380172`](https://www.wikidata.org/wiki/Q380172) | related | (provisional) | Wikidata item 'binary tree' (tree data structure in which each node has at most two children), enwiki sitelink en:Binary_tree, fetched from Special:EntityData rev 2575794906 2026-12-08T13:16:53Z ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); match strength is a classification judgement: traversal of a binary tree |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikipedia/) | [`en:Binary_tree`](https://en.wikipedia.org/wiki/Binary_tree) | related | (provisional) | enwiki sitelink of Wikidata Q380172 ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); same match as the item: traversal of a binary tree |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
