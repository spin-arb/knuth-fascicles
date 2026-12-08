# Autarky

> A set of literals that satisfies every clause it touches; it may be assumed true without loss of satisfiability.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/autarky/

Concept `autarky`, type mathematical-object.

# Autarky

A set of literals that satisfies every clause it touches; it may be assumed true without loss of satisfiability.

- **Record**: `autarky` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/autarky.toml))
- **Type**: mathematical-object

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf6a/7.2.2.2/), p. 44 (draft pagination); observed): An autarky for F is a set A = {a1,...,at} of strictly distinct literals such that every clause of F either contains some literal of A or contains no literal of ~A = {~a1,...,~at}: every clause that A touches, A satisfies.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc6a-ps-gz) p.44

### How it works

- **method** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf6a/7.2.2.2/), p. 44 (draft pagination); observed): Lookahead detects certain autarkies cheaply: when the exploration of l0 yields no new binary-clause weight (w = 0 in (72)) and l0's accumulated score H(l0) is zero, step X9 forces l0 (exercise 166 gives the justification).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc6a-ps-gz) p.44

### Results

- **theorem** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf6a/7.2.2.2/), p. 44 (draft pagination); observed): Autarky principle: if A is an autarky, F is satisfiable iff F|A is; so all of A may be asserted without loss.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc6a-ps-gz) p.44
- **proof** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf6a/7.2.2.2/), p. 44 (draft pagination); observed): The clauses untouched by A form a subset of F and are satisfiable if F is (and they are exactly F|A); A itself satisfies every touched clause, and the two assignments involve disjoint variables.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc6a-ps-gz) p.44

## Where it is treated

| How | Section |
|---|---|
| defined | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf6a/7.2.2.2/) |
| defined | v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/v4f6/7.2.2.2/) |
| defined | v4b [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/v4b/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → generalises | [Pure literal](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/pure-literal/) | (observed) | pf6a p.44 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc6a-ps-gz)) |
| → applied-to | [Satisfiability (SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/satisfiability-problem/) | (observed) | pf6a p.44 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc6a-ps-gz)) |
| ← implemented by | [Algorithm 7.2.2.2X (Lookahead for Algorithm L)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/algorithm-7-2-2-2x/) | (observed) | pf6a p.44 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc6a-ps-gz)) |
| ← required by | [Lookahead (for SAT branching)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/lookahead-sat-solving/) | (observed) | pf6a p.44 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc6a-ps-gz)) |
| ← specialised by | [Pure literal](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/pure-literal/) | (observed) | pf6a p.44 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc6a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/msc2020/) | [`68R07`](https://zbmath.org/classification/?q=cc%3A68R07) Computational aspects of satisfiability | related | (observed) | code and label 'Computational aspects of satisfiability' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p44, match agreed |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/msc2020/) | [`03B05`](https://zbmath.org/classification/?q=cc%3A03B05) Classical propositional logic | related | (observed) | code and label 'Classical propositional logic' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p44, match agreed |
