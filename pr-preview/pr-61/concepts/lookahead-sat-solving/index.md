# Lookahead (for SAT branching)

> Before branching, tentatively assert candidate literals and propagate, to find forced literals, conflicts and autarkies and to score how much each choice would simplify the problem.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-61/concepts/lookahead-sat-solving/

Concept `lookahead-sat-solving`, type technique.

# Lookahead (for SAT branching)

Before branching, tentatively assert candidate literals and propagate, to find forced literals, conflicts and autarkies and to score how much each choice would simplify the problem.

- **Record**: `lookahead-sat-solving` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/lookahead-sat-solving.toml))
- **Type**: technique
- **Aliases**: lookahead SAT solver, failed-literal detection

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **assumption** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-61/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-61/works/pf6a/7.2.2.2/), p. 40 (draft pagination); observed): Spending a hundred times as much work per node pays when it shrinks the search tree a thousandfold.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-61/sources/#src-fasc6a-ps-gz) p.40

### How it works

- **method** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-61/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-61/works/pf6a/7.2.2.2/), p. 40 (draft pagination); observed): Three stages: preselecting promising free variables by cheap scores, nesting the candidates so they can share implied computation, and exploring each candidate's immediate consequences.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-61/sources/#src-fasc6a-ps-gz) p.40
- **method** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-61/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-61/works/pf6a/7.2.2.2/), p. 42 (draft pagination); observed): Failed literal: if propagating l leads to a contradiction, ~l must hold whenever the clauses are satisfiable; it is forced (made proto true) at once.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-61/sources/#src-fasc6a-ps-gz) p.42
- **method** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-61/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-61/works/pf6a/7.2.2.2/), p. 43 (draft pagination); observed): Windfall: a ternary clause (~L OR u OR v) whose L became true and u false as consequences of asserting l0 yields the binary clause (~l0 OR v) for the current subproblem.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-61/sources/#src-fasc6a-ps-gz) p.43
- **method** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-61/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-61/works/pf6a/7.2.2.2/), p. 45 (draft pagination); observed): Necessary assignment: a literal implied both by l0 (through lookahead) and by ~l0 (through BIMP) is forced.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-61/sources/#src-fasc6a-ps-gz) p.45

### Cost and measurements

- **data** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-61/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-61/works/pf6a/7.2.2.2/), p. 39 (draft pagination); observed): With all lookahead heuristics (L+) against none (L0): waerden(3,10;97) 772 Mmu vs 391 Gmu; rand(3,420,100,0) 19 nodes vs 7489 nodes.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-61/sources/#src-fasc6a-ps-gz) p.39

### History

- **history** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-61/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-61/works/pf6a/7.2.2.2/), p. 40 (draft pagination); observed): The recommended procedure follows Marijn Heule's lookahead solver march as it existed in 2013.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-61/sources/#src-fasc6a-ps-gz) p.40

## Where it is treated

| How | Section |
|---|---|
| defined | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-61/works/pf6a/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Satisfiability (SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-61/concepts/satisfiability-problem/) | (observed) | pf6a p.39-40 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-61/sources/#src-fasc6a-ps-gz)) |
| → requires | [Unit propagation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-61/concepts/unit-propagation/) | (observed) | pf6a p.41 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-61/sources/#src-fasc6a-ps-gz)) |
| → requires | [Autarky](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-61/concepts/autarky/) | (observed) | pf6a p.44 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-61/sources/#src-fasc6a-ps-gz)) |
| → specialises | [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-61/concepts/backtracking/) | (provisional) | judgement: the lookahead idea of Section 7.2.2 (pf5b p.10) specialised to clauses |
| ← implemented by | [Algorithm 7.2.2.2L (Satisfiability by DPLL with lookahead)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-61/concepts/algorithm-7-2-2-2l/) | (observed) | pf6a p.39-40 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-61/sources/#src-fasc6a-ps-gz)) |
| ← implemented by | [Algorithm 7.2.2.2X (Lookahead for Algorithm L)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-61/concepts/algorithm-7-2-2-2x/) | (observed) | pf6a p.40-44 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-61/sources/#src-fasc6a-ps-gz)) |
| ← implemented by | [Algorithm 7.2.2.2Y (Double lookahead for Algorithm X)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-61/concepts/algorithm-7-2-2-2y/) | (observed) | pf6a p.45 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-61/sources/#src-fasc6a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-61/classifications/msc2020/) | [`68R07`](https://zbmath.org/classification/?q=cc%3A68R07) Computational aspects of satisfiability | related | (provisional) | code and label 'Computational aspects of satisfiability' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-61/classifications/msc2020/) | [`68T20`](https://zbmath.org/classification/?q=cc%3A68T20) Problem solving in the context of artificial intelligence (heuristics, search strategies, etc.) | broader external class | (provisional) | code and label 'Problem solving in the context of artificial intelligence (heuristics, search strategies, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-61/classifications/acm-ccs-2012/) | `10010147.10010178.10010205.10010206` | related | (provisional) | concept 'Computing methodologies → Artificial intelligence → Search methodologies → Heuristic function construction' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
