# SIMPATH (ZDDs of simple paths)

> Knuth's program family that builds a ZDD of all simple paths (or cycles, Hamiltonian paths) of a graph.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/simpath/

Concept `simpath`, type program.

# SIMPATH (ZDDs of simple paths)

Knuth's program family that builds a ZDD of all simple paths (or cycles, Hamiltonian paths) of a graph.

- **Record**: `simpath` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/simpath.toml))
- **Type**: program

## Where it is treated

No locations recorded yet.

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → implements | [Zero-suppressed decision diagram (ZDD)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/zero-suppressed-decision-diagram/) | (observed) | programs.html entry SIMPATH ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-programs-html)) |
| → applied-to | [Hamiltonian path and cycle problems](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/hamiltonian-cycle-problem/) | (observed) | programs.html entry SIMPATH ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-programs-html)) change files for Hamiltonian paths |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all4a-pre.ps.gz:150`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/errata/#all4a-pre-ps-gz-150) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/v4a/) | p. 275, exercise 225 | exercise | Exercise 225 names the requested algorithm SIMPATH. | (observed) |
| [`err4a.textxt:6`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/errata/#err4a-textxt-6) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/v4a/) | p. ix, new paragraph to follow line 4 | new-text | New paragraph pointing to Knuth's programs web page, singling out the BDD14 and BDD15 toolkits for BDDs and ZDDs and the SIMPATH program of exercise 7.1.4-225. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [facetless-first-placements: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/research/crosswalk/facetless-first-placements/) | `research/crosswalk/facetless-first-placements/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/msc2020/) | [`05C38`](https://zbmath.org/classification/?q=cc%3A05C38) Paths and cycles | broader external class | (provisional) | code and label 'Paths and cycles' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-07); placement is a classification judgement: builds a ZDD of all simple paths or cycles of a graph (programs.html SIMPATH) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/msc2020/) | [`68P05`](https://zbmath.org/classification/?q=cc%3A68P05) Data structures | related | (provisional) | code and label 'Data structures' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-07); placement is a classification judgement: its output is a ZDD |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/acm-ccs-2012/) | `10002950.10003624.10003633.10003641` | related | (provisional) | concept 'Mathematics of computing → Discrete mathematics → Graph theory → Graph enumeration' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-07); match strength is a classification judgement: path enumeration |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/wikidata/) | [`Q8069463`](https://www.wikidata.org/wiki/Q8069463) | related | (provisional) | Wikidata Query Service 2026-12-07: the English Wikipedia article 'Zero-suppressed decision diagram' is about Q8069463 ('Zero-suppressed decision diagram') ([`research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json)); match strength is a judgement: zero-suppressed decision diagram, the structure it builds |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/wikipedia/) | `en:Zero-suppressed decision diagram` | related | (provisional) | article title confirmed as the enwiki sitelink of Q8069463 by the Wikidata Query Service, 2026-12-07 ([`research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json)); match strength is a judgement: enwiki sitelink of Q8069463 |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
