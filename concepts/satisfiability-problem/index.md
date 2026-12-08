# Satisfiability (SAT)

> Decide whether a set of clauses (a Boolean formula in conjunctive normal form) has a satisfying assignment; the subject of Section 7.2.2.2.

Source page: https://spin-arb.github.io/knuth-fascicles/concepts/satisfiability-problem/

Concept `satisfiability-problem`, type problem.

# Satisfiability (SAT)

Decide whether a set of clauses (a Boolean formula in conjunctive normal form) has a satisfying assignment; the subject of Section 7.2.2.2.

- **Record**: `satisfiability-problem` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/satisfiability-problem.toml))
- **Type**: problem
- **Aliases**: Satisfiability, SAT

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf6a](https://spin-arb.github.io/knuth-fascicles/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/works/pf6a/7.2.2.2/), p. 27 (draft pagination); observed): Conditioning: for a set of clauses F and a literal l, F|l ('F given l') deletes every clause containing l and deletes ~l from every clause containing ~l. It commutes: F|l|l' = F|l'|l when l' != ~l; for a set L = {l1,...,lk} of strictly distinct literals, F|L = F|l1|...|lk.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc6a-ps-gz) p.27
- **definition** ([pf6a](https://spin-arb.github.io/knuth-fascicles/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/works/pf6a/7.2.2.2/), p. 30 (draft pagination); observed): A partial assignment fixes some variables and leaves the rest unknown; it is consistent with F if no clause has all its literals false. Solvers keep the partial assignment consistent and try to extend it to a consistent total assignment.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc6a-ps-gz) p.30
- **definition** ([pf6a](https://spin-arb.github.io/knuth-fascicles/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/works/pf6a/7.2.2.2/), p. 1 (draft pagination); observed): Given a Boolean formula in conjunctive normal form (an AND of ORs), decide whether some assignment makes it 1; F of (1) is satisfied by x1x2x3 = 001, and adding the clause excluding 001 gives the unsatisfiable G of (2).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc6a-ps-gz) p.1
- **definition** ([pf6a](https://spin-arb.github.io/knuth-fascicles/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/works/pf6a/7.2.2.2/), p. 2 (draft pagination); observed): Literals are variables v or complements ~v; |l| is l's variable; l is positive if |l| = l, else negative; literals are distinct if l != l', strictly distinct if |l| != |l'|. Clauses are sets of literals and formulas sets of clauses, written in shorthand like 1~2 for (x1 v ~x2) (eq. (3)).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc6a-ps-gz) p.2
- **definition** ([pf6a](https://spin-arb.github.io/knuth-fascicles/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/works/pf6a/7.2.2.2/), p. 3 (draft pagination); observed): kSAT restricts clauses to length \<= k (3SAT for k = 3); clauses of length 1, 2, 3 are unit, binary, ternary; the empty clause has length 0 and is unsatisfiable. A k-clause equals two (k+1)-clauses with a new variable, so kSAT may assume length exactly k; tautological clauses (containing v and ~v) are dropped, so input clauses have strictly distinct literals.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc6a-ps-gz) p.3
- **assumption** ([pf6a](https://spin-arb.github.io/knuth-fascicles/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/works/pf6a/7.2.2.2/), p. 27 (draft pagination); observed): 3SAT is the 'poster child' of NP-completeness: every problem in NP (yes/no questions of size N whose affirmative answers are checkable in N^O(1) steps) can be recast as an equivalent 3SAT instance without great growth (to be shown in Section 7.9).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc6a-ps-gz) p.27

### How it works

- **construction** ([pf6a](https://spin-arb.github.io/knuth-fascicles/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/works/pf6a/7.2.2.2/), p. 28 (draft pagination); observed): Standard internal encoding used by all the algorithms of the section: variable xk has literals 2k (xk) and 2k+1 (~xk), so ~l = l XOR 1 and |l| = l \>\> 1; with variables x1...xn the 2n literals occupy 2 \<= l \<= 2n+1 (eq. (57)).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc6a-ps-gz) p.28

### Results

- **theorem** ([pf6a](https://spin-arb.github.io/knuth-fascicles/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/works/pf6a/7.2.2.2/), p. 27 (draft pagination); observed): F is satisfiable iff F|L is the empty set of clauses for some set L of strictly distinct literals; such an L satisfies every clause of F. An instance containing the empty clause is unsatisfiable; the empty instance is trivially satisfiable.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc6a-ps-gz) p.27
- **theorem** ([pf6a](https://spin-arb.github.io/knuth-fascicles/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/works/pf6a/7.2.2.2/), p. 2 (draft pagination); observed): Covering view: F on x1..xn is satisfiable iff some set of n literals meets every clause of F and of Tn = {1~1, ..., n~n} (eq. (4)); equivalently iff F is covered by a strictly distinct set of literals.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc6a-ps-gz) p.2
- **theorem** ([pf6a](https://spin-arb.github.io/knuth-fascicles/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/works/pf6a/7.2.2.2/), p. 3 (draft pagination); observed): Complementing variables preserves satisfiability, so SAT is equivalent to choosing polarities that leave no all-negative clause; and F is unsatisfiable iff its complement (a DNF, eq. (5)) is a tautology, so SAT and TAUT are essentially the same problem (TAUT is coNP-complete, SAT NP-complete).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc6a-ps-gz) p.3

### Examples

- **example** ([pf6a](https://spin-arb.github.io/knuth-fascicles/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/works/pf6a/7.2.2.2/), p. 27 (draft pagination); observed): Summary of the example applications (run-in heading on p.26): graph colouring, integer factorization, hardware fault testing, machine learning, model checking and tomography all encode as clauses.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc6a-ps-gz) p.27

### Limitations

- **limitation** ([pf6a](https://spin-arb.github.io/knuth-fascicles/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/works/pf6a/7.2.2.2/), p. 35 (draft pagination); observed): Unsatisfiable instances are the better benchmarks: on satisfiable ones performance varies wildly because a solution may be hit by luck. The unsatisfiable family langford(4k+1), easy to refute by a parity argument (beginning of Chapter 7), is very hard for SAT solvers.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc6a-ps-gz) p.35

### History

- **history** ([pf6a](https://spin-arb.github.io/knuth-fascicles/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/works/pf6a/7.2.2.2/), p. 1 (draft pagination); observed): Knuth notes (footnote) that very few people believe P = NP (SIGACT News 43,2 (2012)), but himself suspects N^O(1) algorithms exist yet are unknowable.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc6a-ps-gz) p.1

## Where it is treated

| How | Section |
|---|---|
| defined | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/works/pf6a/7.2.2.2/) |
| defined | v4b [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/works/v4b/7.2.2.2/) |
| defined | v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/works/v4f6/7.2.2.2/) |
| occurs | pf8a [§7.2.2.4 Hamiltonian paths and cycles](https://spin-arb.github.io/knuth-fascicles/works/pf8a/7.2.2.4/) |
| occurs | pf9b [§7.2.2.8 A potpourri of puzzles](https://spin-arb.github.io/knuth-fascicles/works/pf9b/7.2.2.8/) |
| occurs | pf0b [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/works/pf0b/7.1.1/) |
| occurs | pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/works/pf5b/7.2.2/) |
| occurs | pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/works/pf7a/7.2.2.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → reduces-to | [Exact cover problem (XC)](https://spin-arb.github.io/knuth-fascicles/concepts/exact-cover-problem/) | (provisional) | judgement: listed as an application of SAT encodings (pf6a p.5, 'Exact covering'); direction recorded as exact cover encoded in SAT |
| ← solved by | [Algorithm 7.2.2.2A (Satisfiability by backtracking)](https://spin-arb.github.io/knuth-fascicles/concepts/algorithm-7-2-2-2a/) | (observed) | pf6a p.28 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc6a-ps-gz)) |
| ← solved by | [Algorithm 7.2.2.2B (Satisfiability by watching)](https://spin-arb.github.io/knuth-fascicles/concepts/algorithm-7-2-2-2b/) | (observed) | pf6a p.31 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc6a-ps-gz)) |
| ← solved by | [Algorithm 7.2.2.2C (Satisfiability by CDCL)](https://spin-arb.github.io/knuth-fascicles/concepts/algorithm-7-2-2-2c/) | (observed) | pf6a p.68 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc6a-ps-gz)) |
| ← solved by | [Algorithm 7.2.2.2D (Satisfiability by cyclic DPLL)](https://spin-arb.github.io/knuth-fascicles/concepts/algorithm-7-2-2-2d/) | (observed) | pf6a p.33 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc6a-ps-gz)) |
| ← solved by | [Algorithm 7.2.2.2I (Satisfiability by clause learning; Cook's Method I)](https://spin-arb.github.io/knuth-fascicles/concepts/algorithm-7-2-2-2i/) | (observed) | pf6a p.61 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc6a-ps-gz)) |
| ← solved by | [Algorithm 7.2.2.2L (Satisfiability by DPLL with lookahead)](https://spin-arb.github.io/knuth-fascicles/concepts/algorithm-7-2-2-2l/) | (observed) | pf6a p.38 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc6a-ps-gz)) |
| ← solved by | [Algorithm 7.2.2.2P (Satisfiability by random walk)](https://spin-arb.github.io/knuth-fascicles/concepts/algorithm-7-2-2-2p/) | (observed) | pf6a p.77 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc6a-ps-gz)) |
| ← solved by | [Algorithm 7.2.2.2S (Survey propagation)](https://spin-arb.github.io/knuth-fascicles/concepts/algorithm-7-2-2-2s/) | (observed) | pf6a p.93 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc6a-ps-gz)) |
| ← solved by | [Algorithm 7.2.2.2W (WalkSAT)](https://spin-arb.github.io/knuth-fascicles/concepts/algorithm-7-2-2-2w/) | (observed) | pf6a p.79 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc6a-ps-gz)) |
| ← approached by | [Autarky](https://spin-arb.github.io/knuth-fascicles/concepts/autarky/) | (observed) | pf6a p.44 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc6a-ps-gz)) |
| ← reduced from | [Bounded model checking](https://spin-arb.github.io/knuth-fascicles/concepts/bounded-model-checking/) | (observed) | pf6a pp.16-17 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc6a-ps-gz)) |
| ← approached by | [Cardinality constraints as clauses (Sinz and Bailleux-Boufkhad encodings)](https://spin-arb.github.io/knuth-fascicles/concepts/cardinality-constraint-clauses/) | (observed) | pf6a p.8 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc6a-ps-gz)) |
| ← approached by | [Clause learning (conflict analysis)](https://spin-arb.github.io/knuth-fascicles/concepts/clause-learning/) | (observed) | pf6a p.62-63 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc6a-ps-gz)) |
| ← reduced from | [Commafree codes](https://spin-arb.github.io/knuth-fascicles/concepts/commafree-code/) | (observed) | pf5b:7.2.2 exercise 46, answer p.43: the one-word-per-class question is encoded in CNF and given to Algorithm 7.2.2.2C ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc5b-ps-gz)) |
| ← approached by | [Conflict-driven clause learning (CDCL)](https://spin-arb.github.io/knuth-fascicles/concepts/conflict-driven-clause-learning/) | (observed) | pf6a p.62 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc6a-ps-gz)) |
| ← reduced from | [Constraint satisfaction problem (CSP)](https://spin-arb.github.io/knuth-fascicles/concepts/constraint-satisfaction-problem/) | (observed) | pf7a p.39 (any CSP can be formulated as SAT) ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc7a-ps-gz)) |
| ← required by | [Translating CSP to SAT (domain encodings)](https://spin-arb.github.io/knuth-fascicles/concepts/csp-sat-translation/) | (observed) | pf7a p.39 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc7a-ps-gz)) |
| ← reduced from | [Digital tomography (binary image reconstruction from projections)](https://spin-arb.github.io/knuth-fascicles/concepts/digital-tomography/) | (observed) | pf6a p.26 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc6a-ps-gz)) |
| ← reduced from | [Learning a short DNF from examples by SAT](https://spin-arb.github.io/knuth-fascicles/concepts/dnf-learning-clauses/) | (observed) | pf6a pp.14-16 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc6a-ps-gz)) |
| ← approached by | [DPLL algorithm (SAT by partial assignment and backtracking)](https://spin-arb.github.io/knuth-fascicles/concepts/dpll-procedure/) | (observed) | pf6a p.32 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc6a-ps-gz)) |
| ← reduced from | [Enigma machine](https://spin-arb.github.io/knuth-fascicles/concepts/enigma-machine/) | (provisional) | pf9b p.9 margin index hints: SAT solver |
| ← reduced from | [Exact cover problem (XC)](https://spin-arb.github.io/knuth-fascicles/concepts/exact-cover-problem/) | (provisional) | pf9b p.9 margin index hints: exact cover problem; XC problem; SAT solver |
| ← reduced from | [Factoring as SAT (factor_fifo, factor_lifo, factor_rand)](https://spin-arb.github.io/knuth-fascicles/concepts/factoring-clauses/) | (observed) | pf6a pp.8-10 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc6a-ps-gz)) |
| ← reduced from | [Graph colouring as SAT](https://spin-arb.github.io/knuth-fascicles/concepts/graph-coloring-clauses/) | (observed) | pf6a p.6 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc6a-ps-gz)) |
| ← reduced from | [Hamiltonian path and cycle problems](https://spin-arb.github.io/knuth-fascicles/concepts/hamiltonian-cycle-problem/) | (observed) | pf8a:7.2.2.4 p.37 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc8a-ps-gz)) subsection 'SAT encodings' |
| ← reduced from | [Langford clauses langford(n) and langford'(n)](https://spin-arb.github.io/knuth-fascicles/concepts/langford-clauses/) | (observed) | pf6a pp.5-6 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc6a-ps-gz)) |
| ← approached by | [Lookahead (for SAT branching)](https://spin-arb.github.io/knuth-fascicles/concepts/lookahead-sat-solving/) | (observed) | pf6a p.39-40 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc6a-ps-gz)) |
| ← reduced from | [Mutual exclusion protocols (Alice and Bob; Dijkstra, Peterson)](https://spin-arb.github.io/knuth-fascicles/concepts/mutual-exclusion-protocol/) | (observed) | pf6a pp.21-24 via bounded model checking ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc6a-ps-gz)) |
| ← reduced from | [Potent set of relations](https://spin-arb.github.io/knuth-fascicles/concepts/potent-relation-set/) | (provisional) | judgement on pf7a p.90: 3SAT reduces to CSP(S) through gadgets; the relation records the reduction's direction loosely |
| ← specialised by | [Random k-SAT](https://spin-arb.github.io/knuth-fascicles/concepts/random-k-sat/) | (observed) | pf6a p.47 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc6a-ps-gz)) |
| ← approached by | [Reluctant doubling (Luby-Sinclair-Zuckerman restart sequence)](https://spin-arb.github.io/knuth-fascicles/concepts/reluctant-doubling/) | (observed) | pf6a p.81 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc6a-ps-gz)) |
| ← analysed by | [Resolution refutation (proof of unsatisfiability by resolution)](https://spin-arb.github.io/knuth-fascicles/concepts/resolution-refutation/) | (observed) | pf6a pp.55-59 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc6a-ps-gz)) |
| ← approached by | [Resolution (inference rule on clauses)](https://spin-arb.github.io/knuth-fascicles/concepts/resolution-rule/) | (observed) | pf6a p.60 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc6a-ps-gz)) |
| ← exemplified by | [Rivest's clauses R and R' (SAT test cases)](https://spin-arb.github.io/knuth-fascicles/concepts/rivest-clauses/) | (observed) | pf6a p.4 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc6a-ps-gz)) |
| ← approached by | [Certificate of unsatisfiability (reverse unit propagation)](https://spin-arb.github.io/knuth-fascicles/concepts/rup-certificate/) | (observed) | pf6a p.69 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc6a-ps-gz)) |
| ← analysed by | [Satisfiability threshold (phase transition of random k-SAT)](https://spin-arb.github.io/knuth-fascicles/concepts/sat-threshold/) | (observed) | pf6a p.51 (hardness near the threshold) ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc6a-ps-gz)) |
| ← reduced from | [Single-stuck-at fault testing by SAT (ATPG)](https://spin-arb.github.io/knuth-fascicles/concepts/stuck-at-fault-testing/) | (observed) | pf6a pp.12-13 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc6a-ps-gz)) |
| ← approached by | [Survey propagation](https://spin-arb.github.io/knuth-fascicles/concepts/survey-propagation/) | (observed) | pf6a p.90-91 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc6a-ps-gz)) |
| ← approached by | [Tseytin encoding of a Boolean chain](https://spin-arb.github.io/knuth-fascicles/concepts/tseytin-encoding/) | (observed) | pf6a p.9 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc6a-ps-gz)) |
| ← specialised by | [2SAT](https://spin-arb.github.io/knuth-fascicles/concepts/two-sat/) | (observed) | pf6a p.51 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc6a-ps-gz)) |
| ← approached by | [Unit propagation](https://spin-arb.github.io/knuth-fascicles/concepts/unit-propagation/) | (observed) | pf6a p.31 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc6a-ps-gz)) |
| ← reduced from | [Van der Waerden numbers W(j,k) and the clauses waerden(j,k;n)](https://spin-arb.github.io/knuth-fascicles/concepts/van-der-waerden-number/) | (observed) | pf6a pp.4-5: waerden(j,k;n) encodes the existence question as SAT ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc6a-ps-gz)) |
| ← approached by | [Watched literals (lazy clause data structure)](https://spin-arb.github.io/knuth-fascicles/concepts/watched-literals/) | (observed) | pf6a p.30 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc6a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all4a-pre.ps.gz:267`](https://spin-arb.github.io/knuth-fascicles/errata/#all4a-pre-ps-gz-267) | [v4a](https://spin-arb.github.io/knuth-fascicles/works/v4a/) | p. 542, replacement for lines 5{8 of answer 39 | answer | Lines 5-8 of answer 39 are replaced by clauses expressing y = l op r for each gate, plus a clause forcing f = 1. | (observed) |
| [`all4a-pre.ps.gz:270`](https://spin-arb.github.io/knuth-fascicles/errata/#all4a-pre-ps-gz-270) | [v4a](https://spin-arb.github.io/knuth-fascicles/works/v4a/) | p. 544, append new sentence to the last line | new-text | A sentence on page 544 notes that the number of t variables can be reduced as in exercise 7.2.2.2-12. | (observed) |
| [`all4a-pre.ps.gz:64`](https://spin-arb.github.io/knuth-fascicles/errata/#all4a-pre-ps-gz-64) | [v4a](https://spin-arb.github.io/knuth-fascicles/works/v4a/) | p. 56, lines 4 and 5 after (31) | cross-ref | A forward reference to Section 7.9 is replaced by an example reference to Section 7.2.2.2 (satisfiability). | (observed) |
| [`all4a-pre.ps.gz:65`](https://spin-arb.github.io/knuth-fascicles/errata/#all4a-pre-ps-gz-65) | [v4a](https://spin-arb.github.io/knuth-fascicles/works/v4a/) | p. 56, rearrangement of (32) | math | The eight clauses of display (32) are rearranged, and first seven on line -2 becomes last seven. | (observed) |
| [`err4b.textxt:69`](https://spin-arb.github.io/knuth-fascicles/errata/#err4b-textxt-69) | [v4b](https://spin-arb.github.io/knuth-fascicles/works/v4b/) | p. 187, line $-8$ | wording | Names the clauses dealt with as k-clauses. | (observed) |
| [`err4b.textxt:203`](https://spin-arb.github.io/knuth-fascicles/errata/#err4b-textxt-203) | [v4b](https://spin-arb.github.io/knuth-fascicles/works/v4b/) | p. 551, replacement for the opening lines of answer 17 | answer | Replaces the opening of answer 17 with an explicit clause encoding (colour variables, cardinality constraints via the text's equations), unit clauses for the clique, and a binary search on r. | (observed) |
| [`err4b.textxt:223`](https://spin-arb.github.io/knuth-fascicles/errata/#err4b-textxt-223) | [v4b](https://spin-arb.github.io/knuth-fascicles/works/v4b/) | p. 635, replacement for the first paragraph of answer 436 | answer | Replaces the first paragraph of answer 436 with a six-part clause encoding of a finite automaton's runs, using state variables q_k and transition variables t_kaq. | (observed) |
| [`err4f0.textxt:21`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f0-textxt-21) | [v4f0](https://spin-arb.github.io/knuth-fascicles/works/v4f0/) | p. 33, new {\eq(60)} to match {\eq(57)} better | math | Adds a new displayed formula (60), a set of exclusive-or and clause constraints arranged to parallel the earlier formula (57). | (observed) |
| [`err4f0.textxt:30`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f0-textxt-30) | [v4f0](https://spin-arb.github.io/knuth-fascicles/works/v4f0/) | p. 44, in exercise 119 because of the new {\eq(60)} | math | A literal in the exercise's clause is changed (x3 to x4) to agree with the new formula (60). | (observed) |
| [`err4f6.textxt:77`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f6-textxt-77) | [v4f6](https://spin-arb.github.io/knuth-fascicles/works/v4f6/) | p. 150, replacement for exercise 204 | new-exercise | Replaces exercise 204 (rating 28): any set of m ternary clauses can be mechanically transformed into an equally numerous-in-solutions ternary set on O(m) variables with each variable occurring at most four times, in three guided parts. | (observed) |
| [`err4f6.textxt:78`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f6-textxt-78) | [v4f6](https://spin-arb.github.io/knuth-fascicles/works/v4f6/) | p. 150, replacement for exercise 205 | new-exercise | Replaces exercise 205 (rating 26): defines a combination of clause sets via a new splitting variable that preserves unsatisfiability, then asks for 16 unsatisfiable ternary clauses on 15 variables with at most four occurrences each, and an unsatisfiable 4SAT instance with at most five. | (observed) |
| [`err4f6.textxt:137`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f6-textxt-137) | [v4f6](https://spin-arb.github.io/knuth-fascicles/works/v4f6/) | p. 223, replacement for answer 204{(b,c,d)} | answer | Replaces parts (b)-(d) of answer 204 to fit the new exercise 204: E. Wynn's 44 ternary clauses on 35 variables forced all-false, and how to use them. | (observed) |
| [`err4f6.textxt:138`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f6-textxt-138) | [v4f6](https://spin-arb.github.io/knuth-fascicles/works/v4f6/) | p. 223, and 224, replacement for answer 205 | answer | Replaces answer 205 to fit the new exercise 205: a sequence of combined clause sets built from the empty clause, with the new variable put into the four shortest clauses, giving the requested instance. | (observed) |
| [`err4f6.textxt:15`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f6-textxt-15) | [v4f6](https://spin-arb.github.io/knuth-fascicles/works/v4f6/) | p. 3, line $-11$ | wording | Says a binary clause 'can be replaced by' two ternary clauses rather than 'is equivalent to' them. | (observed) |
| [`err4f6.textxt:16`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f6-textxt-16) | [v4f6](https://spin-arb.github.io/knuth-fascicles/works/v4f6/) | p. 3, line $-9$ | wording | Says a k-ary clause is equivalent to the AND of two (k+1)-ary clauses, making the conjunction explicit. | (observed) |
| [`err4f7.textxt:35`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f7-textxt-35) | [v4f7](https://spin-arb.github.io/knuth-fascicles/works/v4f7/) | p. 48, replacement for lines 8--10 | math | Replaces lines 8-10 of page 48 with a corrected count of preclusion clauses and a revised display (86) of the two extra clauses in a SAT encoding of a general relation. | (observed) |
| [`err4f7.textxt:233`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f7-textxt-233) | [v4f7](https://spin-arb.github.io/knuth-fascicles/works/v4f7/) | p. 210, line 4 | math | Corrects the first literal index of a clause on line 4 of page 210 (v_1 becomes v_0). | (observed) |
| [`err4f7.textxt:234`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f7-textxt-234) | [v4f7](https://spin-arb.github.io/knuth-fascicles/works/v4f7/) | p. 210, in answer 241 | math | Corrects a clause and two index sets in the last three lines of answer 241; the head's date is printed as (226.09.13), read as 2026-09-13. | (observed) |
| [`err4f7.textxt:331`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f7-textxt-331) | [v4f7](https://spin-arb.github.io/knuth-fascicles/works/v4f7/) | p. 285, more for that new section | answer | Adds a supplementary answer for exercise 211: Li's 6-universal graph on 14 vertices, found with the SAT solver Kissat, listed edge by edge. | (provisional) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [wikidata-oeis-7-2-2-backtracking](https://spin-arb.github.io/knuth-fascicles/research/crosswalk/wikidata-oeis-7-2-2-backtracking/) | `research/crosswalk/wikidata-oeis-7-2-2-backtracking/` | 5 observation, 1 obstruction | 7 |
| [pf6a-sat-applications](https://spin-arb.github.io/knuth-fascicles/research/inventory/pf6a-sat-applications/) | `research/inventory/pf6a-sat-applications/` | 5  | 3 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/classifications/msc2020/) | [`68R07`](https://zbmath.org/classification/?q=cc%3A68R07) Computational aspects of satisfiability | broader external class | (observed) | code and label 'Computational aspects of satisfiability' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading) corrected exactMatch to broadMatch: exactMatch breaks the MSC vocabulary rule (a concept is narrower than its subject class); 68R07 covers all computational aspects of satisfiability, wider than the decision problem of p.28; further reading 2026-12-08, [`research/crosswalk/prefascicle-corrections-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-corrections-second-reader:) code and label 'Computational aspects of satisfiability' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched 2026-12-08, digest checked); read on pf6a ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc6a-ps-gz), sha256 a2004921…, digest checked) p.1: p.1 states the problem: can a Boolean formula in conjunctive normal form be satisfied; 68R07 covers all computational aspects of satisfiability, broader than the decision problem; match agreed by this further reader, so the placement now has two readers; match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/classifications/msc2020/) | [`03B05`](https://zbmath.org/classification/?q=cc%3A03B05) Classical propositional logic | related | (observed) | code and label 'Classical propositional logic' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p28, match agreed |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/classifications/acm-ccs-2012/) | `10010583.10010717.10010721.10010727` | broader external class | (observed) | concept 'Hardware → Hardware validation → Functional verification → Theorem proving and SAT solving' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p28, match agreed |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/classifications/acm-ccs-2012/) | `10003752.10003790.10003794` | broader external class | (observed) | concept 'Theory of computation → Logic → Automated reasoning' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p28, match agreed |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/classifications/wikipedia/) | [`en:Boolean_satisfiability_problem`](https://en.wikipedia.org/wiki/Boolean_satisfiability_problem) | exact match | (observed) | title judgement; verify the article exists and matches; match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): page 'Boolean satisfiability problem' is an article, not a redirect, with wikibase_item=Q875276 (Wikipedia pageprops 2026-12-08, [`research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/classifications/wikidata/) | [`Q875276`](https://www.wikidata.org/wiki/Q875276) | exact match | (observed) | Wikidata item 'boolean satisfiability problem' (problem of determining if a Boolean formula could be made true), enwiki sitelink en:Boolean_satisfiability_problem, fetched from Special:EntityData rev 2572851062 2026-12-08T00:39:59Z ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); match strength is a classification judgement: item of the record's en:Boolean_satisfiability_problem facet (exactMatch); second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): item 'boolean satisfiability problem' (problem of determining if a Boolean formula could be made true), enwiki sitelink Boolean satisfiability problem, not a redirect, re-read through the Wikidata Query Service 2026-12-08 ([`research/crosswalk/prefascicle-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
