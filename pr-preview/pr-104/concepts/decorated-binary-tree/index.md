# Decorated binary trees (Remy's construction)

> An extended binary tree whose n+1 external nodes carry the labels 0..n; there are (2n)!/n! of them, each obtained in exactly one way by Remy's insertion step, which is why Algorithm R yields uniform random binary trees.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-104/concepts/decorated-binary-tree/

Concept `decorated-binary-tree`, type mathematical-object.

# Decorated binary trees (Remy's construction)

An extended binary tree whose n+1 external nodes carry the labels 0..n; there are (2n)!/n! of them, each obtained in exactly one way by Remy's insertion step, which is why Algorithm R yields uniform random binary trees.

- **Record**: `decorated-binary-tree` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/decorated-binary-tree.toml))
- **Type**: mathematical-object
- **Aliases**: leaf-labelled extended binary tree

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### How it works

- **construction** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-104/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-104/works/pf4a/7.2.1.6/), p. 16 (draft pagination); observed): Remy's step: pick any of the 2n-1 nodes x of a decorated tree of order n-1 and replace it by a new internal node whose children are x and a new leaf labelled n, in either order; 4n-2 choices.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-104/sources/#src-fasc4a-ps-gz) p.16; eq. (33)

### Results

- **formula** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-104/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-104/works/pf4a/7.2.1.6/), p. 16 (draft pagination); observed): D_n = (n+1)! C_n = (2n)!/n! = (4n-2) D_{n-1}.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-104/sources/#src-fasc4a-ps-gz) p.16; eq. (32); R: n <= 4
- **proof** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-104/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-104/works/pf4a/7.2.1.6/), p. 16 (draft pagination); observed): Each decorated tree of order n has a unique predecessor (strike out leaf n and splice), so the process is a bijection from choice sequences to decorated trees and is uniform; forgetting labels gives uniform plain binary trees.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-104/sources/#src-fasc4a-ps-gz) p.16; eq. (34)

### History

- **history** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-104/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-104/works/pf4a/7.2.1.6/), p. 16 (draft pagination); observed): J. L. Remy, RAIRO Informatique Theorique 19 (1985), building on Olinde Rodrigues, J. de Math. 3 (1838).
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-104/sources/#src-fasc4a-ps-gz) p.16

## Where it is treated

| How | Section |
|---|---|
| defined | pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-104/works/pf4a/7.2.1.6/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → counts | [Catalan numbers C_n](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-104/concepts/catalan-number/) | (observed) | pf4a p.16 eq. (32) ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-104/sources/#src-fasc4a-ps-gz)) |
| ← implemented by | [Algorithm 7.2.1.6R (Growing a random binary tree)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-104/concepts/algorithm-7-2-1-6r/) | (observed) | pf4a p.16-17 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-104/sources/#src-fasc4a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all4a-pre.ps.gz:203`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-104/errata/#all4a-pre-ps-gz-203) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-104/works/v4a/) | p. 456, lines -3 and -2 | wording | Lines -3 and -2 of page 456 spell out the numbering of the root and the left and right children of branch nodes. | (observed) |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-104/classifications/msc2020/) | [`05C05`](https://zbmath.org/classification/?q=cc%3A05C05) Trees | broader external class | (provisional) | code and label 'Trees' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-104/classifications/msc2020/) | [`68W20`](https://zbmath.org/classification/?q=cc%3A68W20) Randomized algorithms | related | (provisional) | code and label 'Randomized algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-104/classifications/acm-ccs-2012/) | `10003752.10010061.10010064` | related | (provisional) | concept 'Theory of computation → Randomness, geometry and discrete structures → Generating random combinatorial structures' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-104/classifications/oeis/) | [`A001813`](https://oeis.org/A001813) | exact match | (provisional) | entry name 'Quadruple factorial numbers: a(n) = (2n)!/n!.' read at oeis.org (JSON, 2026-12-04); match strength is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
