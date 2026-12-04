# Commafree codes

> A set of n-letter codewords such that in any concatenation of codewords no codeword occurs out of phase: equivalently, for codewords x1x2x3x4 and x5x6x7x8 none of the overlapping windows x2..x5, x3..x6, x4..x7 is a codeword. Section 7.2.2 uses the four-letter case as its main vehicle for lookahead, 

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/commafree-code/

Concept `commafree-code`, type mathematical-object.

# Commafree codes

A set of n-letter codewords such that in any concatenation of codewords no codeword occurs out of phase: equivalently, for codewords x1x2x3x4 and x5x6x7x8 none of the overlapping windows x2..x5, x3..x6, x4..x7 is a codeword. Section 7.2.2 uses the four-letter case as its main vehicle for lookahead, dynamic ordering, sequential lists and reversible memory.

- **Record**: `commafree-code` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/commafree-code.toml))
- **Type**: mathematical-object
- **Aliases**: comma-free code, self-synchronizing block code

## Where it is treated

| How | Section |
|---|---|
| defined | pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/works/pf5b/7.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → exemplifies | [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/backtracking/) | (observed) | pf5b:7.2.2 pp.9-18 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5b-ps-gz)) |
| → reduces-to | [Satisfiability (SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/satisfiability-problem/) | (observed) | pf5b:7.2.2 exercise 46, answer p.43: the one-word-per-class question is encoded in CNF and given to Algorithm 7.2.2.2C ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5b-ps-gz)) |
| ← solved by | [Algorithm 7.2.2C (Four-letter commafree codes)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/algorithm-7-2-2c/) | (observed) | pf5b:7.2.2 p.17 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5b-ps-gz)) |
| ← approached by | [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/backtracking/) | (observed) | pf5b:7.2.2 pp.9-18 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5b-ps-gz)) |
| ← approached by | [Dynamic ordering of choices (minimum remaining values)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/dynamic-variable-ordering/) | (observed) | pf5b:7.2.2 pp.10-11 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/msc2020/) | [`94A45`](https://zbmath.org/classification/?q=cc%3A94A45) | broader external class | (observed) | MSC2020 'Prefix, length-variable, comma-free codes'; code and label verified in [`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv) (msc2020); match strength is our judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/msc2020/) | [`94B50`](https://zbmath.org/classification/?q=cc%3A94B50) | related | (observed) | MSC2020 'Synchronization error-correcting codes'; code and label verified in authorities.tsv (msc2020); match strength is our judgement (Knuth's alias 'self-synchronizing block code') |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/wikidata/) | [`Q16769588`](https://www.wikidata.org/wiki/Q16769588) | exact match | (provisional) | Wikidata search API 2026-12-04: 'comma-free code', 'block code in which no concatenation of two codewords...' ([`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv)); entity not pinned |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/wikipedia/) | [`en:Comma-free_code`](https://en.wikipedia.org/wiki/Comma-free_code) | exact match | (provisional) | title judgement; verify the article exists and matches |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
