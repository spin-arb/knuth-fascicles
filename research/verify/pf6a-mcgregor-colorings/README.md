# reproduce-and-verify--pf6a-mcgregor-colorings

Append-only investigation record. Acquired 2026-12-09 02:28Z (session `06151d25ac1d`) in run `20261209T021829Z-73f632`: `take one` with preference for independent verification of `#210` and nearby Fascicle 6 numerical results (with `zarankiewicz-table-5-second-reader` and `pf6a-zarankiewicz-exercises` already held live by other peers). Mechanisms `verify:err4b:205`, `verify:err4f6:110`, `verify:pf6a:ex15-20`. No prior investigation has verified the McGregor graph coloring values, counts, or errata of Section 7.2.2.2 exercises 15–20 (`grep -rli mcgregor research/` showed only locator/inventory metadata in `pf6a-sat-applications` and `prefascicles-5-7`).

## Sources

- **pf6a**, `fasc6a.ps.gz` (`sources/registry.tsv`: sha256 `a200492143d9717988041b83cbc1ceab9ee837d8c8f2e393b91d9dbe9e634cbf`, re-fetched 2026-12-09 02:23Z and sha256 matched), Section 7.2.2.2, draft dated 23 September 2015:
  - Main text p.7 (Fig. 33): McGregor's graph of order 10 has 110 vertices and 324 edges; Randal Bryant's 4-coloring using one color 7 times is stated to be unique (up to color permutation).
  - Exercises 15–20 on p.134; Answers 15–20 on pp.186–188 (read from both Ghostscript `pdfwrite` + `pdftotext -layout` and 150-dpi PNG renderings of PDF pages 194–196 to verify every inequality, floor bracket, and formula symbol).
- **err4b.textxt:205** (vendored `sources/knuth/errata/err4b.textxt` lines 1597–1600, dated `24.05.24`): Volume 4B p.552 line 8 of answer 19: `(1, 3, 4, 8, 9, 13)` becomes `(1, 3, 4, 7, 9, 13)`, changing the printed value of $h(6)$ from $8$ to $7$. The draft `pf6a` p.188 already prints `(1, 3, 4, 8, 9, 13)`.
- **err4b.textxt:203** (`sources/knuth/errata/err4b.textxt` lines 1573–1591, dated `25.07.02`) and **err4f6.textxt:112** (`sources/knuth/errata/err4f6.textxt` lines 821–824, dated `22.06.21`): Volume 4B p.551 / Fascicle 6 p.187 answer 17 SAT encoding corrections.
- **err4b.textxt:204** (`sources/knuth/errata/err4b.textxt` lines 1593–1595, dated `25.07.02`): Volume 4B p.552 line 3 of answer 19 (`vertices v_x -> variables v_x`).
- **err4f6.textxt:110** (`sources/knuth/errata/err4f6.textxt` lines 812–814, dated `21.04.05`): Fascicle 6 p.186 line 1 of answer 16: strengthens `There's a unique 4-clique when n >= 5` to `for all n >= 3`.
- **OEIS check (2026-12-09 02:30Z):** Queries to `oeis.org` for `McGregor`, `99,1814,107907`, `2,2,3,4,5,7,7,7,8,9,10`, `4,6,10,13,17,23,28,35,42`, and `1,3,4,7,9,13,18,23` returned no matching OEIS sequence for these McGregor graph invariants.

## Frozen rule and budget (written 2026-12-09 02:31Z, before any computation)

### Claims under test

1. **E15 (pf6a p.186, answer 15):** For all $n \ge 3$ (tested $3 \le n \le 30$), the edge rules of answer 15 define a simple, connected graph $G_n$ on $N = n(n+1)$ vertices with exactly $3N - 6$ edges (Euler maximal planar count).
2. **E16 & err4f6.textxt:110 (pf6a pp.186–187, answer 16):** For all $n \ge 3$ (tested $3 \le n \le 30$, plus structural check), $G_n$ has a unique 4-clique, namely $\{(0,n-2), (0,n-1), (1,n-1), (n,n-1)\}$. Also check the secondary claim that every vertex other than $(0,0)$ and $(1,0)$ has neighbors forming an induced cycle of length $\ge 4$ (testing $n = 3, 4$ explicitly as well as $n \ge 5$).
3. **E19 & err4b.textxt:205 (pf6a p.188, answer 19 — primary disputed entry):** Let $h(n)$ be the maximum number of vertices of $G_n$ that can simultaneously be assigned at least two colors from $\{1,2,3,4\}$ in a valid subset-coloring (every vertex receives a nonempty subset of $\{1,2,3,4\}$, and adjacent vertices receive disjoint subsets).
   - Disputed entry: $h(6) = 7$ (`err4b.textxt:205`) vs printed $8$ (`pf6a` p.188 and unpatched v4b p.552).
   - Full printed sequence: $h(3..8) = (1, 3, 4, 7, 9, 13)$ (with the erratum for $n=6$), plus $h(9) = 18$ and $h(10) = 23$.
   - Also prove and verify the kernel-extension reduction in answer 19 (requiring each color class to be a maximal independent set preserves the exact maximum $h(n)$).
4. **E17 & E18 (pf6a p.7, p.187, answers 17–18):**
   - For $3 \le n \le 16$: $f(n) = (2, 2, 3, 4, 5, 7, 7, 7, 8, 9, 10, 12, 12, 12)$ (smallest color class size in any proper 4-coloring of $G_n$) and $g(n) = (4, 6, 10, 13, 17, 23, 28, 35, 42, 50, 58, 68, 77, 88)$ (largest color class size in any proper 4-coloring of $G_n$), and $g(n) = \alpha(G_n)$ (maximum independent set size).
   - Answer 18 explicit construction: valid proper 4-coloring for all $n \ge 4$ (tested $4 \le n \le 60$) matching the exact printed color distribution formula and achieving both $f(n)$ and $g(n)$ for $4 \le n \le 16$.
   - Uniqueness claims: (a) p.7 claim that Bryant's 4-coloring of $G_{10}$ with a color class of size 7 is unique up to color permutation; (b) answer 18 conjecture that the maximum independent set of $G_n$ is unique when $n \equiv 0 \pmod 6$ and $n > 6$ (tested at $n = 6$ and $n = 12$).
5. **E20 (pf6a p.188, answer 20):** Exact counts of proper 4-colorings of $G_n$ modulo $4!$ (fixing the unique 4-clique to colors $0,1,2,3$): printed values for $3 \le n \le 9$ are $(6, 99, 1814, 107907, 9351764, 2035931737, 847019915170)$, and frontier-width bound $|F_t| \le 2n - 1$ with at most $3^{2n-2}$ feasible frontier states.

### Independent methods and certification taxonomy

Every claim will explicitly record which parts are **certified without trusting a SAT solver** and which (if any) still depend on an uncertified solver verdict:

- **Lower bounds / witnesses (all solver-free certified):** Every witness coloring, subset-coloring, or independent set is checked by standalone pure-Python code (`tools/mcgregor.py`) that builds $G_n$ directly from Answer 15 and verifies every edge, color count, and vertex subset with zero solver code.
- **Upper bounds — Method M1 (independent non-SAT exact computation in C, `tools/exact_nosat.c`):** Direct backtracking / branch-and-bound on $G_n$ with no CNF encoding and no SAT solver, applied to $h(n)$ (targeting at least $n = 3..6$, including the disputed $h(6) \le 7$, and larger $n$ within per-case timeout), $\alpha(G_n)$, and $f(n)$ for small $n$. Also exact frontier dynamic programming in C (`tools/count_4col.c`) for E20 4-coloring counts (solver-free exact integer arithmetic).
- **Upper bounds — Method M2 (SAT with independent proof-certificate verification):** Fresh DIMACS CNF encoding (verified on small $n$ against M1, with symmetry breaking only on the unique 4-clique proved in E16 and, where explicitly noted, the proved kernel-extension lemma) solved by CaDiCaL emitting a proof certificate (LRAT or DRAT), which is then independently verified down to the empty clause by a small, standalone, zero-dependency proof checker (`tools/cert_check.c`) written from scratch without SAT-solver code.
- **Certification labels recorded per entry in `data/results.tsv`:**
  - `certified-direct`: exact algebraic/structural check or solver-free exact enumeration / DP / non-SAT branch-and-bound.
  - `certified-proof`: SAT UNSAT proof certificate verified independently by `tools/cert_check.c` (depends only on the CNF encoding and standalone checker, not on CaDiCaL).
  - `certified-both`: settled independently by BOTH `certified-direct` (non-SAT) AND `certified-proof` (checked proof certificate).
  - `solver-dependent`: SAT solver returned UNSAT within budget, but proof-certificate verification or non-SAT cross-check exceeded budget.
  - `infeasible within budget`: neither settled nor bounded tightly within budget (best bounds recorded).

### Agreement criterion and budget

- **Agreement:** Exact equality for every integer count, extremal value, clique count, and Boolean property. Any unexpected discrepancy against printed text (other than the already-published errata `err4b.textxt:205` and `err4f6.textxt:110`) is re-verified with a second independent method before reporting, recorded as an observation with both values, and flagged in `needs_louis` (never "corrected" in the inventory).
- **Budget:** 45 minutes wall clock, single VM (all available cores), 8 GB RAM; per-instance timeout of 180 s for non-SAT branch-and-bound or proof checking before downgrading an entry to `solver-dependent` or `infeasible within budget`.

## Results (2026-12-09, 02:31–02:50Z)

52 claims were evaluated under the frozen rule (`data/claims.tsv`, `data/results.tsv`, `data/witnesses.tsv`). All 36 stored witnesses ($h(3..10)$, $f(3..16)$, $g(3..16)=\alpha(G_{3..16})$) are independently re-checked without solver code by `tools/reverify_witnesses.py` (`VERIFIED ALL 36 WITNESSES SOLVER-FREE`). **Zero** settled entries depend on trusting an unverified SAT solver verdict: every settled upper bound or uniqueness proof is certified either by direct non-SAT combinatorial computation (`certified-direct`), by an independently verified text LRAT proof checked down to the empty clause by `tools/cert_check.c` (`certified-proof`), or by both (`certified-both`).

| Category | Claims | Verdict summary | Upper-bound / proof certification |
|---|---|---|---|
| E15 graph definition ($n=3..30$) | 1 | **agrees** ($N=n(n+1)$, $E=3N-6$, simple, connected, triangulation) | `certified-direct` (`mcgregor.py` + `exact_nosat.c` matching Knuth's `mcgregor-graph.w`) |
| E16 & `err4f6.textxt:110` 4-cliques ($n=3..30$) | 3 | **disagrees with `err4f6.textxt:110` at $n=3,4$** (2 four-cliques each); **agrees** for $5 \le n \le 30$ (1 unique 4-clique) | `certified-direct` (two independent enumerators + `pf6a` p.134 diagram + algebraic proof below) |
| E19 & `err4b.textxt:205` $h(3..8)$ | 6 | **5 agree**; **$h(6)=7$ agrees with `err4b.textxt:205`** (draft printed 8 is impossible) | `certified-both` (`exact_nosat.c` in 7.3 s total AND raw-CNF LRAT verified by `cert_check.c`, no kernel clauses) |
| E19 $h(9)=18$, $h(10)=23$ | 2 | **2 agree** | `certified-proof` (LRAT verified by `cert_check.c` in 5.20 s / 4.19 s, using the proved 4-clique & kernel-extension lemmas) |
| E17 $f(3..16)$ | 14 | **14 agree**: `(2, 2, 3, 4, 5, 7, 7, 7, 8, 9, 10, 12, 12, 12)` | `certified-proof` (all $14 \times 4 = 56$ clique cases LRAT-verified by `cert_check.c`) |
| E17–18 $g(3..16) = \alpha(G_{3..16})$ | 14 | **14 agree**: `(4, 6, 10, 13, 17, 23, 28, 35, 42, 50, 58, 68, 77, 88)` | `certified-both` ($n=3..12$: `exact_nosat.c` + LRAT); `certified-proof` ($n=13..16$: LRAT) |
| E18 coloring ($4 \le n \le 60$) & uniqueness | 4 | **4 agree** (valid coloring + formula; Bryant $G_{10}$ unique; $G_6$ has 21 MIS; $G_{12}$ has 1 unique MIS) | `certified-direct` (coloring, $G_6$ MIS); `certified-proof` (Bryant $G_{10}$); `certified-both` ($G_{12}$ MIS) |
| E20 4-coloring counts ($3 \le n \le 10$) | 8 | **7 agree** ($3 \le n \le 9$: `6, 99, 1814, 107907, 9351764, 2035931737, 847019915170`); $n=10$ **infeasible within budget** | `certified-direct` (`count_4col.c` exact frontier DP, brute-force matched $n=3..5$; $|F_t|=2n-1$ verified for $3 \le n \le 12$) |

### 1. Disputed entry `err4b.textxt:205` ($h(6) = 7$ vs printed $8$) — settled and double-certified

`pf6a` p.188 (23 Sep 2015) printed $h(n) = (1, 3, 4, 8, 9, 13)$ for $n = (3, 4, 5, 6, 7, 8)$, and `err4b.textxt:205` (24 May 2024, Volume 4B p.552 line 8 of answer 19) changed $8$ to $7$. Three independent checks confirm **$h(6) = 7$**:

1. **Lower bound ($h(6) \ge 7$, solver-free verified):** `data/witnesses.tsv` row `h 6` gives an explicit 42-vertex subset-coloring of $G_6$ with 7 vertices receiving 2 colors and 35 vertices receiving 1 color; `tools/reverify_witnesses.py` checks all 120 edges and 42 vertices with zero solver code.
2. **Upper bound Method M1 (non-SAT combinatorial proof, `tools/exact_nosat.c`):** Using the triangulation lemma proved below, every double-colored vertex set $D$ in $G_6$ must be an independent set contained in the 30-vertex set $B_6 = \{v \in V(G_6) : G_6[N(v)] \text{ is bipartite}\}$, and assigning a 2-color mask $\{c_1, c_2\}$ to $v \in D$ forces $N(v)$ into one of the two proper 2-colorings using the complementary pair $\{c_3, c_4\}$. Fixing the unique 4-clique $\{(0,4),(0,5),(1,5),(6,5)\}$ to singletons $\{1\},\{2\},\{3\},\{4\}$ (exact by 4-color symmetry), exact branch-and-bound exhaustively proves $h(6) \le 7$ in **4,458 search nodes (0.010 s)** with no SAT solver and no CNF encoding. The same non-SAT program independently certifies all six values $h(3..8) = (1, 3, 4, 7, 9, 13)$ in 7.3 s total.
3. **Upper bound Method M2 (raw CNF + LRAT proof certificate, `tools/verify_sat_and_cert.py` + `tools/cert_check.c`):** Encoding the literal Answer 19 clauses **without** kernel clauses, CaDiCaL 1.7.3 proves $h(6) \ge 8$ UNSAT in 2.17 s and emits a text LRAT proof that our standalone zero-dependency C verifier `tools/cert_check.c` checks down to the empty clause in **0.29 s**.

**Triangulation and kernel-extension lemmas (used in M1 and for $h(9), h(10)$):**
- *Triangulation lemma:* Every edge $(u, v)$ of $G_n$ ($n \ge 3$) lies in a triangle $(u, v, w)$ (verified directly on $G_n$ at runtime). Consequently, in any valid subset 4-coloring $M: V \to 2^{\{1,2,3,4\}} \setminus \{\emptyset\}$: (i) no vertex can receive $\ge 3$ colors (since its neighbors contain an edge and cannot all share the single remaining color); (ii) no two adjacent vertices $u, v$ can both receive 2 colors (since $M(u) \cup M(v) = \{1,2,3,4\}$ would leave their common neighbor $w$ with $M(w) = \emptyset$); (iii) if $|M(v)| = 2$, then every $w \in N(v)$ receives a singleton from the complementary 2 colors, so $G_n[N(v)]$ must be bipartite, i.e. $v \in B_n$.
- *Kernel-extension lemma (Answer 19):* Given any valid subset 4-coloring $M$, each color class $S_k = \{v : k \in M(v)\}$ is an independent set and can be greedily extended to a maximal independent set (kernel) $K_k \supseteq S_k$. The resulting subset-coloring $M'(v) = \{k : v \in K_k\}$ satisfies $M'(v) \supseteq M(v)$ for all $v$, hence does not decrease $|\{v : |M(v)| \ge 2\}|$. Thus adding the kernel clauses $c(v, k) \lor \bigvee_{u \in N(v)} c(u, k)$ preserves $h(n)$ exactly. Cross-checked empirically on $n = 3..8$ (identical LRAT-verified bounds for all six values) and used to obtain LRAT-verified proofs for $h(9) \le 18$ (cert 5.20 s) and $h(10) \le 23$ (cert 4.19 s).

### 2. New discrepancy: `err4f6.textxt:110` (Answer 16 unique 4-clique amendment) is false at $n = 3$ and $n = 4$

In `pf6a` p.186 (23 Sep 2015), Answer 16 stated:
> "There's a unique 4-clique when $n \ge 5$, namely $\{(0,n-2), (0,n-1), (1,n-1), (n,n-1)\}$. All other vertices, except $(0,0)$ and $(1,0)$, are surrounded by neighbors that form an induced cycle of length 4 or more (usually 6)."

On 5 April 2021, `err4f6.textxt:110` (and `all4f6.ps.gz` p.10, sha256 `76f68c6b…7efac`) amended `when n >= 5` to `for all n >= 3`. Both independent implementations — `tools/mcgregor.py` (from `pf6a` Answer 15) and `tools/exact_nosat.c` (transcribed directly from Knuth's own `mcgregor-graph.w` in `SATexamples.tgz`, sha256 `8c2effe2…21e1eff`, which is identical to Answer 15) — find **two** 4-cliques at $n = 3$ and $n = 4$, and a unique 4-clique only for $n \ge 5$:

- **$G_3$ (12 vertices, 30 edges):** two 4-cliques: $\{(0,1), (0,2), (1,2), (3,2)\}$ and **$\{(0,0), (1,0), (3,1), (3,2)\}$** (directly visible in the drawing of $G_3$ on `pf6a` p.134, where regions `00`, `10`, `31`, `32` are mutually adjacent).
- **$G_4$ (20 vertices, 54 edges):** two 4-cliques: $\{(0,2), (0,3), (1,3), (4,3)\}$ and **$\{(0,0), (1,0), (4,2), (4,3)\}$**.
- **Algebraic proof for all $n \ge 3$:** Let $x = \lfloor n/2 \rfloor$. From Answer 15 / `mcgregor-graph.w`, $(0,0)$ and $(1,0)$ are adjacent, and their common neighbors are precisely $N(0,0) \cap N(1,0) = \{(n, x), (n, n-1)\}$. Thus $\{(0,0), (1,0), (n,x), (n,n-1)\}$ is a 4-clique if and only if $(n, x)$ is adjacent to $(n, n-1)$, which holds if and only if $x = n - 2$ (via $(j,k)-(j,k+1)$ at $j=n$), i.e., $\lfloor n/2 \rfloor = n - 2$, whose exact integer solutions for $n \ge 3$ are $n = 3$ ($x = 1$) and $n = 4$ ($x = 2$). Moreover, at $n=3$ and $n=4$ the vertex $(n, x)$ lies in that second 4-clique, so its 6 neighbors contain the triangle $\{(0,0),(1,0),(n,n-1)\}$ and do not form an induced cycle. For all $n \ge 5$ (checked exhaustively for $5 \le n \le 30$), $\lfloor n/2 \rfloor \le n - 3$, the second 4-clique disappears, every vertex outside $K^{(1)}_n \cup \{(0,0),(1,0)\}$ has an induced-cycle neighborhood of length $\ge 4$, and $K^{(1)}_n = \{(0,n-2), (0,n-1), (1,n-1), (n,n-1)\}$ is the unique 4-clique.

`err4b.textxt` (through 17 April 2026) contains no entry reverting `err4f6.textxt:110`. Because the printed Volume 4B page (`4b.551`) is not freely available, we cannot directly observe whether Volume 4B's first printing incorporated the April 2021 amendment (though `taocp.html` states that `err4f6` makes Fascicle 6 essentially consistent with Volume 4B's first printing). Nothing in `inventory/` is modified; checking printed Volume 4B answer 16 and deciding whether to report this to Knuth is an outward owner action, recorded in `findings.tsv` and the delta.

### 3. Additional observations and caveats

- **Exercise 18 MIS counts (from `exact_nosat.c`, `certified-direct`):** For $n = 3..12$, the exact numbers of maximum independent sets of size $\alpha(G_n) = g(n)$ are `(5, 34, 1, 21, 67, 6, 38, 2, 16, 1)`. In particular, $G_6$ has 21 maximum independent sets of size 13 while $G_{12}$ has a **unique** maximum independent set of size 50 (`certified-both`: non-SAT in 6.71 s and LRAT in 1.13 s), matching Knuth's conjecture (`n mod 6 = 0` and `n > 6`).
- **Exercise 20 ($n=10$):** Frontier width $|F_t| = 2n - 1 = 19$ is verified by `tools/mcgregor.py`, and exact counts for $3 \le n \le 9$ match all 7 printed values (`certified-direct`). Computing $n = 10$ (`898,431,907,970,211`) was not attempted because the observed ~10× growth in peak frontier states (`14.8M` at $n=9 \to \sim 150\text{M}$ at $n=10$) would exceed the 8 GB memory budget with our open-addressed hash table.
- **Trusted base:** For `certified-direct` entries, only the small C/Python verifiers (`mcgregor.py`, `exact_nosat.c`, `count_4col.c`). For `certified-proof` entries, only the small CNF encoder (`verify_sat_and_cert.py`) and the ~280-line standalone LRAT verifier (`cert_check.c`), NOT CaDiCaL.
- **Budget:** ~12 minutes wall clock total across 2 cores and < 1.5 GB peak RAM, well within the frozen 45 minutes / 8 GB budget.
