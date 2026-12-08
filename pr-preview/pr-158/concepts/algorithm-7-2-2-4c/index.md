# Algorithm 7.2.2.4C (CEGAR cuts)

> Finds Hamiltonian cycles with a SAT solver: solve a relaxation, find the short cycles in the answer, add clauses that cut them, repeat.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/concepts/algorithm-7-2-2-4c/

Concept `algorithm-7-2-2-4c`, type algorithm.

# Algorithm 7.2.2.4C (CEGAR cuts)

Finds Hamiltonian cycles with a SAT solver: solve a relaxation, find the short cycles in the answer, add clauses that cut them, repeat.

- **Record**: `algorithm-7-2-2-4c` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-2-4c.toml))
- **Type**: algorithm

## Where it is treated

| How | Section |
|---|---|
| defined | `pf8a:7.2.2.4:alg-C` (no unit record yet) |
| defines (unit record) | pf8a [§7.2.2.4 Hamiltonian paths and cycles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/works/pf8a/7.2.2.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → implements | [Counterexample-guided abstraction refinement (CEGAR)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/concepts/cegar/) | (observed) | pf8a:7.2.2.4 p.40 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/sources/#src-fasc8a-ps-gz)) algorithm title |
| → implements | [Algorithm 7.2.2.2C (Satisfiability by CDCL)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/concepts/algorithm-7-2-2-2c/) | (observed) | pf8a:7.2.2.4 p.47 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/sources/#src-fasc8a-ps-gz)) implemented as an extension of Algorithm 7.2.2.2C |
| → solves | [Hamiltonian path and cycle problems](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/concepts/hamiltonian-cycle-problem/) | (observed) | pf8a:7.2.2.4 p.40 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/sources/#src-fasc8a-ps-gz)) |
| → implements | [Cycle cover](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/concepts/cycle-cover/) | (observed) | pf8a ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/sources/#src-fasc8a-ps-gz), sha256 edf5e819…) p.37 (the solver is asked only for a cycle cover), p.40 step C2 (clauses specifying a cycle cover), Fig. 127 p.38; second reading 2026-12-07, [`research/crosswalk/pf8a-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf8a-second-reader) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [facetless-first-placements: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/research/crosswalk/facetless-first-placements/) | `research/crosswalk/facetless-first-placements/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/classifications/msc2020/) | [`05C45`](https://zbmath.org/classification/?q=cc%3A05C45) Eulerian and Hamiltonian graphs | broader external class | (observed) | code and label 'Eulerian and Hamiltonian graphs' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf8a p.40: Algorithm C finds a Hamiltonian cycle or proves there is none (statement on p.40; the record's p.37 is the section's opening); match strength is a classification judgement, agreed by a second reader (second reading 2026-12-07, [`research/crosswalk/pf8a-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf8a-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/classifications/msc2020/) | [`68R07`](https://zbmath.org/classification/?q=cc%3A68R07) Computational aspects of satisfiability | related | (observed) | code and label 'Computational aspects of satisfiability' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf8a p.40: step C2 gives the solver cycle-cover clauses; cuts are added on later rounds; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-07, [`research/crosswalk/pf8a-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf8a-second-reader)) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/classifications/acm-ccs-2012/) | `10003752.10003790.10003794` | related | (observed) | concept 'Theory of computation → Logic → Automated reasoning' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…); basis read on pf8a p.37: SAT-based method; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-07, [`research/crosswalk/pf8a-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf8a-second-reader)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/classifications/wikidata/) | [`Q127513779`](https://www.wikidata.org/wiki/Q127513779) | broader external class | (observed) | item Q127513779 labelled counterexample-guided abstraction refinement (enwiki 'Counterexample-guided abstraction refinement'; [`research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json)) in the saved Wikidata Query Service answer; basis read on pf8a p.37: p.37 names the method counterexample-guided abstraction refinement (CEGAR); Algorithm C is one instance; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-07, [`research/crosswalk/pf8a-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf8a-second-reader)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/classifications/wikipedia/) | `en:Counterexample-guided abstraction refinement` | broader external class | (observed) | article title is the enwiki sitelink of Q127513779 ([`research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json)); basis read on pf8a p.37: enwiki sitelink of Q127513779; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-07, [`research/crosswalk/pf8a-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf8a-second-reader)) |
