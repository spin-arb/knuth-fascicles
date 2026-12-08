# SGB five-letter words and the graphs words(n,l,t,s)

> Knuth's frozen list of 5757 common five-letter English words, ranked by frequency, and the Stanford GraphBase graphs on them in which two words are adjacent when they differ in exactly one position (Lewis Carroll's Doublets). Used throughout Volume 4 as realistic test data.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/sgb-word-graph/

Concept `sgb-word-graph`, type mathematical-object.

# SGB five-letter words and the graphs words(n,l,t,s)

Knuth's frozen list of 5757 common five-letter English words, ranked by frequency, and the Stanford GraphBase graphs on them in which two words are adjacent when they differ in exactly one position (Lewis Carroll's Doublets). Used throughout Volume 4 as realistic test data.

- **Record**: `sgb-word-graph` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/sgb-word-graph.toml))
- **Type**: mathematical-object
- **Aliases**: WORDS(n), sgb-words.txt, words(5757,0,0,0), word ladder graph, Doublets

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/7/), p. 9 (draft pagination); observed): The SGB word list: 5757 five-letter words collected 1972-1992 and frozen; file sgb-words.txt lists them by frequency from 'which' to 'pupal'; WORDS(n) = the n most common.
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz) p.9-10
- **definition** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/7/), p. 12 (draft pagination); observed): words(n,l,t,s): the SGB graph on n words (weights l, threshold t, seed s for tie-breaking) with edges between words at Hamming distance 1; words(n,0,0,0) is Carroll's graph on WORDS(n); every such graph is an induced subgraph of words(5757,0,0,0).
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz) p.12-13

### Cost and measurements

- **data** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/7/), p. 10 (draft pagination); observed): Words of rank 1000, 2000, 3000, 4000, 5000 are ditch, galls, visas, faker, pismo.
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz) p.10; recomputed from sgb-words.txt in [`research/inventory/pf0a-concepts/data/words-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0a-concepts/data/words-run.txt)
- **data** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/7/), p. 16 (draft pagination); observed): words(5757,0,0,0) has 671 isolated words, 103 components of order 2 and a giant component of order 4493.
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz) p.16; recomputed in [`research/inventory/pf0a-concepts/data/words-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0a-concepts/data/words-run.txt)
- **data** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/7/), p. 16 (draft pagination); observed): Giant components of words(n,0,0,0) for n = 5000, 4000, 3000, 2000, 1000 have orders 3825, 2986, 2056, 1186, 224; words(500,0,0,0) has 327 components, none of order 15 or more. The draft prints 1198 for n = 2000, a misprint corrected by erratum all4a-pre.ps.gz:31.
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz) p.16; recomputed in [`research/inventory/pf0a-concepts/data/words-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0a-concepts/data/words-run.txt); [`inventory/errata/all4a-pre.ps.gz/pv-280.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/errata/all4a-pre.ps.gz/pv-280.tsv) row 28

### Examples

- **example** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/7/), p. 11 (draft pagination); observed): Other derived structures: word squares and symmetric word cubes (three from WORDS(3000), 83,576 from all 5757 words), edge rules by shared 4-letter subwords or dot products, and a digraph in which a word points to words containing its last four letters.
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz) pp.11-12 (read, not recomputed)

## Where it is treated

| How | Section |
|---|---|
| defined | pf0a [§7 Introduction to combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/7/) |
| defined | v4f0 [§7 Introduction to combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f0/7/) |
| defined | v4a [§7 Combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → exemplifies | [Graph (simple undirected graph)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/graph/) | (observed) | pf0a:7 pp.11-16 ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz)) |
| → requires | [Stanford GraphBase (SGB) representation and generators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/stanford-graphbase/) | (observed) | pf0a:7 pp.9-12 ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-pf3b-pf0a-v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/) | `research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/` | 4 observation | 12 |
| [pf0a-concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/pf0a-concepts/) | `research/inventory/pf0a-concepts/` | 5 observation, 1 handoff | 3 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`68R10`](https://zbmath.org/classification/?q=cc%3A68R10) Graph theory (including graph drawing) in computer science | broader external class | (observed) | code and label 'Graph theory (including graph drawing) in computer science' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf0a ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz), sha256 3fc8eac4…) p.11, p.12, p.16: graphs words(n,l,t,s) on SGB five-letter words, adjacent at Hamming distance 1, used for distance and connectivity examples; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0a-facets-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`00A08`](https://zbmath.org/classification/?q=cc%3A00A08) Recreational mathematics | related | (observed) | code and label 'Recreational mathematics' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf0a ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz), sha256 3fc8eac4…) p.11, p.12: descends from Lewis Carroll's Doublets word game, whose shortest transformations are shortest paths in this graph; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0a-facets-second-reader)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikidata/) | [`Q965866`](https://www.wikidata.org/wiki/Q965866) | related | (provisional) | Wikidata item 'Word ladder' (word game), enwiki sitelink en:Word_ladder, fetched from Special:EntityData rev 2558332822 2026-12-08T13:16:53Z ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); match strength is a classification judgement: Lewis Carroll's Doublets, the word-ladder game, is the graph's origin |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikipedia/) | [`en:Word_ladder`](https://en.wikipedia.org/wiki/Word_ladder) | related | (provisional) | enwiki sitelink of Wikidata Q965866 ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); same match as the item: Lewis Carroll's Doublets, the word-ladder game, is the graph's origin |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
