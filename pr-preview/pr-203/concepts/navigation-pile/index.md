# Navigation pile

> Katajainen and Vitale's priority queue on a sideways heap, whose branch nodes point to their largest leaf using rho j bits each, under two bits per item on average.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/navigation-pile/

Concept `navigation-pile`, type data-structure.

# Navigation pile

Katajainen and Vitale's priority queue on a sideways heap, whose branch nodes point to their largest leaf using rho j bits each, under two bits per item on average.

- **Record**: `navigation-pile` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/navigation-pile.toml))
- **Type**: data-structure
- **Aliases**: Katajainen-Vitale navigation pile

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/), p. 35 (draft pagination); observed): A priority queue on a sideways heap (J. Katajainen and F. Vitale) (pf1a p.35, eq. (144) for n = 10): data elements, possibly wide and in any order, sit in the leaf positions 1, 3, ..., 2n - 1; each branch position j holds a pointer to its largest descendant leaf, which needs only rho j bits (one bit for 2, 6, 10, ..., two for 4, 12, 20, ...), fewer than two bits per item on average (exercise 153). Little extra memory and good cache behaviour.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz) p.35

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/) |
| defined | v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f1/7.1.3/) |
| defined | v4a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → implements | [Sideways heap](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/sideways-heap/) | (observed) | pf1a p.35 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz)) |
| → requires | [Ruler function rho x](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/ruler-function/) | (observed) | pf1a p.35 (pointer j needs rho j bits) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`68P05`](https://zbmath.org/classification/?q=cc%3A68P05) Data structures | broader external class | (observed) | code and label 'Data structures' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.35: the navigation pile, a priority-queue data structure on a sideways heap; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: code and label 'Data structures' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/acm-ccs-2012/) | `10003752.10003809.10010031` | related | (observed) | concept 'Theory of computation → Design and analysis of algorithms → Data structures design and analysis' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.35: the navigation pile, a priority-queue data structure on a sideways heap; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: concept 'Theory of computation → Design and analysis of algorithms → Data structures design and analysis' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement |
