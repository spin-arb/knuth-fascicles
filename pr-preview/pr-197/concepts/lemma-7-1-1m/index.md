# Lemma M (intervals of a median algebra)

> Every interval [u..v] of a median algebra is an ideal, and x lies in [u..v] iff x = <uxv>.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/concepts/lemma-7-1-1m/

Concept `lemma-7-1-1m`, type theorem.

# Lemma M (intervals of a median algebra)

Every interval [u..v] of a median algebra is an ideal, and x lies in [u..v] iff x = <uxv>.

- **Record**: `lemma-7-1-1m` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/lemma-7-1-1m.toml))
- **Type**: theorem

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf0b/7.1.1/), p. 19 (draft pagination); observed): Every interval \[u..v\] is an ideal, and x in \[u..v\] iff x = \<uxv\>.
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc0b-ps-gz) p.19
- **formula** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf0b/7.1.1/), p. 19 (draft pagination); observed): Consequences (58)-(60): \[u..u\] = {u}; x in \[u..v\] implies \[u..x\] contained in \[u..v\]; and x in \[u..v\] implies \[u..z\] meet \[v..z\] contained in \[x..z\] for every z (exercise 72).
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc0b-ps-gz) p.19
- **proof** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf0b/7.1.1/), p. 19 (draft pagination); observed): \<\<xuv\>\<yuv\>z\> = \<\<xyz\>uv\> by (51) and (53); and \<xuv\> = \<u\<xuv\>v\> by (51) and (55).
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc0b-ps-gz) p.19

## Where it is treated

| How | Section |
|---|---|
| defined | pf0b [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf0b/7.1.1/) |
| defined | v4f0 [§7.1.1 Boolean basics (with the opening of Section 7.1)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/v4f0/7.1.1/) |
| defined | `v4a:7.1.1:lemma-M` (no unit record yet) |
| defines (unit record) | v4a [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/v4a/7.1.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Median algebras and the median operation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/concepts/median-algebra/) | (observed) | pf0b p.19 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc0b-ps-gz)) |
| ← required by | [Median algebras and the median operation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/concepts/median-algebra/) | (observed) | pf0b p.19 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc0b-ps-gz)) |
| ← required by | [Theorem G (median algebras are connected median graphs)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/concepts/theorem-7-1-1g/) | (observed) | pf0b p.20 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc0b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-1-boolean](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/research/crosswalk/wikidata-oeis-7-1-boolean/) | `research/crosswalk/wikidata-oeis-7-1-boolean/` | 4 observation | 10 |
| [wikidata-oeis-7-1-boolean-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/) | `research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/` | 6 observation, 1 obstruction | 4 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/classifications/msc2020/) | [`08A62`](https://zbmath.org/classification/?q=cc%3A08A62) Finitary algebras | related | (observed) | code and label 'Finitary algebras' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf0b ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc0b-ps-gz), sha256 f704c4ba…) p.19: Lemma M: intervals (u..v) of a median algebra (a ternary finitary algebra) are ideals, and x is in (u..v) iff x = <uxv>; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0b-pf9b-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0b-pf9b-facets-second-reader)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/classifications/wikidata/) | [`Q6806108`](https://www.wikidata.org/wiki/Q6806108) | related | (observed) | Wikidata item 'median algebra' (algebraic triple product generalising the algebraic properties of the majority function), enwiki sitelink en:Median_algebra, fetched from Special:EntityData rev 2573647136 2026-12-08T05:24:30Z ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); match strength is a classification judgement: a lemma about intervals of a median algebra; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): item Q6806108 label 'median algebra' re-read in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf0b p.19 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/classifications/wikipedia/) | [`en:Median_algebra`](https://en.wikipedia.org/wiki/Median_algebra) | related | (observed) | enwiki sitelink of Wikidata Q6806108 ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); same match as the item: a lemma about intervals of a median algebra; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): title en:Median_algebra re-read as the enwiki sitelink of the paired item in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf0b p.19 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
