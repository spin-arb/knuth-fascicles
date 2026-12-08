# Oriented forests and trees (unordered rooted)

> Forests in which only the parent relation matters (children unordered), given by parent pointers p1...pn; each has a unique canonical ordered representative (Scoins order: subtree level codes nonincreasing), which Algorithm O enumerates in decreasing lexicographic order.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/concepts/oriented-forest/

Concept `oriented-forest`, type mathematical-object.

# Oriented forests and trees (unordered rooted)

Forests in which only the parent relation matters (children unordered), given by parent pointers p1...pn; each has a unique canonical ordered representative (Scoins order: subtree level codes nonincreasing), which Algorithm O enumerates in decreasing lexicographic order.

- **Record**: `oriented-forest` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/oriented-forest.toml))
- **Type**: mathematical-object
- **Aliases**: rooted unordered trees, parent-pointer forests

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf4a/7.2.1.6/), p. 21 (draft pagination); observed): An n-node oriented forest is a parent sequence p1...pn (p_j = 0 for roots) whose arcs j -\> p_j have no oriented cycles; an oriented tree has one root; n-node oriented forests correspond to (n+1)-node oriented trees by adding a common root 0.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc4a-ps-gz) p.21
- **definition** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf4a/7.2.1.6/), p. 21 (draft pagination); observed): Canonical ordered forest (H. I. Scoins 1968): in every family the subtrees' level codes are in nonincreasing lexicographic order; the canonical code is the lexicographically largest over all reorderings (n = 4: 0000, 0100, 0101, 0110, 0111, 0120, 0121, 0122, 0123).
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc4a-ps-gz) p.21

### How it works

- **construction** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf4a/) [§7.2.1.6, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf4a/7.2.1.6/exercises/), p. 40 (draft pagination); observed): Exercise 90: with p1...pn canonical, the edges k - p_k form a free tree; slight changes to Algorithm O restrict to centroid-rooted codes and so list free trees (bicentroidal ones by pairing two canonical forests of size n/2).
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc4a-ps-gz) p.40; exercise 90 p.40; answer 90

### Cost and measurements

- **data** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf4a/7.2.1.6/), p. 21 (draft pagination); observed): A_n (oriented trees on n nodes) = 1, 1, 2, 4, 9, 20, 48, 115, 286, 719, 1842, 4766, 12486, 32973 for n = 1..14, with A_n = c alpha^n n^{-3/2} + O(alpha^n n^{-5/2}), alpha ~ 2.9558, c ~ 0.4399; only 9 of the 14 ordered 4-node forests are distinct as oriented forests.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc4a-ps-gz) p.21; eq. (46); R: Algorithm O counts n <= 9

## Where it is treated

| How | Section |
|---|---|
| defined | pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf4a/7.2.1.6/) |
| defined | v4f4 [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/v4f4/7.2.1.6/) |
| defined | v4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/v4a/7.2.1.6/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → counts | [Catalan numbers C_n](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/concepts/catalan-number/) | (observed) | pf4a p.21: ordered forests counted by C_n map onto oriented forests ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc4a-ps-gz)) |
| ← solved by | [Algorithm 7.2.1.6O (Oriented forests)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/concepts/algorithm-7-2-1-6o/) | (observed) | pf4a p.22 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc4a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all3-prepre.ps.gz:49`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/errata/#all3-prepre-ps-gz-49) | [v3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/v3/) | p. 47, line 1 of exercise 27 | wording | Exercise 27 says an oriented forest rather than a forest (exercises close 5.1.3). | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf4a-facets-confirm: second reading of the pf4a (7.2.1.6) facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/research/crosswalk/pf4a-facets-confirm/) | `research/crosswalk/pf4a-facets-confirm/` | 3 observation, 1 obstruction | 1 |
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [pf4a-trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/research/inventory/pf4a-trees/) | `research/inventory/pf4a-trees/` | 9 observation, 4 next, 2 gap | 6 |
| [printed-v4f4-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/research/inventory/printed-v4f4-concept-locators/) | `research/inventory/printed-v4f4-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/classifications/msc2020/) | [`05C05`](https://zbmath.org/classification/?q=cc%3A05C05) Trees | broader external class | (observed) | code and label 'Trees' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: code and label re-read in the pinned file (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/classifications/msc2020/) | [`05C30`](https://zbmath.org/classification/?q=cc%3A05C30) Enumeration in graph theory | related | (observed) | code and label 'Enumeration in graph theory' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: code and label re-read in the pinned file (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/classifications/acm-ccs-2012/) | `10002950.10003624.10003633.10003634` | broader external class | (observed) | concept 'Mathematics of computing → Discrete mathematics → Graph theory → Trees' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: concept id and prefLabel path re-read in the pinned file (ACM CCS 2012 SKOS sha256 49f791172553…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/classifications/oeis/) | [`A000081`](https://oeis.org/A000081) | exact match | (observed) | entry name 'Number of unlabeled rooted trees with n nodes (or connected functions with a fixed point).' read at oeis.org (JSON, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: entry and name re-read in the pinned file (oeis.org entry JSON, fetched afresh, digest checked) and the match judged agree-with-note ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/classifications/oeis/) | [`A000055`](https://oeis.org/A000055) | related | (observed) | entry name 'Number of trees with n unlabeled nodes.' read at oeis.org (JSON, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: entry and name re-read in the pinned file (oeis.org entry JSON, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/classifications/wikidata/) | [`Q272735`](https://www.wikidata.org/wiki/Q272735) | broader external class | (observed) | Wikidata item for the English Wikipedia article 'Tree (graph theory)' (Wikidata Query Service, [`research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json)); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): item 'tree' (undirected, connected and acyclic graph), enwiki sitelink Tree (graph theory), not a redirect, re-read through the Wikidata Query Service 2026-12-08 ([`research/crosswalk/prefascicle-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wqs.json)); match judged agree with a note: the item is the free tree; its article also treats rooted trees and forests, so broadMatch is defensible ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/classifications/wikipedia/) | `en:Tree (graph theory)` | broader external class | (observed) | article title confirmed as a sitelink of Q272735 in [`research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): page 'Tree (graph theory)' is an article, not a redirect, with wikibase_item=Q272735 (Wikipedia pageprops 2026-12-08, [`research/crosswalk/prefascicle-facets-second-reader/data/wp-1.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wp-1.json)); match judged agree with a note: the article treats rooted trees and forests in sections; broadMatch is defensible ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
