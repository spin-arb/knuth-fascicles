# Nim (game)

> The take-away game on several piles, won by the player to move exactly when the nim sum of the pile sizes is nonzero.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-47/concepts/nim/

Concept `nim`, type puzzle.

# Nim (game)

The take-away game on several piles, won by the player to move exactly when the nim sum of the pile sizes is nonzero.

- **Record**: `nim` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/nim.toml))
- **Type**: puzzle
- **Aliases**: game of Nim

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-47/works/pf1a/) [§7.1.3, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-47/works/pf1a/7.1.3/exercises/), p. 52 (draft pagination); observed): k piles of sticks; a move removes any positive number of sticks from one pile; a player with no move loses (pf1a exercise 9, p.52). The player to move can force a win iff a1 ^ ... ^ ak != 0 (answer 9, p.71, citing Bouton 1901-02): by the Sprague-Grundy rule of exercise 8 the piles are equivalent to a single pile of size a1 ^ ... ^ ak. The game gives the nim sum its name (p.2).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-47/sources/#src-fasc1a-ps-gz) p.52, p.71, p.2

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-47/works/pf1a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Nim sum (bitwise exclusive or)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-47/concepts/nim-sum/) | (observed) | pf1a exercise 9 p.52 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-47/sources/#src-fasc1a-ps-gz)) |
| → requires | [Minimal excludant mex](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-47/concepts/minimal-excludant/) | (observed) | pf1a answer 9 p.71 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-47/sources/#src-fasc1a-ps-gz)) |
| ← approached by | [Minimal excludant mex](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-47/concepts/minimal-excludant/) | (observed) | pf1a answer 9 p.71 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-47/sources/#src-fasc1a-ps-gz)) |
| ← approached by | [Nim sum (bitwise exclusive or)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-47/concepts/nim-sum/) | (observed) | pf1a exercise 9 p.52; answer 9 p.71 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-47/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-47/classifications/msc2020/) | [`91A46`](https://zbmath.org/classification/?q=cc%3A91A46) | broader external class | (provisional) | code and label 'Combinatorial games' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-47/classifications/acm-ccs-2012/) | `10003752.10010070.10010099.10010100` | related | (provisional) | concept 'Theory of computation → Theory and algorithms for application domains → Algorithmic game theory and mechanism design → Algorithmic game theory' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-47/classifications/wikidata/) | [`Q724409`](https://www.wikidata.org/wiki/Q724409) | exact match | (provisional) | Wikidata Query Service 2026-12-04: the English Wikipedia article 'Nim' is about Q724409 ('Nim') ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-47/classifications/wikipedia/) | [`en:Nim`](https://en.wikipedia.org/wiki/Nim) | exact match | (provisional) | article title confirmed to exist by the same query ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-47/classifications/wikidata/) | [`Q1687147`](https://www.wikidata.org/wiki/Q1687147) | related | (provisional) | Wikidata Query Service 2026-12-04: the English Wikipedia article 'Sprague–Grundy theorem' is about Q1687147 ('Sprague–Grundy theorem') ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-47/classifications/wikipedia/) | [`en:Sprague–Grundy_theorem`](https://en.wikipedia.org/wiki/Sprague–Grundy_theorem) | related | (provisional) | article title confirmed to exist by the same query ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
