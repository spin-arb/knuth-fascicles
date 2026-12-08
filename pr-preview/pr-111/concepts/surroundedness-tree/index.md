# Surroundedness tree of a bitmap's components

> The tree of a picture's black (kingwise) and white (rookwise) components, each surrounded by its parent, rooted at the background and computable one row at a time.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/concepts/surroundedness-tree/

Concept `surroundedness-tree`, type mathematical-object.

# Surroundedness tree of a bitmap's components

The tree of a picture's black (kingwise) and white (rookwise) components, each surrounded by its parent, rooted at the background and computable one row at a time.

- **Record**: `surroundedness-tree` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/surroundedness-tree.toml))
- **Type**: mathematical-object
- **Aliases**: component hierarchy of an image, connected-component tree

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/works/pf1a/7.1.3/), p. 41 (draft pagination); observed): For a picture with finitely many black pixels (pf1a p.41-43): black pixels form kingwise-connected components and white pixels rookwise-connected components (different adjacencies keep 'inside' and 'outside' meaningful, after Rosenfeld 1970; corner points imagined black). There is one infinite white component, the background. Components form an oriented tree rooted at the background: each component is surrounded by its parent; black components lie at odd levels, white at even; childless components are simply connected. Example: the Cheshire cat's labelled components and tree (eq. (162)).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/sources/#src-fasc1a-ps-gz) p.41-43

### How it works

- **method** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/works/pf1a/7.1.3/), p. 43 (draft pagination); observed): Computation: online, one row at a time, merging and launching components as rows are compared (eq. (163)); Algorithm I in answer 179 maintains the tree with double-order traversal and can record area, first pixel, bounding box or centre of gravity on the fly.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/sources/#src-fasc1a-ps-gz) p.43

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/works/pf1a/7.1.3/) |
| defines (unit record) | v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/works/v4f1/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Rookwise connectivity](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/concepts/rookwise-connectivity/) | (observed) | pf1a p.41 (white components are rookwise connected) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all4a-pre.ps.gz:334`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/errata/#all4a-pre-ps-gz-334) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/works/v4a/) | p. 612, lines 12{14 | algorithm | Lines 12-14 of page 612 are replaced by explicit pointer updates using CHILD, SIB and PARENT depending on whether P equals P'. | (provisional) |
| [`all4a-pre.ps.gz:335`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/errata/#all4a-pre-ps-gz-335) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/works/v4a/) | p. 612, line 4 of step I4 | algorithm | Line 4 of a step I4 on page 612 drops an assignment, leaving R set to SIB(R). | (provisional) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf1a-bitwise](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/research/inventory/pf1a-bitwise/) | `research/inventory/pf1a-bitwise/` | 6 observation, 3 next, 1 obstruction | 9 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/classifications/msc2020/) | [`68U10`](https://zbmath.org/classification/?q=cc%3A68U10) Computing methodologies for image processing | related | (provisional) | code and label 'Computing methodologies for image processing' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/classifications/msc2020/) | [`54H30`](https://zbmath.org/classification/?q=cc%3A54H30) Applications of general topology to computer science (e.g., digital topology, image processing) | related | (provisional) | code and label 'Applications of general topology to computer science (e.g., digital topology, image processing)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/classifications/msc2020/) | [`68U03`](https://zbmath.org/classification/?q=cc%3A68U03) Computational aspects of digital topology | related | (provisional) | code and label 'Computational aspects of digital topology' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/classifications/wikidata/) | [`Q3136397`](https://www.wikidata.org/wiki/Q3136397) | related | (provisional) | Wikidata Query Service 2026-12-04: the English Wikipedia article 'Connected-component labeling' is about Q3136397 ('connected-component labeling') ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/classifications/wikipedia/) | [`en:Connected-component_labeling`](https://en.wikipedia.org/wiki/Connected-component_labeling) | related | (provisional) | article title confirmed to exist by the same query ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
