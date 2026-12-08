# Algorithm 7.4.1.2W (Weak components)

> Extends Algorithm 7.4.1.2T (its steps W1-W8 replace step T8) so that the weak components are found in the same pass, still in O(m+n). Because T discovers strong components from right to left in topological order, each newly found component acts like a new vertex inserted at the left of the current d

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/algorithm-7-4-1-2w/

Concept `algorithm-7-4-1-2w`, type algorithm.

# Algorithm 7.4.1.2W (Weak components)

Extends Algorithm 7.4.1.2T (its steps W1-W8 replace step T8) so that the weak components are found in the same pass, still in O(m+n). Because T discovers strong components from right to left in topological order, each newly found component acts like a new vertex inserted at the left of the current dag of weak components, and the case analysis of where it lands needs only the sources of each weak component. Extra vertex fields: WLINK (leader of the next weak component), SRC (next source), one-bit HIT and WHIT (keep the time linear), SRANK (serial number of a strong component in topological order). At the end all vertices are linked so that every strong and every weak component is consecutive, led by its leader. After Tarjan, Information Processing Letters 3 (1974). The preface points to the CWEB program tarjan-strong-and-weak.w.

- **Record**: `algorithm-7-4-1-2w` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-4-1-2w.toml))
- **Type**: algorithm

## Where it is treated

| How | Section |
|---|---|
| defined | `pf12a:7.4.1.2:alg-W` (no unit record yet) |
| defines (unit record) | pf12a [§7.4.1.2 Depth-first search](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf12a/7.4.1.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → variant-of | [Algorithm 7.4.1.2T (Strong components)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/algorithm-7-4-1-2t/) | (observed) | pf12a:7.4.1.2 p.14 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc12a-ps-gz)): extends Algorithm T; steps W1-W8 take the place of T8 |
| → solves | [Weak component (Knuth's sense)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/weak-component/) | (observed) | pf12a:7.4.1.2 p.14 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc12a-ps-gz)) |
| → solves | [Strong component](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/strong-component/) | (observed) | pf12a:7.4.1.2 p.14 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc12a-ps-gz)): identifies the weak components while still finding the strong ones |
| → attributed-to | `person:robert-e-tarjan` (no concept record yet) | (observed) | pf12a:7.4.1.2 p.13 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc12a-ps-gz)): Tarjan, IPL 3 (1974), 13-15 |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/classifications/msc2020/) | [`05C85`](https://zbmath.org/classification/?q=cc%3A05C85) Graph algorithms (graph-theoretic aspects) | broader external class | (observed) | code and label 'Graph algorithms (graph-theoretic aspects)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf12a ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc12a-ps-gz), sha256 95e0d43e…) p.14: an extension of Algorithm T that finds the weak components in O(m+n); match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf12a-pf14a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf12a-pf14a-facets-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/classifications/msc2020/) | [`05C40`](https://zbmath.org/classification/?q=cc%3A05C40) Connectivity | related | (observed) | code and label 'Connectivity' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf12a ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc12a-ps-gz), sha256 95e0d43e…) p.11, p.14: its output, weak components, is a connectivity notion; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf12a-pf14a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf12a-pf14a-facets-second-reader)) |
