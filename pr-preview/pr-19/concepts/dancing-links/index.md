# Dancing links

> Reversible deletion from doubly linked lists, letting a backtrack search undo its choices cheaply; the mechanism of Algorithm 7.2.2.1X.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-19/concepts/dancing-links/

Concept `dancing-links`, type technique.

# Dancing links

Reversible deletion from doubly linked lists, letting a backtrack search undo its choices cheaply; the mechanism of Algorithm 7.2.2.1X.

- **Record**: `dancing-links` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/dancing-links.toml))
- **Type**: technique
- **Aliases**: DLX

## Where it is treated

| How | Section |
|---|---|
| defined | `v4b:7.2.2.1` (no unit record yet); same section number recorded in [pf5c §7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-19/works/pf5c/7.2.2.1/) |
| defined | `v4f5:7.2.2.1` (no unit record yet); same section number recorded in [pf5c §7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-19/works/pf5c/7.2.2.1/) |
| occurs | pf9b [§7.2.2.8 A potpourri of puzzles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-19/works/pf9b/7.2.2.8/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Exact cover problem (XC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-19/concepts/exact-cover-problem/) | (observed) | programs.html entry DLX1 ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-19/sources/#src-programs-html)) |
| → applied-to | [Discrete dissections](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-19/concepts/discrete-dissection/) | (provisional) | pf9b p.20 margin index hints: dancing links |
| ← implemented by | [Algorithm 7.2.2.1C$ (min-cost covers)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-19/concepts/algorithm-7-2-2-1c-dollar/) | (observed) | programs.html entry DLX5 ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-19/sources/#src-programs-html)) |
| ← implemented by | [Algorithm 7.2.2.1C (color-controlled covers)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-19/concepts/algorithm-7-2-2-1c/) | (observed) | programs.html entry DLX2 ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-19/sources/#src-programs-html)) |
| ← implemented by | [Algorithm 7.2.2.1M (general column sums)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-19/concepts/algorithm-7-2-2-1m/) | (observed) | programs.html entry DLX3 ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-19/sources/#src-programs-html)) |
| ← implemented by | [Algorithm 7.2.2.1X (exact cover via dancing links)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-19/concepts/algorithm-7-2-2-1x/) | (observed) | programs.html entry DLX1 ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-19/sources/#src-programs-html)) |
| ← implemented by | [Algorithm 7.2.2.1Z (dancing with ZDDs)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-19/concepts/algorithm-7-2-2-1z/) | (observed) | programs.html entry DLX6 ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-19/sources/#src-programs-html)) |
| ← implemented by | [Algorithm 7.2.2L (Langford pairs)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-19/concepts/algorithm-7-2-2l/) | (observed) | pf5b:7.2.2 p.7: the undo pj <- k is 'the germ of an idea called dancing links' ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-19/sources/#src-fasc5b-ps-gz)) |
| ← has variant | [Dancing cells](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-19/concepts/dancing-cells/) | (provisional) | programs.html entry SSXCC0 ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-19/sources/#src-programs-html)) ('instead of dancing links'); relation type is our judgement |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-19/classifications/msc2020/) | [`68P05`](https://zbmath.org/classification/?q=cc%3A68P05) | related | (provisional) | classification judgement; verify against a pinned MSC2020 file |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-19/classifications/wikipedia/) | [`en:Dancing_Links`](https://en.wikipedia.org/wiki/Dancing_Links) | exact match | (provisional) | title judgement; verify the article exists and matches |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
