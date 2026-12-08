# Mutual exclusion protocols (Alice and Bob; Dijkstra, Peterson)

> Two processes sharing Boolean signal variables must never be critical together, without deadlock or starvation; 7.2.2.2 models candidate protocols as transition systems and uses bounded model checking to refute the flawed ones and verify G. L. Peterson's.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/mutual-exclusion-protocol/

Concept `mutual-exclusion-protocol`, type problem.

# Mutual exclusion protocols (Alice and Bob; Dijkstra, Peterson)

Two processes sharing Boolean signal variables must never be critical together, without deadlock or starvation; 7.2.2.2 models candidate protocols as transition systems and uses bounded model checking to refute the flawed ones and verify G. L. Peterson's.

- **Record**: `mutual-exclusion-protocol` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/mutual-exclusion-protocol.toml))
- **Type**: problem
- **Aliases**: critical section problem, Peterson's algorithm

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/), p. 20 (draft pagination); observed): Protocol model: each process runs a short program of four command types ('maybe go to', 'critical, go to', 'set v \<- b, go to', 'if v go to s1 else s0') over shared Boolean variables; at each time exactly one process, chosen nondeterministically, executes a step, and only the 'maybe' state may be lingered in.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz) p.20

### How it works

- **construction** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/), p. 21 (draft pagination); observed): Encoding of protocol (40) as clauses: state variables per time, binary exclusion clauses keeping each process in one state, a scheduling variable per step; (41) fixes the initial state and (42) gives 30 transition clauses per step. With unit clauses A3_r and B3_r the 13 + 50r clauses in 11 + 12r variables are satisfiable at r = 6: both can be critical.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz) p.21

### Results

- **theorem** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/), p. 23 (draft pagination); observed): G. L. Peterson's protocol (49) (Information Proc. Letters 12 (1981), 115-116) combines (43) and (45) with three lights a, b, l; it has 392 states and its longest simple path has 54 steps.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz) p.23
- **theorem** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/), p. 24 (draft pagination); observed): Invariant (50) cuts Peterson's 392 states by a factor of 4; mutual exclusion then needs checking only on paths of length 2, and the protocol is starvation-free (exercise 98).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz) p.24

### Examples

- **example** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/), p. 21 (draft pagination); observed): Refinements: (43), alternating on one light, is apparently exclusive but forces strict alternation; (44), one light each, fails like (40); (45), set own light then wait, guarantees exclusion (exercise 95) but deadlocks with both waiting.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz) p.21
- **example** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/), p. 22 (draft pagination); observed): E. W. Dijkstra's improvement (46) (Cooperating Sequential Processes, 1965, section 2.1) withdraws and retries, but permits starvation: one process can wait forever while the other keeps entering. Deadlock-style failures of (43), (45), (46) all show up as satisfiable starvation cycles (47)-(48) (exercise 90).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz) p.22

### Limitations

- **limitation** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/), p. 24 (draft pagination); observed): Correctness assumes sequential consistency (L. Lamport, IEEE Trans. C-28 (1979), 690-691); on most modern hardware, caches and write buffers can let one process see a stale value, so (49) is unsafe without extra synchronisation.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz) p.24

## Where it is treated

| How | Section |
|---|---|
| defined | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/) |
| defined | v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f6/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → reduces-to | [Satisfiability (SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/satisfiability-problem/) | (observed) | pf6a pp.21-24 via bounded model checking ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz)) |
| → requires | [Bounded model checking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/bounded-model-checking/) | (observed) | pf6a p.20 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz)) |
| ← approached by | [Bounded model checking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/bounded-model-checking/) | (observed) | pf6a pp.20-24 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf6a-sat-applications](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/pf6a-sat-applications/) | `research/inventory/pf6a-sat-applications/` | 5  | 3 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`68Q85`](https://zbmath.org/classification/?q=cc%3A68Q85) | broader external class | (provisional) | code and label 'Models and methods for concurrent and distributed computing (process algebras, bisimulation, transition nets, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched 2026-12-08, digest checked); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`68W15`](https://zbmath.org/classification/?q=cc%3A68W15) | related | (provisional) | code and label 'Distributed algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched 2026-12-08, digest checked); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`68Q60`](https://zbmath.org/classification/?q=cc%3A68Q60) | related | (provisional) | code and label 'Specification and verification (program logics, model checking, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched 2026-12-08, digest checked); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/acm-ccs-2012/) | `10011007.10010940.10010941.10010949.10010957.10010962` | close match | (provisional) | concept 'Software and its engineering → Software organization and properties → Contextual software domains → Operating systems → Process management → Mutual exclusion' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, fetched 2026-12-08, digest checked); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/acm-ccs-2012/) | `10003752.10003809.10011778` | broader external class | (provisional) | concept 'Theory of computation → Design and analysis of algorithms → Concurrent algorithms' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, fetched 2026-12-08, digest checked); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikidata/) | [`Q1047554`](https://www.wikidata.org/wiki/Q1047554) | close match | (provisional) | Wikidata item 'mutual exclusion' (enwiki sitelink by title) read through the Wikidata Query Service 2026-12-08 ([`research/inventory/pf6a-sat-applications/data/wqs-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf6a-sat-applications/data/wqs-20261208.json)); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikidata/) | [`Q903721`](https://www.wikidata.org/wiki/Q903721) | related | (provisional) | Wikidata item 'Peterson's algorithm' (enwiki sitelink by title) read through the Wikidata Query Service 2026-12-08 ([`research/inventory/pf6a-sat-applications/data/wqs-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf6a-sat-applications/data/wqs-20261208.json)); match strength is a classification judgement; related: one protocol of the record |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
