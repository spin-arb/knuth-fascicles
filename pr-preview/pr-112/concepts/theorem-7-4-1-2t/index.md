# Theorem 7.4.1.2T (LOW = PRE identifies a sink-component leader)

> When vertex v becomes inactive during a depth-first search for strong components, v is the leader of the current sink component exactly when LOW(v) = PRE(v). Here, while v is seen and unsettled, LOW(v) is the least preorder rank of an unsettled vertex reached from v by a 'downpath', an oriented path

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/concepts/theorem-7-4-1-2t/

Concept `theorem-7-4-1-2t`, type theorem.

# Theorem 7.4.1.2T (LOW = PRE identifies a sink-component leader)

When vertex v becomes inactive during a depth-first search for strong components, v is the leader of the current sink component exactly when LOW(v) = PRE(v). Here, while v is seen and unsettled, LOW(v) is the least preorder rank of an unsettled vertex reached from v by a 'downpath', an oriented path whose arcs matured in reverse order along it (a tree arc matures when its head becomes inactive, a nontree arc when first seen); at most one LOW changes per step. Knuth calls it Tarjan's 'secret sauce'; proof in exercise 60. Tarjan's original 1972 LOW was defined differently; this version follows Eve and Kurki-Suonio (1977).

- **Record**: `theorem-7-4-1-2t` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/theorem-7-4-1-2t.toml))
- **Type**: theorem

## Where it is treated

| How | Section |
|---|---|
| defined | `pf12a:7.4.1.2:thm-T` (no unit record yet) |
| defines (unit record) | pf12a [§7.4.1.2 Depth-first search](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/works/pf12a/7.4.1.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → analyses | [Algorithm 7.4.1.2T (Strong components)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/concepts/algorithm-7-4-1-2t/) | (observed) | pf12a:7.4.1.2 p.10 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/sources/#src-fasc12a-ps-gz)): step T7 refers to Theorem T |
| → requires | [Lemma 7.4.1.2S (structure of the unsettled vertices)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/concepts/lemma-7-4-1-2s/) | (provisional) | pf12a:7.4.1.2 p.9 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/sources/#src-fasc12a-ps-gz)): LOW is introduced as the ingredient missing from Lemma S's structure; the dependency is our reading |
| → attributed-to | `person:robert-e-tarjan` (no concept record yet) | (observed) | pf12a:7.4.1.2 p.9 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/sources/#src-fasc12a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/classifications/msc2020/) | [`05C40`](https://zbmath.org/classification/?q=cc%3A05C40) Connectivity | broader external class | (provisional) | [`inventory/vocabularies/msc2020/codes.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/vocabularies/msc2020/codes.tsv) (from MSC_2020.csv, sha256 f7c88935...d3c78c, retrieved 2026-12-04): code and label verified there; the match strength is our judgement; 05C40 Connectivity |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/classifications/msc2020/) | [`05C85`](https://zbmath.org/classification/?q=cc%3A05C85) Graph algorithms (graph-theoretic aspects) | broader external class | (provisional) | [`inventory/vocabularies/msc2020/codes.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/vocabularies/msc2020/codes.tsv) (from MSC_2020.csv, sha256 f7c88935...d3c78c, retrieved 2026-12-04): code and label verified there; the match strength is our judgement; 05C85 Graph algorithms (graph-theoretic aspects) |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
