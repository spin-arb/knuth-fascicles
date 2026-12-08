# Spanning trees of a graph

> Sets of n-1 acyclic edges connecting all n vertices of a (multi)graph; their set obeys the contraction/deletion recursion S(G) = e S(G/e) U S(G\e), which Feussner (1902) and Smith's revolving-door Algorithm S turn into generators, and their number is given by Laplacian eigenvalues.

Source page: https://spin-arb.github.io/knuth-fascicles/concepts/spanning-tree/

Concept `spanning-tree`, type mathematical-object.

# Spanning trees of a graph

Sets of n-1 acyclic edges connecting all n vertices of a (multi)graph; their set obeys the contraction/deletion recursion S(G) = e S(G/e) U S(G\e), which Feussner (1902) and Smith's revolving-door Algorithm S turn into generators, and their number is given by Laplacian eigenvalues.

- **Record**: `spanning-tree` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/spanning-tree.toml))
- **Type**: mathematical-object
- **Aliases**: spanning tree enumeration

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf4a](https://spin-arb.github.io/knuth-fascicles/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/works/pf4a/7.2.1.6/), p. 22 (draft pagination); observed): For connected G on n vertices (parallel edges allowed, self-loops excluded), a spanning tree is a set of n-1 edges containing no cycle, equivalently a free tree touching every vertex; a near tree is a cycle-free set of n-2 edges.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc4a-ps-gz) p.22; p.23

### Results

- **theorem** ([pf4a](https://spin-arb.github.io/knuth-fascicles/works/pf4a/) [§7.2.1.6, exercises](https://spin-arb.github.io/knuth-fascicles/works/pf4a/7.2.1.6/exercises/), p. 43 (draft pagination); observed): Exercise 110: a connected loopless multigraph has more than sqrt((d1-1)...(dn-1)) spanning trees (d_j the degrees).
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc4a-ps-gz) p.43; exercise 110 p.43
- **formula** ([pf4a](https://spin-arb.github.io/knuth-fascicles/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/works/pf4a/7.2.1.6/), p. 23 (draft pagination); observed): S(G) = e S(G/e) U S(G\\e): trees through edge e are e plus trees of the contraction G/e; trees avoiding e are trees of the deletion G\\e (W. Feussner, Annalen der Physik (4) 9 (1902)).
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc4a-ps-gz) p.23; eq. (47)
- **formula** ([pf4a](https://spin-arb.github.io/knuth-fascicles/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/works/pf4a/7.2.1.6/), p. 28 (draft pagination); observed): The n-cube has 2^{2^n-n-1} prod_{k=1}^{n} k^{binom(n,k)} spanning trees (D. M. Cvetkovic 1971), e.g. 42,467,328 for n = 4.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc4a-ps-gz) p.28; eq. (57); Table 5; R

### Cost and measurements

- **data** ([pf4a](https://spin-arb.github.io/knuth-fascicles/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/works/pf4a/7.2.1.6/), p. 29 (draft pagination); observed): Table 5 counts: K10 10^8; K5,5 390,625; 4x4 grid 100,352; 5x5 grid 557,568,000; 4x4 cylinder 2,558,976; 5x5 cylinder 38,720,000,000; 4x4 torus and 4-cube 42,467,328; a random 16-vertex multigraph 59,933,756; 16 cities 179,678,881.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc4a-ps-gz) p.29; Table 5

### Examples

- **example** ([pf4a](https://spin-arb.github.io/knuth-fascicles/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/works/pf4a/7.2.1.6/), p. 23 (draft pagination); observed): The 4-vertex, 5-edge graph (48) has 8 spanning trees; Smith's order starting from near tree {p,q} lists pqs, pqt, pts, ptr, prs and then rsq, rqt, qts.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc4a-ps-gz) p.23; eqs. (48)-(50)

## Where it is treated

| How | Section |
|---|---|
| defined | pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/works/pf4a/7.2.1.6/) |
| defined | v4f4 [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/works/v4f4/7.2.1.6/) |
| defined | v4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/works/v4a/7.2.1.6/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Matrix tree theorem and graph aspects (Laplacian eigenvalues)](https://spin-arb.github.io/knuth-fascicles/concepts/matrix-tree-theorem/) | (observed) | pf4a exercises 104-109 pp.42-43 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc4a-ps-gz)) |
| ← solved by | [Algorithm 7.2.1.6F (Spanning and near trees of series-parallel graphs, answer 99)](https://spin-arb.github.io/knuth-fascicles/concepts/algorithm-7-2-1-6f/) | (observed) | pf4a exercise 99 p.42 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc4a-ps-gz)) |
| ← solved by | [Algorithm 7.2.1.6S (All spanning trees)](https://spin-arb.github.io/knuth-fascicles/concepts/algorithm-7-2-1-6s/) | (observed) | pf4a p.24 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc4a-ps-gz)) |
| ← counted by | [Matrix tree theorem and graph aspects (Laplacian eigenvalues)](https://spin-arb.github.io/knuth-fascicles/concepts/matrix-tree-theorem/) | (observed) | pf4a exercise 104(b) p.42 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc4a-ps-gz)) |
| ← required by | [Series-parallel graphs and their decomposition trees](https://spin-arb.github.io/knuth-fascicles/concepts/series-parallel-graph/) | (observed) | pf4a pp.25-27 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc4a-ps-gz)) |
| ← required by | [Theorem 7.2.1.6S (Sekanina: the cube of a connected graph is Hamiltonian)](https://spin-arb.github.io/knuth-fascicles/concepts/theorem-7-2-1-6s/) | (observed) | pf4a p.30 proof ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc4a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err1-2e.ps.gz:227`](https://spin-arb.github.io/knuth-fascicles/errata/#err1-2e-ps-gz-227) | v1e2 | p. 381, new exercise | new-exercise | New exercise 27: oriented subtree sums give a steady state of a random process (Markov chain tree theorem). | (observed) |
| [`err1.textxt:98`](https://spin-arb.github.io/knuth-fascicles/errata/#err1-textxt-98) | [v1](https://spin-arb.github.io/knuth-fascicles/works/v1/) | p. 371, line 1 of exercise 11 | exercise | A parenthetical citation to Prim is deleted from exercise 11. | (observed) |
| [`err1.textxt:99`](https://spin-arb.github.io/knuth-fascicles/errata/#err1-textxt-99) | [v1](https://spin-arb.github.io/knuth-fascicles/works/v1/) | p. 371, line $-4$ of exercise 11 | wording | Minimal cost tree becomes minimum cost tree. | (observed) |
| [`err1.textxt:177`](https://spin-arb.github.io/knuth-fascicles/errata/#err1-textxt-177) | [v1](https://spin-arb.github.io/knuth-fascicles/works/v1/) | p. 579, new paragraph at end of answer 11 | bibliography | A reference paragraph citing Jarnik and Prim is added at the end of answer 11. | (observed) |
| [`err4f4.textxt:15`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f4-textxt-15) | [v4f4](https://spin-arb.github.io/knuth-fascicles/works/v4f4/) | p. 25, line 8 | bibliography | Corrects the year of Smith's master's thesis from 1999 to 1997 (draft page 22 gives 1999). | (observed) |
| [`err4f4.textxt:16`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f4-textxt-16) | [v4f4](https://spin-arb.github.io/knuth-fascicles/works/v4f4/) | p. 25, line $-9$ | notation | Writes a one-edge set as {q} instead of the bare q in the spanning-tree discussion (draft page 22 has the bare q). | (observed) |
| [`err4f4.textxt:18`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f4-textxt-18) | [v4f4](https://spin-arb.github.io/knuth-fascicles/works/v4f4/) | p. 31, notational changes in Table 5 | notation | Table 5 row labels switch from the times sign to the Cartesian-product symbol (P_4 x P_4 and so on), in line with the new graph notation of the preface note. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf4a-facets-confirm: second reading of the pf4a (7.2.1.6) facets](https://spin-arb.github.io/knuth-fascicles/research/crosswalk/pf4a-facets-confirm/) | `research/crosswalk/pf4a-facets-confirm/` | 3 observation, 1 obstruction | 1 |
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [pf4a-trees](https://spin-arb.github.io/knuth-fascicles/research/inventory/pf4a-trees/) | `research/inventory/pf4a-trees/` | 9 observation, 4 next, 2 gap | 6 |
| [printed-v4f4-concept-locators](https://spin-arb.github.io/knuth-fascicles/research/inventory/printed-v4f4-concept-locators/) | `research/inventory/printed-v4f4-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/classifications/msc2020/) | [`05C05`](https://zbmath.org/classification/?q=cc%3A05C05) Trees | broader external class | (observed) | code and label 'Trees' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: code and label re-read in the pinned file (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/classifications/msc2020/) | [`05C30`](https://zbmath.org/classification/?q=cc%3A05C30) Enumeration in graph theory | broader external class | (observed) | code and label 'Enumeration in graph theory' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: code and label re-read in the pinned file (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked) and the match judged agree-with-note ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/classifications/msc2020/) | [`05C85`](https://zbmath.org/classification/?q=cc%3A05C85) Graph algorithms (graph-theoretic aspects) | related | (observed) | code and label 'Graph algorithms (graph-theoretic aspects)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: code and label re-read in the pinned file (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/classifications/acm-ccs-2012/) | `10002950.10003624.10003633.10003634` | broader external class | (observed) | concept 'Mathematics of computing → Discrete mathematics → Graph theory → Trees' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: concept id and prefLabel path re-read in the pinned file (ACM CCS 2012 SKOS sha256 49f791172553…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/classifications/acm-ccs-2012/) | `10002950.10003624.10003633.10003641` | related | (observed) | concept 'Mathematics of computing → Discrete mathematics → Graph theory → Graph enumeration' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: concept id and prefLabel path re-read in the pinned file (ACM CCS 2012 SKOS sha256 49f791172553…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/classifications/oeis/) | [`A006237`](https://oeis.org/A006237) | related | (observed) | entry name 'Number of spanning trees of n-cube.' read at oeis.org (JSON, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: entry and name re-read in the pinned file (oeis.org entry JSON, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/classifications/oeis/) | [`A007341`](https://oeis.org/A007341) | related | (observed) | entry name 'Number of spanning trees in n X n grid.' read at oeis.org (JSON, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: entry and name re-read in the pinned file (oeis.org entry JSON, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/classifications/oeis/) | [`A000272`](https://oeis.org/A000272) | related | (observed) | entry name 'Number of trees on n labeled nodes: n^(n-2) with a(0)=1.' read at oeis.org (JSON, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: entry and name re-read in the pinned file (oeis.org entry JSON, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/classifications/wikidata/) | [`Q831672`](https://www.wikidata.org/wiki/Q831672) | exact match | (observed) | Wikidata item for the English Wikipedia article 'Spanning tree' (Wikidata Query Service, [`research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json)); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): item 'spanning tree' (subgraph of an undirected graph G that is a tree which includes all of the vertices of G), enwiki sitelink Spanning tree, not a redirect, re-read through the Wikidata Query Service 2026-12-08 ([`research/crosswalk/prefascicle-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/classifications/wikipedia/) | `en:Spanning tree` | exact match | (observed) | article title confirmed as a sitelink of Q831672 in [`research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): page 'Spanning tree' is an article, not a redirect, with wikibase_item=Q831672 (Wikipedia pageprops 2026-12-08, [`research/crosswalk/prefascicle-facets-second-reader/data/wp-1.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wp-1.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/classifications/wikidata/) | [`Q65067058`](https://www.wikidata.org/wiki/Q65067058) | related | (observed) | Wikidata item for the English Wikipedia article 'Deletion–contraction formula' (Wikidata Query Service, [`research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json)); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): item 'Deletion–contraction formula' (formula in graph theory), enwiki sitelink Deletion–contraction formula, not a redirect, re-read through the Wikidata Query Service 2026-12-08 ([`research/crosswalk/prefascicle-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/classifications/wikipedia/) | `en:Deletion–contraction formula` | related | (observed) | article title confirmed as a sitelink of Q65067058 in [`research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): page 'Deletion–contraction formula' is an article, not a redirect, with wikibase_item=Q65067058 (Wikipedia pageprops 2026-12-08, [`research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
