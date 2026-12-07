# Binary decision diagram (BDD)

> A reduced, ordered binary decision dag for a Boolean function f(x1..xn): branch nodes (V, LO, HI) test variables in increasing index order down to the sinks FALSE and TRUE, no node has LO = HI and no two nodes share (V, LO, HI); every function has exactly one, whose nodes are the beads of its truth 

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/concepts/binary-decision-diagram/

Concept `binary-decision-diagram`, type data-structure.

# Binary decision diagram (BDD)

A reduced, ordered binary decision dag for a Boolean function f(x1..xn): branch nodes (V, LO, HI) test variables in increasing index order down to the sinks FALSE and TRUE, no node has LO = HI and no two nodes share (V, LO, HI); every function has exactly one, whose nodes are the beads of its truth table, and its size B(f) governs the cost of everything done with it.

- **Record**: `binary-decision-diagram` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/binary-decision-diagram.toml))
- **Type**: data-structure
- **Aliases**: BDD, ordered reduced BDD, OBDD, ROBDD, binary decision dag, binary-decision program

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/works/pf1b/7.1.4/), p. 1 (draft pagination); observed): A node is a triple (V, LO, HI): V indexes the variable tested, LO and HI point to nodes or to the sinks bottom (FALSE) and top (TRUE). Ordered: every arc from a branch on xi to a branch on xj has i \< j, so no variable is queried twice on a path. Reduced: LO != HI in every branch node, no two nodes have the same (V, LO, HI), and every node is reachable from the root. The draft writes bottom/top rather than 0/1 for the sinks.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/sources/#src-fasc1b-ps-gz) p.1
- **definition** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/works/pf1b/7.1.4/), p. 4 (draft pagination); observed): Sequential form used by the algorithms: instructions I(s-1), ..., I1, I0 with Ik = (vk ? lk : hk) meaning 'if x_vk = 0 go to I_lk else to I_hk'; branches go downward, lk, hk \< k and v_lk, v_hk \> vk for k \>= 2 (eq. (9), p.5); I1 and I0 are the sinks TRUE and FALSE with vk = n+1 and lk = hk = k; the root is I(s-1); s = B(f) except that s = 2 when f is identically 1. Any numbering consistent with a topological order is allowed (eq. (10) is another of 48 for (6)).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/sources/#src-fasc1b-ps-gz) p.4

### How it works

- **method** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/works/pf1b/7.1.4/), p. 3 (draft pagination); observed): Building the BDD from a truth table: at each level split each bead into halves, replace each half by its square root until it is a bead (identifying duplicates), and continue to order 0; the distinct beads met are the nodes.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/sources/#src-fasc1b-ps-gz) p.3
- **method** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/works/pf1b/7.1.4/), p. 4 (draft pagination); observed): Evaluation of f(x) in at most n branch steps from the root. Lexicographically least solution of f(x) = 1: from the root take LO unless LO goes straight to FALSE; set xj = 1 only where HI was forced; n steps suffice because every branch node is a nonzero bead (fails only if f = 0).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/sources/#src-fasc1b-ps-gz) p.4

### Results

- **theorem** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/works/pf1b/7.1.4/), p. 3 (draft pagination); observed): Canonicity: the nodes of f's BDD correspond one-to-one with the beads of f's truth table (a branch on xk for each bead of order n+1-k; its LO and HI are the roots of the two halves), so every Boolean function has exactly one BDD. B(f) = number of beads = number of nodes including sinks; B(\<x1x2x3\>) = 6, and the 'more-or-less random' function with truth table 1100100100001111 has B = 9.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/sources/#src-fasc1b-ps-gz) p.3; recomputed by [`research/inventory/pf1b-bdd/tools/verify_numbers.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1b-bdd/tools/verify_numbers.py) (line 'B(<x1x2x3>), B(1100100100001111)')
- **theorem** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/works/pf1b/7.1.4/), p. 11 (draft pagination); observed): Friendly families: a symmetric function of n variables has B(f) = O(n^2) (triangle of branch nodes indexed by the running sum, then reduced; at most C(n+2, 2) nodes); identifying adjacent variables never increases B (exercise 40), so a threshold function \[w1x1 + ... + wnxn \>= t\] with nonnegative integer weights has B = O((w1 + ... + wn)^2); the lexicographic threshold \[ (x1..xn)_2 \>= (t1..tn)_2 \] has exactly n+2 nodes when tn = 1 (exercise 170). Knuth's errata for the printed Fascicle 1 replace the bound C(n+2, 2) by C(n+1, 2) + 2.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/sources/#src-fasc1b-ps-gz) p.11; recomputed by [`research/inventory/pf1b-bdd/tools/verify_numbers.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1b-bdd/tools/verify_numbers.py) (line 'B((x >= (101101)_2))'); sources/knuth/errata/err4f1.textxt line 386 (page 4f1.81)

### Cost and measurements

- **cost** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/works/pf1b/7.1.4/), p. 4 (draft pagination); observed): Given the BDD: count solutions in O(n B(f)) bit operations (Algorithm C); uniformly random solutions after counting; list all N solutions in O(nN) (exercise 16); maximise a linear weight over solutions in O(n + B(f)) (Algorithm B); solution generating function by weight (exercise 25); reliability polynomial in O(B(f)) (exercise 26); conjunction and substitution f(x1..x(j-1), g, x(j+1)..xn) are also efficient.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/sources/#src-fasc1b-ps-gz) p.4
- **data** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/works/pf1b/7.1.4/), p. 7 (draft pagination); observed): Cycle C100 has 1,630,580,875,002 kernels but the kernel BDD has 855 nodes, so one hundred steps generate a uniformly random kernel.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/sources/#src-fasc1b-ps-gz) p.7; recomputed by [`research/inventory/pf1b-bdd/tools/verify_numbers.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1b-bdd/tools/verify_numbers.py) (line 'kernels of C100 (Perrin recurrence)')
- **data** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/works/pf1b/7.1.4/), p. 8 (draft pagination); observed): The 49-vertex contiguous-USA graph has kernel BDD 780 (266,137 kernels) and independent-set BDD 428 (p.8-9; 211,954,906 independent sets, p.9); neither family needs listing for optimisation.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/sources/#src-fasc1b-ps-gz) p.8
- **data** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/works/pf1b/7.1.4/), p. 10 (draft pagination); observed): The 8x8 grid connectedness function (112 edge variables; the draft says 'connectivity function', which err4f1 changes to 'connectedness function') has a 43,790-node BDD, against 37 for P3xP3 (Fig. 22); its weight generating function starts 126231322912498539682594816 z^63, the number of spanning trees of the 8x8 grid (OEIS A007341).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/sources/#src-fasc1b-ps-gz) p.10; sources/knuth/errata/err4f1.textxt line 382 (page 4f1.80)

### Limitations

- **limitation** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/works/pf1b/7.1.4/), p. 31 (draft pagination); observed): Most functions are incompressible: of the 2^(2^98) functions of 98 variables at most 2^(2^46) have B(f) below a trillion, and almost all have B(f) about 2^98/98, roughly 3.2 x 10^27 (exercise 108). BDDs pay off when the problem has more solutions than can be listed and a local structure that keeps few subproblems alive at once (p.56, 'Caveat').
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/sources/#src-fasc1b-ps-gz) p.31

### History

- **history** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/works/pf1b/7.1.4/), p. 55 (draft pagination); observed): Shannon (1938) implicitly (symmetric functions need at most C(n+1, 2) branch nodes); C. Y. Lee (1959) 'binary-decision programs'; S. Akers (1978) named binary decision diagrams, built them bottom-up or top-down, counted root-to-sink paths; Cobham (1966) and Fortune-Hopcroft-Schmidt (1978, free B-schemes = FBDDs) in complexity theory; R. E. Bryant (IEEE Trans. C-35, 1986) made them ordered and reduced, proved canonicity and gave synthesis; Brace-Rudell-Bryant's package (DAC 1990) shaped later toolkits; Wegener's book (SIAM 2000) surveys the field.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/sources/#src-fasc1b-ps-gz) p.55

## Where it is treated

| How | Section |
|---|---|
| defined | pf1b [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/works/pf1b/7.1.4/) |
| defined | v4a [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/works/v4a/7.1.4/) |
| defined | v4f1 [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/works/v4f1/7.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Bead (of a truth table)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/concepts/truth-table-bead/) | (observed) | pf1b p.3 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/sources/#src-fasc1b-ps-gz)) |
| → generalises | [Quasi-BDD (QDD)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/concepts/quasi-bdd/) | (observed) | pf1b p.32 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/sources/#src-fasc1b-ps-gz)) |
| ← required by | [Algorithm C (Count solutions)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/concepts/algorithm-7-1-4c/) | (observed) | pf1b p.5 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/sources/#src-fasc1b-ps-gz)) |
| ← analysed by | [Algorithm J (Sifting a variable)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/concepts/algorithm-7-1-4j/) | (observed) | pf1b p.42 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/sources/#src-fasc1b-ps-gz)) |
| ← required by | [Algorithm R (Reduction to a BDD)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/concepts/algorithm-7-1-4r/) | (observed) | pf1b p.14 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/sources/#src-fasc1b-ps-gz)) |
| ← generalised by | [BDD base (shared BDD)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/concepts/bdd-base/) | (observed) | pf1b p.13 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/sources/#src-fasc1b-ps-gz)) |
| ← required by | [Melding of BDDs](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/concepts/bdd-melding/) | (observed) | pf1b p.16 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/sources/#src-fasc1b-ps-gz)) |
| ← required by | [Bottom-up BDD evaluation over a distributive algebra (fully elaborated truth table)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/concepts/bdd-semiring-evaluation/) | (observed) | pf1b p.10 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/sources/#src-fasc1b-ps-gz)) |
| ← required by | [Linear Boolean programming problem](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/concepts/boolean-programming-problem/) | (observed) | pf1b p.7 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/sources/#src-fasc1b-ps-gz)) |
| ← analysed by | [Master profile chart](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/concepts/master-profile-chart/) | (observed) | pf1b p.37 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/sources/#src-fasc1b-ps-gz)) |
| ← has variant | [Quasi-BDD (QDD)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/concepts/quasi-bdd/) | (observed) | pf1b p.32 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/sources/#src-fasc1b-ps-gz)) |
| ← required by | [Reliability polynomial (multilinear representation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/concepts/reliability-polynomial/) | (observed) | pf1b p.10 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/sources/#src-fasc1b-ps-gz)) |
| ← analysed by | [Theorem A (Amano-Maruoka upper bound for the middle bit)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/concepts/theorem-7-1-4a/) | (observed) | pf1b p.46 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/sources/#src-fasc1b-ps-gz)) |
| ← analysed by | [Theorem K (permutation-matrix function needs large BDDs)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/concepts/theorem-7-1-4k/) | (observed) | pf1b p.36 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/sources/#src-fasc1b-ps-gz)) |
| ← analysed by | [Theorem M (BDD size of a linear network of modules)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/concepts/theorem-7-1-4m/) | (observed) | pf1b p.12 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/sources/#src-fasc1b-ps-gz)) |
| ← analysed by | [Theorem U (worst-case BDD size)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/concepts/theorem-7-1-4u/) | (observed) | pf1b p.32 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/sources/#src-fasc1b-ps-gz)) |
| ← analysed by | [Theorem X (Woelfel: the middle bit of multiplication needs exponential BDDs)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/concepts/theorem-7-1-4x/) | (observed) | pf1b p.45 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/sources/#src-fasc1b-ps-gz)) |
| ← analysed by | [Theorem Y (any product bit with one constant operand has small BDDs)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/concepts/theorem-7-1-4y/) | (observed) | pf1b p.46 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/sources/#src-fasc1b-ps-gz)) |
| ← has variant | [Zero-suppressed decision diagram (ZDD)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/concepts/zero-suppressed-decision-diagram/) | (observed) | programs.html entry BDD15 ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/sources/#src-programs-html)) (ZDD package for Section 7.1.4) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all4a-pre.ps.gz:124`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/errata/#all4a-pre-ps-gz-124) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/works/v4a/) | p. 207, line -6 | wording | Article inserted: is best possible becomes is the best possible. | (observed) |
| [`all4a-pre.ps.gz:125`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/errata/#all4a-pre-ps-gz-125) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/works/v4a/) | p. 208, top | wording | The top of page 208 is reworded so as not to imply that (12) contains three BDDs. | (observed) |
| [`all4a-pre.ps.gz:126`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/errata/#all4a-pre-ps-gz-126) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/works/v4a/) | p. 208, line -5 | wording | A sentence about setting x_1 = 0 with probability 13/18 is reordered. | (observed) |
| [`all4a-pre.ps.gz:129`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/errata/#all4a-pre-ps-gz-129) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/works/v4a/) | p. 225, new notation in line 4 | notation | A notation change: subscripts v on f, g, h (the BDD node functions) become o, everywhere except in (72) and answer 7.1.4-93, a total of 104 changes. | (observed) |
| [`all4a-pre.ps.gz:132`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/errata/#all4a-pre-ps-gz-132) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/works/v4a/) | p. 243, line 5 | math | A displayed quantity involving B(f) on line 5 is corrected. | (observed) |
| [`all4a-pre.ps.gz:135`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/errata/#all4a-pre-ps-gz-135) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/works/v4a/) | p. 249, line 5 before (122) | wording | Before (122), a node branches to becomes the node's HI points to. | (observed) |
| [`err4a.textxt:6`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/errata/#err4a-textxt-6) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/works/v4a/) | p. ix, new paragraph to follow line 4 | new-text | New paragraph pointing to Knuth's programs web page, singling out the BDD14 and BDD15 toolkits for BDDs and ZDDs and the SIMPATH program of exercise 7.1.4-225. | (observed) |
| [`err4f1.textxt:120`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/errata/#err4f1-textxt-120) | [v4f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/works/v4f1/) | p. 243, new answer | answer | Adds the answer to new exercise 265: counts c_j bottom-up as in Algorithm C, then a top-down selection of the m-th solution. | (observed) |
| [`err4f1.textxt:32`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/errata/#err4f1-textxt-32) | [v4f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/works/v4f1/) | p. 74, line 21 | wording | Replaces 'list all solutions' by 'generate all solutions'. | (observed) |
| [`err4f1.textxt:36`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/errata/#err4f1-textxt-36) | [v4f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/works/v4f1/) | p. 99, beginning at line 21 | new-text | Supplants the old text from (67) to the top of page 100 by simpler copy: defines IND and KER, the adjacency of kernels through a count of changed entries, isolated kernels via quantification, and sizes for the 49-state map example. | (observed) |
| [`err4f1.textxt:56`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/errata/#err4f1-textxt-56) | [v4f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/works/v4f1/) | p. 134, line 1 of exercise 113 | wording | Specifies that the variant diagram has two sink nodes. | (observed) |
| [`err4f1.textxt:62`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/errata/#err4f1-textxt-62) | [v4f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/works/v4f1/) | p. 148, new exercise | new-exercise | Adds exercise 265: from a BDD for f, find the m-th smallest solution of f(x)=1 in lexicographic order in O(nB(f)+n^2) steps. | (observed) |
| [`err4f7.textxt:103`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/errata/#err4f7-textxt-103) | [v4f7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/works/v4f7/) | p. 140, append new paragraph to exercise 280 | exercise | Adds a part (d) to exercise 280 relating a count to thin BDDs (exercise 7.1.4-174). | (observed) |
| [`err4f7.textxt:247`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/errata/#err4f7-textxt-247) | [v4f7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/works/v4f7/) | p. 218, append new paragraph to end of answer 280 | answer | Appends part (d) to answer 280, pointing to a one-to-many correspondence discussed on page 286. | (observed) |
| [`err4f7.textxt:335`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/errata/#err4f7-textxt-335) | [v4f7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/works/v4f7/) | p. 286, and 287 more for that new section | answer | Adds a supplementary answer for exercise 280 (pages 286-287): polarized BDDs and their correspondence with chain problems for m = 2. | (provisional) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [oeis-facets-second-reader](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/research/crosswalk/oeis-facets-second-reader/) | `research/crosswalk/oeis-facets-second-reader/` | 3 observation, 1 operation | 3 |
| [oeis-named-sequences](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/research/crosswalk/oeis-named-sequences/) | `research/crosswalk/oeis-named-sequences/` | 5 gap, 1 observation, 1 lead | 4 |
| [pf1b-bdd](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/research/inventory/pf1b-bdd/) | `research/inventory/pf1b-bdd/` | 9 observation, 4 next, 1 obstruction | 5 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/classifications/msc2020/) | [`68P05`](https://zbmath.org/classification/?q=cc%3A68P05) Data structures | broader external class | (provisional) | code and label 'Data structures' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/classifications/msc2020/) | [`06E30`](https://zbmath.org/classification/?q=cc%3A06E30) Boolean functions | related | (provisional) | code and label 'Boolean functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/classifications/msc2020/) | [`94C11`](https://zbmath.org/classification/?q=cc%3A94C11) Switching theory, applications of Boolean algebras to circuits and networks | related | (provisional) | code and label 'Switching theory, applications of Boolean algebras to circuits and networks' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/classifications/acm-ccs-2012/) | `10002950.10003648.10003649.10003653` | related | (provisional) | concept 'Mathematics of computing → Probability and statistics → Probabilistic representations → Decision diagrams' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/classifications/acm-ccs-2012/) | `10010147.10010148.10010164.10010167` | broader external class | (provisional) | concept 'Computing methodologies → Symbolic and algebraic manipulation → Representation of mathematical objects → Representation of Boolean functions' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/classifications/wikidata/) | [`Q864155`](https://www.wikidata.org/wiki/Q864155) | exact match | (provisional) | Wikidata Query Service 2026-12-04: the English Wikipedia article 'Binary decision diagram' is about Q864155 ('binary decision diagram') ([`research/inventory/pf1b-bdd/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1b-bdd/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/classifications/wikipedia/) | [`en:Binary_decision_diagram`](https://en.wikipedia.org/wiki/Binary_decision_diagram) | exact match | (provisional) | article title confirmed to exist by the same query ([`research/inventory/pf1b-bdd/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1b-bdd/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/classifications/oeis/) | [`A007341`](https://oeis.org/A007341) | related | (observed) | entry name 'Number of spanning trees in n X n grid.'; quoted terms compared with the entry data in [`research/crosswalk/oeis-named-sequences/data/oeis/id-A007341.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/oeis-named-sequences/data/oeis/id-A007341.json) (oeis.org JSON, sha256 d675ec7c39ae…, 2026-12-07): the record names OEIS A007341 for the number of spanning trees of the 8x8 grid (pf1b p.10); a(8) in the entry equals the quoted coefficient; second reading 2026-12-07 ([`research/crosswalk/oeis-facets-second-reader/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/oeis-facets-second-reader/README.md)): pf1b p.10 prints 126231322912498539682594816 as the z^63 coefficient of G(z) for the 8x8 grid but names neither spanning trees nor OEIS there; the identification is the record's inference (a connected spanning subgraph of the 64-vertex grid with 63 edges is a spanning tree), and the coefficient equals A007341(8) in the oeisdata record; match strength is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
