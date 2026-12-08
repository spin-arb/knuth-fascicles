# Prepostorder and postpreorder traversal

> Hybrid forest traversals that visit roots first on even levels and last on odd levels (or vice versa); consecutive nodes are always within distance 3, which gives Theorem S, a loopless successor routine (Algorithm Q) and the lucky/unlucky node theory.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/prepostorder/

Concept `prepostorder`, type technique.

# Prepostorder and postpreorder traversal

Hybrid forest traversals that visit roots first on even levels and last on odd levels (or vice versa); consecutive nodes are always within distance 3, which gives Theorem S, a loopless successor routine (Algorithm Q) and the lucky/unlucky node theory.

- **Record**: `prepostorder` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/prepostorder.toml))
- **Type**: technique
- **Aliases**: prepostorder, postpreorder

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf4a/7.2.1.6/), p. 29 (draft pagination); observed): Prepostorder: visit the first tree's root, traverse its subtrees in postpreorder, then the remaining trees in prepostorder; postpreorder: traverse the first tree's subtrees in prepostorder, visit its root, then the remaining trees in postpreorder. Roots come first on even-numbered levels and last on odd-numbered ones.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc4a-ps-gz) p.29; eq. (58)

### How it works

- **method** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf4a/7.2.1.6/), p. 31 (draft pagination); observed): A complete traversal is a worm walk around the forest that reports even-level nodes when passing them on the left and odd-level nodes when passing on the right.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc4a-ps-gz) p.31

### Results

- **theorem** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf4a/7.2.1.6/), p. 30 (draft pagination); observed): At most two nodes intervene between consecutive nodes (distance \<= 3, counting an invisible super-parent), because postpreorder(F) begins with the first root or its leftmost child and prepostorder(F) ends with the last root or its rightmost child.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc4a-ps-gz) p.30
- **theorem** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf4a/) [§7.2.1.6, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf4a/7.2.1.6/exercises/), p. 43 (draft pagination); observed): Exercise 116: label nodes 1..n in prepostorder and call k lucky if adjacent to k+1, unlucky if three steps away (n+1 the super-root); lucky nodes lie on even levels, unlucky ones on odd levels, non-ordinary nodes alternate starting and ending lucky, so lucky = unlucky + 1 for n \> 0.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc4a-ps-gz) p.43; exercise 116 p.43; answer 116

## Where it is treated

| How | Section |
|---|---|
| defined | pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf4a/7.2.1.6/) |
| defined | v4f4 [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v4f4/7.2.1.6/) |
| defined | v4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v4a/7.2.1.6/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Worm walk (depth sequence) of a forest](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/worm-walk/) | (observed) | pf4a p.31 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc4a-ps-gz)) |
| → applied-to | [Loopless generation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/loopless-generation/) | (observed) | pf4a p.30 Algorithm Q ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc4a-ps-gz)) |
| ← implemented by | [Algorithm 7.2.1.6Q (Prepostorder successor in a triply linked forest)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/algorithm-7-2-1-6q/) | (observed) | pf4a p.30 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc4a-ps-gz)) |
| ← required by | [Theorem 7.2.1.6S (Sekanina: the cube of a connected graph is Hamiltonian)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/theorem-7-2-1-6s/) | (observed) | pf4a p.30 proof ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc4a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err1-2e.ps.gz:438`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/errata/#err1-2e-ps-gz-438) | v1e2 | p. 562, replacement for answer 21 | answer | Answer 21 is replaced by Morris's stackless traversal, Robson's method and Lindstrom-Dwyer triple-order traversal, with a pointer to prepostorder. | (observed) |
| [`err4f4.textxt:23`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/errata/#err4f4-textxt-23) | [v4f4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v4f4/) | p. 32, {(not an error)} | index | Knuth's note, flagged 'not an error', that the index entry for a resisted pun on this page (the prepostorder discussion; the draft index already has it) means 'preposterous'; no text change. | (observed) |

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
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/msc2020/) | [`05C05`](https://zbmath.org/classification/?q=cc%3A05C05) Trees | related | (observed) | code and label 'Trees' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: code and label re-read in the pinned file (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/msc2020/) | [`68P05`](https://zbmath.org/classification/?q=cc%3A68P05) Data structures | related | (observed) | code and label 'Data structures' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: code and label re-read in the pinned file (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/acm-ccs-2012/) | `10002950.10003624.10003633.10003634` | related | (observed) | concept 'Mathematics of computing → Discrete mathematics → Graph theory → Trees' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: concept id and prefLabel path re-read in the pinned file (ACM CCS 2012 SKOS sha256 49f791172553…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/wikidata/) | [`Q1210082`](https://www.wikidata.org/wiki/Q1210082) | broader external class | (observed) | Wikidata item for the English Wikipedia article 'Tree traversal' (Wikidata Query Service, [`research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json)); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): item 'tree traversal' (class of algorithms), enwiki sitelink Tree traversal, not a redirect, re-read through the Wikidata Query Service 2026-12-08 ([`research/crosswalk/prefascicle-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/wikipedia/) | `en:Tree traversal` | broader external class | (observed) | article title confirmed as a sitelink of Q1210082 in [`research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): page 'Tree traversal' is an article, not a redirect, with wikibase_item=Q1210082 (Wikipedia pageprops 2026-12-08, [`research/crosswalk/prefascicle-facets-second-reader/data/wp-1.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wp-1.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
