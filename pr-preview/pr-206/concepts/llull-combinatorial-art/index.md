# Llull's combinatorial art (ars combinatoria)

> Ramon Llull's method (c. 1274 onward) of identifying basic principles, coding them by letters and contemplating all their pairwise and triple combinations, drawn as complete graphs, stair-step charts and movable concentric wheels; extended by Kircher (1669) to complete bipartite graphs and echoed in

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/llull-combinatorial-art/

Concept `llull-combinatorial-art`, type historical-note.

# Llull's combinatorial art (ars combinatoria)

Ramon Llull's method (c. 1274 onward) of identifying basic principles, coding them by letters and contemplating all their pairwise and triple combinations, drawn as complete graphs, stair-step charts and movable concentric wheels; extended by Kircher (1669) to complete bipartite graphs and echoed in Schillinger's musical system.

- **Record**: `llull-combinatorial-art` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/llull-combinatorial-art.toml))
- **Type**: historical-note
- **Aliases**: Ars Magna, Llullian circles, Lullian art, ars combinatoria

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### How it works

- **construction** ([pf4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf4b/) [§7.2.1.7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf4b/7.2.1.7/), p. 9 (draft pagination); observed): Fig. 44 (1280) draws the sixteen letter-coded attributes as the complete graph K16 and the virtues and vices as two independent K7s; Fig. 45 (c. 1325) reduces to nine (B..K) with the C(9,2) = 36 pairs in a stair-step chart, triangles as three-valued logics, and a vertical table that exercise 11 deciphers as the C(6,3) = 20 combinations of (b,c,d,B,C,D) in lexicographic order, with two typographic errors.
  Evidence: [fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc4b-ps-gz) p.9 (Figs. 44-45; answer 11 pp.29-30); recomputed in [`research/inventory/pf4b-history-concepts/data/recompute.txt:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4b-history-concepts/data/recompute.txt:) 36 and 20

### Examples

- **example** ([pf4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf4b/) [§7.2.1.7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf4b/7.2.1.7/), p. 12 (draft pagination); observed): Schillinger's System of Musical Composition (1946), the most extensive modern Llull-like work, lists the 24 permutations of {a,b,c,d} in plain-changes order and gives (13), a universal cycle of 2-combinations of {0,...,6}: an Eulerian trail in K7 using each of the 21 pairs once.
  Evidence: [fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc4b-ps-gz) p.12 (display (13)); recomputed in [`research/inventory/pf4b-history-concepts/data/recompute.txt:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4b-history-concepts/data/recompute.txt:) the 21 cyclically adjacent pairs of (13) are all distinct and exhaust the 2-subsets of 7

### History

- **history** ([pf4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf4b/) [§7.2.1.7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf4b/7.2.1.7/), p. 8 (draft pagination); observed): Ars Compendiosa Inveniendi Veritatem (c. 1274): sixteen attributes of God give C(16,2) = 120 short essays; seven virtues and seven vices give C(14,2) = 91 subchapters; other chapters split into 28, 105, 6 and 120. Wibold's 56 virtues would have needed C(56,2) = 1540.
  Evidence: [fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc4b-ps-gz) p.8 (pp.8-9); recomputed in [`research/inventory/pf4b-history-concepts/data/recompute.txt:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4b-history-concepts/data/recompute.txt:) 120, 91, 28, 105, 6, 1540
- **history** ([pf4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf4b/) [§7.2.1.7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf4b/7.2.1.7/), p. 11 (draft pagination); observed): Movable concentric wheels let several letter sets be combined at once; Kircher's Ars Magna Sciendi (1669) added five wheels and drew complete bipartite graphs K(m,n) (Fig. 46, K(9,9)).
  Evidence: [fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc4b-ps-gz) p.11 (Fig. 46)

## Where it is treated

| How | Section |
|---|---|
| defined | pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf4b/7.2.1.7/) |
| defined | v4f4 [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f4/7.2.1.7/) |
| defined | v4a [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4a/7.2.1.7/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → attributed-to | `person:ramon-llull` (no concept record yet) | (observed) | pf4b:7.2.1.7 p.8: c. 1232-1316 ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc4b-ps-gz)) |
| → exemplifies | [Combination ((s,t)-combination)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/combination/) | (observed) | pf4b:7.2.1.7 p.8: systematic contemplation of all pairs and triples ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc4b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf4b-history-concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/research/inventory/pf4b-history-concepts/) | `research/inventory/pf4b-history-concepts/` | – | 3 |
| [printed-v4f4-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/research/inventory/printed-v4f4-concept-locators/) | `research/inventory/printed-v4f4-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/msc2020/) | [`01A35`](https://zbmath.org/classification/?q=cc%3A01A35) History of mathematics in Late Antiquity and medieval Europe | broader external class | (provisional) | code and label 'History of mathematics in Late Antiquity and medieval Europe' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf4b ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc4b-ps-gz), sha256 95204027…) pp.8-11: Llull's 13th-14th century works; match strength is a classification judgement, not yet second-read |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/msc2020/) | [`05-03`](https://zbmath.org/classification/?q=cc%3A05-03) History of combinatorics | broader external class | (provisional) | code and label 'History of combinatorics' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf4b ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc4b-ps-gz), sha256 95204027…) pp.8-12: combinations as a method of inquiry; match strength is a classification judgement, not yet second-read |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/msc2020/) | [`00A65`](https://zbmath.org/classification/?q=cc%3A00A65) Mathematics and music | related | (provisional) | code and label 'Mathematics and music' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf4b ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc4b-ps-gz), sha256 95204027…) p.12: Schillinger's combinatorial composition; match strength is a classification judgement, not yet second-read |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
