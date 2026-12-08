# Bounded model checking

> Unroll a transition relation r times into clauses and ask a SAT solver for a path with given properties (an error state, a starvation cycle); invariants and simple-path bounds turn the search for counterexamples into proofs of correctness.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/bounded-model-checking/

Concept `bounded-model-checking`, type technique.

# Bounded model checking

Unroll a transition relation r times into clauses and ask a SAT solver for a path with given properties (an error state, a starvation cycle); invariants and simple-path bounds turn the search for counterexamples into proofs of correctness.

- **Record**: `bounded-model-checking` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/bounded-model-checking.toml))
- **Type**: technique
- **Aliases**: BMC

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/), p. 16 (draft pagination); observed): A design is a transition relation X -\> X' on Boolean state vectors; the questions concern sequences X0 -\> X1 -\> ... -\> Xr (eq. (33)), e.g. whether an initial state can reach an error state.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz) p.16

### How it works

- **method** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/), p. 23 (draft pagination); observed): Invariants: Phi(X) is invariant if Phi(X) and X -\> X' imply Phi(X'), checked by unsatisfiability of Phi(X) ^ (X -\> X') ^ ~Phi(X') (51), plus Phi of the initial state; then Phi may be added at every time step (induction).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz) p.23
- **construction** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/), p. 17 (draft pagination); observed): With T(X, X') as m clauses on 2n state variables and q auxiliary variables, the path (33) exists iff the mr clauses T(X0,X1) ^ ... ^ T(X(r-1),Xr) (eq. (34)) on n(r+1) + qr variables are satisfiable; further clauses constrain X0, Xr or the path. 'Bounded' because only r transitions are considered.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz) p.17
- **construction** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/), p. 22 (draft pagination); observed): Starvation is a loop X_p -\> ... -\> X_r = X_p (47) in which both processes are scheduled at least once (clauses (48) on the scheduling variables) and one process never reaches a 'maybe' or 'critical' state (unit clauses) (exercise 91).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz) p.22

### Results

- **theorem** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/), p. 23 (draft pagination); observed): A shortest counterexample repeats no state, so r need not exceed the number of states; clauses can express 'a simple path of length r exists' (exercise 92). For Peterson's protocol (49) the longest simple path has 54 steps.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz) p.23

### Examples

- **example** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/), p. 24 (draft pagination); observed): For (49), with invariant (50) the clauses (52) asking for a path of r steps ending with both processes critical, from an arbitrary state satisfying Phi, are unsatisfiable at r = 3; so mutual exclusion need only be checked on paths of length 2 (exercise 93).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz) p.24

## Where it is treated

| How | Section |
|---|---|
| defined | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/) |
| defined | v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f6/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → reduces-to | [Satisfiability (SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/satisfiability-problem/) | (observed) | pf6a pp.16-17 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz)) |
| → applied-to | [Mutual exclusion protocols (Alice and Bob; Dijkstra, Peterson)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/mutual-exclusion-protocol/) | (observed) | pf6a pp.20-24 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz)) |
| → applied-to | [Conway's Game of Life](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/game-of-life/) | (observed) | pf6a pp.17-20 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz)) |
| → requires | [Tseytin encoding of a Boolean chain](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/tseytin-encoding/) | (observed) | pf6a p.17 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz)) |
| ← exemplified by | [Conway's Game of Life](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/game-of-life/) | (observed) | pf6a p.17 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz)) |
| ← required by | [Mutual exclusion protocols (Alice and Bob; Dijkstra, Peterson)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/mutual-exclusion-protocol/) | (observed) | pf6a p.20 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf6a-sat-applications](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/pf6a-sat-applications/) | `research/inventory/pf6a-sat-applications/` | 5  | 3 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`68Q60`](https://zbmath.org/classification/?q=cc%3A68Q60) | broader external class | (provisional) | code and label 'Specification and verification (program logics, model checking, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched 2026-12-08, digest checked); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`68R07`](https://zbmath.org/classification/?q=cc%3A68R07) Computational aspects of satisfiability | related | (provisional) | code and label 'Computational aspects of satisfiability' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched 2026-12-08, digest checked); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/acm-ccs-2012/) | `10003752.10003790.10011192` | broader external class | (provisional) | concept 'Theory of computation → Logic → Verification by model checking' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, fetched 2026-12-08, digest checked); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/acm-ccs-2012/) | `10010583.10010717.10010721.10003791` | related | (provisional) | concept 'Hardware → Hardware validation → Functional verification → Model checking' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, fetched 2026-12-08, digest checked); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikidata/) | [`Q1569697`](https://www.wikidata.org/wiki/Q1569697) | broader external class | (provisional) | Wikidata item 'model checking' (enwiki sitelink by title) read through the Wikidata Query Service 2026-12-08 ([`research/inventory/pf6a-sat-applications/data/wqs-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf6a-sat-applications/data/wqs-20261208.json)); match strength is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
