# Guo-Hall thinning automaton

> A two-phase 3x3 cellular automaton (Guo and Hall) that strips black components down to skeletons while preserving their connectivity structure.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/guo-hall-thinning/

Concept `guo-hall-thinning`, type algorithm.

# Guo-Hall thinning automaton

A two-phase 3x3 cellular automaton (Guo and Hall) that strips black components down to skeletons while preserving their connectivity structure.

- **Record**: `guo-hall-thinning` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/guo-hall-thinning.toml))
- **Type**: algorithm
- **Aliases**: thinning, skeletonization (Guo-Hall)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **contract** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf1a/7.1.3/), p. 40 (draft pagination); observed): Problem: reduce each black component of an image to a thin skeleton without changing its connectivity, e.g. before character or fingerprint recognition (pf1a p.40-41). Earlier symmetric parallel schemes erred (e.g. erasing all four pixels of a 2x2 block); Rutovitz (1966) proposed a 4x4 scheme.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc1a-ps-gz) p.40-41

### How it works

- **method** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf1a/7.1.3/), p. 41 (draft pagination); observed): Rule (Z. Guo and R. W. Hall 1989): f = x AND NOT g(neighbours), where g = 1 in 37 specified configurations around a black pixel (eq. (159)); apply on odd steps, and its 180-degree rotation on even steps; stop when two consecutive cycles change nothing. Guo and Hall proved it preserves the connectivity structure; images with no three mutually king-adjacent pixels are left intact; four extra configurations (eq. (160)) thin slightly more. g is computable by a Boolean chain of length 25 (exercises 170-172). Fig. 16 shows an example.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc1a-ps-gz) p.41

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf1a/7.1.3/) |
| defined | v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v4f1/7.1.3/) |
| defined | v4a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v4a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → implements | [3x3 cellular automaton on a bitmap](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/cellular-automaton-3x3/) | (observed) | pf1a p.41 eq. (159) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f1.textxt:19`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/errata/#err4f1-textxt-19) | [v4f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v4f1/) | p. 41, in Fig.~16 | figure | Swaps the Chinese character used in the thinning example for a more fitting one. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf1a-facets-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/research/crosswalk/pf1a-facets-second-reader/) | `research/crosswalk/pf1a-facets-second-reader/` | 5 observation | 5 |
| [pf1a-bitwise](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/research/inventory/pf1a-bitwise/) | `research/inventory/pf1a-bitwise/` | 6 observation, 3 next, 1 obstruction | 9 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/msc2020/) | [`68U10`](https://zbmath.org/classification/?q=cc%3A68U10) Computing methodologies for image processing | related | (observed) | code and label 'Computing methodologies for image processing' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.41: Guo and Hall's 3x3 automaton thinning an image while preserving its connectivity structure; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: code and label 'Computing methodologies for image processing' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/msc2020/) | [`68T45`](https://zbmath.org/classification/?q=cc%3A68T45) Machine vision and scene understanding | related | (observed) | code and label 'Machine vision and scene understanding' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.41: Guo and Hall's 3x3 automaton thinning an image while preserving its connectivity structure; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: code and label 'Machine vision and scene understanding' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/msc2020/) | [`54H30`](https://zbmath.org/classification/?q=cc%3A54H30) Applications of general topology to computer science (e.g., digital topology, image processing) | related | (observed) | code and label 'Applications of general topology to computer science (e.g., digital topology, image processing)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.41: Guo and Hall's 3x3 automaton thinning an image while preserving its connectivity structure; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: code and label 'Applications of general topology to computer science (e.g., digital topology, image processing)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/wikidata/) | [`Q786441`](https://www.wikidata.org/wiki/Q786441) | related | (observed) | item Q786441 'topological skeleton', enwiki sitelink 'Topological skeleton', read in the Wikidata wbgetentities answer of 2026-12-08 ([`research/crosswalk/pf1a-facets-second-reader/data/wd-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader/data/wd-0.json)); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.41: Guo and Hall's 3x3 automaton thinning an image while preserving its connectivity structure; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: Wikidata Query Service 2026-12-04: the English Wikipedia article 'Topological skeleton' is about Q786441 ('topological skeleton') ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/wikipedia/) | [`en:Topological_skeleton`](https://en.wikipedia.org/wiki/Topological_skeleton) | related | (observed) | 'Topological skeleton' is the enwiki sitelink of Q786441 in the Wikidata wbgetentities answer of 2026-12-08 ([`research/crosswalk/pf1a-facets-second-reader/data/wd-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader/data/wd-0.json)) (the Wikipedia API refused this run); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.41: Guo and Hall's 3x3 automaton thinning an image while preserving its connectivity structure; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: article title confirmed to exist by the same query ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
