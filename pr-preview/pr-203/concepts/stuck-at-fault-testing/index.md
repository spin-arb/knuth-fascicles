# Single-stuck-at fault testing by SAT (ATPG)

> Find input patterns that reveal every detectable single-stuck-at fault of a circuit: random biased patterns catch most faults cheaply, and SAT on a good copy plus a faulty copy (with Larrabee's active-path variables) finds the rest or proves them undetectable.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/stuck-at-fault-testing/

Concept `stuck-at-fault-testing`, type problem.

# Single-stuck-at fault testing by SAT (ATPG)

Find input patterns that reveal every detectable single-stuck-at fault of a circuit: random biased patterns catch most faults cheaply, and SAT on a good copy plus a faulty copy (with Larrabee's active-path variables) finds the rest or proves them undetectable.

- **Record**: `stuck-at-fault-testing` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/stuck-at-fault-testing.toml))
- **Type**: problem
- **Aliases**: single-stuck-at fault, automatic test pattern generation, ATPG

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/), p. 10 (draft pagination); observed): A single-stuck-at fault: one wire of a circuit has a constant output; a circuit with w wires has 2w such faults. A circuit with m outputs, n inputs and g two-input gates has g + m - n fanout gates and 3g + 2m - n wires (exercise 47).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz) p.10

### How it works

- **construction** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/), p. 13 (draft pagination); observed): SAT formulation: clauses F of the good circuit, a faulty copy F' with primed variables only for tarnished wires (the fault and wires downstream of it) and the faulty gate replaced by a constant, and clauses demanding some output differs. Larrabee's sharped variables g# mark the active path: (25) g# implies g != g'; (~v# v g#) for each gate with tarnished input v; (26) ~g# v g1# v g2# at fanouts; assert the fault's g# and the OR of the tarnished outputs' #.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz) p.13

### Results

- **theorem** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/), p. 12 (draft pagination); observed): Five patterns detect every detectable single fault of Fig. 34, and 's2 stuck at 1' is undetectable, so gate q can be removed (c2 \<- p OR c1) (exercise 49).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz) p.12

### Cost and measurements

- **data** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/), p. 12 (draft pagination); observed): The Table 1 pattern detects 44 of the 100 faults; e.g. q stuck at 1 is masked because p = 1.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz) p.12
- **data** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/), p. 12 (draft pagination); observed): prod(32,32), the Stanford GraphBase parallel multiplier (depth 33, delay O(log(m+n))): 64 inputs, 64 outputs, 3660 AND, 1203 OR, 2145 XOR and 7008 fanout gates, 21,088 wires, 42,176 single faults. Random patterns biased to bit probability .9: a million inputs leave 243 patterns that detect all but 140 faults.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz) p.12
- **data** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/), p. 13 (draft pagination); observed): One hard fault of prod(32,32) (W^26_21 stuck at 1) gives 23,194 clauses in 7,082 variables.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz) p.13
- **data** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/), p. 14 (draft pagination); observed): Of the 140 hard faults, 26 are undetectable (only one, Q^46_26 stuck at 0, needing a nontrivial proof); the author's factorizations #87FBC059 \* #F0F87817 = 2^63 - 1 and (2^31 - 2^16 + 1)(2^31 + 2^16 + 1) = 2^62 + 1 (eq. 4.5.4-(15)) supplied patterns for most of the toughest; all 42,150 detectable faults are covered by at most 196 patterns (exercise 51).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz) p.14

### Examples

- **example** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/), p. 10 (draft pagination); observed): Fig. 34, the circuit of chain (23): 15 AND/OR/XOR gates, 15 fanout gates, 50 wires. Table 1 simulates input x = 3, y = 6 (z = 18) bitwise under each of the 100 single faults.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz) p.10

### History

- **history** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/), p. 13 (draft pagination); observed): Active-path variables: Tracy Larrabee, IEEE Trans. CAD-11 (1992), 4-15, who found they speed up the solver significantly.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz) p.13

## Where it is treated

| How | Section |
|---|---|
| defined | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/) |
| defined | v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f6/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → reduces-to | [Satisfiability (SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/satisfiability-problem/) | (observed) | pf6a pp.12-13 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz)) |
| → requires | [Tseytin encoding of a Boolean chain](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/tseytin-encoding/) | (observed) | pf6a p.13: F is the 49 clauses of (23) ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz)) |
| → requires | [Boolean chain (straight-line Boolean computation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/boolean-chain/) | (observed) | pf6a p.10 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf6a-sat-applications](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/pf6a-sat-applications/) | `research/inventory/pf6a-sat-applications/` | 5  | 3 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`94C12`](https://zbmath.org/classification/?q=cc%3A94C12) | broader external class | (provisional) | code and label 'Fault detection; testing in circuits and networks' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched 2026-12-08, digest checked); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`68M15`](https://zbmath.org/classification/?q=cc%3A68M15) | related | (provisional) | code and label 'Reliability, testing and fault tolerance of networks and computer systems' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched 2026-12-08, digest checked); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/acm-ccs-2012/) | `10010583.10010737.10010748` | broader external class | (provisional) | concept 'Hardware → Hardware test → Test-pattern generation and fault simulation' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, fetched 2026-12-08, digest checked); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/acm-ccs-2012/) | `10010583.10010737.10010745` | related | (provisional) | concept 'Hardware → Hardware test → Fault models and test metrics' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, fetched 2026-12-08, digest checked); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikidata/) | [`Q7627418`](https://www.wikidata.org/wiki/Q7627418) | broader external class | (provisional) | Wikidata item 'Stuck-at fault' (enwiki sitelink by title) read through the Wikidata Query Service 2026-12-08 ([`research/inventory/pf6a-sat-applications/data/wqs-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf6a-sat-applications/data/wqs-20261208.json)); match strength is a classification judgement; broadMatch: the item is the fault model, the record the testing problem |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikidata/) | [`Q837455`](https://www.wikidata.org/wiki/Q837455) | close match | (provisional) | Wikidata item 'Automatic test pattern generation' (enwiki sitelink by title) read through the Wikidata Query Service 2026-12-08 ([`research/inventory/pf6a-sat-applications/data/wqs-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf6a-sat-applications/data/wqs-20261208.json)); match strength is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
