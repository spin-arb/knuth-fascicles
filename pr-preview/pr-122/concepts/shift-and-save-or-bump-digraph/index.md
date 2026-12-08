# SB(m, n), shift and save or bump

> Digraph on m-ary n-strings with a rotation arc and a rotate-and-increment arc from each vertex; Hamiltonicity studied in exercises.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/concepts/shift-and-save-or-bump-digraph/

Concept `shift-and-save-or-bump-digraph`, type mathematical-object.

# SB(m, n), shift and save or bump

Digraph on m-ary n-strings with a rotation arc and a rotate-and-increment arc from each vertex; Hamiltonicity studied in exercises.

- **Record**: `shift-and-save-or-bump-digraph` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/shift-and-save-or-bump-digraph.toml))
- **Type**: mathematical-object

## Where it is treated

| How | Section |
|---|---|
| defined | `pf8a:7.2.2.4:ex-223` (no unit record yet) |
| occurs | `pf8a:7.2.2.4:ex-224` (no unit record yet) |
| occurs | `pf8a:7.2.2.4:ex-225` (no unit record yet) |
| defines (unit record) | pf8a [§7.2.2.4 Hamiltonian paths and cycles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/works/pf8a/7.2.2.4/) |
| uses (unit record) | pf8a [§7.2.2.4 Hamiltonian paths and cycles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/works/pf8a/7.2.2.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → exemplifies | [Hamiltonian path and cycle problems](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/concepts/hamiltonian-cycle-problem/) | (observed) | pf8a:7.2.2.4:ex-223 to ex-225 p.63, answers p.109 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/sources/#src-fasc8a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [facetless-first-placements: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/research/crosswalk/facetless-first-placements/) | `research/crosswalk/facetless-first-placements/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/classifications/msc2020/) | [`05C20`](https://zbmath.org/classification/?q=cc%3A05C20) Directed graphs (digraphs), tournaments | broader external class | (observed) | code and label 'Directed graphs (digraphs), tournaments' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf8a p.63: exercise 223 defines a digraph; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-07, [`research/crosswalk/pf8a-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf8a-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/classifications/msc2020/) | [`05C45`](https://zbmath.org/classification/?q=cc%3A05C45) Eulerian and Hamiltonian graphs | related | (observed) | code and label 'Eulerian and Hamiltonian graphs' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf8a p.63: exercises 223-225 study its Hamiltonian cycles; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-07, [`research/crosswalk/pf8a-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf8a-second-reader)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/classifications/wikidata/) | [`Q1953457`](https://www.wikidata.org/wiki/Q1953457) | related | (observed) | item Q1953457 labelled De Bruijn sequence (enwiki 'De Bruijn sequence'; [`research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2-2026-12-07.json)) in the saved Wikidata Query Service answer; basis read on pf8a p.109: answer 223(b): every Hamiltonian cycle corresponds to an m-ary de Bruijn cycle; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-07, [`research/crosswalk/pf8a-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf8a-second-reader)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/classifications/wikipedia/) | `en:De Bruijn sequence` | related | (observed) | article title is the enwiki sitelink of Q1953457 ([`research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2-2026-12-07.json)); basis read on pf8a p.109: enwiki sitelink of Q1953457; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-07, [`research/crosswalk/pf8a-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf8a-second-reader)) |
