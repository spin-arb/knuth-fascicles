# Theorem 7.4.1.2D (classifying nontree arcs by PRE and POST)

> After a depth-first search, a nontree arc v->u is a back arc exactly when PRE(v) > PRE(u) and POST(v) < POST(u), a forward arc exactly when PRE(v) < PRE(u) and POST(v) > POST(u), and a cross arc exactly when both ranks of v exceed those of u; the fourth combination cannot occur. The proof follows a 

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-105/concepts/theorem-7-4-1-2d/

Concept `theorem-7-4-1-2d`, type theorem.

# Theorem 7.4.1.2D (classifying nontree arcs by PRE and POST)

After a depth-first search, a nontree arc v->u is a back arc exactly when PRE(v) > PRE(u) and POST(v) < POST(u), a forward arc exactly when PRE(v) < PRE(u) and POST(v) > POST(u), and a cross arc exactly when both ranks of v exceed those of u; the fourth combination cannot occur. The proof follows a vertex from unseen to active to explored and uses the characterization of ancestry by preorder and postorder (exercise 2.3.2-20), completed in exercise 18.

- **Record**: `theorem-7-4-1-2d` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/theorem-7-4-1-2d.toml))
- **Type**: theorem

## Where it is treated

| How | Section |
|---|---|
| defined | `pf12a:7.4.1.2:thm-D` (no unit record yet) |
| defines (unit record) | pf12a [§7.4.1.2 Depth-first search](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-105/works/pf12a/7.4.1.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → analyses | [Algorithm 7.4.1.2D (Depth-first search)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-105/concepts/algorithm-7-4-1-2d/) | (observed) | pf12a:7.4.1.2 p.6 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-105/sources/#src-fasc12a-ps-gz)) |
| → requires | [Depth-first search](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-105/concepts/depth-first-search/) | (observed) | pf12a:7.4.1.2 p.6 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-105/sources/#src-fasc12a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-105/classifications/msc2020/) | [`05C85`](https://zbmath.org/classification/?q=cc%3A05C85) Graph algorithms (graph-theoretic aspects) | broader external class | (provisional) | [`inventory/vocabularies/msc2020/codes.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/vocabularies/msc2020/codes.tsv) (from MSC_2020.csv, sha256 f7c88935...d3c78c, retrieved 2026-12-04): code and label verified there; the match strength is our judgement; 05C85 Graph algorithms (graph-theoretic aspects) |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
