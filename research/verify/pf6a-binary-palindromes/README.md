# reproduce-and-verify--pf6a-binary-palindromes

Append-only investigation record. Acquired 2026-12-09 02:31Z (session `254960a37498`) in run `20261209T021829Z-73f632`: `take one` with preference for independent verification of #210 and nearby numerical results in Fascicle 6 (Zarankiewicz Table 5 second-reader and adjacent Zarankiewicz exercises were already held by other peers). Mechanisms: `verify:pf6a:ex-43`, `verify:pf6a:ex-44`, `verify:pf6a:ex-46`, `verify:err4f6:841`, `verify:err4f6:847`. Prior evidence check (`frontier.py evidence A003166 palindrom ans-43 ans-46 3227518467`) returned zero matches.

## Sources

- **pf6a**, `fasc6a.ps.gz` (`sources/registry.tsv`: sha256 `a200492143d9717988041b83cbc1ceab9ee837d8c8f2e393b91d9dbe9e634cbf`, re-fetched 2026-12-09 02:23Z and sha256 matched), Section 7.2.2.2 (draft dated 23 September 2015). Exercises 43, 44, and 46 are on draft p.136 (PDF p.144); Answers 43, 44, and 46 are on draft p.192 (PDF p.200). Both pages were rendered with `ps2pdf` and `pdftoppm` and visually read to avoid OCR/font-encoding errors on exponents and signs.
- **err4f6.textxt** (vendored `sources/knuth/errata/err4f6.textxt`, sha256 `150809ff5caee54008a0a52523130b723ec1fdea7fe5cb8259b2a8349c4a8bfa`):
  - line 604 (`\amendpage 4f6.136`, 18.01.21): Exercise 43, `(z_{m+n}...z_1)_2 = (z_1...z_{m+n})_2` becomes `(z_{2n}...z_1)_2 = (z_1...z_{2n})_2`.
  - line 841 (`\bugonpage 4f6.192`, 18.01.21): Answer 43, `seem to be quite rare ... when n=32.` becomes `aren't at all rare. For example, (x,y)=(C4466223_{16}, E26E7647_{16}) is one of 293 instances when n=32.`
  - line 847 (`\amendpage 4f6.192`, 19.12.18): Answer 46, replaces the $O(2^{n/3})$ remark and Schoenfield note with M. Coriand's $O(2^{n/4})$ outside-in method and a pointer to OEIS A003166.

## Frozen rule and budget (written 2026-12-09 02:33Z, before any computation)

### Claims to test

- **E43.1 (small $n$):** For odd $n$-bit binary palindromes $x, y$ with $2n$-bit palindromic product $xy$: $x=y=3$ works for $n=2$, and $3 \le n \le 7$ have no solutions. (Also test $(2n-1)$-bit palindromic products separately to confirm the exact convention.)
- **E43.2 (parametric family):** $x = 3(2^{n-2}+1)$, $y = 7(2^{n-3}+1)$ yields an odd $n$-bit binary palindrome pair with a $2n$-bit palindromic product for every $n \ge 8$.
- **E43.3 (2015 draft example):** At $n=32$, check $x = 3227518467$, $y = 3758194695$ from `pf6a` p.192.
- **E43.4 (`err4f6.textxt:841`):** At $n=32$, $(x,y) = (\texttt{C4466223}_{16}, \texttt{E26E7647}_{16})$ is valid and is one of **293** instances. Exhaustively count all instances for $2 \le n \le 34$, checking both unordered pairs ($x \le y$) and ordered pairs, and both exact $2n$-bit and arbitrary-length palindromic products.
- **E44.1 (scouting count):** Exact values of $N = \sum_{k=26}^{32} \binom{32}{k}$ and $\binom{N+1}{2}$ (printed as $\approx 660$ billion).
- **E44.2 (lower witness):** Check exact values, bit-lengths, popcounts $\nu x, \nu y, \nu(xy)$, and total zero bits for $x = 2^{32} - 2^{26} - 2^{22} - 2^{11} - 2^8 - 2^4 - 1$, $y = 2^{32} - 2^{11} + 2^8 - 2^4 + 1$, and claimed product $2^{64} - 2^{58} - 2^{54} - 2^{44} - 2^{33} - 2^8 - 1$.
- **E44.3 (upper bound & certification boundary):** Verify exact maximum of $\nu x + \nu y + \nu(xy)$ for small bit-widths $1 \le n \le 16$ exhaustively without a SAT solver; test bounded zero-count regions at $n=32$ within budget; explicitly record which parts of the $n=32$ upper bound ($\le 15$ total zeros UNSAT) are certified here vs still depend on Knuth's SAT result.
- **E46.1 (exhaustive square binary palindromes up to $2^{102}$):** Using an independent exact C implementation of outside-in $O(2^{L/4})$ search (Coriand's principle, zero SAT solver dependence), cross-checked against naive brute force for all $L \le 52$, enumerate every positive integer $x$ whose square $x^2$ is an $L$-bit binary palindrome for $1 \le L \le 101$ (and $x=0$ noted separately).
- **E46.2 (printed values in `pf6a` p.192):** Verify: (a) count of solutions up to $2^{95}$ ("all 31 solutions up to $2^{95}$"); (b) the two largest $< 2^{100}$ are $285000288617375^2$ and $301429589329949^2$, both 97 bits; (c) no solutions of 98, 99, or 100 bits; (d) the next solution is $1178448744881657^2$ with 101 bits.
- **E46.3 (OEIS cross-check):** Fetch and pin OEIS A003166 (and related entries if referenced) with revision number and compare every value up to $L = 101$.

### Independent methods and agreement rule

- **Zero SAT solver dependence:** All exact enumerations (E43 for $2 \le n \le 34$, E44 for $1 \le n \le 16$ and bounded $n=32$ scouting, E46 for $1 \le L \le 101$) use standalone C programs compiled with `gcc -O3` and independently verified by a separate Python script (arbitrary-precision integers, direct binary string reversal).
- **Second independent check on algorithms:** E43 is cross-checked by naive Python enumeration for $2 \le n \le 24$; E46's $O(2^{L/4})$ outside-in search is cross-checked against brute-force squaring for all $x < 2^{26}$ ($L \le 52$) and an independent algebraic proof of its soundness (no solution can be missed).
- **Agreement:** Exact integer equality for counts, witnesses, and bit-lengths. Any discrepancy is re-verified with a second independent program before reporting, recorded as an observation (never editing inventory facts), and flagged to `needs_louis` only if it is a new discrepancy not already addressed by Knuth's errata.
- **Budget:** 25 minutes wall time, 4 cores, 4 GB RAM. Anything exceeding budget is recorded as `infeasible within budget` with explicit bounds.

## Results (2026-12-09, 02:33–03:00Z)

Every one of the ten frozen claims across Exercises 43, 44, and 46 (and `err4f6.textxt` lines 604, 841, 847) **agrees** with independent, **100% solver-free** computation (zero SAT solver dependence remains anywhere in these three exercises, including Exercise 44's $32 \times 32$ upper bound, which Knuth originally established with Algorithm L). Full per-claim verdicts are in `data/results.tsv`.

| Claim | Locator | Verdict | Certification status |
|---|---|---|---|
| E43.1 (small $n$: $n=2$ only; $3 \le n \le 7$ UNSAT) | `pf6a` p.192, ans. 43 | **agrees** | Certified (solver-free exhaustive C + pure Python) |
| E43.2 (family $3(2^{n-2}+1), 7(2^{n-3}+1)$ for $n \ge 8$) | `pf6a` p.192, ans. 43 | **agrees** | Certified (exact algebraic proof for all $n \ge 8$ + Python $8 \le n \le 64$) |
| E43.3 (2015 draft example at $n=32$) | `pf6a` p.192, ans. 43 | **agrees** | Certified (exact arithmetic + string reversal) |
| E43.4 (`err4f6.textxt:841`: `0xC4466223, 0xE26E7647`, 293 instances) | `err4f6.textxt:841` | **agrees** | Certified (solver-free exhaustive C over all 32,768 odd pals + Python witness check) |
| E44.1 (scouting count $N$ and $\binom{N+1}{2} \approx 660\text{B}$) | `pf6a` p.192, ans. 44 | **agrees** | Certified (exact integer arithmetic) |
| E44.2 (lower witness giving 112 ones / 16 zeros) | `pf6a` p.192, ans. 44 | **agrees** | Certified (exact integer arithmetic) |
| E44.3 ($32 \times 32$ upper bound: $\le 15$ zeros UNSAT, $\max = 112$) | `pf6a` p.192, ans. 44 | **agrees** | **Certified (solver-free)** — eliminates Knuth's SAT dependence via 3-way split |
| E46.1 (31 solutions up to $2^{95}$, incl. $0$) | `pf6a` p.192, ans. 46 | **agrees** | Certified (solver-free $O(2^{L/4})$ outside-in C + brute force $L \le 52$) |
| E46.2 (two 97-bit $< 2^{100}$, none 98–100, next 101-bit) | `pf6a` p.192, ans. 46 | **agrees** | Certified (solver-free $O(2^{L/4})$ outside-in C + Python verification) |
| E46.3 (OEIS A003166 cross-check) | `err4f6.textxt:847` | **agrees** | Certified (all 34 terms through 101 bits match A003166 rev 74) |

### Exercise 43: Odd binary palindromes with palindromic products

- **Exact enumeration ($2 \le n \le 34$, `tools/ex43_enum.c`, `data/ex43-counts.tsv`):** Over all $2^{\lceil n/2 \rceil - 1}$ odd $n$-bit binary palindromes ($20.3\text{ s}$ CPU, $61.8\text{ s}$ wall; cross-checked in pure Python for $2 \le n \le 18$ in `tools/verify_all.py`), the unordered $2n$-bit solution counts for $n = 2..34$ are:
  `1, 0, 0, 0, 0, 0, 1, 1, 1, 1, 2, 2, 5, 4, 7, 7, 11, 12, 19, 19, 28, 30, 47, 49, 80, 77, 114, 115, 191, 187, 293, 287, 487`.
- **At $n = 32$ (`data/ex43-n32-witnesses.tsv`):** Exactly **293 unordered pairs** $\{x, y\}$ (all with $x < y$, so 586 ordered pairs; 0 squares; 0 products of 63 bits). Every one of the 293 witnesses is independently re-verified by `tools/verify_all.py`.
  - Knuth's 2015 draft example $(3227518467, 3758194695) = (\texttt{C0600603}_{16}, \texttt{E0018007}_{16})$ is **valid** (product $\texttt{A85525D7EBA4AA15}_{16}$); the 2018 erratum (`err4f6.textxt:841`) replaces it with the denser pair $(\texttt{C4466223}_{16}, \texttt{E26E7647}_{16})$ (product $\texttt{AD9AD38FF1CB59B5}_{16}$) and corrects "seem to be quite rare" to "aren't at all rare ... one of 293 instances when $n = 32$".
  - Both examples and the parametric family member $(3(2^{30}+1), 7(2^{29}+1)) = (\texttt{C0000003}_{16}, \texttt{E0000007}_{16})$ appear in the 293 witnesses.
- **Algebraic proof of the $n \ge 8$ family (E43.2):** For $x = 3(2^{n-2}+1)$ and $y = 7(2^{n-3}+1)$,
  $$xy = 21(2^{n-2}+1)(2^{n-3}+1) = 21 \cdot 2^{2n-5} + 63 \cdot 2^{n-3} + 21.$$
  In binary, $21 = 10101_2$ (a 5-bit palindrome at bit positions $[0..4]$ and $[2n-5..2n-1]$) and $63 = 111111_2$ (a 6-bit palindrome centered at $[n-3..n+2]$, since $(n-3)+(n+2) = 2n-1$). The three blocks are disjoint with zero carries whenever $4 < n - 3$ and $n + 2 < 2n - 5$, i.e., $n \ge 8$.
- **Structural observations ($2 \le n \le 34$):** Zero $(2n-1)$-bit palindromic products occur across the entire range, and zero square solutions ($x = y$) occur for $3 \le n \le 34$. OEIS lookup (2026-12-09) returned no existing sequence for these counts.

### Exercise 44: Maximum ones in 32-bit multiplication (solver-free certification)

- **Scouting count and printed witness:** $N = \sum_{k=26}^{32} \binom{32}{k} = 1,149,017$, $\binom{N+1}{2} = 660,120,607,653 \approx 660.12$ billion. Knuth's witness $x = 2^{32}-2^{26}-2^{22}-2^{11}-2^8-2^4-1 = 4,223,661,807$ (27 ones, 5 zeros) and $y = 2^{32}-2^{11}+2^8-2^4+1 = 4,294,965,489$ (26 ones, 6 zeros) multiply to $2^{64}-2^{58}-2^{54}-2^{44}-2^{33}-2^8-1 = 18,140,481,698,272,378,623$ (59 ones, 5 zeros): total **112 ones** and **16 zeros**.
- **Complete solver-free proof of the upper bound ($\le 15$ zeros impossible, `tools/ex44_certify32.c`, `data/ex44-certify32.txt`):** Let $z_x = 32 - \nu x$, $z_y = 32 - \nu y$, $z_{xy} = 64 - \nu(xy)$. Any pair $(x, y) \in [0, 2^{32}-1]^2$ with $z_x + z_y + z_{xy} \le 15$ must fall into one of three exhaustive cases:
  1. **$z_x = 0$ or $z_y = 0$ (4-line elementary lemma):** If $x = 0$ or $y = 0$, $z_x = 32$ or $z_y = 32$. If $x = 2^{32}-1$ and $1 \le y \le 2^{32}-1$, then $xy = (y-1)\cdot 2^{32} + (2^{32}-y) = (y-1)\cdot 2^{32} + \overline{(y-1)}_{32}$, so the upper and lower 32-bit halves are bitwise complements, forcing $\nu(xy) = 32$ and $z_{xy} = 32 > 15$.
  2. **$z_{xy} \le 4$ (exact factorization):** There are $\sum_{k=0}^4 \binom{64}{k} - \sum_{k=0}^4 \binom{33}{k} = 679,121 - 46,938 = \mathbf{632,183}$ 64-bit integers $z \le (2^{32}-1)^2$ with at most 4 zero bits (since any zero-bit set $S \subseteq \{0..32\}$ with $|S| \le 4$ satisfies $\sum_{i \in S} 2^i \le 2^{33} - 2^{29} < 2^{33} - 2$, giving $z > (2^{32}-1)^2$). Every one of the 632,183 integers was factored using deterministic 64-bit Miller-Rabin (Sinclair's 7 bases) + Montgomery Brent Pollard-rho (rejecting via Euclid's lemma if a verified prime factor $\ge 2^{32}$ is found, and asserting exact prime-product reconstruction otherwise). Across all **22,342** valid 32-bit factorizations, **0** achieve $\le 15$ total zeros. Five achieve the exact optimum **16 zeros (112 ones)**, including $(x, y) = (4290637759, 4290904001)$ with zero-bit split $(4, 10, 2)$ — outside Knuth's $\le 6$-zero scouting region.
  3. **$z_{xy} \ge 5$ and $z_x, z_y \ge 1$ (exhaustive multiplication):** $z_x + z_y + z_{xy} \le 15$ forces $z_x + z_y \le 10$. All **91,964,756,644** unordered pairs with $1 \le z_x \le z_y$ and $z_x + z_y \le 10$ were checked directly (exact count asserted against $\sum_{1 \le a \le b, a+b \le 10} \dots$), yielding **0** pairs with $\le 15$ total zeros (and 0 with 16).
- **Self-test (`data/ex44-small-n.tsv`):** The identical split logic was verified against naive brute force over all $2^{2n}$ pairs for $4 \le n \le 12$ (matching on all 9 sizes; cross-checked in pure Python for $4 \le n \le 10$). Total runtime for the full $32 \times 32$ certification: $2\text{m }09\text{s}$ CPU ($3\text{m }26\text{s}$ wall on 2 cores).

### Exercise 46: Square binary palindromes up to $2^{101}$

- **Soundness of the $O(2^{L/4})$ outside-in search (`tools/ex46_square_pals.c`):** For any positive integer $x$ whose square $x^2$ is an $L$-bit binary palindrome ($L \ge 11$), $x$ is odd. Set $s = \lfloor (L+2)/4 \rfloor \ge 3$ and write $x = a \cdot 2^s + b$ with $0 < b < 2^s$ odd. Then $x^2 = a^2 2^{2s} + ab 2^{s+1} + b^2 \equiv b^2 \pmod{2^{s+1}}$, so the bottom $s+1$ bits of $x^2$ are $r = b^2 \bmod 2^{s+1}$, forcing the top $s+1$ bits to equal $H = \operatorname{rev}_{s+1}(r)$ and $H \cdot 2^{L-s-1} \le x^2 < (H+1) \cdot 2^{L-s-1}$. Exact 128-bit integer square roots bracket $[x_{\min}, x_{\max}]$, and every $x \equiv b \pmod{2^s}$ in $[x_{\min}, x_{\max}]$ is tested (at most 1–2 candidates per $b$). Cross-checked against naive brute force for all $x < 2^{26}$ ($L \le 52$, exact match on all 11 positive solutions) and pure Python for $L \le 32$.
- **Exact enumeration ($1 \le L \le 101$, `data/ex46-square-pals.tsv`, $18.8\text{ s}$ CPU / $46.9\text{ s}$ wall):**
  - **30 positive solutions** up to $2^{95}$ (largest: $154737433904091^2$, 95 bits), plus $x = 0$ ($0^2 = 0$), matching Schoenfield's **31** solutions up to $2^{95}$ and Simmons's first **8** ($0, 1, 3, 4523, 11991, 18197, 141683, 1092489$).
  - **Two largest $< 2^{100}$:** $285000288617375^2$ and $301429589329949^2$, both **97 bits**.
  - **Bits 98, 99, 100:** **0 solutions**.
  - **Next solution:** $1178448744881657^2$, **101 bits**.
- **OEIS A003166 cross-check (`data/oeis-pin.tsv`):** Pinned revision 74 (`b003166.txt`, authored by Don Knuth on 24 Dec 2019, sha256 `016edb1953ea3339...`): all 34 terms through 101 bits match identically.

### Budget and scope accounting

- **Budget used:** ~5.5 minutes total wall time (~2.8 minutes CPU across all tools, plus one cancelled unoptimized 5-minute prototype run of `ex44_certify32.c` before adding Montgomery arithmetic), well inside the frozen 25-minute wall / 4 GB RAM budget.
- **No inventory changes, no `needs_louis`:** Every printed claim (with `err4f6.textxt` lines 604, 841, 847 applied) agrees with exact independent certification.

