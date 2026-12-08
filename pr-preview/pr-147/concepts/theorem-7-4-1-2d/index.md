# Theorem 7.4.1.2D (classifying nontree arcs by PRE and POST)

> After a depth-first search, a nontree arc v->u is a back arc exactly when PRE(v) > PRE(u) and POST(v) < POST(u), a forward arc exactly when PRE(v) < PRE(u) and POST(v) > POST(u), and a cross arc exactly when both ranks of v exceed those of u; the fourth combination cannot occur. The proof follows a 

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/concepts/theorem-7-4-1-2d/

Concept `theorem-7-4-1-2d`, type theorem.

# Theorem 7.4.1.2D (classifying nontree arcs by PRE and POST)

After a depth-first search, a nontree arc v->u is a back arc exactly when PRE(v) > PRE(u) and POST(v) < POST(u), a forward arc exactly when PRE(v) < PRE(u) and POST(v) > POST(u), and a cross arc exactly when both ranks of v exceed those of u; the fourth combination cannot occur. The proof follows a vertex from unseen to active to explored and uses the characterization of ancestry by preorder and postorder (exercise 2.3.2-20), completed in exercise 18.

- **Record**: `theorem-7-4-1-2d` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/theorem-7-4-1-2d.toml))
- **Type**: theorem

## Where it is treated

| How | Section |
|---|---|
| defined | `pf12a:7.4.1.2:thm-D` (no unit record yet) |
| defines (unit record) | pf12a [§7.4.1.2 Depth-first search](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/works/pf12a/7.4.1.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → analyses | [Algorithm 7.4.1.2D (Depth-first search)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/concepts/algorithm-7-4-1-2d/) | (observed) | pf12a:7.4.1.2 p.6 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/sources/#src-fasc12a-ps-gz)) |
| → requires | [Depth-first search](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/concepts/depth-first-search/) | (observed) | pf12a:7.4.1.2 p.6 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/sources/#src-fasc12a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/classifications/msc2020/) | [`05C85`](https://zbmath.org/classification/?q=cc%3A05C85) Graph algorithms (graph-theoretic aspects) | broader external class | (observed) | code and label 'Graph algorithms (graph-theoretic aspects)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf12a ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/sources/#src-fasc12a-ps-gz), sha256 95e0d43e…) p.6: classifies nontree arcs of a depth-first search by PRE and POST; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf12a-pf14a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf12a-pf14a-facets-second-reader)) |
