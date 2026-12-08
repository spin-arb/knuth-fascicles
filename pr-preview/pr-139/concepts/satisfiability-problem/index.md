# Satisfiability (SAT)

> Decide whether a set of clauses (a Boolean formula in conjunctive normal form) has a satisfying assignment; the subject of Section 7.2.2.2.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/concepts/satisfiability-problem/

Concept `satisfiability-problem`, type problem.

# Satisfiability (SAT)

Decide whether a set of clauses (a Boolean formula in conjunctive normal form) has a satisfying assignment; the subject of Section 7.2.2.2.

- **Record**: `satisfiability-problem` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/satisfiability-problem.toml))
- **Type**: problem
- **Aliases**: Satisfiability, SAT

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/pf6a/7.2.2.2/), p. 27 (draft pagination); observed): Conditioning: for a set of clauses F and a literal l, F|l ('F given l') deletes every clause containing l and deletes ~l from every clause containing ~l. It commutes: F|l|l' = F|l'|l when l' != ~l; for a set L = {l1,...,lk} of strictly distinct literals, F|L = F|l1|...|lk.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc6a-ps-gz) p.27
- **definition** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/pf6a/7.2.2.2/), p. 30 (draft pagination); observed): A partial assignment fixes some variables and leaves the rest unknown; it is consistent with F if no clause has all its literals false. Solvers keep the partial assignment consistent and try to extend it to a consistent total assignment.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc6a-ps-gz) p.30
- **assumption** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/pf6a/7.2.2.2/), p. 27 (draft pagination); observed): 3SAT is the 'poster child' of NP-completeness: every problem in NP (yes/no questions of size N whose affirmative answers are checkable in N^O(1) steps) can be recast as an equivalent 3SAT instance without great growth (to be shown in Section 7.9).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc6a-ps-gz) p.27

### How it works

- **construction** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/pf6a/7.2.2.2/), p. 28 (draft pagination); observed): Standard internal encoding used by all the algorithms of the section: variable xk has literals 2k (xk) and 2k+1 (~xk), so ~l = l XOR 1 and |l| = l \>\> 1; with variables x1...xn the 2n literals occupy 2 \<= l \<= 2n+1 (eq. (57)).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc6a-ps-gz) p.28

### Results

- **theorem** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/pf6a/7.2.2.2/), p. 27 (draft pagination); observed): F is satisfiable iff F|L is the empty set of clauses for some set L of strictly distinct literals; such an L satisfies every clause of F. An instance containing the empty clause is unsatisfiable; the empty instance is trivially satisfiable.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc6a-ps-gz) p.27

### Limitations

- **limitation** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/pf6a/7.2.2.2/), p. 35 (draft pagination); observed): Unsatisfiable instances are the better benchmarks: on satisfiable ones performance varies wildly because a solution may be hit by luck. The unsatisfiable family langford(4k+1), easy to refute by a parity argument (beginning of Chapter 7), is very hard for SAT solvers.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc6a-ps-gz) p.35

## Where it is treated

| How | Section |
|---|---|
| defined | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/pf6a/7.2.2.2/) |
| defined | v4b [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/v4b/7.2.2.2/) |
| defined | v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/v4f6/7.2.2.2/) |
| occurs | pf8a [§7.2.2.4 Hamiltonian paths and cycles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/pf8a/7.2.2.4/) |
| occurs | pf9b [§7.2.2.8 A potpourri of puzzles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/pf9b/7.2.2.8/) |
| uses (unit record) | pf0b [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/pf0b/7.1.1/) |
| uses (unit record) | pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/pf5b/7.2.2/) |
| uses (unit record) | pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/pf7a/7.2.2.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → reduces-to | [Exact cover problem (XC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/concepts/exact-cover-problem/) | (provisional) | judgement: listed as an application of SAT encodings (pf6a p.5, 'Exact covering'); direction recorded as exact cover encoded in SAT |
| ← solved by | [Algorithm 7.2.2.2A (Satisfiability by backtracking)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/concepts/algorithm-7-2-2-2a/) | (observed) | pf6a p.28 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc6a-ps-gz)) |
| ← solved by | [Algorithm 7.2.2.2B (Satisfiability by watching)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/concepts/algorithm-7-2-2-2b/) | (observed) | pf6a p.31 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc6a-ps-gz)) |
| ← solved by | [Algorithm 7.2.2.2C (Satisfiability by CDCL)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/concepts/algorithm-7-2-2-2c/) | (observed) | pf6a p.68 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc6a-ps-gz)) |
| ← solved by | [Algorithm 7.2.2.2D (Satisfiability by cyclic DPLL)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/concepts/algorithm-7-2-2-2d/) | (observed) | pf6a p.33 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc6a-ps-gz)) |
| ← solved by | [Algorithm 7.2.2.2I (Satisfiability by clause learning; Cook's Method I)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/concepts/algorithm-7-2-2-2i/) | (observed) | pf6a p.61 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc6a-ps-gz)) |
| ← solved by | [Algorithm 7.2.2.2L (Satisfiability by DPLL with lookahead)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/concepts/algorithm-7-2-2-2l/) | (observed) | pf6a p.38 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc6a-ps-gz)) |
| ← solved by | [Algorithm 7.2.2.2S (survey propagation SAT solver)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/concepts/algorithm-7-2-2-2s/) | (observed) | programs.html entry SAT9 ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-programs-html)) |
| ← solved by | [Algorithm 7.2.2.2W (WalkSAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/concepts/algorithm-7-2-2-2w/) | (observed) | programs.html entry SAT8 ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-programs-html)) |
| ← approached by | [Autarky](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/concepts/autarky/) | (observed) | pf6a p.44 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc6a-ps-gz)) |
| ← approached by | [Clause learning (conflict analysis)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/concepts/clause-learning/) | (observed) | pf6a p.62-63 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc6a-ps-gz)) |
| ← reduced from | [Commafree codes](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/concepts/commafree-code/) | (observed) | pf5b:7.2.2 exercise 46, answer p.43: the one-word-per-class question is encoded in CNF and given to Algorithm 7.2.2.2C ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc5b-ps-gz)) |
| ← approached by | [Conflict-driven clause learning (CDCL)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/concepts/conflict-driven-clause-learning/) | (observed) | pf6a p.62 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc6a-ps-gz)) |
| ← reduced from | [Constraint satisfaction problem (CSP)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/concepts/constraint-satisfaction-problem/) | (observed) | pf7a p.39 (any CSP can be formulated as SAT) ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc7a-ps-gz)) |
| ← required by | [Translating CSP to SAT (domain encodings)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/concepts/csp-sat-translation/) | (observed) | pf7a p.39 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc7a-ps-gz)) |
| ← approached by | [DPLL algorithm (SAT by partial assignment and backtracking)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/concepts/dpll-procedure/) | (observed) | pf6a p.32 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc6a-ps-gz)) |
| ← reduced from | [Enigma machine](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/concepts/enigma-machine/) | (provisional) | pf9b p.9 margin index hints: SAT solver |
| ← reduced from | [Exact cover problem (XC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/concepts/exact-cover-problem/) | (provisional) | pf9b p.9 margin index hints: exact cover problem; XC problem; SAT solver |
| ← reduced from | [Hamiltonian path and cycle problems](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/concepts/hamiltonian-cycle-problem/) | (observed) | pf8a:7.2.2.4 p.37 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc8a-ps-gz)) subsection 'SAT encodings' |
| ← approached by | [Lookahead (for SAT branching)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/concepts/lookahead-sat-solving/) | (observed) | pf6a p.39-40 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc6a-ps-gz)) |
| ← reduced from | [Potent set of relations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/concepts/potent-relation-set/) | (provisional) | judgement on pf7a p.90: 3SAT reduces to CSP(S) through gadgets; the relation records the reduction's direction loosely |
| ← specialised by | [Random k-SAT](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/concepts/random-k-sat/) | (observed) | pf6a p.47 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc6a-ps-gz)) |
| ← analysed by | [Resolution refutation (proof of unsatisfiability by resolution)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/concepts/resolution-refutation/) | (observed) | pf6a pp.55-59 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc6a-ps-gz)) |
| ← approached by | [Resolution (inference rule on clauses)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/concepts/resolution-rule/) | (observed) | pf6a p.60 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc6a-ps-gz)) |
| ← approached by | [Certificate of unsatisfiability (reverse unit propagation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/concepts/rup-certificate/) | (observed) | pf6a p.69 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc6a-ps-gz)) |
| ← analysed by | [Satisfiability threshold (phase transition of random k-SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/concepts/sat-threshold/) | (observed) | pf6a p.51 (hardness near the threshold) ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc6a-ps-gz)) |
| ← specialised by | [2SAT](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/concepts/two-sat/) | (observed) | pf6a p.51 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc6a-ps-gz)) |
| ← approached by | [Unit propagation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/concepts/unit-propagation/) | (observed) | pf6a p.31 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc6a-ps-gz)) |
| ← approached by | [Watched literals (lazy clause data structure)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/concepts/watched-literals/) | (observed) | pf6a p.30 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc6a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all4a-pre.ps.gz:267`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/errata/#all4a-pre-ps-gz-267) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/v4a/) | p. 542, replacement for lines 5{8 of answer 39 | answer | Lines 5-8 of answer 39 are replaced by clauses expressing y = l op r for each gate, plus a clause forcing f = 1. | (observed) |
| [`all4a-pre.ps.gz:270`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/errata/#all4a-pre-ps-gz-270) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/v4a/) | p. 544, append new sentence to the last line | new-text | A sentence on page 544 notes that the number of t variables can be reduced as in exercise 7.2.2.2-12. | (observed) |
| [`all4a-pre.ps.gz:64`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/errata/#all4a-pre-ps-gz-64) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/v4a/) | p. 56, lines 4 and 5 after (31) | cross-ref | A forward reference to Section 7.9 is replaced by an example reference to Section 7.2.2.2 (satisfiability). | (observed) |
| [`all4a-pre.ps.gz:65`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/errata/#all4a-pre-ps-gz-65) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/v4a/) | p. 56, rearrangement of (32) | math | The eight clauses of display (32) are rearranged, and first seven on line -2 becomes last seven. | (observed) |
| [`err4b.textxt:69`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/errata/#err4b-textxt-69) | [v4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/v4b/) | p. 187, line $-8$ | wording | Names the clauses dealt with as k-clauses. | (observed) |
| [`err4b.textxt:203`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/errata/#err4b-textxt-203) | [v4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/v4b/) | p. 551, replacement for the opening lines of answer 17 | answer | Replaces the opening of answer 17 with an explicit clause encoding (colour variables, cardinality constraints via the text's equations), unit clauses for the clique, and a binary search on r. | (observed) |
| [`err4b.textxt:223`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/errata/#err4b-textxt-223) | [v4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/v4b/) | p. 635, replacement for the first paragraph of answer 436 | answer | Replaces the first paragraph of answer 436 with a six-part clause encoding of a finite automaton's runs, using state variables q_k and transition variables t_kaq. | (observed) |
| [`err4f0.textxt:21`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/errata/#err4f0-textxt-21) | [v4f0](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/v4f0/) | p. 33, new {\eq(60)} to match {\eq(57)} better | math | Adds a new displayed formula (60), a set of exclusive-or and clause constraints arranged to parallel the earlier formula (57). | (observed) |
| [`err4f0.textxt:30`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/errata/#err4f0-textxt-30) | [v4f0](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/v4f0/) | p. 44, in exercise 119 because of the new {\eq(60)} | math | A literal in the exercise's clause is changed (x3 to x4) to agree with the new formula (60). | (observed) |
| [`err4f6.textxt:77`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/errata/#err4f6-textxt-77) | [v4f6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/v4f6/) | p. 150, replacement for exercise 204 | new-exercise | Replaces exercise 204 (rating 28): any set of m ternary clauses can be mechanically transformed into an equally numerous-in-solutions ternary set on O(m) variables with each variable occurring at most four times, in three guided parts. | (observed) |
| [`err4f6.textxt:78`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/errata/#err4f6-textxt-78) | [v4f6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/v4f6/) | p. 150, replacement for exercise 205 | new-exercise | Replaces exercise 205 (rating 26): defines a combination of clause sets via a new splitting variable that preserves unsatisfiability, then asks for 16 unsatisfiable ternary clauses on 15 variables with at most four occurrences each, and an unsatisfiable 4SAT instance with at most five. | (observed) |
| [`err4f6.textxt:137`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/errata/#err4f6-textxt-137) | [v4f6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/v4f6/) | p. 223, replacement for answer 204{(b,c,d)} | answer | Replaces parts (b)-(d) of answer 204 to fit the new exercise 204: E. Wynn's 44 ternary clauses on 35 variables forced all-false, and how to use them. | (observed) |
| [`err4f6.textxt:138`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/errata/#err4f6-textxt-138) | [v4f6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/v4f6/) | p. 223, and 224, replacement for answer 205 | answer | Replaces answer 205 to fit the new exercise 205: a sequence of combined clause sets built from the empty clause, with the new variable put into the four shortest clauses, giving the requested instance. | (observed) |
| [`err4f6.textxt:15`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/errata/#err4f6-textxt-15) | [v4f6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/v4f6/) | p. 3, line $-11$ | wording | Says a binary clause 'can be replaced by' two ternary clauses rather than 'is equivalent to' them. | (observed) |
| [`err4f6.textxt:16`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/errata/#err4f6-textxt-16) | [v4f6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/v4f6/) | p. 3, line $-9$ | wording | Says a k-ary clause is equivalent to the AND of two (k+1)-ary clauses, making the conjunction explicit. | (observed) |
| [`err4f7.textxt:35`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/errata/#err4f7-textxt-35) | [v4f7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/v4f7/) | p. 48, replacement for lines 8--10 | math | Replaces lines 8-10 of page 48 with a corrected count of preclusion clauses and a revised display (86) of the two extra clauses in a SAT encoding of a general relation. | (observed) |
| [`err4f7.textxt:233`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/errata/#err4f7-textxt-233) | [v4f7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/v4f7/) | p. 210, line 4 | math | Corrects the first literal index of a clause on line 4 of page 210 (v_1 becomes v_0). | (observed) |
| [`err4f7.textxt:234`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/errata/#err4f7-textxt-234) | [v4f7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/v4f7/) | p. 210, in answer 241 | math | Corrects a clause and two index sets in the last three lines of answer 241; the head's date is printed as (226.09.13), read as 2026-09-13. | (observed) |
| [`err4f7.textxt:331`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/errata/#err4f7-textxt-331) | [v4f7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/v4f7/) | p. 285, more for that new section | answer | Adds a supplementary answer for exercise 211: Li's 6-universal graph on 14 vertices, found with the SAT solver Kissat, listed edge by edge. | (provisional) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [wikidata-oeis-7-2-2-backtracking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/research/crosswalk/wikidata-oeis-7-2-2-backtracking/) | `research/crosswalk/wikidata-oeis-7-2-2-backtracking/` | 5 observation, 1 obstruction | 7 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/classifications/msc2020/) | [`68R07`](https://zbmath.org/classification/?q=cc%3A68R07) Computational aspects of satisfiability | broader external class | (provisional) | code and label 'Computational aspects of satisfiability' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading) corrected exactMatch to broadMatch: exactMatch breaks the MSC vocabulary rule (a concept is narrower than its subject class); 68R07 covers all computational aspects of satisfiability, wider than the decision problem of p.28 |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/classifications/msc2020/) | [`03B05`](https://zbmath.org/classification/?q=cc%3A03B05) Classical propositional logic | related | (observed) | code and label 'Classical propositional logic' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p28, match agreed |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/classifications/acm-ccs-2012/) | `10010583.10010717.10010721.10010727` | broader external class | (observed) | concept 'Hardware → Hardware validation → Functional verification → Theorem proving and SAT solving' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p28, match agreed |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/classifications/acm-ccs-2012/) | `10003752.10003790.10003794` | broader external class | (observed) | concept 'Theory of computation → Logic → Automated reasoning' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p28, match agreed |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/classifications/wikipedia/) | [`en:Boolean_satisfiability_problem`](https://en.wikipedia.org/wiki/Boolean_satisfiability_problem) | exact match | (observed) | title judgement; verify the article exists and matches; match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): page 'Boolean satisfiability problem' is an article, not a redirect, with wikibase_item=Q875276 (Wikipedia pageprops 2026-12-08, [`research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/classifications/wikidata/) | [`Q875276`](https://www.wikidata.org/wiki/Q875276) | exact match | (observed) | Wikidata item 'boolean satisfiability problem' (problem of determining if a Boolean formula could be made true), enwiki sitelink en:Boolean_satisfiability_problem, fetched from Special:EntityData rev 2572851062 2026-12-08T00:39:59Z ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); match strength is a classification judgement: item of the record's en:Boolean_satisfiability_problem facet (exactMatch); second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): item 'boolean satisfiability problem' (problem of determining if a Boolean formula could be made true), enwiki sitelink Boolean satisfiability problem, not a redirect, re-read through the Wikidata Query Service 2026-12-08 ([`research/crosswalk/prefascicle-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
