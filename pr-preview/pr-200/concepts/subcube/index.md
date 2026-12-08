# Subcubes of the n-cube (wildcard strings)

> Strings over {0, 1, *} naming the points that agree with the fixed positions; an implicant of f is a subcube inside f's set of true points and a prime implicant is a maximal one; two subcubes have a consensus exactly when they clash in one coordinate.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/subcube/

Concept `subcube`, type mathematical-object.

# Subcubes of the n-cube (wildcard strings)

Strings over {0, 1, *} naming the points that agree with the fixed positions; an implicant of f is a subcube inside f's set of true points and a prime implicant is a maximal one; two subcubes have a consensus exactly when they clash in one coordinate.

- **Record**: `subcube` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/subcube.toml))
- **Type**: mathematical-object
- **Aliases**: k-cube, consensus of subcubes, maximal subcube

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf0b/7.1.1/), p. 8 (draft pagination); observed): A subcube is a string with asterisks as wild cards (as in Section 6.5); each implicant corresponds to a subcube contained in the set of points where f = 1, and each prime implicant to a maximal subcube (maximal number of asterisks, minimal number of literals).
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc0b-ps-gz) p.8

### How it works

- **method** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf0b/) [§7.1.1, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf0b/7.1.1/exercises/), p. 37 (draft pagination); observed): Algorithm E (exercise 31) finds the maximal subcubes of a union of given subcubes by repeated consensus of j-cubes for j = 0, 1, ..., without listing the points; answer 31(c) proves the invariant that every j-cube inside V lies in some current subcube.
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc0b-ps-gz) p.37

### Results

- **formula** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf0b/) [§7.1.1, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf0b/7.1.1/exercises/), p. 37 (draft pagination); observed): Exercise 31(a): the consensus c u c' is computed coordinatewise with x u x = x u \* = \* u x = x and x u (NOT x) = \* (x in {0,1}), \* u \* = \*; it exists iff the clash rule is used in exactly one coordinate; (b) the consensus of a k-cube and a k'-cube, if it exists, is a k''-cube with 1 \<= k'' \<= min(k, k') + 1.
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc0b-ps-gz) p.37

### History

- **history** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf0b/) [§7.1.1, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf0b/7.1.1/exercises/), p. 56 (draft pagination); observed): The consensus notion is due to Archie Blake's Ph.D. thesis (answer 31 references); Algorithm E is credited in the answers to Ann C. Ewing.
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc0b-ps-gz) p.56

## Where it is treated

| How | Section |
|---|---|
| defined | pf0b [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf0b/7.1.1/) |
| defined | v4f0 [§7.1.1 Boolean basics (with the opening of Section 7.1)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/v4f0/7.1.1/) |
| defined | v4a [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/v4a/7.1.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Disjunctive and conjunctive normal forms](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/boolean-normal-forms/) | (observed) | pf0b p.8 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc0b-ps-gz)) |
| ← solved by | [Algorithm E (Find maximal subcubes)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/algorithm-7-1-1e/) | (observed) | pf0b p.37 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc0b-ps-gz)) |
| ← required by | [Disjunctive and conjunctive normal forms](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/boolean-normal-forms/) | (observed) | pf0b p.8 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc0b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-1-boolean](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/research/crosswalk/wikidata-oeis-7-1-boolean/) | `research/crosswalk/wikidata-oeis-7-1-boolean/` | 4 observation | 10 |
| [wikidata-oeis-7-1-boolean-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/) | `research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/` | 6 observation, 1 obstruction | 4 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/msc2020/) | [`06E30`](https://zbmath.org/classification/?q=cc%3A06E30) Boolean functions | related | (observed) | code and label 'Boolean functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf0b ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc0b-ps-gz), sha256 f704c4ba…) p.8: subcubes (wildcard strings over 0, 1, *) of the n-cube correspond to implicants of a Boolean function and maximal ones to prime implicants; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0b-pf9b-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0b-pf9b-facets-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) Combinatorics in computer science | related | (observed) | code and label 'Combinatorics in computer science' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf0b ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc0b-ps-gz), sha256 f704c4ba…) p.8: a combinatorial object of the n-cube used for computing with Boolean functions; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0b-pf9b-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0b-pf9b-facets-second-reader)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/wikidata/) | [`Q1291626`](https://www.wikidata.org/wiki/Q1291626) | related | (observed) | Wikidata item 'implicant' ("covering" of one or more minterms in a sum of products of a boolean function in Boolean logic), enwiki sitelink en:Implicant, fetched from Special:EntityData rev 2575377021 2026-12-08T05:24:30Z ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); match strength is a classification judgement: an implicant is a subcube inside the true points; the item is implicants; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): item Q1291626 label 'implicant' re-read in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf0b p.38, pf0b p.8 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/wikipedia/) | [`en:Implicant`](https://en.wikipedia.org/wiki/Implicant) | related | (observed) | enwiki sitelink of Wikidata Q1291626 ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); same match as the item: an implicant is a subcube inside the true points; the item is implicants; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): title en:Implicant re-read as the enwiki sitelink of the paired item in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf0b p.38, pf0b p.8 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/wikidata/) | [`Q958394`](https://www.wikidata.org/wiki/Q958394) | related | (observed) | Wikidata item 'hypercube graph' (graphs formed by a hypercube's edges and vertices), enwiki sitelink en:Hypercube_graph, fetched from Special:EntityData rev 2453756862 2026-12-08T05:24:30Z ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); match strength is a classification judgement: subcubes of the n-cube; the item is the hypercube graph; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): item Q958394 label 'hypercube graph' re-read in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf0b p.38, pf0b p.8 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/wikipedia/) | [`en:Hypercube_graph`](https://en.wikipedia.org/wiki/Hypercube_graph) | related | (observed) | enwiki sitelink of Wikidata Q958394 ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); same match as the item: subcubes of the n-cube; the item is the hypercube graph; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): title en:Hypercube_graph re-read as the enwiki sitelink of the paired item in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf0b p.38, pf0b p.8 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
