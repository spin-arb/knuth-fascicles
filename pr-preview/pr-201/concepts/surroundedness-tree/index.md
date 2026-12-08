# Surroundedness tree of a bitmap's components

> The tree of a picture's black (kingwise) and white (rookwise) components, each surrounded by its parent, rooted at the background and computable one row at a time.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/concepts/surroundedness-tree/

Concept `surroundedness-tree`, type mathematical-object.

# Surroundedness tree of a bitmap's components

The tree of a picture's black (kingwise) and white (rookwise) components, each surrounded by its parent, rooted at the background and computable one row at a time.

- **Record**: `surroundedness-tree` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/surroundedness-tree.toml))
- **Type**: mathematical-object
- **Aliases**: component hierarchy of an image, connected-component tree

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf1a/7.1.3/), p. 41 (draft pagination); observed): For a picture with finitely many black pixels (pf1a p.41-43): black pixels form kingwise-connected components and white pixels rookwise-connected components (different adjacencies keep 'inside' and 'outside' meaningful, after Rosenfeld 1970; corner points imagined black). There is one infinite white component, the background. Components form an oriented tree rooted at the background: each component is surrounded by its parent; black components lie at odd levels, white at even; childless components are simply connected. Example: the Cheshire cat's labelled components and tree (eq. (162)).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc1a-ps-gz) p.41-43

### How it works

- **method** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf1a/7.1.3/), p. 43 (draft pagination); observed): Computation: online, one row at a time, merging and launching components as rows are compared (eq. (163)); Algorithm I in answer 179 maintains the tree with double-order traversal and can record area, first pixel, bounding box or centre of gravity on the fly.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc1a-ps-gz) p.43

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf1a/7.1.3/) |
| defined | v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/v4f1/7.1.3/) |
| defined | v4a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/v4a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Rookwise connectivity](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/concepts/rookwise-connectivity/) | (observed) | pf1a p.41 (white components are rookwise connected) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all4a-pre.ps.gz:334`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/errata/#all4a-pre-ps-gz-334) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/v4a/) | p. 612, lines 12{14 | algorithm | Lines 12-14 of page 612 are replaced by explicit pointer updates using CHILD, SIB and PARENT depending on whether P equals P'. | (observed) |
| [`all4a-pre.ps.gz:335`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/errata/#all4a-pre-ps-gz-335) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/v4a/) | p. 612, line 4 of step I4 | algorithm | Line 4 of a step I4 on page 612 drops an assignment, leaving R set to SIB(R). | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf1a-facets-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/research/crosswalk/pf1a-facets-second-reader/) | `research/crosswalk/pf1a-facets-second-reader/` | 5 observation | 5 |
| [pf1a-bitwise](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/research/inventory/pf1a-bitwise/) | `research/inventory/pf1a-bitwise/` | 6 observation, 3 next, 1 obstruction | 9 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/classifications/msc2020/) | [`68U10`](https://zbmath.org/classification/?q=cc%3A68U10) Computing methodologies for image processing | related | (observed) | code and label 'Computing methodologies for image processing' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.41, p.43: the surroundedness tree of the black and white components of a bitmap; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: code and label 'Computing methodologies for image processing' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/classifications/msc2020/) | [`54H30`](https://zbmath.org/classification/?q=cc%3A54H30) Applications of general topology to computer science (e.g., digital topology, image processing) | related | (observed) | code and label 'Applications of general topology to computer science (e.g., digital topology, image processing)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.41, p.43: the surroundedness tree of the black and white components of a bitmap; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: code and label 'Applications of general topology to computer science (e.g., digital topology, image processing)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/classifications/msc2020/) | [`68U03`](https://zbmath.org/classification/?q=cc%3A68U03) Computational aspects of digital topology | related | (observed) | code and label 'Computational aspects of digital topology' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.41, p.43: the surroundedness tree of the black and white components of a bitmap; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: code and label 'Computational aspects of digital topology' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/classifications/wikidata/) | [`Q3136397`](https://www.wikidata.org/wiki/Q3136397) | related | (observed) | item Q3136397 'connected-component labeling', enwiki sitelink 'Connected-component labeling', read in the Wikidata wbgetentities answer of 2026-12-08 ([`research/crosswalk/pf1a-facets-second-reader/data/wd-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader/data/wd-0.json)); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.41, p.43: the surroundedness tree of the black and white components of a bitmap; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: Wikidata Query Service 2026-12-04: the English Wikipedia article 'Connected-component labeling' is about Q3136397 ('connected-component labeling') ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/classifications/wikipedia/) | [`en:Connected-component_labeling`](https://en.wikipedia.org/wiki/Connected-component_labeling) | related | (observed) | 'Connected-component labeling' is the enwiki sitelink of Q3136397 in the Wikidata wbgetentities answer of 2026-12-08 ([`research/crosswalk/pf1a-facets-second-reader/data/wd-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader/data/wd-0.json)) (the Wikipedia API refused this run); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.41, p.43: the surroundedness tree of the black and white components of a bitmap; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: article title confirmed to exist by the same query ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
