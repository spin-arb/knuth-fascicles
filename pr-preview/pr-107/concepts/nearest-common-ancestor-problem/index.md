# Nearest common ancestor problem

> Given two vertices of an oriented forest, find their deepest common ancestor (or report different trees); equivalent to range minimum queries.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/concepts/nearest-common-ancestor-problem/

Concept `nearest-common-ancestor-problem`, type problem.

# Nearest common ancestor problem

Given two vertices of an oriented forest, find their deepest common ancestor (or report different trees); equivalent to range minimum queries.

- **Record**: `nearest-common-ancestor-problem` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/nearest-common-ancestor-problem.toml))
- **Type**: problem
- **Aliases**: lowest common ancestor, LCA, NCA

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/works/pf1a/7.1.3/), p. 33 (draft pagination); observed): In an oriented forest (acyclic digraph with at most one arc out of each vertex; roots have out-degree 0; m trees and n vertices have n - m arcs), w is the nearest common ancestor of u and v when u -\>\* z and v -\>\* z hold iff w -\>\* z (pf1a p.33, eq. (139)); it exists iff u and v lie in the same tree.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/sources/#src-fasc1a-ps-gz) p.33

### History

- **history** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/works/pf1a/7.1.3/), p. 33 (draft pagination); observed): Known solutions cited: dynamic forests, asymptotically efficient (Harel and Tarjan 1984); fixed forests, simpler, by Schieber and Vishkin (1988) via sideways heaps, realised as Algorithm 7.1.3V with O(n) preprocessing (exercise 149) and constant-time queries. Equivalent in difficulty to range minimum queries (exercises 150-151).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/sources/#src-fasc1a-ps-gz) p.33

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/works/pf1a/7.1.3/) |
| defines (unit record) | v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/works/v4f1/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → reduces-to | [Range minimum query problem](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/concepts/range-minimum-query/) | (provisional) | pf1a exercise 151 p.64 (conversely RMQ solves NCA) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/sources/#src-fasc1a-ps-gz)) |
| ← solved by | [Algorithm 7.1.3V (Nearest common ancestors, Schieber-Vishkin)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/concepts/algorithm-7-1-3v/) | (observed) | pf1a p.34 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/sources/#src-fasc1a-ps-gz)) |
| ← reduced from | [Range minimum query problem](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/concepts/range-minimum-query/) | (observed) | pf1a answer 150 (via Cartesian tree) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/sources/#src-fasc1a-ps-gz)) |
| ← approached by | [Sideways heap](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/concepts/sideways-heap/) | (observed) | pf1a p.33 eq. (138) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f1.textxt:16`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/errata/#err4f1-textxt-16) | [v4f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/works/v4f1/) | p. 33, line 5 | wording | Adds a remark that descendants of a node in the sideways-heap tree include the node itself. | (observed) |
| [`err4f1.textxt:17`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/errata/#err4f1-textxt-17) | [v4f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/works/v4f1/) | p. 33, line $-13$ | wording | Makes the definition of 'ancestor' explicitly inclusive. | (observed) |
| [`err4f1.textxt:18`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/errata/#err4f1-textxt-18) | [v4f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/works/v4f1/) | p. 33, line $-2$ | wording | States that ancestor means inclusive ancestor in the following sentence. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf1a-bitwise](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/research/inventory/pf1a-bitwise/) | `research/inventory/pf1a-bitwise/` | 6 observation, 3 next, 1 obstruction | 9 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/classifications/msc2020/) | [`05C05`](https://zbmath.org/classification/?q=cc%3A05C05) Trees | related | (provisional) | code and label 'Trees' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/classifications/acm-ccs-2012/) | `10002950.10003624.10003633.10003634` | related | (provisional) | concept 'Mathematics of computing → Discrete mathematics → Graph theory → Trees' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/classifications/wikidata/) | [`Q4312352`](https://www.wikidata.org/wiki/Q4312352) | exact match | (provisional) | Wikidata Query Service 2026-12-04: the English Wikipedia article 'Lowest common ancestor' is about Q4312352 ('lowest common ancestor') ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/classifications/wikipedia/) | [`en:Lowest_common_ancestor`](https://en.wikipedia.org/wiki/Lowest_common_ancestor) | exact match | (provisional) | article title confirmed to exist by the same query ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
