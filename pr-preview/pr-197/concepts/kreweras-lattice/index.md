# Kreweras lattice of forests (noncrossing partitions)

> Order n-node forests by 'F coalesces F'' (nodes that are siblings in F' are siblings in F); sibling classes are exactly the noncrossing partitions of {1..n}, so this is the noncrossing-partition lattice, whose maximal chains count factorizations of an n-cycle.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/concepts/kreweras-lattice/

Concept `kreweras-lattice`, type mathematical-object.

# Kreweras lattice of forests (noncrossing partitions)

Order n-node forests by 'F coalesces F'' (nodes that are siblings in F' are siblings in F); sibling classes are exactly the noncrossing partitions of {1..n}, so this is the noncrossing-partition lattice, whose maximal chains count factorizations of an n-cycle.

- **Record**: `kreweras-lattice` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/kreweras-lattice.toml))
- **Type**: mathematical-object
- **Aliases**: coalescence order

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf4a/) [§7.2.1.6, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf4a/7.2.1.6/exercises/), p. 33 (draft pagination); observed): With nodes numbered in preorder, F \< F' iff j and k are siblings in F whenever they are siblings in F'. In depth code c1...cn, j \< k are siblings iff c_j = c_k \<= c_{j+1}, ..., c_{k-1}.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc4a-ps-gz) p.33; exercise 26 p.33; Fig. 39

### Results

- **theorem** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf4a/) [§7.2.1.6, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf4a/7.2.1.6/exercises/), p. 51 (draft pagination); observed): A partition of {1..n} is the sibling partition of some preorder-labelled forest iff it is noncrossing; the forest is unique, and its depth code follows from the partition's restricted growth string (answer 26(a)). The greatest common refinement of two noncrossing partitions is noncrossing, giving the lattice meet.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc4a-ps-gz) p.51; answer 26 p.51
- **theorem** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf4a/) [§7.2.1.6, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf4a/7.2.1.6/exercises/), p. 36 (draft pagination); observed): Exercise 33(d,e): F' covers F iff sigma(F') = (j k) sigma(F) for siblings j, k of F (sigma the permutation representation), so maximal chains correspond to factorizations of an n-cycle into n-1 transpositions ; answer 33(e) solves the recurrence q_n = sum_l (n-l) binom(n-2,l-1) q_l q_{n-l} to q_n = n^{n-2}.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc4a-ps-gz) p.36; exercise 33 p.36; answer 33

## Where it is treated

| How | Section |
|---|---|
| defined | pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf4a/7.2.1.6/) |
| defined | v4f4 [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/v4f4/7.2.1.6/) |
| defined | v4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/v4a/7.2.1.6/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Restricted growth string](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/concepts/restricted-growth-string/) | (observed) | pf4a answer 26(a) p.52 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc4a-ps-gz)) |
| → requires | [Partition of a set](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/concepts/set-partition/) | (observed) | pf4a exercise 26 p.34 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc4a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all4a-pre.ps.gz:437`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/errata/#all4a-pre-ps-gz-437) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/v4a/) | p. 788, replacement for answer 31 | answer | Answer 31 is replaced: on degenerate forests the Kreweras and Tamari lattices become the Boolean lattice of subsets, citing George Markowsky (1992). | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf4a-facets-confirm: second reading of the pf4a (7.2.1.6) facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/research/crosswalk/pf4a-facets-confirm/) | `research/crosswalk/pf4a-facets-confirm/` | 3 observation, 1 obstruction | 1 |
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [pf4a-trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/research/inventory/pf4a-trees/) | `research/inventory/pf4a-trees/` | 9 observation, 4 next, 2 gap | 6 |
| [printed-v4f4-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/research/inventory/printed-v4f4-concept-locators/) | `research/inventory/printed-v4f4-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/classifications/msc2020/) | [`06A07`](https://zbmath.org/classification/?q=cc%3A06A07) Combinatorics of partially ordered sets | broader external class | (observed) | code and label 'Combinatorics of partially ordered sets' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: code and label re-read in the pinned file (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/classifications/msc2020/) | [`05A18`](https://zbmath.org/classification/?q=cc%3A05A18) Partitions of sets | related | (observed) | code and label 'Partitions of sets' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: code and label re-read in the pinned file (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/classifications/wikidata/) | [`Q7049245`](https://www.wikidata.org/wiki/Q7049245) | close match | (observed) | Wikidata item for the English Wikipedia article 'Noncrossing partition' (Wikidata Query Service, [`research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json)); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): item 'Noncrossing partition' (Concept in combinatorial mathematics), enwiki sitelink Noncrossing partition, not a redirect, re-read through the Wikidata Query Service 2026-12-08 ([`research/crosswalk/prefascicle-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wqs.json)); match judged agree with a note: the item is noncrossing partitions, whose article treats their lattice; closeMatch, not exactMatch, is right ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/classifications/wikipedia/) | `en:Noncrossing partition` | close match | (observed) | article title confirmed as a sitelink of Q7049245 in [`research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): page 'Noncrossing partition' is an article, not a redirect, with wikibase_item=Q7049245 (Wikipedia pageprops 2026-12-08, [`research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json)); match judged agree with a note: the article treats the noncrossing partition lattice in a section; closeMatch holds ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
