# reproduce-and-verify--pf6a-zarankiewicz-exercises

Append-only investigation record. Acquired 2026-12-09 02:27Z (session `7cb062d2cace`) under run `20261209T021829Z-73f632`: `take one` with preference for independent verification of #210 and nearby numerical results in Fascicle 6. Because PR #210's second-reader audit (`reproduce-and-verify--zarankiewicz-table-5-second-reader`) was already held by another peer, this investigation takes the distinct companion numerical exercises immediately adjacent to Table 5 in Section 7.2.2.2 (`pf6a` exercises 447–451 and 497, plus `err4f6.textxt` line 1430 on answer 448).

Mechanisms: `verify:pf6a:ex-447`, `verify:pf6a:ex-448`, `verify:pf6a:ex-449`, `verify:pf6a:ex-450`, `verify:pf6a:ex-451`, `verify:pf6a:ex-497`, `verify:err4f6:ex-448`.

## Pinned Sources

- **pf6a**, `fasc6a.ps.gz` (`sources/registry.tsv`: SHA-256 `a200492143d9717988041b83cbc1ceab9ee837d8c8f2e393b91d9dbe9e634cbf`, re-fetched 2026-12-09 02:23Z, digest matched), Section 7.2.2.2, draft dated 23 September 2015:
  - Text pp. 106–107 (PDF pp. 114–115): equations `(184)`–`(186)`, Table 5.
  - Exercises p. 176 (447–451) and p. 183 (497).
  - Answers pp. 274–275 (PDF pp. 282–283: answers 447–451, figures and 9 matrices) and p. 284 (PDF p. 292: answer 497).
- **err4f6.textxt** (vendored `sources/knuth/errata/err4f6.textxt`, SHA-256 `150809ff5caee54008a0a52523130b723ec1fdea7fe5cb8259b2a8349c4a8bfa`), lines 1430–1433 (`\amendpage 4f6.274 end of answer 448 (19.08.17)`): Horsley's formula `Z(m,n) = 3n + floor(1 - m/14)`.
- **reproduce-and-verify--zarankiewicz-table-5** (`51913f976110d9c44030c1058b8147cc8bf378a7`, provenance only; no code reused from it).

## Frozen rule and budget (frozen 2026-12-09 02:30Z, before any computation)

- **Claims to settle (15 sub-claims across 6 exercises + 1 erratum):**
  1. `447.clause-count`: Number of 6-cycle clauses in answer 447 equals $m^{\underline 3} n^{\underline 3}/3!$.
  2. `447.printed-graph`: The 19-edge graph illustrated in answer 447 (p. 274) is a subgraph of $K_{8,8}$ with 19 edges and girth $\ge 8$.
  3. `447.upper-bound`: No subgraph of $K_{8,8}$ with 20 edges has girth $\ge 8$.
  4. `448.odd-sts`: When $m$ is odd and $n = m(m-1)/6$, $Z(m,n) = 3n + 1$ (proof + explicit STS witnesses for $m \in \{3,7,9,13,15\}$).
  5. `448.even-horsley`: When $m$ is even and $\binom{m}{2} = 3n$, Horsley's formula $Z(m,n) = 3n + \lfloor 1 - m/14 \rfloor$ (`err4f6.textxt:1430`): general proof of upper bound plus exact witnesses/verification for $m \in \{4, 6, 10, 12, 16\}$ (including $(16, 40)$, beyond Table 5).
  6. `449.printed-matrices`: All 9 printed $n \times n$ matrices ($8 \le n \le 16$) on p. 274 are quad-free, achieve $Z(n,n)-1$ ones, and satisfy `(185)` and `(186)`.
  7. `449.symmetric-claims`: For each $n \in \{8,\dots,16\}$, certify existence or impossibility of a symmetric ($x_{ij}=x_{ji}$) maximum quad-free matrix obeying `(185)`–`(186)` (Knuth claims impossible for $n = 9, 12, 13$, and also for $n = 15, 16$ with five 1s in the top row; possible otherwise). Also determine existence without `(185)`–`(186)` to isolate what is due to symmetry breaking.
  8. `449.projective-plane`: Verify $n = 13$ printed matrix is an incidence matrix of $PG(2,3)$ with $m = n = q^2+q+1 = 13$ and $Z(13,13) = (q+1)n + 1 = 53$.
  9. `450.unary-clause`: Check the printed statement "add the unary clause $(\bar x_{15})$ to the others; this problem is rapidly found to be unsatisfiable, hence no line has more than 4 points" against `(184)`–`(186)` and $\sum x_{ij} \ge 34$, testing both $(\bar x_{15})$ and $(x_{15})$.
  10. `450.no-5-line`: Certify without a SAT solver that no $10 \times 10$ quad-free matrix with 34 ones has a row or column of weight $\ge 5$ or $\le 2$ (including certifying $Z(9,10)=32$).
  11. `450.uniqueness`: Certify both Knuth's combinatorial deduction and by exhaustive enumeration that all $10 \times 10$ quad-free matrices with 34 ones lie in a single $S_{10} \times S_{10}$ isomorphism class.
  12. `451.printed-boards`: Extract both printed $10 \times 10$ 3-colored boards on p. 275 directly from `fasc6a.ps` and verify they avoid monochromatic rectangles with distributions $\{34,34,32\}$ and $\{33,33,33\}$ (with one cell deleted).
  13. `451.no-34-33-33`: Certify without a SAT solver that after fixing the unique 34-cell color class, no 2-coloring of the remaining 66 cells avoiding 0-quads and 1-quads has odd class size (ruling out $\{34,33,33\}$).
  14. `451.any-square-removed`: Certify that removing any single cell of $10 \times 10$ admits a $\{33,33,33\}$ nonchromatic-rectangle 3-coloring.
  15. `497.total-and-gf` and `497.polya`: Independently compute the exact generating function $\sum_{r=0}^{64} a_r z^r$ of all $8 \times 8$ binary matrices with nondecreasing rows and columns (exact DP, verified against brute force for $n \le 4$ and against an independent transposed/row-wise DP), verify every printed integer in answer 497 (`818,230,288,201`, $a_0..a_4$, $a_{24}, a_{25}, a_{39}, a_{40}$, $a_{60}..a_{64}$), and independently compute the Pólya/Burnside count (`14,685,630,688`) with OEIS cross-check.

- **Independent method & certification policy:**
  - Every primary verification is implemented from scratch in standalone Python/C without using external SAT solvers or BDD libraries.
  - Every verdict records its certification standing: `certified-algebraic`, `certified-witness` (independent direct check), `certified-exhaustive` (complete solver-free backtrack or exact DP with soundness/completeness argument and cross-check), or `solver-dependent` (used only if an exhaustive solver-free check exceeds budget, clearly labelled).
  - Exact equality is required for all counts and boolean existence claims. Any disagreement with printed `pf6a` text is verified by a second independent method before reporting; printed `v4f6`/`v4b` status remains `unknown` unless covered by a vendored errata file, and nothing in `inventory/` is modified.

- **Finite budget:** 90 minutes wall time, 4 cores, 8 GB RAM. Any sub-claim not settled within budget is marked `infeasible within budget` with exact bounds attained.

## Results (2026-12-09, about 02:31–03:05Z)

Every one of the **15 sub-claims** across exercises 447–451, 497, and `err4f6.textxt:1430` is settled **completely without any SAT solver or BDD library** (`0` solver-dependent verdicts). Full machine-readable outputs are in `data/results.tsv` and `data/ex*-results.json`.

| Sub-claim | Verdict vs `pf6a` | Certification standing | Key result |
|---|---|---|---|
| `447.clause-count` | agrees | `certified-algebraic` | $m^{\underline 3}n^{\underline 3}/3!$ verified algebraically and against direct 6-cycle enumeration for $3 \le m,n \le 7$ ($18{,}816$ for $K_{8,8}$). |
| `447.printed-graph` | agrees | `certified-witness` | Illustrated graph on p. 274 has 16 vertices (8+8 bipartite), 19 edges, and exact girth 8 (`tools/ex447_verify.py`). |
| `447.upper-bound` | agrees | `certified-exhaustive` | No 20-edge subgraph of $K_{8,8}$ has girth $\ge 8$: 2-packing column-co-occurrence search (`tools/ex447_certify.c`) exhausts the space in **932 nodes (0.003 s)** with `0` solutions (brute-force cross-checked on $K_{3,3}, K_{3,4}, K_{4,4}, K_{4,5}$). |
| `448.odd-sts` | agrees | `certified-algebraic+witness` | $Z(m,n) = 3n + 1$ for odd $m$, $n = m(m-1)/6$: convexity upper bound plus explicit STS witnesses for $m \in \{3, 7, 9, 13, 15\}$. |
| `448.even-horsley` | agrees | `certified-algebraic+witness` | Elementary 4-line parity + convexity proof gives $Z(m,n) \le 3n + \lfloor 1 - m/14 \rfloor$ for **all** even $m$ with $\binom{m}{2}=3n$; closed-form quad-free witnesses certify exact equality for $m = 4, 6, 10, 12$ and **$m = 16, n = 40$ ($Z(16,40)=119$, 118 ones, first case with $\lfloor 1 - m/14 \rfloor = -1$, beyond Table 5)**. |
| `449.printed-matrices` | **disagrees_draft** | `certified-witness` | 8 of 9 printed matrices ($n = 8\dots 13, 15, 16$) pass all checks; **printed $n = 14$ matrix violates `(185)` and `(186)` at rows/cols 5–6** (`01000100001001 < 01001001000100`), satisfying only leading-4 lex. Valid full-lex symmetric $14 \times 14$ solutions exist. |
| `449.symmetric-claims` | **disagrees_draft** | `certified-exhaustive+witness` | Under `(185)`–`(186)`: impossible for $n=9,12,13$ and $n=15$ ($k=5$), double-certified by two independent C verifiers (`ex449_sym_certify.c` and `ex449_sym_crosscheck.c`) plus hand proof for $n=13$; **HOWEVER for $n=16, R=67, k=5$ (five 1s in top row), 18 explicit full-lex symmetric solutions exist**, refuting `pf6a`'s parenthetical impossibility claim for $n=16$. Without `(185)`–`(186)`, symmetric maximum solutions exist for all of $n=9, 12, 13$. |
| `449.projective-plane` | agrees | `certified-witness` | Printed $n=13$ matrix (52 ones) satisfies all $PG(2,3)$ incidence axioms ($q=3, m=n=q^2+q+1=13, Z(13,13)=53$). |
| `450.unary-clause` | **disagrees_draft** | `certified-witness+algebraic` | `pf6a` p. 274 line 1 prints adding $(\bar x_{15})$ makes the problem unsatisfiable; in fact $(\bar x_{15})$ is **satisfiable** (the unique 34-one witness in Answer 449 has $x_{15}=0$), while **$(x_{15})$** is unsatisfiable. |
| `450.no-5-line` | agrees | `certified-algebraic+witness` | Solver-free 3-line proofs: no line $\ge 5$ ($25 - c_1 > 9 + \binom{10-c_1}{2}$ for $5 \le c_1 \le 10$); no line $\le 2$ via $Z(9,10)=32$ ($4^2 3^8$ parity contradiction + 31-one witness). |
| `450.uniqueness` | **disagrees_draft** | `certified-exhaustive+witness` | Uniqueness of $(10,10,34)$ up to $S_{10} \times S_{10}$ is certified (2,880 valid 4-line configs with $L_0$ fixed all have degree multiset $1^4 2^6$; 1 unique completion to 6 triples; isomorphic to Answer 449's $10\times 10$ matrix). **HOWEVER `pf6a` p. 274 last line misprints `AC = {a, c, ad}`** (shares $\{a, ad\}$ with $A$, forming a quad) instead of **`AC = {a, c, bd}`**. |
| `451.printed-boards` | agrees | `certified-witness` | Both MetaPost figures parsed directly from `fasc6a.ps` (`v4b.1701`: $\{34,34,32\}$; `v4b.1702`: $\{33,33,33\}$ with `(0,0)` removed) have 0 monochromatic rectangles. |
| `451.no-34-33-33` | agrees | `certified-exhaustive` | Zero-symmetry-breaking exhaustive search (`tools/ex451_certify.c`, 436,827 nodes, 1.4 s CPU) over all 2-colorings of the 66 cells outside $C_0$ finds exactly **24** valid 2-colorings: 12 with $(34,32)$, 12 with $(32,34)$, and **0** with odd class size. |
| `451.any-square-removed` | agrees | `certified-witness` | All 100 single-cell deletions verified to admit a valid $\{33,33,33\}$ 3-coloring via row/col swaps of `v4b.1702`. |
| `497.total-and-gf-and-polya` | agrees | `certified-exhaustive+algebraic` | All 16 printed integers in Answer 497 (total `818,230,288,201`, $a_0..a_4$, $a_{24}, a_{25}, a_{39}, a_{40}$, $a_{60}..a_{64}$, Pólya count `14,685,630,688`) match exactly via two independent exact DPs (col-by-col $\le$ in 0.85 s; row-by-row $\ge$ in 0.96 s; brute-force checked for $\le 4\times 4$), Burnside's lemma, and OEIS `A089006` (rev 42) / `A002724` (rev 106). |

### Key Certified Algebraic Proofs (Solver-Free)

1. **Horsley's upper bound for all even $m$ with $\binom{m}{2} = 3n$ (Ex 448 / `err4f6.textxt:1430`).**
   Let a quad-free $m \times n$ matrix have $r = 3n - k$ ones with column sizes $c_j = 3 + d_j$ ($\sum d_j = -k$) and $u = \binom{m}{2} - \sum \binom{c_j}{2} \ge 0$ uncovered row-pairs. Then $2u = 5k - \sum d_j^2 \ge 0$. Since $m - 1$ is odd, every row must lie in at least one even-size column ($d_j$ odd) or one uncovered pair, so
   $$m \le \sum_{d_j \text{ odd}} (3 + d_j) + 2u = 14k - 4u + \sum_{j=1}^n h(d_j), \qquad h(d) = (3+d)\mathbf{1}_{d \text{ odd}} - 3d^2 - d.$$
   Because $h(0) = h(1) = h(-1) = 0$ and $h(d) \le 3 + 2|d| - 3d^2 \le -5$ for all $|d| \ge 2$, we have $m \le 14k$, hence $k \ge \lceil m/14 \rceil$ and $Z(m,n) \le 3n + 1 - \lceil m/14 \rceil = 3n + \lfloor 1 - m/14 \rfloor$. At $m = 16, n = 40$, the closed-form cyclic decomposition of $K_{16}$ into 4 blocks $\{r, r+4, r+8, r+12\}$, 16 triples $\{x, x+1, x+7\}$, 14 triples $\{x, x+2, x+5\}$ ($x < 14$), and 6 pairs from $x = 14, 15$ achieves 118 ones (0 quads), certifying $Z(16,40) = 119$.

2. **Impossibility of symmetric lex-ordered $PG(2,3)$ at $n = 13, R = 52$ (Ex 449).**
   With 52 ones in $13 \times 13$, $\sum \binom{c_j}{2} \ge 13 \binom{4}{2} = 78 = \binom{13}{2}$ forces every row/col weight to be 4 with zero slack. Under `(185)`–`(186)` and $x_{ij} = x_{ji}$, row 1 = col 1 = `1111000000000`, so rows 2, 3, 4 partition columns $\{5..13\}$ into three 3-blocks (`{5,6,7}`, `{8,9,10}`, `{11,12,13}`). By symmetry, rows 5, 6, 7 all have `1` in column 2, so they have `0` in $\{5,6,7\}$ and their remaining three 1s each must be pairwise disjoint subsets of the 6 columns $\{8..13\}$ — impossible since $3 \times 3 = 9 > 6$. By contrast, without `(185)`–`(186)`, the cyclic Hankel polarity $M_{ij} = [i + j \in \{0,1,3,9\} \bmod 13]$ is symmetric and quad-free with 52 ones (and symmetric non-lex witnesses also exist for $n = 9, R = 29$ and $n = 12, R = 45$).

3. **No line $\ge 5$ or $\le 2$ in $(10,10,34)$ (Ex 450, replacing SAT in Knuth's answer).**
   If column 1 has $c_1 \ge 5$ ones (rows $A$), each of the remaining 9 columns hits $A$ in $\le 1$ row, so the $(10-c_1) \times 9$ submatrix $B$ outside $A$ has $r_B \ge 34 - c_1 - 9 = 25 - c_1$ ones. Since $b_j - 1 \le \binom{b_j}{2}$ for all integers $b_j \ge 0$, $r_B - 9 \le \sum \binom{b_j}{2} \le \binom{10-c_1}{2}$, which fails for every $5 \le c_1 \le 10$ ($20 > 19$ at $c_1 = 5$, etc.). For $Z(9,10) = 32$: 32 ones in 10 columns force $4^2 3^8$ with zero slack ($\binom{9}{2} = 36$), so every row has even degree 8 and must lie in 0 or 2 of the two 4-columns, forcing the two 4-columns to coincide (contradiction); deleting a weight-3 row of Answer 449's $10\times 10$ matrix gives 31 ones.

### Four Draft Discrepancies Observed on `pf6a` p. 274

All four were verified directly on 400 DPI renderings of `fasc6a.ps.gz` (PDF p. 282, draft dated 23 Sep 2015) and double-checked by independent methods. None appears in `sources/knuth/errata/err4f6.textxt` (final 2022) or `sources/knuth/errata/err4b.textxt` (17 Apr 2026). Because printed Volume 4 Fascicle 6 and Volume 4B are copyrighted and not freely available, whether any of the four survived into print is **`unknown`**; checking a printed copy and deciding whether to report any surviving discrepancy to Knuth is an owner-only action.

1. **Answer 449, printed $14 \times 14$ matrix:** Row 5 (`01000100001001`) $<$ Row 6 (`01001001000100`), violating `(185)` and (by symmetry) `(186)` at index 5. It satisfies only leading-4 lex (cf. p. 107's remark on shortening lex constraints to leading 4 elements). A valid full-lex symmetric $14 \times 14$ witness with 56 ones exists and is recorded in `data/ex449-results.json`.
2. **Answer 449, parenthetical impossibility claim for $n = 16$ with five 1s in the top row:** `pf6a` states symmetric solutions obeying `(185)`–`(186)` are impossible *"when $n = 9, 12, 13$ (and also when $n = 15$ and $16$ if we insist on five 1s in the top row)."* While $n = 15, R = 61, k = 5$ is indeed impossible (`0` solutions certified by both `ex449_sym_certify.c` [86,620 nodes] and `ex449_sym_crosscheck.c` [147,257,678 nodes]), **$n = 16, R = 67, k = 5$ has 18 explicit full-lex symmetric solutions** (e.g. top row `1111100000000000`, row weights `[5,4,4,4,3,4,4,4,5,4,4,4,5,4,5,4]`, verified independently in `tools/ex449_verify.py`). By pigeonhole on rows 2–5 ($16 - 5 = 11 < 4 \times 3$), every such solution must have a row of weight $\le 3$.
3. **Answer 450, line 1:** Prints *"add the unary clause $(\bar x_{15})$ to the others; this problem is rapidly found to be unsatisfiable"*. Under `(184)`–`(186)` with $\sum x_{ij} \ge 34$, $(\bar x_{15})$ is satisfiable (the unique 34-one witness printed right above it in Answer 449 has $x_{15} = 0$); the unsatisfiable clause is the positive literal $(x_{15})$.
4. **Answer 450, last line:** Prints *"$AB = \{a, b, cd\}$, $AC = \{a, c, ad\}$, etc."* Since $A = \{a, ab, ac, ad\}$, $AC = \{a, c, ad\}$ shares $\{a, ad\}$ with $A$ (a quad). It must be $AC = \{a, c, bd\}$.

### What this does and does not establish

- **Establishes:** All 15 sub-claims in `pf6a` exercises 447–451, 497 and `err4f6.textxt:1430` are settled with 100% solver-free certification (algebraic proofs, direct witnesses, and exact exhaustive backtrack/DP cross-checked by independent code and OEIS).
- **Does not establish:** Whether the four `pf6a` p. 274 discrepancies were fixed before printed v4f6 (Dec 2015) or v4b (Oct 2022), or whether the BDD node count (`71,719 nodes` in Answer 497, which depends on variable ordering) matches Knuth's specific BDD ordering. Nothing in `inventory/` is changed.

### Budget

About 35 minutes wall time total (including the ~4-minute independent cross-check of `n = 15, R = 61, k = 5`), well within the frozen 90-minute wall budget and 8 GB RAM.

