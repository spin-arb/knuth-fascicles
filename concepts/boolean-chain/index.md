# Boolean chain (straight-line Boolean computation)

> A sequence of steps x_i = x_j(i) op_i x_k(i), each a binary Boolean operation on earlier steps; its length measures the cost C(f) of the last step, while shortest formulas (trees) give L(f) and least depth gives D(f). Section 7.1.2 computes all three exactly for every function of 4 and 5 variables.

Source page: https://spin-arb.github.io/knuth-fascicles/concepts/boolean-chain/

Concept `boolean-chain`, type mathematical-object.

# Boolean chain (straight-line Boolean computation)

A sequence of steps x_i = x_j(i) op_i x_k(i), each a binary Boolean operation on earlier steps; its length measures the cost C(f) of the last step, while shortest formulas (trees) give L(f) and least depth gives D(f). Section 7.1.2 computes all three exactly for every function of 4 and 5 variables.

- **Record**: `boolean-chain` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/boolean-chain.toml))
- **Type**: mathematical-object
- **Aliases**: straight-line computation, Boolean circuit with fan-in 2, combinational complexity C(f), cost of a Boolean function, formula length L(f), depth D(f)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf0c](https://spin-arb.github.io/knuth-fascicles/works/pf0c/) [§7.1.2](https://spin-arb.github.io/knuth-fascicles/works/pf0c/7.1.2/), p. 0 (draft pagination); observed): A Boolean chain for n variables is (x(n+1), ..., x(n+r)) with x_i = x_j(i) op_i x_k(i), 1 \<= j(i), k(i) \< i, op_i one of the 16 binary operators of Table 7.1.1-1 (eq. (1)). Gates have fan-in 2 and unlimited fan-out, all of equal cost; chains are drawn as binary trees with shared subtrees (eqs. (3)-(4)), any topological sort giving an equivalent chain.
  Evidence: [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc0c-ps-gz) p.0-1
- **definition** ([pf0c](https://spin-arb.github.io/knuth-fascicles/works/pf0c/) [§7.1.2](https://spin-arb.github.io/knuth-fascicles/works/pf0c/7.1.2/), p. 1 (draft pagination); observed): C(f), the cost (combinational complexity), is the least r with x(n+r) = f; L(f), the length, is the least number of binary operators in a formula (a chain whose tree has no shared internal nodes); D(f), the depth, is the least possible longest downward path. L(f) \>= C(f), with L = C whenever n \<= 3; the mux (x1 ? x2 : x3) has cost 3.
  Evidence: [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc0c-ps-gz) p.1-3

### Results

- **theorem** ([pf0c](https://spin-arb.github.io/knuth-fascicles/works/pf0c/) [§7.1.2, exercises](https://spin-arb.github.io/knuth-fascicles/works/pf0c/7.1.2/exercises/), p. 29 (draft pagination); observed): Depth and length (exercise 4, Spira 1971): lg L(f) \< D(f) \<= alpha lg L(f) + 1, alpha = 2/lg(3/2) ~ 3.419; formula length (exercise 3, Finikov 1957): a function true at k points has L(f) \< 2n + (k-2) 2^(k-1).
  Evidence: [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc0c-ps-gz) p.29; answers 3-4 p.38
- **formula** ([pf0c](https://spin-arb.github.io/knuth-fascicles/works/pf0c/) [§7.1.2](https://spin-arb.github.io/knuth-fascicles/works/pf0c/7.1.2/), p. 4 (draft pagination); observed): Normalization: f is normal if f(0,...,0) = 0; f xor f(0,...,0) is its normalization (eq. (10)). Any chain normalizes stepwise, so only the 5 nontrivial normal operators AND, AND-NOT (both orders), OR and XOR are needed, with j(i) \< k(i); complements have equal C, L and D.
  Evidence: [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc0c-ps-gz) p.4

### Cost and measurements

- **data** ([pf0c](https://spin-arb.github.io/knuth-fascicles/works/pf0c/) [§7.1.2](https://spin-arb.github.io/knuth-fascicles/works/pf0c/7.1.2/), p. 5 (draft pagination); observed): Table 1 (n = 4; classes under permutation and complementation of variables and complementation of the value, 222 in all; functions out of 65536): C = 0..7 in 2, 2, 5, 20, 34, 75, 72, 12 classes and 10, 60, 456, 2474, 10624, 24184, 25008, 2720 functions; L = 0..7 the same up to 5, then 68 and 16 classes, 24640 and 3088 functions; D = 0..4 in 2, 2, 17, 179, 22 classes and 10, 60, 1458, 56456, 7552 functions.
  Evidence: [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc0c-ps-gz) p.5; recomputed: [`research/inventory/pf0c-boolean-evaluation/tools/chains4.c`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/tools/chains4.c) (exhaustive canonical enumeration) + analyse_n4.py, output [`research/inventory/pf0c-boolean-evaluation/data/reproduction-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/data/reproduction-run.txt) (every entry equal)
- **data** ([pf0c](https://spin-arb.github.io/knuth-fascicles/works/pf0c/) [§7.1.2](https://spin-arb.github.io/knuth-fascicles/works/pf0c/7.1.2/), p. 9 (draft pagination); observed): Table 2 (n = 5, 616126 classes): C = 0..12 in 2, 2, 5, 20, 93, 389, 1988, 11382, 60713, 221541, 293455, 26535, 1 classes (12, 100, 1140, 11570, 109826, 995240, 8430800, 63401728, 383877392, 1519125536, 2123645248, 195366784, 1920 functions); L reaches 12 for 4423 classes; every 5-variable function has depth \<= 4 (D = 3 for 1789 classes, D = 4 for 614316). The unique class of cost 12 has truth table 169ae443 (hex) and L = 12.
  Evidence: [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc0c-ps-gz) p.9; function counts for C = 0..5 and D = 0..4 recomputed by [`research/inventory/pf0c-boolean-evaluation/tools/chains5.c`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/tools/chains5.c) (equal); higher costs, L and class counts not recomputed here
- **data** ([pf0c](https://spin-arb.github.io/knuth-fascicles/works/pf0c/) [§7.1.2](https://spin-arb.github.io/knuth-fascicles/works/pf0c/7.1.2/), p. 3 (draft pagination); provisional): Independent result (not in the source): for n = 4, 32 of the 222 classes (11456 of 65536 functions) have no minimum-cost chain of minimum depth; each pays exactly one level (least depth among cost-C(f) chains = D(f) + 1), and reaching depth D(f) costs C(f) + 1 for 30 of them and C(f) + 2 for two (representatives 06b9 and 07f1, C = 5, D = 3). By cost: 2 classes with C = 4, 14 with C = 5, 16 with C = 6; the 12 classes with C = 7 all reach D(f) at cost 7. Among symmetric functions only S23 and S12 are affected, as the text says of Fig. 9.
  Evidence: depths at every cost <= 6 from the exhaustive enumeration [`research/inventory/pf0c-boolean-evaluation/tools/chains4.c`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/tools/chains4.c); cost-7 chains by SAT with every model decoded and executed ([`research/inventory/pf0c-boolean-evaluation/tools/sat_depth.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/tools/sat_depth.py), validated against the enumeration on four classes); table [`research/inventory/pf0c-boolean-evaluation/data/cost-depth-n4.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/data/cost-depth-n4.tsv) by [`research/inventory/pf0c-boolean-evaluation/tools/cost_depth.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/tools/cost_depth.py); no step relies on an unsatisfiable answer

### Examples

- **example** ([pf0c](https://spin-arb.github.io/knuth-fascicles/works/pf0c/) [§7.1.2](https://spin-arb.github.io/knuth-fascicles/works/pf0c/7.1.2/), p. 2 (draft pagination); observed): The pi-function 1100 1001 0000 1111 needs a 10-step DNF (5) but equals (((x2 AND NOT x4) XOR NOT x3) AND NOT x1) XOR x2 (eq. (6)), so its cost is at most 4. S2(x1..x4) has C = 6 via chain (7) with a shared step and L = 7 (formula (8)); every other symmetric 4-variable function has an optimum chain that is a pure tree (Fig. 9).
  Evidence: [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc0c-ps-gz) p.2; eq. (6), chain (7) and formula (8) executed and C = 4, C(S2) = 6, L(S2) = 7 recomputed by [`research/inventory/pf0c-boolean-evaluation/tools/checks_text.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/tools/checks_text.py)

### History

- **history** ([pf0c](https://spin-arb.github.io/knuth-fascicles/works/pf0c/) [§7.1.2](https://spin-arb.github.io/knuth-fascicles/works/pf0c/7.1.2/), p. 8 (draft pagination); observed): Liang (1977, unpublished) established the n = 4 values of Table 1 by studying chains irreducible by the bottom-up construction; the author computed Table 2 while writing the section. Earlier: Aiken staff, Annals Comp. Lab. Harvard 27 (1951), with a vacuum-tube cost V(f) (402 classes, V(f) \< 20 except one class at 20); Hellerman, IEEE Trans. EC-12 (1963), fewest NOR gates for 3 variables with fan-in/fan-out \<= 3.
  Evidence: [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc0c-ps-gz) p.8-9

## Where it is treated

| How | Section |
|---|---|
| defined | pf0c [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/works/pf0c/7.1.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Bitwise Boolean operations on integers](https://spin-arb.github.io/knuth-fascicles/concepts/bitwise-boolean-operations/) | (observed) | pf0c p.4 ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc0c-ps-gz)) |
| ← solved by | [Algorithm L (Find normal lengths)](https://spin-arb.github.io/knuth-fascicles/concepts/algorithm-7-1-2l/) | (observed) | pf0c p.4 ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc0c-ps-gz)) |
| ← analysed by | [Lower bounds on combinational complexity](https://spin-arb.github.io/knuth-fascicles/concepts/boolean-complexity-lower-bounds/) | (observed) | pf0c p.26 ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc0c-ps-gz)) |
| ← exemplified by | [4 x 4-bit S-boxes whose coordinates all have cost 7](https://spin-arb.github.io/knuth-fascicles/concepts/cost-seven-s-box/) | (observed) | pf0c p.33 ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc0c-ps-gz)) |
| ← approached by | [Footprint heuristic (upper bounds U(f) and footprints phi(f))](https://spin-arb.github.io/knuth-fascicles/concepts/footprint-heuristic/) | (observed) | pf0c p.5 ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc0c-ps-gz)) |
| ← exemplified by | [Full adder, half adder and sideways addition chains](https://spin-arb.github.io/knuth-fascicles/concepts/full-adder/) | (observed) | pf0c p.11 ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc0c-ps-gz)) |
| ← approached by | [Functional (Ashenhurst-Curtis) decomposition](https://spin-arb.github.io/knuth-fascicles/concepts/functional-decomposition/) | (observed) | pf0c p.21 ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc0c-ps-gz)) |
| ← approached by | [Minimum-memory evaluation Cm(f)](https://spin-arb.github.io/knuth-fascicles/concepts/minimum-memory-computation/) | (observed) | pf0c p.6 ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc0c-ps-gz)) |
| ← generalised by | [Partial Boolean function (don't-cares)](https://spin-arb.github.io/knuth-fascicles/concepts/partial-boolean-function/) | (observed) | pf0c p.17 ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc0c-ps-gz)) |
| ← analysed by | [Theorem L (Shannon-Lupanov: C(n) ~ 2^n/n)](https://spin-arb.github.io/knuth-fascicles/concepts/theorem-7-1-2l/) | (observed) | pf0c p.15 ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc0c-ps-gz)) |
| ← analysed by | [Theorem S (almost every Boolean function costs more than 2^n/n)](https://spin-arb.github.io/knuth-fascicles/concepts/theorem-7-1-2s/) | (observed) | pf0c p.13 ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc0c-ps-gz)) |
| ← exemplified by | [Tic-tac-toe as a Boolean chain](https://spin-arb.github.io/knuth-fascicles/concepts/tic-tac-toe-boolean-player/) | (observed) | pf0c p.19 ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc0c-ps-gz)) |
| ← approached by | [Exact minimum cost via top-down, bottom-up and special chains](https://spin-arb.github.io/knuth-fascicles/concepts/top-down-bottom-up-chain-search/) | (observed) | pf0c p.7 ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc0c-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all4a-pre.ps.gz:284`](https://spin-arb.github.io/knuth-fascicles/errata/#all4a-pre-ps-gz-284) | [v4a](https://spin-arb.github.io/knuth-fascicles/works/v4a/) | p. 561, replacement for lines 3{10 of answer 4 | answer | Lines 3-10 of answer 4 are replaced by a proof of the new exercise 4's depth bound via a recurrence related to Perrin numbers, with references to Spira; Brent, Kuck and Maruyama; and Muller and Preparata. | (observed) |
| [`all4a-pre.ps.gz:289`](https://spin-arb.github.io/knuth-fascicles/errata/#all4a-pre-ps-gz-289) | [v4a](https://spin-arb.github.io/knuth-fascicles/works/v4a/) | p. 564, replacement for lines 3{6 of answer 21 | answer | Lines 3-6 of answer 21 are replaced: the cost of the hardest function (20) is still unknown, but David Stevenson showed V(f) <= 17 with an explicit formula. | (provisional) |
| [`all4a-pre.ps.gz:296`](https://spin-arb.github.io/knuth-fascicles/errata/#all4a-pre-ps-gz-296) | [v4a](https://spin-arb.github.io/knuth-fascicles/works/v4a/) | p. 572, replacement for answer 57 | answer | Answer 57 is replaced, giving truth tables for the seven-segment chain and Corey Plover's 12-step chain with a non-greedy step in which nondigits never look like digits, plus his classification of 11-step solutions. | (provisional) |
| [`all4a-pre.ps.gz:82`](https://spin-arb.github.io/knuth-fascicles/errata/#all4a-pre-ps-gz-82) | [v4a](https://spin-arb.github.io/knuth-fascicles/works/v4a/) | p. 100, line 8 | wording | A definition is extended to chains in which each step x_i is normal. | (observed) |
| [`all4a-pre.ps.gz:83`](https://spin-arb.github.io/knuth-fascicles/errata/#all4a-pre-ps-gz-83) | [v4a](https://spin-arb.github.io/knuth-fascicles/works/v4a/) | p. 103, just before the displayed special chains | wording | The phrase cannot obviously be shortened is reworded as cannot be shortened in an obvious way. | (observed) |
| [`all4a-pre.ps.gz:84`](https://spin-arb.github.io/knuth-fascicles/errata/#all4a-pre-ps-gz-84) | [v4a](https://spin-arb.github.io/knuth-fascicles/works/v4a/) | p. 108, the line after (28) | wording | After (28), needed to compute becomes that will compute. | (observed) |
| [`all4a-pre.ps.gz:85`](https://spin-arb.github.io/knuth-fascicles/errata/#all4a-pre-ps-gz-85) | [v4a](https://spin-arb.github.io/knuth-fascicles/works/v4a/) | p. 109, line 5 | math | A three-term formula for S on page 109 has its complements moved to the correct operands. | (observed) |
| [`all4a-pre.ps.gz:88`](https://spin-arb.github.io/knuth-fascicles/errata/#all4a-pre-ps-gz-88) | [v4a](https://spin-arb.github.io/knuth-fascicles/works/v4a/) | p. 114, replacement for (45) and the line above it | math | Display (45) and the line above are replaced by an 11-step chain with fewer than 1.6 operations per output, found by Corey Plover in 2011, which chooses x_7 non-greedily. | (observed) |
| [`all4a-pre.ps.gz:93`](https://spin-arb.github.io/knuth-fascicles/errata/#all4a-pre-ps-gz-93) | [v4a](https://spin-arb.github.io/knuth-fascicles/works/v4a/) | p. 125, replacement for exercise 4 | new-exercise | Exercise 4 is replaced by an [M28] exercise bounding minimum depth against formula length via the constant 1/lg of the plastic constant, about 2.465, with a hint. | (observed) |
| [`err4a.textxt:59`](https://spin-arb.github.io/knuth-fascicles/errata/#err4a-textxt-59) | [v4a](https://spin-arb.github.io/knuth-fascicles/works/v4a/) | p. 571, replacement for opening lines of answer 54 | answer | Opening lines of answer 54 replaced: Runge's hungry search gives a 13-step chain, listed, in place of the earlier greedy-footprint discussion. | (provisional) |
| [`err4a.textxt:61`](https://spin-arb.github.io/knuth-fascicles/errata/#err4a-textxt-61) | [v4a](https://spin-arb.github.io/knuth-fascicles/works/v4a/) | p. 572, replacement for first lines of answer 59 | answer | First lines of answer 59 replaced: greedy footprints give a 17-step chain and Runge's hungry search gives 15 steps, with the chain listed. | (provisional) |
| [`err4a.textxt:18`](https://spin-arb.github.io/knuth-fascicles/errata/#err4a-textxt-18) | [v4a](https://spin-arb.github.io/knuth-fascicles/works/v4a/) | p. 113, replacement for {\eq(43)} and preceding lines | new-text | Replaces the end of the discussion of formula (43): a 22-step chain is superseded by Oliver Runge's 19-step chain found by a footprint-based "hungry search", listed in full for the seven outputs a-g. | (observed) |
| [`err4f0.textxt:77`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f0-textxt-77) | [v4f0](https://spin-arb.github.io/knuth-fascicles/works/v4f0/) | p. 184, addendum to answer 21 | history | Adds an addendum: a vacuum-tube variant of the footprint method shows the hardest 4-variable function has cost at most 18, with a printed circuit. | (observed) |
| [`err4f0.textxt:88`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f0-textxt-88) | [v4f0](https://spin-arb.github.io/knuth-fascicles/works/v4f0/) | p. 191, replacement for first six lines of answer 54 | algorithm | First six lines replaced by a greedy-footprint chain of length 14 printed in full. | (observed) |
| [`err4f0.textxt:90`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f0-textxt-90) | [v4f0](https://spin-arb.github.io/knuth-fascicles/works/v4f0/) | p. 191, additional material for answer 57 | algorithm | Adds Stevenson's alternative 13-step chain with its truth tables, and an open question about 16 distinct outputs; the file says this change appears only in the hardcover. | (observed) |
| [`err4f0.textxt:91`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f0-textxt-91) | [v4f0](https://spin-arb.github.io/knuth-fascicles/works/v4f0/) | p. 192, replacement for lines 2--6 of answer 59 | algorithm | Lines 2-6 of answer 59 replaced by a new printed chain. | (observed) |
| [`err4f0.textxt:49`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f0-textxt-49) | [v4f0](https://spin-arb.github.io/knuth-fascicles/works/v4f0/) | p. 113, replacement for {\eq(43)} and the preceding line | algorithm | Replaces formula (43) and the line before it: the seven-segment-style chain of 22 steps is now said to improve to 21 steps when one variable is chosen non-greedily (David Stevenson), with the new chain printed. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf0c-boolean-evaluation](https://spin-arb.github.io/knuth-fascicles/research/inventory/pf0c-boolean-evaluation/) | `research/inventory/pf0c-boolean-evaluation/` | 5 observation, 3 next, 1 finding, 1 disagreement | 14 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/classifications/msc2020/) | [`68Q06`](https://zbmath.org/classification/?q=cc%3A68Q06) Networks and circuits as models of computation; circuit complexity | close match | (provisional) | code and label 'Networks and circuits as models of computation; circuit complexity' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20..., re-fetched and digest-matched 2026-12-06); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/classifications/msc2020/) | [`06E30`](https://zbmath.org/classification/?q=cc%3A06E30) Boolean functions | related | (provisional) | code and label 'Boolean functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20..., re-fetched and digest-matched 2026-12-06); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/classifications/msc2020/) | [`94C11`](https://zbmath.org/classification/?q=cc%3A94C11) Switching theory, applications of Boolean algebras to circuits and networks | related | (provisional) | code and label 'Switching theory, applications of Boolean algebras to circuits and networks' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20..., re-fetched and digest-matched 2026-12-06); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/classifications/wikidata/) | [`Q837479`](https://www.wikidata.org/wiki/Q837479) | close match | (provisional) | Wikidata Query Service 2026-12-06: the English Wikipedia article 'Boolean circuit' is about Q837479 ('Boolean circuit') ([`research/inventory/pf0c-boolean-evaluation/data/wikidata-enwiki-titles-2026-12-06.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/data/wikidata-enwiki-titles-2026-12-06.json)); match strength is a judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/classifications/wikipedia/) | [`en:Boolean_circuit`](https://en.wikipedia.org/wiki/Boolean_circuit) | close match | (provisional) | article title confirmed to exist by the same query ([`research/inventory/pf0c-boolean-evaluation/data/wikidata-enwiki-titles-2026-12-06.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/data/wikidata-enwiki-titles-2026-12-06.json)); match strength is a judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/classifications/wikidata/) | [`Q1055112`](https://www.wikidata.org/wiki/Q1055112) | related | (provisional) | Wikidata Query Service 2026-12-06: the English Wikipedia article 'Circuit complexity' is about Q1055112 ('circuit complexity') ([`research/inventory/pf0c-boolean-evaluation/data/wikidata-enwiki-titles-2026-12-06.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/data/wikidata-enwiki-titles-2026-12-06.json)); match strength is a judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/classifications/wikipedia/) | [`en:Circuit_complexity`](https://en.wikipedia.org/wiki/Circuit_complexity) | related | (provisional) | article title confirmed to exist by the same query ([`research/inventory/pf0c-boolean-evaluation/data/wikidata-enwiki-titles-2026-12-06.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/data/wikidata-enwiki-titles-2026-12-06.json)); match strength is a judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
