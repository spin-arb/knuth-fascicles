# Tamari lattice of forests (and the associahedron)

> Order n-node forests by F <= F' iff every node (in preorder) has at least as many descendants in F' as in F; this is a lattice whose meet is the componentwise minimum of scope coordinates and whose covering moves are rotations; its covering graph is the associahedron.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/concepts/tamari-lattice/

Concept `tamari-lattice`, type mathematical-object.

# Tamari lattice of forests (and the associahedron)

Order n-node forests by F <= F' iff every node (in preorder) has at least as many descendants in F' as in F; this is a lattice whose meet is the componentwise minimum of scope coordinates and whose covering moves are rotations; its covering graph is the associahedron.

- **Record**: `tamari-lattice` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/tamari-lattice.toml))
- **Type**: mathematical-object
- **Aliases**: associahedron, rotation lattice

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/works/pf4a/) [§7.2.1.6, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/works/pf4a/7.2.1.6/exercises/), p. 34 (draft pagination); observed): F \<= F' iff s_j \<= s'_j for 1 \<= j \<= n, where s_j counts the descendants of the jth node in preorder (scope coordinates, Table 2). Fig. 40 draws order 4 with depth codes and scope codes.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/sources/#src-fasc4a-ps-gz) p.34; exercise 27 p.34; Fig. 40

### Results

- **theorem** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/works/pf4a/) [§7.2.1.6, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/works/pf4a/7.2.1.6/exercises/), p. 34 (draft pagination); observed): Meet: the componentwise minimum of two valid scope sequences is again valid and is the greatest lower bound F meet F'; the join is (F^D meet F'^D)^D through the dual forests, because dualization preserves covering and exchanges left with right; exercise 32 derives the semidistributive laws.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/sources/#src-fasc4a-ps-gz) p.34; exercises 27, 32 pp.34-36
- **theorem** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/works/pf4a/) [§7.2.1.6, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/works/pf4a/7.2.1.6/exercises/), p. 35 (draft pagination); observed): Covering is exactly one rotation (exercise 27(b)); the covering graph is called the associahedron, and the order-4 picture looks like three squares and six regular pentagons but cannot be realised that way (exercise 29: the 4-edged faces are not planar squares).
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/sources/#src-fasc4a-ps-gz) p.35; exercise 29 p.35; answer 29

### Cost and measurements

- **data** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/works/pf4a/) [§7.2.1.6, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/works/pf4a/7.2.1.6/exercises/), p. 55 (draft pagination); observed): The number of maximal chains in Tamari lattices has no known formula; the answer to exercise 34 lists 1, 1, 2, 9, 98, 2981, 340549, ...
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/sources/#src-fasc4a-ps-gz) p.55; answer 34 p.55

## Where it is treated

| How | Section |
|---|---|
| defined | pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/works/pf4a/7.2.1.6/) |
| defined | v4f4 [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/works/v4f4/7.2.1.6/) |
| defined | v4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/works/v4a/7.2.1.6/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Natural correspondence between forests and binary trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/concepts/forest-binary-tree-correspondence/) | (observed) | pf4a exercise 27 p.34 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/sources/#src-fasc4a-ps-gz)) |
| → requires | [Rotation of binary trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/concepts/tree-rotation/) | (observed) | pf4a answer 27 p.52 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/sources/#src-fasc4a-ps-gz)) |
| ← approached by | [Rotation of binary trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/concepts/tree-rotation/) | (observed) | pf4a answer 27(b) p.52: covering = rotation ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/sources/#src-fasc4a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all4a-pre.ps.gz:212`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/errata/#all4a-pre-ps-gz-212) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/works/v4a/) | p. 475, replacement for exercise 30 | new-exercise | Exercise 30 is replaced by an [M33] exercise on the canopy of a forest (which preorder nodes are not leaves), including a characterization of complements in the Tamari lattice. | (observed) |
| [`all4a-pre.ps.gz:436`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/errata/#all4a-pre-ps-gz-436) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/works/v4a/) | p. 788, replacement for answer 30 | answer | Answer 30 is replaced to match the new canopy exercise: canopy of the dual, an enumeration formula with an example value 114044694, and the complement criterion, crediting Lakser and Viennot. | (observed) |
| [`all4a-pre.ps.gz:437`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/errata/#all4a-pre-ps-gz-437) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/works/v4a/) | p. 788, replacement for answer 31 | answer | Answer 31 is replaced: on degenerate forests the Kreweras and Tamari lattices become the Boolean lattice of subsets, citing George Markowsky (1992). | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [oeis-named-sequences](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/research/crosswalk/oeis-named-sequences/) | `research/crosswalk/oeis-named-sequences/` | 5 gap, 1 observation, 1 lead | 4 |
| [pf4a-facets-confirm: second reading of the pf4a (7.2.1.6) facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/research/crosswalk/pf4a-facets-confirm/) | `research/crosswalk/pf4a-facets-confirm/` | 3 observation, 1 obstruction | 1 |
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [pf4a-trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/research/inventory/pf4a-trees/) | `research/inventory/pf4a-trees/` | 9 observation, 4 next, 2 gap | 6 |
| [printed-v4f4-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/research/inventory/printed-v4f4-concept-locators/) | `research/inventory/printed-v4f4-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/classifications/msc2020/) | [`06B05`](https://zbmath.org/classification/?q=cc%3A06B05) Structure theory of lattices | broader external class | (observed) | code and label 'Structure theory of lattices' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: code and label re-read in the pinned file (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/classifications/msc2020/) | [`05C05`](https://zbmath.org/classification/?q=cc%3A05C05) Trees | related | (observed) | code and label 'Trees' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: code and label re-read in the pinned file (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/classifications/msc2020/) | [`52B05`](https://zbmath.org/classification/?q=cc%3A52B05) Combinatorial properties of polytopes and polyhedra (number of faces, shortest paths, etc.) | related | (observed) | code and label 'Combinatorial properties of polytopes and polyhedra (number of faces, shortest paths, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: code and label re-read in the pinned file (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/classifications/wikidata/) | [`Q7680890`](https://www.wikidata.org/wiki/Q7680890) | exact match | (observed) | Wikidata item for the English Wikipedia article 'Tamari lattice' (Wikidata Query Service, [`research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json)); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): item 'tamari lattice' (mathematical object formed by an order on the way of parenthesing an expression), enwiki sitelink Tamari lattice, not a redirect, re-read through the Wikidata Query Service 2026-12-08 ([`research/crosswalk/prefascicle-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/classifications/wikipedia/) | `en:Tamari lattice` | exact match | (observed) | article title confirmed as a sitelink of Q7680890 in [`research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): page 'Tamari lattice' is an article, not a redirect, with wikibase_item=Q7680890 (Wikipedia pageprops 2026-12-08, [`research/crosswalk/prefascicle-facets-second-reader/data/wp-1.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wp-1.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/classifications/wikidata/) | [`Q4809117`](https://www.wikidata.org/wiki/Q4809117) | related | (observed) | Wikidata item for the English Wikipedia article 'Associahedron' (Wikidata Query Service, [`research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json)); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): item 'associahedron' ((𝑛−2)-dimensional convex polytope in which each vertex corresponds to a parenthesization of a word of 𝑛 letters and each edge corresponds to an application of the associativity rule), enwiki sitelink Associahedron, not a redirect, re-read through the Wikidata Query Service 2026-12-08 ([`research/crosswalk/prefascicle-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/classifications/wikipedia/) | [`en:Associahedron`](https://en.wikipedia.org/wiki/Associahedron) | related | (observed) | article title confirmed as a sitelink of Q4809117 in [`research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): page 'Associahedron' is an article, not a redirect, with wikibase_item=Q4809117 (Wikipedia pageprops 2026-12-08, [`research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-169/classifications/oeis/) | [`A027686`](https://oeis.org/A027686) | related | (observed) | entry name 'Number of ways to transform say (((((((ab)c)d)e)f)g)h) to (a(b(c(d(e(f(gh))))))) where ...'; quoted terms compared with the entry data in [`research/crosswalk/oeis-named-sequences/data/oeis/s-tamari-chains.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/oeis-named-sequences/data/oeis/s-tamari-chains.json) (oeis.org JSON, sha256 43098505f38d…, 2026-12-07): entry comment: number of maximal chains in the Tamari lattice T_n; entry cites 7.2.1.6 answer to exercise 34; the record quotes no index, so offset not compared; match strength is a classification judgement |
