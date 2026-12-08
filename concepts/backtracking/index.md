# Backtrack programming

> Systematic generation of all sequences x1...xn satisfying a property Pn, by extending a partial sequence one component at a time and abandoning (cutting off) a prefix as soon as an intermediate property Pl fails, then undoing the last choice and trying the next. The search traverses the backtrack tr

Source page: https://spin-arb.github.io/knuth-fascicles/concepts/backtracking/

Concept `backtracking`, type technique.

# Backtrack programming

Systematic generation of all sequences x1...xn satisfying a property Pn, by extending a partial sequence one component at a time and abandoning (cutting off) a prefix as soon as an intermediate property Pl fails, then undoing the last choice and trying the next. The search traverses the backtrack tree depth-first using memory proportional to its depth; Section 7.2.2 frames 7.2.2.1-7.2.2.9.

- **Record**: `backtracking` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/backtracking.toml))
- **Type**: technique
- **Aliases**: backtrack, backtrack search, Tatonniren (Gauss)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf5b](https://spin-arb.github.io/knuth-fascicles/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/works/pf5b/7.2.2/), p. 2 (draft pagination); observed): Problem form: find all x1x2...xn with Pn(x1,...,xn) true, each xk drawn from a given finite domain Dk of integers. Backtracking needs cutoff properties Pl(x1,...,xl), 0 \<= l \< n, with P0() true.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc5b-ps-gz) p.2
- **assumption** ([pf5b](https://spin-arb.github.io/knuth-fascicles/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/works/pf5b/7.2.2/), p. 2 (draft pagination); observed): Two requirements on the cutoffs: (monotonicity) Pl+1(x1,...,xl+1) implies Pl(x1,...,xl); (incrementality) Pl is cheap to test once Pl-1 is known to hold. Monotonicity is what makes it safe to discard every extension of a prefix whose Pl fails.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc5b-ps-gz) p.2 (two displayed conditions)

### How it works

- **method** ([pf5b](https://spin-arb.github.io/knuth-fascicles/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/works/pf5b/7.2.2/), p. 4 (draft pagination); observed): Downdating usually undoes the updates of the move being retracted in reverse order; independent updates can be undone in any order.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc5b-ps-gz) pp.4-5
- **method** ([pf5b](https://spin-arb.github.io/knuth-fascicles/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/works/pf5b/7.2.2/), p. 10 (draft pagination); observed): Dynamic ordering: a node need not branch on x(l+1) next; each node may choose which variable to branch on (and the order of its values) from the current state, recording the chosen variable and value as a 'move' in a per-level frame. Branching on the variable with fewest remaining choices is the 'minimum remaining values' idea credited to Golomb and Baumert (1965).
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc5b-ps-gz) pp.10-11, 26
- **method** ([pf5b](https://spin-arb.github.io/knuth-fascicles/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/works/pf5b/7.2.2/), p. 10 (draft pagination); observed): Lookahead: rule out values that a current choice already makes impossible, before they are tried, so failure is detected before a bad choice rather than after it (illustrated on commafree codes, where choosing one codeword excludes whole prefix/suffix families).
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc5b-ps-gz) p.10
- **method** ([pf5b](https://spin-arb.github.io/knuth-fascicles/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/works/pf5b/7.2.2/), p. 24 (draft pagination); observed): Factoring: if Pn = G(x1..xk) AND H(xk+1..xn) with no shared variables, the backtrack tree has size about the product of the two subtrees' sizes even with dynamic ordering; solving G and H separately costs only the sum. More generally, solutions of homomorphic-image subproblems (relaxations) may be combined and lifted to solutions of the whole.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc5b-ps-gz) pp.24-25
- **method** ([pf5b](https://spin-arb.github.io/knuth-fascicles/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/works/pf5b/7.2.2/), p. 27 (draft pagination); observed): Recursive form try(l): visit if l \> n, else for each x in Dl satisfying Pl call try(l+1). Knuth prefers the iterative Algorithm 7.2.2B because efficiency comes from explicit updating and downdating of auxiliary data at level changes, which recursion hides.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc5b-ps-gz) exercise 5 p.27; answer p.36
- **construction** ([pf5b](https://spin-arb.github.io/knuth-fascicles/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/works/pf5b/7.2.2/), p. 2 (draft pagination); observed): All the basic patterns of 7.2.1 (n-tuples, permutations, combinations, integer partitions, set partitions, nested parentheses) can be cast as domains Dk with cutoff properties Pl.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc5b-ps-gz) p.2, exercise 1 (p.27)
- **construction** ([pf5b](https://spin-arb.github.io/knuth-fascicles/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/works/pf5b/7.2.2/), p. 27 (draft pagination); observed): Encodings of 7.2.1's patterns: permutations Dk = {1..n}, Pl = all distinct; combinations of n out of N, Dk = {1..N+1-k}, Pl = 'x1 \> ... \> xl'; set partitions as restricted growth strings, Dk = {0..k-1}, Pl = each new value at most one more than the previous maximum; nested parentheses by the positions of left parentheses, Dk = {1..2k-1}, increasing.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc5b-ps-gz) exercise 1 p.27; answer p.36

### Cost and measurements

- **cost** ([pf5b](https://spin-arb.github.io/knuth-fascicles/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/works/pf5b/7.2.2/), p. 2 (draft pagination); observed): Memory is small (one partial sequence plus whatever state the cutoff tests keep) even when the number of solutions is huge; time is the sum of per-node costs over the backtrack tree, which can be estimated in advance by Monte Carlo (Algorithm 7.2.2E).
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc5b-ps-gz) pp.2, 18-21

### Examples

- **example** ([pf5b](https://spin-arb.github.io/knuth-fascicles/works/pf5b/) [§7.2.2, exercises](https://spin-arb.github.io/knuth-fascicles/works/pf5b/7.2.2/exercises/), p. 32 (draft pagination); observed): Factoring by hand: a four-disk rotating sum puzzle (Fool's Disk) splits into successive conditions on ray sums, reducing 8^3 trials to 2^3 + 2^3 + 2^3; a nine-card sum puzzle (Royal Aquarium Thirteen) is solved through its mod-2 image and row/column symmetries.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc5b-ps-gz) exercise 66 p.32; answer p.47
- **example** ([pf5b](https://spin-arb.github.io/knuth-fascicles/works/pf5b/) [§7.2.2, exercises](https://spin-arb.github.io/knuth-fascicles/works/pf5b/7.2.2/exercises/), p. 33 (draft pagination); observed): Self-referential questionnaire (D. R. Woods' twenty questions): each answer constrains a Boolean grading; backtracking with simple propagation and deferred checking of hard questions proves no perfect score in 52,859 nodes (3.4 megamems) and finds the three score-19 answer lists.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc5b-ps-gz) exercise 71 p.33; answer p.49
- **example** ([pf5b](https://spin-arb.github.io/knuth-fascicles/works/pf5b/) [§7.2.2, exercises](https://spin-arb.github.io/knuth-fascicles/works/pf5b/7.2.2/exercises/), p. 34 (draft pagination); observed): Generating all n-vertex connected subsets containing v (Algorithm R in the answer): extends a canonical breadth-first listing, using per-vertex tag counts so that rejected vertices stay excluded until an earlier decision changes; run from each vertex in turn (excluding earlier vertices) it counts the connected n-cell subsets of the n x n grid, i.e. n-omino placements: 1, 4, 22, 113, 571, 2816, 13616, 64678, 302574 for n = 1..9.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc5b-ps-gz) exercise 75 p.34; answer p.51
- **example** ([pf5b](https://spin-arb.github.io/knuth-fascicles/works/pf5b/) [§7.2.2, exercises](https://spin-arb.github.io/knuth-fascicles/works/pf5b/7.2.2/exercises/), p. 35 (draft pagination); observed): Counting playable pipe-organ sounds: the pipe functions are monotone in the console inputs (usable as cutoffs), couplers can be simulated, and the problem factors into three independent divisions whose generating functions multiply, Q(z) = P(z) S(z) G(z); e.g. Q1 = 700 of 812 single pipes, Q811 = 12.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc5b-ps-gz) exercise 79 p.35; answer p.52

### History

- **history** ([pf5b](https://spin-arb.github.io/knuth-fascicles/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/works/pf5b/7.2.2/), p. 25 (draft pagination); observed): Named 'backtrack' by R. J. Walker in the 1950s (Proc. Symp. Applied Math 10, 1960, 91-94, which gave Algorithm W in machine form). Gauss (letter to Schumacher, 27 Sep 1850) described finding all 8-queens solutions this way ('Tatonniren'); traces appear in James Bernoulli's 17th-century solution of 'Tot tibi sunt dotes'. Golomb and Baumert (JACM 12, 1965) formulated the general problem, lookahead and fewest-choices ordering; Balas (1965) and Geoffrion's 'implicit enumeration' (1967) applied it to integer programming; Gaschnig (1979) introduced backmarking and backjumping.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc5b-ps-gz) pp.25-26
- **history** ([pf5b](https://spin-arb.github.io/knuth-fascicles/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/works/pf5b/7.2.2/), p. 25 (draft pagination); observed): Backtrack trees traverse in depth-first order, the graph exploration that Lucas (1882) credited to Tremaux. Disjoint subtrees are independent, so backtracking parallelises with little communication (Lehmer 1964 load balancing; Finkel and Manber 1987). Alekhnovich et al. (Computational Complexity 20, 2011) define priority branching trees to prove lower bounds on what backtrack programs can do.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc5b-ps-gz) pp.25-26

## Where it is treated

| How | Section |
|---|---|
| defined | pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/works/pf5b/7.2.2/) |
| defined | v4f5 [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/works/v4f5/7.2.2/) |
| defined | v4b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/works/v4b/7.2.2/) |
| occurs | pf8a [§7.2.2.4 Hamiltonian paths and cycles](https://spin-arb.github.io/knuth-fascicles/works/pf8a/7.2.2.4/) |
| occurs | pf9b [§7.2.2.8 A potpourri of puzzles](https://spin-arb.github.io/knuth-fascicles/works/pf9b/7.2.2.8/) |
| occurs | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/works/pf5c/7.2.2.1/) |
| occurs | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/works/pf6a/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Backtrack tree (search tree) and its profile](https://spin-arb.github.io/knuth-fascicles/concepts/backtrack-tree/) | (observed) | pf5b:7.2.2 p.3 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc5b-ps-gz)) |
| → applied-to | [n queens problem](https://spin-arb.github.io/knuth-fascicles/concepts/n-queens-problem/) | (observed) | pf5b:7.2.2 pp.3-6 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc5b-ps-gz)) |
| → applied-to | [Langford pairs](https://spin-arb.github.io/knuth-fascicles/concepts/langford-pairs/) | (observed) | pf5b:7.2.2 pp.6-8 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc5b-ps-gz)) |
| → applied-to | [Word rectangles](https://spin-arb.github.io/knuth-fascicles/concepts/word-rectangle/) | (observed) | pf5b:7.2.2 pp.8-9 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc5b-ps-gz)) |
| → applied-to | [Commafree codes](https://spin-arb.github.io/knuth-fascicles/concepts/commafree-code/) | (observed) | pf5b:7.2.2 pp.9-18 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc5b-ps-gz)) |
| → applied-to | [Polyominoes (and their packing as exact cover)](https://spin-arb.github.io/knuth-fascicles/concepts/polyomino/) | (observed) | pf5b:7.2.2 exercise 76, answer p.52: connected-subset generation counts polyomino placements ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc5b-ps-gz)) |
| ← implemented by | [Algorithm 7.2.2.1X (exact cover via dancing links)](https://spin-arb.github.io/knuth-fascicles/concepts/algorithm-7-2-2-1x/) | (observed) | pf5c:7.2.2.1 p.5 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc5c-ps-gz)): levels l with backtrack list x_0..x_T |
| ← implemented by | [Algorithm 7.2.2.2A (Satisfiability by backtracking)](https://spin-arb.github.io/knuth-fascicles/concepts/algorithm-7-2-2-2a/) | (observed) | pf6a p.27-28 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc6a-ps-gz)) |
| ← implemented by | [Algorithm 7.2.2.4H (All Hamiltonian cycles)](https://spin-arb.github.io/knuth-fascicles/concepts/algorithm-7-2-2-4h/) | (observed) | pf8a:7.2.2.4 p.11 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc8a-ps-gz)) subsection 'Searching exhaustively' |
| ← implemented by | [Algorithm 7.2.2.4W (Warnsdorf's rule)](https://spin-arb.github.io/knuth-fascicles/concepts/algorithm-7-2-2-4w/) | (provisional) | programs.html entry BACK-WARNSDORF ([programs.html](https://spin-arb.github.io/knuth-fascicles/sources/#src-programs-html)) and pf8a:7.2.2.4 p.iv pair W with that program; but the printed steps W1-W7 (p.7) make one greedy pass in linear time with no backtracking, so the relation holds of the program's name, not of Algorithm W as printed (second reading 2026-12-07) |
| ← implemented by | [Algorithm 7.2.2.8P (Perfect digital invariants)](https://spin-arb.github.io/knuth-fascicles/concepts/algorithm-7-2-2-8p/) | (observed) | read on pf9b ([fasc9b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc9b-ps-gz), sha256 d8ebee21…) p.12: the method is introduced as 'a nice backtrack algorithm' (choose x_m, then x_(m-1), ..., ruling out bad cases early) and stated as Algorithm P on p.13 (second reading 2026-12-08, [`research/crosswalk/pf0b-pf9b-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0b-pf9b-facets-second-reader); first reading: pf9b p.12 margin index hints: backtrack algorithm) |
| ← implemented by | [Algorithm 7.2.2B (Basic backtrack)](https://spin-arb.github.io/knuth-fascicles/concepts/algorithm-7-2-2b/) | (observed) | pf5b:7.2.2 p.2 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc5b-ps-gz)); pf8a:7.2.2.4 p.37 cites Algorithm 7.2.2B ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc8a-ps-gz)) |
| ← implemented by | [Algorithm 7.2.2C (Four-letter commafree codes)](https://spin-arb.github.io/knuth-fascicles/concepts/algorithm-7-2-2c/) | (observed) | pf5b:7.2.2 pp.16-18 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc5b-ps-gz)) |
| ← implemented by | [Algorithm 7.2.2L (Langford pairs)](https://spin-arb.github.io/knuth-fascicles/concepts/algorithm-7-2-2l/) | (observed) | pf5b:7.2.2 pp.6-7 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc5b-ps-gz)) |
| ← implemented by | [Algorithm 7.2.2W (Walker's backtrack)](https://spin-arb.github.io/knuth-fascicles/concepts/algorithm-7-2-2w/) | (observed) | pf5b:7.2.2 p.5 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc5b-ps-gz)) |
| ← required by | [Backtrack tree (search tree) and its profile](https://spin-arb.github.io/knuth-fascicles/concepts/backtrack-tree/) | (observed) | pf5b:7.2.2 p.3 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc5b-ps-gz)) |
| ← required by | [Branch and bound](https://spin-arb.github.io/knuth-fascicles/concepts/branch-and-bound/) | (observed) | pf5c:7.2.2.1 p.54 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc5c-ps-gz)): the cutoff is applied inside a backtrack search |
| ← exemplified by | [Commafree codes](https://spin-arb.github.io/knuth-fascicles/concepts/commafree-code/) | (observed) | pf5b:7.2.2 pp.9-18 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc5b-ps-gz)) |
| ← required by | [Constraint satisfaction problem (CSP)](https://spin-arb.github.io/knuth-fascicles/concepts/constraint-satisfaction-problem/) | (observed) | pf7a p.38, p.50 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc7a-ps-gz)) |
| ← approached by | [Dancing links](https://spin-arb.github.io/knuth-fascicles/concepts/dancing-links/) | (observed) | pf5c:7.2.2.1 p.1 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc5c-ps-gz)): motivation is that backtrack algorithms must undo their changes |
| ← exemplified by | [Discrete dissections](https://spin-arb.github.io/knuth-fascicles/concepts/discrete-dissection/) | (observed) | programs.html entry BACK-DISSECT ([programs.html](https://spin-arb.github.io/knuth-fascicles/sources/#src-programs-html)) |
| ← specialised by | [DPLL algorithm (SAT by partial assignment and backtracking)](https://spin-arb.github.io/knuth-fascicles/concepts/dpll-procedure/) | (observed) | pf6a p.27-28 (backtracking applied to clauses) ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc6a-ps-gz)) |
| ← required by | [Dynamic ordering of choices](https://spin-arb.github.io/knuth-fascicles/concepts/dynamic-variable-ordering/) | (observed) | pf5b:7.2.2 pp.10-11 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc5b-ps-gz)) |
| ← exemplified by | [Langford pairs](https://spin-arb.github.io/knuth-fascicles/concepts/langford-pairs/) | (observed) | pf5b:7.2.2 pp.6-8 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc5b-ps-gz)) |
| ← specialised by | [Lookahead (for SAT branching)](https://spin-arb.github.io/knuth-fascicles/concepts/lookahead-sat-solving/) | (provisional) | judgement: the lookahead idea of Section 7.2.2 (pf5b p.10) specialised to clauses |
| ← exemplified by | [n queens problem](https://spin-arb.github.io/knuth-fascicles/concepts/n-queens-problem/) | (observed) | pf5b:7.2.2 pp.3-6 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc5b-ps-gz)) |
| ← approached by | [Progress reports and the completion estimate of a backtrack search](https://spin-arb.github.io/knuth-fascicles/concepts/progress-report/) | (observed) | pf5c:7.2.2.1 p.9 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc5c-ps-gz)) |
| ← required by | [Reversible memory: UNDO stack with stamping](https://spin-arb.github.io/knuth-fascicles/concepts/reversible-memory-stack/) | (observed) | pf5b:7.2.2 pp.15-16 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc5b-ps-gz)) |
| ← exemplified by | [Skeleton multiplication puzzles](https://spin-arb.github.io/knuth-fascicles/concepts/skeleton-multiplication-puzzle/) | (observed) | programs.html entry BACK-SKELETON ([programs.html](https://spin-arb.github.io/knuth-fascicles/sources/#src-programs-html)); pf9b:7.2.2.8 p.14 ([fasc9b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc9b-ps-gz)) |
| ← exemplified by | [The tot-tibi problem (Proteus verse enumeration)](https://spin-arb.github.io/knuth-fascicles/concepts/tot-tibi-problem/) | (observed) | pf4b:7.2.1.7 p.17: Bernoulli's derivation adhered to the backtrack method ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc4b-ps-gz)) |
| ← exemplified by | [Word rectangles](https://spin-arb.github.io/knuth-fascicles/concepts/word-rectangle/) | (observed) | pf5b:7.2.2 pp.8-9 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc5b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f6.textxt:14`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f6-textxt-14) | [v4f6](https://spin-arb.github.io/knuth-fascicles/works/v4f6/) | p. viii, line 5 | wording | The table of contents renames Section 7.2.2 from 'Basic Backtrack' to 'Backtrack Programming'. | (observed) |
| [`err4f6.textxt:60`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f6-textxt-60) | [v4f6](https://spin-arb.github.io/knuth-fascicles/works/v4f6/) | p. 121, lines $-15$ through $-13$ | history | Revises a comparison on page 121: the reference method becomes the backtrack method of exercise 7.2.2-21 instead of dancing links, and its timings change (7.2 to 4 teramems, 90 to 50 minutes). | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [oeis-facets-second-reader](https://spin-arb.github.io/knuth-fascicles/research/crosswalk/oeis-facets-second-reader/) | `research/crosswalk/oeis-facets-second-reader/` | 3 observation, 1 operation | 3 |
| [oeis-named-sequences](https://spin-arb.github.io/knuth-fascicles/research/crosswalk/oeis-named-sequences/) | `research/crosswalk/oeis-named-sequences/` | 5 gap, 1 observation, 1 lead | 4 |
| [printed-facets-second-reader: second reading of the facets on printed-work concepts](https://spin-arb.github.io/knuth-fascicles/research/crosswalk/printed-facets-second-reader/) | `research/crosswalk/printed-facets-second-reader/` | 3 observation, 1 counterexample, 1 obstruction | 2 |
| [concepts-backtracking](https://spin-arb.github.io/knuth-fascicles/research/inventory/concepts-backtracking/) | `research/inventory/concepts-backtracking/` | 2 observation, 1 operation, 1 obstruction, 1 conjecture | – |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/classifications/msc2020/) | [`68T20`](https://zbmath.org/classification/?q=cc%3A68T20) Problem solving in the context of artificial intelligence (heuristics, search strategies, etc.) | related | (observed) | MSC2020 'Problem solving in the context of artificial intelligence (heuristics, search strategies, etc.)'; code and label verified in [`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv) (msc2020); match strength is our judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) Combinatorics in computer science | broader external class | (observed) | MSC2020 'Combinatorics in computer science'; code and label verified in [`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv) (msc2020); match strength is our judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/classifications/wikidata/) | [`Q798554`](https://www.wikidata.org/wiki/Q798554) | exact match | (observed) | Wikidata search API 2026-12-04: label 'backtracking', description 'class of algorithm' ([`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv)); entity not pinned; match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (Wikidata Query Service 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wqs.json)), which gives 'backtracking \| class of algorithm'; match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/classifications/wikipedia/) | [`en:Backtracking`](https://en.wikipedia.org/wiki/Backtracking) | exact match | (observed) | title judgement; verify the article exists and matches; match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (Wikipedia pageprops 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wp-0.json)), which gives 'wikibase_item=Q798554'; match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/classifications/oeis/) | [`A272435`](https://oeis.org/A272435) | related | (observed) | entry name 'Number of n-ominoes in n X n grid (i.e., rookwise connected sets of n cells in a square...'; quoted terms compared with the entry data in [`research/crosswalk/oeis-named-sequences/data/oeis/s-polyomino-grid.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/oeis-named-sequences/data/oeis/s-polyomino-grid.json) (oeis.org JSON, sha256 4adb5abab284…, 2026-12-07): entry counts n-ominoes in the n x n grid (rookwise connected n-cell sets), n = 1..9; second reading 2026-12-07 ([`research/crosswalk/oeis-facets-second-reader/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/oeis-facets-second-reader/README.md)): the nine counts are printed in the answer to exercise 76 on pf5b p.52, not on p.34 (exercise 75, connected subsets), and equal A272435(1..9) in the oeisdata record (sha256 in [`research/crosswalk/oeis-facets-second-reader/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/oeis-facets-second-reader/authorities.tsv)); match strength is a classification judgement |
