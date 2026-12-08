# Algorithm 7.2.2.2B (Satisfiability by watching)

> Algorithm A rebuilt on watched literals: one literal field per cell, one watch list per literal, no work at all when backtracking.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/algorithm-7-2-2-2b/

Concept `algorithm-7-2-2-2b`, type algorithm.

# Algorithm 7.2.2.2B (Satisfiability by watching)

Algorithm A rebuilt on watched literals: one literal field per cell, one watch list per literal, no work at all when backtracking.

- **Record**: `algorithm-7-2-2-2b` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-2-2b.toml))
- **Type**: algorithm
- **Aliases**: Algorithm 7.2.2.2B (teeny tiny SAT solver)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **contract** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/), p. 31 (draft pagination); observed): Input: nonempty clauses C1...Cm on x1...xn in the lazy representation. Output: a satisfying assignment iff one exists, with move codes m1...mn as in Algorithm A (codes 0-3 only).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.31
- **assumption** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/), p. 31 (draft pagination); observed): Ties go to x_d = 0 (as in A), because human-designed instances tend to have solutions made of mostly false literals.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.31

### How it works

- **method** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/), p. 31 (draft pagination); observed): At depth d set m_d = \[W_2d = 0 or W_2d+1 != 0\] and l = 2d + m_d: make x_d true only if some clause watches ~x_d and none watches x_d, i.e. prefer the polarity whose falsified literal is watched by nobody, with ties going to x_d = 0. Making l true, every clause watching ~l must move its watch to a literal that is not false; if some clause cannot, try the other polarity, then backtrack. The emptied list W_~l is cleared and the depth advances.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.31
- **construction** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/), p. 30 (draft pagination); observed): Data: cells hold only L(p); clause j occupies START(j) up to START(j-1)-1; its watched literal is the one at START(j); LINK(j) chains the clauses watching the same literal, from the head W_l.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.30
- **invariant** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/), p. 30 (draft pagination); observed): Every clause watches a literal that is not false under the current partial assignment.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.30

### Cost and measurements

- **cost** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/), p. 31 (draft pagination); observed): 'Almost unbelievably short'; probably the simplest SAT solver that is efficient on problems of modest size. More nodes than A (no pure literals) but much less work per node: more than three times faster than A on langford(5), and on waerden(3,10;97) 6.2 Gmu against A's 150.9 and D's 1430.4.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.31
- **data** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/), p. 35 (draft pagination); observed): langford(9) (1722 clauses, 3702 cells, 104 variables): A 332.0 Mmu, 1,405,230 nodes; B 53.4 Mmu, 1,654,352 nodes; D 23.4 Mmu, 6093 nodes. langford(13) (5875 clauses, 228 variables): A 2699.1 Gmu, 8.7 giganodes; B 305.2 Gmu, 10.6 giganodes; D 71.7 Gmu, 14.0 meganodes. Satisfiable langford(16) (11494 clauses, 352 variables): A 11262.6 Mmu, 28.8 meganodes; B 932.1 Mmu, 40.9 meganodes; D 4.9 Mmu, 167 nodes.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.35
- **data** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/), p. 35 (draft pagination); observed): waerden(3,10;97) (2779 unsatisfiable clauses, 97 variables): A 150.9 Gmu, 106.7114 meganodes; B 6.2 Gmu, 106.7116 meganodes; D 1430.4 Gmu, 102.7 meganodes. Satisfiable waerden(3,10;96) (2721 clauses, 96 variables): A 96.9 Mmu, 72.9 kilonodes; B 12.4 Mmu, 207.7 kilonodes; D 57962.8 Mmu, 4447.7 kilonodes.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.35

## Where it is treated

| How | Section |
|---|---|
| defined | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/) |
| defined | v4b [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4b/7.2.2.2/) |
| defined | v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f6/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Satisfiability (SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/satisfiability-problem/) | (observed) | pf6a p.31 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz)) |
| → variant-of | [Algorithm 7.2.2.2A (Satisfiability by backtracking)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/algorithm-7-2-2-2a/) | (observed) | pf6a p.30 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz)) |
| → implements | [Watched literals (lazy clause data structure)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/watched-literals/) | (observed) | pf6a p.30-31 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz)) |
| ← has variant | [Algorithm 7.2.2.2D (Satisfiability by cyclic DPLL)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/algorithm-7-2-2-2d/) | (observed) | pf6a p.32 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/msc2020/) | [`68R07`](https://zbmath.org/classification/?q=cc%3A68R07) Computational aspects of satisfiability | broader external class | (observed) | code and label 'Computational aspects of satisfiability' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p31, match agreed |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/acm-ccs-2012/) | `10010583.10010717.10010721.10010727` | broader external class | (observed) | concept 'Hardware → Hardware validation → Functional verification → Theorem proving and SAT solving' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p31, match agreed |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/acm-ccs-2012/) | `10003752.10003809.10011254.10011255` | broader external class | (observed) | concept 'Theory of computation → Design and analysis of algorithms → Algorithm design techniques → Backtracking' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p31, match agreed |
