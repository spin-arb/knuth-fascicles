# Biconnected component (bicomponent)

> Named in pre-fascicle 12a only as the subject of a planned major algorithm, Algorithm 7.4.1.2B, the Hopcroft-Tarjan method for bicomponents; the subsection 'Biconnected components' has a heading and an epigraph but no text yet, and no definition is given. The historical notes credit Hopcroft and Tar

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/concepts/biconnected-component/

Concept `biconnected-component`, type mathematical-object.

# Biconnected component (bicomponent)

Named in pre-fascicle 12a only as the subject of a planned major algorithm, Algorithm 7.4.1.2B, the Hopcroft-Tarjan method for bicomponents; the subsection 'Biconnected components' has a heading and an epigraph but no text yet, and no definition is given. The historical notes credit Hopcroft and Tarjan's discovery of Algorithm B with revealing how useful depth-first search is for graph algorithms. External mappings are therefore presumptive until the definition appears.

- **Record**: `biconnected-component` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/biconnected-component.toml))
- **Type**: mathematical-object
- **Aliases**: bicomponent, block (graph theory), 2-connected component

## Where it is treated

| How | Section |
|---|---|
| occurs | pf12a [§7.4.1.2 Depth-first search](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/works/pf12a/7.4.1.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → attributed-to | `person:john-hopcroft` (no concept record yet) | (observed) | pf12a:7.4.1.2 p.15 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/sources/#src-fasc12a-ps-gz)): 'the Hopcroft-Tarjan (algorithm) for bicomponents' |
| → attributed-to | `person:robert-e-tarjan` (no concept record yet) | (observed) | pf12a:7.4.1.2 p.15 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/sources/#src-fasc12a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4b.textxt:175`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/errata/#err4b-textxt-175) | [v4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/works/v4b/) | p. 506, replacement for four paragraphs in answer 325 | answer | Replaces four paragraphs of answer 325 with vertex-degree statistics of the strong and full Somaps, their isolated and pendant vertices, components, bicomponents and diameter. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [concepts-graph-traversal-matching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/research/inventory/concepts-graph-traversal-matching/) | `research/inventory/concepts-graph-traversal-matching/` | 2 observation, 1 oracle, 1 operation, 1 obstruction, 1 conjecture | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/classifications/wikidata/) | [`Q25439959`](https://www.wikidata.org/wiki/Q25439959) | exact match | (provisional) | Wikidata Q25439959 rev 2476350979 (Special:EntityData, 2026-12-04; [`research/inventory/concepts-graph-traversal-matching/data/wikidata-entities.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-graph-traversal-matching/data/wikidata-entities.json)): label 'biconnected component', description 'maximal biconnected subgraph'; Knuth gives no definition yet; the identification rests on the name |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/classifications/wikipedia/) | [`en:Biconnected_component`](https://en.wikipedia.org/wiki/Biconnected_component) | exact match | (provisional) | enwiki sitelink of Wikidata Q25439959 (rev 2476350979), title resolved by the Wikipedia API on 2026-12-04 |
| [MathWorld](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/classifications/mathworld/) | `Block` | close match | (provisional) | https://mathworld.wolfram.com/Block.html read 2026-12-04 (page description): graph block, a maximal connected subgraph without a cut vertex |
| [NIST DADS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/classifications/nist-dads/) | `biconnectedComponent` | exact match | (provisional) | https://xlinux.nist.gov/dads/HTML/biconnectedComponent.html read 2026-12-04 (Definition): maximal set of edges whose induced subgraph cannot be disconnected by deleting a vertex |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/classifications/msc2020/) | [`05C40`](https://zbmath.org/classification/?q=cc%3A05C40) Connectivity | broader external class | (provisional) | [`inventory/vocabularies/msc2020/codes.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/vocabularies/msc2020/codes.tsv) (from MSC_2020.csv, sha256 f7c88935...d3c78c, retrieved 2026-12-04): code and label verified there; the match strength is our judgement; 05C40 Connectivity |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
