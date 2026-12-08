# Algorithm 7.4.1.2T (Strong components)

> Tarjan's one-pass method: a depth-first search that keeps the inactive but unsettled vertices on a stack (top SINK, linked through LINK) and, when a vertex finishes with LOW = PRE (Theorem 7.4.1.2T), pops it together with its unsettled descendants as a new strong component, setting REP to SENT plus 

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-153/concepts/algorithm-7-4-1-2t/

Concept `algorithm-7-4-1-2t`, type algorithm.

# Algorithm 7.4.1.2T (Strong components)

Tarjan's one-pass method: a depth-first search that keeps the inactive but unsettled vertices on a stack (top SINK, linked through LINK) and, when a vertex finishes with LOW = PRE (Theorem 7.4.1.2T), pops it together with its unsettled descendants as a new strong component, setting REP to SENT plus the leader for each, so REP(v) = REP(w) at the end exactly when v and w are strongly connected. This draft stores only whether LOW = PRE (in LINK) and keeps LOW itself in REP, a space saving Tarjan noticed in 2021. At most 6m+14n memory accesses (exercise 63); it may stop before seeing every arc once the last component is known (step T6). Components emerge in reverse topological order, so on an acyclic digraph it is a backwards topological sort. Knuth names it the algorithm he loves best. Precursor in Tarjan, SICOMP 1 (1972); earlier, less efficient methods by Sargent and Westerberg (1964), Leifman (1966), Purdom (1970), Munro (1971). The preface points to the CWEB program tarjan-strong.w.

- **Record**: `algorithm-7-4-1-2t` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-4-1-2t.toml))
- **Type**: algorithm
- **Aliases**: Tarjan's strongly connected components algorithm, Tarjan's algorithm for strong components

## Where it is treated

| How | Section |
|---|---|
| defined | `pf12a:7.4.1.2:alg-T` (no unit record yet) |
| defines (unit record) | pf12a [§7.4.1.2 Depth-first search](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-153/works/pf12a/7.4.1.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Strong component](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-153/concepts/strong-component/) | (observed) | pf12a:7.4.1.2 p.10 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-153/sources/#src-fasc12a-ps-gz)) |
| → implements | [Depth-first search](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-153/concepts/depth-first-search/) | (observed) | pf12a:7.4.1.2 p.6 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-153/sources/#src-fasc12a-ps-gz)): strong components found during a depth-first search by modest changes to Algorithm D |
| → attributed-to | `person:robert-e-tarjan` (no concept record yet) | (observed) | pf12a:7.4.1.2 p.6 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-153/sources/#src-fasc12a-ps-gz)); p.16 historical notes |
| ← has variant | [Algorithm 7.4.1.2W (Weak components)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-153/concepts/algorithm-7-4-1-2w/) | (observed) | pf12a:7.4.1.2 p.14 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-153/sources/#src-fasc12a-ps-gz)): extends Algorithm T; steps W1-W8 take the place of T8 |
| ← analysed by | [Lemma 7.4.1.2S (structure of the unsettled vertices)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-153/concepts/lemma-7-4-1-2s/) | (observed) | pf12a:7.4.1.2 p.8 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-153/sources/#src-fasc12a-ps-gz))-9: the structure that 'almost gives' the efficient algorithm |
| ← analysed by | [Theorem 7.4.1.2T (LOW = PRE identifies a sink-component leader)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-153/concepts/theorem-7-4-1-2t/) | (observed) | pf12a:7.4.1.2 p.10 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-153/sources/#src-fasc12a-ps-gz)): step T7 refers to Theorem T |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f7.textxt:7`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-153/errata/#err4f7-textxt-7) | [v4f7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-153/works/v4f7/) | p. viii, line 13 | cross-ref | Renumbers a forward reference to an exercise of Section 7.4.1.2 (from 50 to 60) in the strong-components foretaste. | (observed) |
| [`err4f7.textxt:8`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-153/errata/#err4f7-textxt-8) | [v4f7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-153/works/v4f7/) | p. viii, line $-11$ | algorithm | Drops ROOT from the list of vertex pointer variables used by Tarjan's strong-components algorithm (Algorithm T). | (observed) |
| [`err4f7.textxt:9`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-153/errata/#err4f7-textxt-9) | [v4f7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-153/works/v4f7/) | p. viii, line $-4$ | algorithm | Removes the assignment to ROOT from a step of Algorithm T, leaving only the moves to w and the PARENT sentinel. | (observed) |
| [`err4f7.textxt:10`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-153/errata/#err4f7-textxt-10) | [v4f7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-153/works/v4f7/) | p. ix, lines 3 and 4 | algorithm | Replaces the comparison with ROOT by a comparison with w in the step of Algorithm T that tests for the last component, completing the removal of ROOT. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [concepts-graph-traversal-matching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-153/research/inventory/concepts-graph-traversal-matching/) | `research/inventory/concepts-graph-traversal-matching/` | 2 observation, 1 oracle, 1 operation, 1 obstruction, 1 conjecture | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-153/classifications/wikidata/) | [`Q1972285`](https://www.wikidata.org/wiki/Q1972285) | exact match | (observed) | Wikidata Q1972285 rev 2569474036 (Special:EntityData, 2026-12-04; [`research/inventory/concepts-graph-traversal-matching/data/wikidata-entities.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-graph-traversal-matching/data/wikidata-entities.json)): label 'Tarjan's strongly connected components algorithm', description 'graph theory algorithm' |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-153/classifications/wikipedia/) | [`en:Tarjan's_strongly_connected_components_algorithm`](https://en.wikipedia.org/wiki/Tarjan's_strongly_connected_components_algorithm) | exact match | (observed) | enwiki sitelink of Wikidata Q1972285 (rev 2569474036), title resolved by the Wikipedia API on 2026-12-04 |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-153/classifications/acm-ccs-2012/) | `10002950.10003624.10003633.10010917` | broader external class | (observed) | concept 'Mathematics of computing → Discrete mathematics → Graph theory → Graph algorithms' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…) under the identifier 10002950.10003624.10003633.10010917; the earlier code 10010917 came from Wikidata P2179 (Wikidata Q1972285 rev 2569474036 property P2179 (ACM CCS id); not checked in the CCS 2012 SKOS file, which was not reachable (dl.acm.org refused, 2026-12-04); match strength our judgement) and is not an identifier in the file; basis read on pf12a ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-153/sources/#src-fasc12a-ps-gz), sha256 95e0d43e…) p.10; code corrected by second reading 2026-12-08, [`research/crosswalk/pf12a-pf14a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf12a-pf14a-facets-second-reader); match strength is a classification judgement, one reader since the correction; further reading 2026-12-08, [`research/crosswalk/prefascicle-corrections-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-corrections-second-reader:) concept 'Mathematics of computing > Discrete mathematics > Graph theory > Graph algorithms' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, fetched 2026-12-08, digest checked); read on pf12a ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-153/sources/#src-fasc12a-ps-gz), sha256 95e0d43e…, digest checked) p.10: Algorithm T determines the strong components of a digraph: a graph algorithm; match agreed by this further reader, so the placement now has two readers; match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-153/classifications/msc2020/) | [`05C85`](https://zbmath.org/classification/?q=cc%3A05C85) Graph algorithms (graph-theoretic aspects) | broader external class | (observed) | code and label 'Graph algorithms (graph-theoretic aspects)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf12a ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-153/sources/#src-fasc12a-ps-gz), sha256 95e0d43e…) p.10: an algorithm determining the strong components of a digraph; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf12a-pf14a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf12a-pf14a-facets-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-153/classifications/msc2020/) | [`68R10`](https://zbmath.org/classification/?q=cc%3A68R10) Graph theory (including graph drawing) in computer science | broader external class | (observed) | code and label 'Graph theory (including graph drawing) in computer science' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf12a ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-153/sources/#src-fasc12a-ps-gz), sha256 95e0d43e…) p.10, p.11: a linear-time graph algorithm with stated memory-access count, the computer-science side of graph theory; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf12a-pf14a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf12a-pf14a-facets-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-153/classifications/msc2020/) | [`05C40`](https://zbmath.org/classification/?q=cc%3A05C40) Connectivity | related | (observed) | code and label 'Connectivity' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf12a ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-153/sources/#src-fasc12a-ps-gz), sha256 95e0d43e…) p.6, p.10: its output is the strong components, a connectivity notion; the algorithm itself is not connectivity theory, so related; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf12a-pf14a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf12a-pf14a-facets-second-reader)) |
