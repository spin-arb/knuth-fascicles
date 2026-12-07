# Algorithm 7.2.2.4C (CEGAR cuts)

> Finds Hamiltonian cycles with a SAT solver: solve a relaxation, find the short cycles in the answer, add clauses that cut them, repeat.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/concepts/algorithm-7-2-2-4c/

Concept `algorithm-7-2-2-4c`, type algorithm.

# Algorithm 7.2.2.4C (CEGAR cuts)

Finds Hamiltonian cycles with a SAT solver: solve a relaxation, find the short cycles in the answer, add clauses that cut them, repeat.

- **Record**: `algorithm-7-2-2-4c` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-2-4c.toml))
- **Type**: algorithm

## Where it is treated

| How | Section |
|---|---|
| defined | `pf8a:7.2.2.4:alg-C` (no unit record yet) |
| defines (unit record) | pf8a [§7.2.2.4 Hamiltonian paths and cycles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/works/pf8a/7.2.2.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → implements | [Counterexample-guided abstraction refinement (CEGAR)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/concepts/cegar/) | (observed) | pf8a:7.2.2.4 p.40 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/sources/#src-fasc8a-ps-gz)) algorithm title |
| → implements | [Algorithm 7.2.2.2C (Satisfiability by CDCL)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/concepts/algorithm-7-2-2-2c/) | (observed) | pf8a:7.2.2.4 p.47 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/sources/#src-fasc8a-ps-gz)) implemented as an extension of Algorithm 7.2.2.2C |
| → solves | [Hamiltonian path and cycle problems](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/concepts/hamiltonian-cycle-problem/) | (observed) | pf8a:7.2.2.4 p.40 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/sources/#src-fasc8a-ps-gz)) |
| → implements | [Cycle cover](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/concepts/cycle-cover/) | (provisional) | pf8a:7.2.2.4 p.38 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/sources/#src-fasc8a-ps-gz)) Fig. 127 shows cycle covers in the SAT-encodings subsection |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [facetless-first-placements: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/research/crosswalk/facetless-first-placements/) | `research/crosswalk/facetless-first-placements/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/classifications/msc2020/) | [`05C45`](https://zbmath.org/classification/?q=cc%3A05C45) Eulerian and Hamiltonian graphs | broader external class | (provisional) | code and label 'Eulerian and Hamiltonian graphs' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-07); placement is a classification judgement: finds a Hamiltonian cycle or proves none exists (pf8a 7.2.2.4 p.37) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/classifications/msc2020/) | [`68R07`](https://zbmath.org/classification/?q=cc%3A68R07) Computational aspects of satisfiability | related | (provisional) | code and label 'Computational aspects of satisfiability' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-07); placement is a classification judgement: works through a SAT solver with cycle-cover clauses and cuts (pf8a p.37) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/classifications/acm-ccs-2012/) | `10003752.10003790.10003794` | related | (provisional) | concept 'Theory of computation → Logic → Automated reasoning' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-07); match strength is a classification judgement: SAT-based method |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/classifications/wikidata/) | [`Q127513779`](https://www.wikidata.org/wiki/Q127513779) | broader external class | (provisional) | Wikidata Query Service 2026-12-07: the English Wikipedia article 'Counterexample-guided abstraction refinement' is about Q127513779 ('counterexample-guided abstraction refinement') ([`research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json)); match strength is a judgement: pf8a p.37 names the method 'counterexample-guided abstraction refinement, or CEGAR'; Algorithm C is one instance |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/classifications/wikipedia/) | `en:Counterexample-guided abstraction refinement` | broader external class | (provisional) | article title confirmed as the enwiki sitelink of Q127513779 by the Wikidata Query Service, 2026-12-07 ([`research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json)); match strength is a judgement: enwiki sitelink of Q127513779 |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
