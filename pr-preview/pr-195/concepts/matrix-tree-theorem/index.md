# Matrix tree theorem and graph aspects (Laplacian eigenvalues)

> With C(G) the degree-minus-adjacency matrix, its eigenvalues ('aspects') 0 = alpha0 <= ... <= alpha_{n-1} give the number of spanning trees as alpha1...alpha_{n-1}/n; product graphs have sum aspects, which explains the 'round' spanning-tree counts of grids, cylinders, tori and cubes.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/matrix-tree-theorem/

Concept `matrix-tree-theorem`, type theorem.

# Matrix tree theorem and graph aspects (Laplacian eigenvalues)

With C(G) the degree-minus-adjacency matrix, its eigenvalues ('aspects') 0 = alpha0 <= ... <= alpha_{n-1} give the number of spanning trees as alpha1...alpha_{n-1}/n; product graphs have sum aspects, which explains the 'round' spanning-tree counts of grids, cylinders, tori and cubes.

- **Record**: `matrix-tree-theorem` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/matrix-tree-theorem.toml))
- **Type**: theorem
- **Aliases**: Kirchhoff's theorem, aspects of a graph

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf4a/) [§7.2.1.6, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf4a/7.2.1.6/exercises/), p. 42 (draft pagination); observed): Exercise 104: C(G) has entries c_ij = delta_ij d_i - e_ij (e_ij edges between V_i and V_j); its real eigenvalues alpha0 \<= ... \<= alpha_{n-1} are called the aspects of G.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc4a-ps-gz) p.42; exercise 104 p.42

### Results

- **theorem** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf4a/) [§7.2.1.6, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf4a/7.2.1.6/exercises/), p. 70 (draft pagination); observed): alpha0 = 0 (C is diagonally dominant, hence positive semidefinite, and C(1,...,1)^T = 0), and c(G) = alpha1 ... alpha_{n-1}/n via the matrix tree theorem; K_n has aspects 0 and n (n-1 times), giving n^{n-2}.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc4a-ps-gz) p.70; answer 104 p.70
- **theorem** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf4a/) [§7.2.1.6, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf4a/7.2.1.6/exercises/), p. 42 (draft pagination); observed): Exercise 103(d): in the abelian sandpile on a digraph rooted at V0, the number of congruence classes of states equals the number of oriented spanning trees rooted at V0 (directed matrix tree theorem, exercise 2.3.4.2-19).
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc4a-ps-gz) p.42; exercise 103 p.42
- **formula** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf4a/) [§7.2.1.6, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf4a/7.2.1.6/exercises/), p. 71 (draft pagination); observed): Exercise 106: the path P_n has aspects 4 sin^2(j pi/(2n)) and the cycle C_n has 4 sin^2(j pi/n) for 0 \<= j \< n; Cartesian products add aspects, so c(Pm x Pn) = prod_{j=1}^{m-1} prod_{k=1}^{n-1} (4 sin^2(j pi/(2m)) + 4 sin^2(k pi/(2n))), and similarly for cylinders and tori.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc4a-ps-gz) p.71; answer 106 p.71; R: reproduces Table 5's grid, cylinder and torus counts

## Where it is treated

| How | Section |
|---|---|
| defined | pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf4a/7.2.1.6/) |
| defined | v4f4 [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v4f4/7.2.1.6/) |
| defined | v4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v4a/7.2.1.6/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → counts | [Spanning trees of a graph](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/spanning-tree/) | (observed) | pf4a exercise 104(b) p.42 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc4a-ps-gz)) |
| ← required by | [Abelian sandpile on a digraph](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/abelian-sandpile/) | (observed) | pf4a exercise 103(d) p.42 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc4a-ps-gz)) |
| ← required by | [Spanning trees of a graph](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/spanning-tree/) | (observed) | pf4a exercises 104-109 pp.42-43 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc4a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all1-prepre.ps.gz:564`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/errata/#all1-prepre-ps-gz-564) | [v1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v1/) | p. 583, better answer for exercise 21 | answer | Answer 21 is replaced at the end of p.583 by a determinant argument with an added indeterminate, partitioned submatrices and the count of oriented subtrees. | (observed) |
| [`all4a-pre.ps.gz:216`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/errata/#all4a-pre-ps-gz-216) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v4a/) | p. 482, new copy after line 5 of exercise 104 | new-text | Exercise 104 adds that the matrix is called the Laplacian of G, with a pointer to answer 2.3.4.2-19. | (observed) |
| [`err1-2e.ps.gz:226`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/errata/#err1-2e-ps-gz-226) | v1e2 | p. 378, lines 1 and 2 of exercise 19 | history | Exercise 19's attribution is replaced by the name matrix tree theorem. | (observed) |
| [`err1-2e.ps.gz:451`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/errata/#err1-2e-ps-gz-451) | v1e2 | p. 578, answer 19 | answer | Answer 19 corrects a matrix entry and replaces deleted lines by a worked example of the determinant splitting. | (observed) |
| [`err1-2e.ps.gz:452`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/errata/#err1-2e-ps-gz-452) | v1e2 | p. 578, last three lines of answer 19 | history | Answer 19's notes generalize to oriented forests and credit the matrix tree theorem to Tutte and Borchardt rather than Kirchhoff, with Sylvester's earlier work. | (observed) |
| [`err1-2e.ps.gz:460`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/errata/#err1-2e-ps-gz-460) | v1e2 | p. 581, another new answer before Section 2.3.4.3 | answer | New answer 28 counts oriented trees in a bipartite determinant, with Sylvester's 1857 conjecture and its misattribution to Cayley. | (observed) |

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
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/msc2020/) | [`05C50`](https://zbmath.org/classification/?q=cc%3A05C50) Graphs and linear algebra (matrices, eigenvalues, etc.) | broader external class | (observed) | code and label 'Graphs and linear algebra (matrices, eigenvalues, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: code and label re-read in the pinned file (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/msc2020/) | [`05C30`](https://zbmath.org/classification/?q=cc%3A05C30) Enumeration in graph theory | related | (observed) | code and label 'Enumeration in graph theory' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: code and label re-read in the pinned file (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/acm-ccs-2012/) | `10002950.10003624.10003633.10003645` | related | (observed) | concept 'Mathematics of computing → Discrete mathematics → Graph theory → Spectra of graphs' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: concept id and prefLabel path re-read in the pinned file (ACM CCS 2012 SKOS sha256 49f791172553…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/wikidata/) | [`Q2226691`](https://www.wikidata.org/wiki/Q2226691) | exact match | (observed) | Wikidata item for the English Wikipedia article 'Kirchhoff's theorem' (Wikidata Query Service, [`research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json)); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): item 'Kirchhoff's theorem' (theorem of computing the number of spanning trees in a graph), enwiki sitelink Kirchhoff's theorem, not a redirect, re-read through the Wikidata Query Service 2026-12-08 ([`research/crosswalk/prefascicle-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wqs.json)); match judged agree with a note: the record adds Knuth's aspects of product graphs to Kirchhoff's theorem; exactMatch on the theorem itself ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/wikipedia/) | `en:Kirchhoff's theorem` | exact match | (observed) | article title confirmed as a sitelink of Q2226691 in [`research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): page 'Kirchhoff's theorem' is an article, not a redirect, with wikibase_item=Q2226691 (Wikipedia pageprops 2026-12-08, [`research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json)); match judged agree with a note: the record adds Knuth's aspects of product graphs; exactMatch on the theorem itself ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/wikidata/) | [`Q772067`](https://www.wikidata.org/wiki/Q772067) | related | (observed) | Wikidata item for the English Wikipedia article 'Laplacian matrix' (Wikidata Query Service, [`research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json)); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): item 'Laplacian matrix' (matrix representation of a graph), enwiki sitelink Laplacian matrix, not a redirect, re-read through the Wikidata Query Service 2026-12-08 ([`research/crosswalk/prefascicle-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/wikipedia/) | `en:Laplacian matrix` | related | (observed) | article title confirmed as a sitelink of Q772067 in [`research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): page 'Laplacian matrix' is an article, not a redirect, with wikibase_item=Q772067 (Wikipedia pageprops 2026-12-08, [`research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
