# Abelian sandpile on a digraph

> Grains on the vertices of a digraph with a sink V0; any vertex holding at least its out-degree topples, sending one grain along each out-arc; avalanches terminate in a stable state independent of toppling order, and the recurrent states are counted by oriented spanning trees.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/abelian-sandpile/

Concept `abelian-sandpile`, type mathematical-object.

# Abelian sandpile on a digraph

Grains on the vertices of a digraph with a sink V0; any vertex holding at least its out-degree topples, sending one grain along each out-arc; avalanches terminate in a stable state independent of toppling order, and the recurrent states are counted by oriented spanning trees.

- **Record**: `abelian-sandpile` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/abelian-sandpile.toml))
- **Type**: mathematical-object
- **Aliases**: sandpile model, chip firing

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf4a/) [§7.2.1.6, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf4a/7.2.1.6/exercises/), p. 42 (draft pagination); observed): Exercise 103: vertices V0..Vn, e_ij arcs, out-degree d_i; if x_i \>= d_i for some i \>= 1, subtract d_i and add e_ij to each x_j; V0 never topples. A state with all x_i \< d_i is stable; a stable state is recurrent if it is the result of stabilising some x with all x_i \>= d_i.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc4a-ps-gz) p.42; exercise 103 p.42

### Results

- **theorem** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf4a/) [§7.2.1.6, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf4a/7.2.1.6/exercises/), p. 69 (draft pagination); observed): Every avalanche terminates, and the final state depends only on the initial state (toppling increases the vector lexicographically while preserving the total; topplings commute).
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc4a-ps-gz) p.69; answer 103(a) p.69
- **theorem** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf4a/) [§7.2.1.6, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf4a/7.2.1.6/exercises/), p. 42 (draft pagination); observed): x is recurrent iff x is the stabilisation of x + t with t = d - sigma(d); states congruent modulo the toppling vectors a_i form exactly as many classes as there are oriented spanning trees rooted at V0.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc4a-ps-gz) p.42; exercise 103(c,d) p.42; answer 103

## Where it is treated

| How | Section |
|---|---|
| defined | pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf4a/7.2.1.6/) |
| defined | v4f4 [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v4f4/7.2.1.6/) |
| defined | v4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v4a/7.2.1.6/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Matrix tree theorem and graph aspects (Laplacian eigenvalues)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/matrix-tree-theorem/) | (observed) | pf4a exercise 103(d) p.42 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc4a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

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
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/msc2020/) | [`05C57`](https://zbmath.org/classification/?q=cc%3A05C57) Games on graphs (graph-theoretic aspects) | broader external class | (observed) | code and label 'Games on graphs (graph-theoretic aspects)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: code and label re-read in the pinned file (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/msc2020/) | [`82C27`](https://zbmath.org/classification/?q=cc%3A82C27) Dynamic critical phenomena in statistical mechanics | related | (observed) | code and label 'Dynamic critical phenomena in statistical mechanics' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: code and label re-read in the pinned file (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/wikidata/) | [`Q4666685`](https://www.wikidata.org/wiki/Q4666685) | exact match | (observed) | Wikidata item for the English Wikipedia article 'Abelian sandpile model' (Wikidata Query Service, [`research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json)); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): item 'Abelian sandpile model' (cellular automaton), enwiki sitelink Abelian sandpile model, not a redirect, re-read through the Wikidata Query Service 2026-12-08 ([`research/crosswalk/prefascicle-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/wikipedia/) | `en:Abelian sandpile model` | exact match | (observed) | article title confirmed as a sitelink of Q4666685 in [`research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): page 'Abelian sandpile model' is an article, not a redirect, with wikibase_item=Q4666685 (Wikipedia pageprops 2026-12-08, [`research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
