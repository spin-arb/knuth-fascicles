# Zero-suppressed decision diagram (ZDD)

> BDD variant suited to families of sparse sets; Section 7.1.4.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/concepts/zero-suppressed-decision-diagram/

Concept `zero-suppressed-decision-diagram`, type data-structure.

# Zero-suppressed decision diagram (ZDD)

BDD variant suited to families of sparse sets; Section 7.1.4.

- **Record**: `zero-suppressed-decision-diagram` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/zero-suppressed-decision-diagram.toml))
- **Type**: data-structure

## Where it is treated

| How | Section |
|---|---|
| defined | `v4a:7.1.4` (no unit record yet) |
| defined | `v4f1:7.1.4` (no unit record yet) |
| uses (unit record) | pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/works/pf5b/7.2.2/) |
| uses (unit record) | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/works/pf5c/7.2.2.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → variant-of | [Binary decision diagram (BDD)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/concepts/binary-decision-diagram/) | (observed) | programs.html entry BDD15 ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/sources/#src-programs-html)) (ZDD package for Section 7.1.4) |
| ← implemented by | [Algorithm 7.2.2.1Z (dancing with ZDDs)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/concepts/algorithm-7-2-2-1z/) | (observed) | pf5c:7.2.2.1 pp.55-56 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/sources/#src-fasc5c-ps-gz)) |
| ← implemented by | [SIMPATH (ZDDs of simple paths)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/concepts/simpath/) | (observed) | programs.html entry SIMPATH ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/sources/#src-programs-html)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/classifications/wikipedia/) | [`en:Zero-suppressed_decision_diagram`](https://en.wikipedia.org/wiki/Zero-suppressed_decision_diagram) | exact match | (provisional) | title judgement; verify the article exists and matches |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
