# Algorithm 7.2.2.2P (Satisfiability by random walk)

> Stochastic local search for SAT: start from a random assignment and repeatedly flip a random literal of an unsatisfied clause, giving up after N flips.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/algorithm-7-2-2-2p/

Concept `algorithm-7-2-2-2p`, type algorithm.

# Algorithm 7.2.2.2P (Satisfiability by random walk)

Stochastic local search for SAT: start from a random assignment and repeatedly flip a random literal of an unsatisfied clause, giving up after N flips.

- **Record**: `algorithm-7-2-2-2p` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-2-2p.toml))
- **Type**: algorithm
- **Aliases**: Algorithm P (7.2.2.2), Papadimitriou's random walk, Schoening's algorithm

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **contract** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf6a/7.2.2.2/), p. 77 (draft pagination); observed): Input: m nonempty clauses C1...Cm on x1...xn and a trial limit N. Output: a satisfying assignment, or unsuccessful termination after N flips; it can never prove unsatisfiability.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc6a-ps-gz) p.77
- **assumption** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf6a/7.2.2.2/), p. 77 (draft pagination); observed): Papadimitriou: on 2SAT each flip has roughly a 50-50 chance of progress, so the walk is reasonably effective.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc6a-ps-gz) p.77
- **assumption** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf6a/7.2.2.2/), p. 80 (draft pagination); observed): Trial limits discussed for it: N = 2n for 3SAT (Corollary W) and N = n^2 for 2SAT (exercise 299).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc6a-ps-gz) p.80

### How it works

- **method** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf6a/7.2.2.2/), p. 77 (draft pagination); observed): Steps P1-P4: assign random values; cycle j through the clauses counting how many in a row are satisfied (s), succeeding when s = m; otherwise, unless t = N flips have been made, pick a uniformly random literal of the violated clause Cj, make it true, reset s and count the flip.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc6a-ps-gz) p.77

### Examples

- **example** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf6a/7.2.2.2/), p. 77 (draft pagination); observed): On the seven clauses R0 of eq. (7) (m = 7, n = 4, two solutions) every nonsolution violates exactly one clause; exact analysis (exercise 294) gives 8.25 flips on average, no better than brute force over the 2^4 = 16 assignments.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc6a-ps-gz) p.77

### Limitations

- **limitation** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf6a/7.2.2.2/), p. 79 (draft pagination); observed): If the clauses are unsatisfiable the algorithm never says so conclusively; repeated failure only makes satisfiability improbable (after 100(4/3)^n runs with N = 2n, below 10^-21 by Corollary W).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc6a-ps-gz) p.79

### History

- **history** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf6a/7.2.2.2/), p. 77 (draft pagination); observed): The simplest SAT-oriented stochastic local search, introduced by J. Gu (SIGART Bulletin 3,1 (January 1992), 8-12) and C. H. Papadimitriou (FOCS 32 (1991), 163-169).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc6a-ps-gz) p.77

## Where it is treated

| How | Section |
|---|---|
| defined | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf6a/7.2.2.2/) |
| defined | `v4f6:7.2.2.2:alg-P` (no unit record yet) |
| defined | `v4b:7.2.2.2:alg-P` (no unit record yet) |
| defines (unit record) | v4b [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/v4b/7.2.2.2/) |
| defines (unit record) | v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/v4f6/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Satisfiability (SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/satisfiability-problem/) | (observed) | pf6a p.77 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc6a-ps-gz)) |
| → analyses | [2SAT](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/two-sat/) | (provisional) | judgement: the text reports Papadimitriou's observation that the walk suits 2SAT (p.77); recorded as the algorithm being applied to that problem |
| ← has variant | [Algorithm 7.2.2.2W (WalkSAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/algorithm-7-2-2-2w/) | (observed) | pf6a p.79 (a walk that chooses its flips intelligently) ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc6a-ps-gz)) |
| ← analysed by | [Corollary 7.2.2.2W (repeated random walks on 3SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/corollary-7-2-2-2w/) | (observed) | pf6a p.79 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc6a-ps-gz)) |
| ← analysed by | [Theorem 7.2.2.2U (random walk on satisfiable 3SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/theorem-7-2-2-2u/) | (observed) | pf6a p.78 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc6a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/classifications/msc2020/) | [`68R07`](https://zbmath.org/classification/?q=cc%3A68R07) Computational aspects of satisfiability | broader external class | (provisional) | code and label 'Computational aspects of satisfiability' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/classifications/msc2020/) | [`68W20`](https://zbmath.org/classification/?q=cc%3A68W20) Randomized algorithms | related | (provisional) | code and label 'Randomized algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/classifications/acm-ccs-2012/) | `10003752.10003809.10003716.10011136.10011797.10011801` | broader external class | (provisional) | concept 'Theory of computation → Design and analysis of algorithms → Mathematical optimization → Discrete optimization → Optimization with randomized search heuristics → Randomized local search' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-08); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/classifications/acm-ccs-2012/) | `10010583.10010717.10010721.10010727` | related | (provisional) | concept 'Hardware → Hardware validation → Functional verification → Theorem proving and SAT solving' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-08); match strength is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
