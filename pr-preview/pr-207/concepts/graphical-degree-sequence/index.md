# Graphical degree sequence

> A sequence d1 >= ... >= dn of nonnegative integers is graphical if some graph on {1..n} gives vertex k degree dk. Section 7 decides and constructs by Havel's 1955 method (Algorithm 7H), justified by majorization (Lemma 7M, Corollary 7H), and points to an O(n) test in exercise 105.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/graphical-degree-sequence/

Concept `graphical-degree-sequence`, type problem.

# Graphical degree sequence

A sequence d1 >= ... >= dn of nonnegative integers is graphical if some graph on {1..n} gives vertex k degree dk. Section 7 decides and constructs by Havel's 1955 method (Algorithm 7H), justified by majorization (Lemma 7M, Corollary 7H), and points to an O(n) test in exercise 105.

- **Record**: `graphical-degree-sequence` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/graphical-degree-sequence.toml))
- **Type**: problem
- **Aliases**: graphic sequence, degree sequence, Havel's method

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0a/7/), p. 29 (draft pagination); observed): d1 ... dn (nonincreasing) is graphical if some simple graph on {1..n} has deg(k) = dk; necessary: d1 \< n and the sum even; 3311 shows these do not suffice.
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0a-ps-gz) p.29

### How it works

- **method** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0a/7/), p. 29 (draft pagination); observed): Havel's tableau: row k has dk slots; column counts c_j = #{k : dk \>= j}; vertex n is joined to the dn vertices of highest remaining degree, taking the lowest row of each top block so the slots keep a tableau shape; recurse on n-1.
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0a-ps-gz) p.29-30

### Cost and measurements

- **data** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0a/7/), p. 30 (draft pagination); observed): Checked: the printed Algorithm H succeeds exactly on the sequences satisfying the Erdos-Gallai inequalities, over all 33,089 nonincreasing sequences with n \<= 9 (6,058 graphical).
  Evidence: [`research/inventory/pf0a-concepts/data/alg-h-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0a-concepts/data/alg-h-run.txt) (Erdos-Gallai is our independent oracle, not cited by the text)

### Examples

- **example** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0a/7/), p. 29 (draft pagination); observed): 55544322: the first steps create 8-3, 8-2, then 7-1, 7-5, then 6-4, 6-3, 6-2, leaving 43333 with c1...c4 = 5551.
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0a-ps-gz) pp.29-30; reproduced by [`research/inventory/pf0a-concepts/tools/alg_h.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0a-concepts/tools/alg_h.py) (data/alg-h-run.txt)

## Where it is treated

| How | Section |
|---|---|
| defined | pf0a [§7 Introduction to combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0a/7/) |
| defined | v4f0 [§7 Introduction to combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f0/7/) |
| defined | v4a [§7 Combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4a/7/) |
| occurs | `pf0a:7:alg-H` (no unit record yet) |
| occurs | `pf0a:7:lemma-M` (no unit record yet) |
| occurs | `pf0a:7:cor-H` (no unit record yet) |
| occurs | `pf0a:7:ex-103` (no unit record yet) |
| occurs | `pf0a:7:ex-105` (no unit record yet) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Majorization of partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/majorization/) | (observed) | pf0a:7 p.30 ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0a-ps-gz)) |
| → requires | [Graph (simple undirected graph)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/graph/) | (observed) | pf0a:7 p.29 ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0a-ps-gz)) |
| ← solved by | [Algorithm 7H (Graph generator for specified degrees)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/algorithm-7h/) | (observed) | pf0a:7 p.30 ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0a-ps-gz)) |
| ← approached by | [Lemma 7M (majorized degree sequences stay graphical)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/lemma-7m/) | (observed) | pf0a:7 p.30 ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0a-ps-gz)) |
| ← approached by | [Majorization of partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/majorization/) | (observed) | pf0a:7 p.30, Lemma M ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-pf3b-pf0a-v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/) | `research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/` | 4 observation | 12 |
| [pf0a-concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/inventory/pf0a-concepts/) | `research/inventory/pf0a-concepts/` | 5 observation, 1 handoff | 3 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/msc2020/) | [`05C07`](https://zbmath.org/classification/?q=cc%3A05C07) Vertex degrees | broader external class | (observed) | code and label 'Vertex degrees' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf0a ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0a-ps-gz), sha256 3fc8eac4…) p.29: a sequence is graphical when some graph on 1..n has those vertex degrees; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0a-facets-second-reader)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikidata/) | [`Q13368642`](https://www.wikidata.org/wiki/Q13368642) | close match | (provisional) | Wikidata item 'degree sequence' (nonincreasing sequence of vertex degrees), enwiki sitelink en:Degree_sequence, fetched from Special:EntityData rev 2575098423 2026-12-08T13:16:53Z ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); match strength is a classification judgement: the record's graphical sequences are exactly the degree sequences of simple graphs |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikipedia/) | [`en:Degree_sequence`](https://en.wikipedia.org/wiki/Degree_sequence) | close match | (provisional) | enwiki sitelink of Wikidata Q13368642 ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); same match as the item: the record's graphical sequences are exactly the degree sequences of simple graphs |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikidata/) | [`Q5385323`](https://www.wikidata.org/wiki/Q5385323) | related | (provisional) | Wikidata item 'Erdős–Gallai theorem' (result in graph theory solving the graph realization problem), enwiki sitelink en:Erdős–Gallai_theorem, fetched from Special:EntityData rev 2439622218 2026-12-08T13:16:53Z ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); match strength is a classification judgement: the record checks Algorithm H against the Erdos-Gallai inequalities |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikipedia/) | [`en:Erdős–Gallai_theorem`](https://en.wikipedia.org/wiki/Erdős–Gallai_theorem) | related | (provisional) | enwiki sitelink of Wikidata Q5385323 ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); same match as the item: the record checks Algorithm H against the Erdos-Gallai inequalities |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikidata/) | [`Q18207665`](https://www.wikidata.org/wiki/Q18207665) | related | (provisional) | Wikidata item 'Havel–Hakimi algorithm' (algorithm in graph theory), enwiki sitelink en:Havel–Hakimi_algorithm, fetched from Special:EntityData rev 2387189702 2026-12-08T13:16:53Z ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); match strength is a classification judgement: the record's construction is Havel's method |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikipedia/) | [`en:Havel–Hakimi_algorithm`](https://en.wikipedia.org/wiki/Havel–Hakimi_algorithm) | related | (provisional) | enwiki sitelink of Wikidata Q18207665 ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); same match as the item: the record's construction is Havel's method |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/oeis/) | [`A004251`](https://oeis.org/A004251) | related | (provisional) | OEIS A004251 'Number of graphical partitions (degree-vectors for simple graphs with n vertices, or possible ordered row-sum vectors for a symmetric 0-1 matrix with diagonal values 0).' (revision 129, fetched 2026-12-08T13:05:56Z, [`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/oeis-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/oeis-20261208.json)); terms compared by tools/compare_oeis.py against tools/terms.py's computation from the record's own definition, n=0..9 10 terms agree; match strength is a classification judgement: counts graphical nonincreasing sequences of length n (Erdos-Gallai); its terms for n = 1..9, less the 9 all-zero sequences, sum to the record's 6,058 graphical out of 33,089 |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
