# Lemma 7M (majorized degree sequences stay graphical)

> If a degree sequence is graphical, so is every partition of the same sum that it majorizes; proved by reducing to a single unit transfer between two entries and swapping one edge.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/concepts/lemma-7m/

Concept `lemma-7m`, type theorem.

# Lemma 7M (majorized degree sequences stay graphical)

If a degree sequence is graphical, so is every partition of the same sum that it majorizes; proved by reducing to a single unit transfer between two entries and swapping one edge.

- **Record**: `lemma-7m` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/lemma-7m.toml))
- **Type**: theorem
- **Aliases**: Lemma M (Section 7)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/works/pf0a/7/), p. 30 (draft pagination); observed): If d1...dn is graphical and majorizes d'1...d'n, then d'1...d'n is graphical.
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/sources/#src-fasc0a-ps-gz) p.30
- **proof** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/works/pf0a/7/), p. 30 (draft pagination); observed): It suffices to move one unit from entry i to entry j \> i (55); then d_i \> d_j, so some vertex v is adjacent to i but not to j; replacing edge v -- i by v -- j gives the new sequence.
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/sources/#src-fasc0a-ps-gz) p.30

## Where it is treated

| How | Section |
|---|---|
| defined | `pf0a:7:lemma-M` (no unit record yet) |
| occurs | `pf0a:7:cor-H` (no unit record yet) |
| defines (unit record) | pf0a [§7 Introduction to combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/works/pf0a/7/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Majorization of partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/concepts/majorization/) | (observed) | pf0a:7 p.30 ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/sources/#src-fasc0a-ps-gz)) |
| → applied-to | [Graphical degree sequence](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/concepts/graphical-degree-sequence/) | (observed) | pf0a:7 p.30 ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/sources/#src-fasc0a-ps-gz)) |
| ← required by | [Corollary 7H (Algorithm H succeeds on every graphical sequence)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/concepts/corollary-7h/) | (observed) | pf0a:7 pp.30-31 ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/sources/#src-fasc0a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/classifications/msc2020/) | [`05C07`](https://zbmath.org/classification/?q=cc%3A05C07) | broader external class | (provisional) | MSC2020 'Vertex degrees'; MSC2020 file (sha256 f7c88935...; [`inventory/vocabularies/msc2020/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/vocabularies/msc2020/README.md)) checked 2026-12-08; placement is our judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
