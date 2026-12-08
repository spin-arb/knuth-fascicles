# Algorithm E (Find maximal subcubes)

> Given subcubes whose union is V, outputs the maximal subcubes of V (the prime implicants of the function true on V) by taking consensuses of j-cubes for increasing j, never listing V's points.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/concepts/algorithm-7-1-1e/

Concept `algorithm-7-1-1e`, type algorithm.

# Algorithm E (Find maximal subcubes)

Given subcubes whose union is V, outputs the maximal subcubes of V (the prime implicants of the function true on V) by taking consensuses of j-cubes for increasing j, never listing V's points.

- **Record**: `algorithm-7-1-1e` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-1-1e.toml))
- **Type**: algorithm
- **Aliases**: iterated consensus

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **contract** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf0b/) [§7.1.1, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf0b/7.1.1/exercises/), p. 37 (draft pagination); observed): Input: a family C of subcubes of the n-cube. Output: the maximal subcubes of V, the union of C, without computing V (exercise 31).
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc0b-ps-gz) p.37

### How it works

- **method** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf0b/) [§7.1.1, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf0b/7.1.1/exercises/), p. 37 (draft pagination); observed): Steps E1-E4: discard subcubes contained in others; at stage j every j-cube inside V lies in a member of C and C has no smaller cubes; output the j-cubes that cannot combine further, add consensuses of j-cubes with the family, delete the j-cubes and advance j (exercise 31(c) asks why it works; answer 31 proves the invariant and the output property).
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc0b-ps-gz) p.37-56

### History

- **history** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf0b/) [§7.1.1, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf0b/7.1.1/exercises/), p. 56 (draft pagination); observed): Credited in the answer to Ann C. Ewing; consensus goes back to Archie Blake's thesis.
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc0b-ps-gz) p.56

## Where it is treated

| How | Section |
|---|---|
| defined | pf0b [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf0b/7.1.1/) |
| defined | v4f0 [§7.1.1 Boolean basics (with the opening of Section 7.1)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/v4f0/7.1.1/) |
| defined | `v4a:7.1.1:alg-E` (no unit record yet) |
| defines (unit record) | v4a [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/v4a/7.1.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Subcubes of the n-cube (wildcard strings)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/concepts/subcube/) | (observed) | pf0b p.37 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc0b-ps-gz)) |
| → requires | [Prime implicants as a ZDD family](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/concepts/prime-implicant/) | (observed) | pf0b p.37 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc0b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-1-boolean](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/research/crosswalk/wikidata-oeis-7-1-boolean/) | `research/crosswalk/wikidata-oeis-7-1-boolean/` | 4 observation | 10 |
| [wikidata-oeis-7-1-boolean-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/) | `research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/` | 6 observation, 1 obstruction | 4 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/classifications/msc2020/) | [`06E30`](https://zbmath.org/classification/?q=cc%3A06E30) Boolean functions | related | (observed) | code and label 'Boolean functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf0b ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc0b-ps-gz), sha256 f704c4ba…) p.37: Algorithm E (exercise 30c) finds the maximal subcubes of a union of subcubes, which are the prime implicants of the function true on it; Boolean functions are related, not the algorithm's class; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0b-pf9b-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0b-pf9b-facets-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/classifications/msc2020/) | [`68W40`](https://zbmath.org/classification/?q=cc%3A68W40) Analysis of algorithms | related | (observed) | code and label 'Analysis of algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf0b ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc0b-ps-gz), sha256 f704c4ba…) p.56: answer 30 discusses the average running time (nearly proportional to the output) and that the output may be huge; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0b-pf9b-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0b-pf9b-facets-second-reader)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/classifications/wikidata/) | [`Q948116`](https://www.wikidata.org/wiki/Q948116) | related | (observed) | Wikidata item 'consensus theorem' (theorem), enwiki sitelink en:Consensus_theorem, fetched from Special:EntityData rev 2036776270 2026-12-08T05:24:30Z ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); match strength is a classification judgement: the algorithm iterates consensus of subcubes, the operation of the consensus theorem; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): item Q948116 label 'consensus theorem' re-read in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf0b p.37 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/classifications/wikipedia/) | [`en:Consensus_theorem`](https://en.wikipedia.org/wiki/Consensus_theorem) | related | (observed) | enwiki sitelink of Wikidata Q948116 ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); same match as the item: the algorithm iterates consensus of subcubes, the operation of the consensus theorem; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): title en:Consensus_theorem re-read as the enwiki sitelink of the paired item in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf0b p.37 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
