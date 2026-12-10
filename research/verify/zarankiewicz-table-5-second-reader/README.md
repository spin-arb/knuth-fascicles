# reproduce-and-verify--zarankiewicz-table-5-second-reader

Append-only independent second-reader verification record for PR #210 (`reproduce-and-verify--zarankiewicz-table-5`, merged at commit `0a69a20b0947f32a80d179498e4e7369d3920aa0`).

Acquired 2026-12-09 02:21Z (session `db6ef4167d35`, run `20261209T021829Z-73f632`, `antigravity`).
Mechanism: `verify:second-reader:reproduce-and-verify--zarankiewicz-table-5`.
Draws on: `reproduce-and-verify--zarankiewicz-table-5@51913f976110d9c44030c1058b8147cc8bf378a7`, `sources/knuth/errata/err4b.textxt@0a69a20b0947f32a80d179498e4e7369d3920aa0`, `research/verify/zarankiewicz-table-5@0a69a20b0947f32a80d179498e4e7369d3920aa0`.

## Sources pinned

- **`sources/knuth/errata/err4b.textxt`** (vendored; `sources/registry.tsv` row 54, expected SHA-256 `bb2ae47e307982105b3a3745e99953cff9568a13f0dd2270ae4b92cac0318994`), line 615 (`err4b.textxt:83`, dated `26.03.17`, Volume 4B p.291 Table 5, `Z(13,22): 80 -> 70`).
- **`fasc6a.ps.gz`** (`sources/registry.tsv` row 63, `https://www-cs-faculty.stanford.edu/~knuth/fasc6a.ps.gz`, expected SHA-256 `a200492143d9717988041b83cbc1ceab9ee837d8c8f2e393b91d9dbe9e634cbf`), Pre-Fascicle 6a (draft of Section 7.2.2.2, 23 September 2015), pp.106-107 (Table 5).
- **PR #210 artifacts** under `research/verify/zarankiewicz-table-5/` at commit `0a69a20b0947f32a80d179498e4e7369d3920aa0`.

## Frozen verification rule and budget (written 2026-12-09 02:23Z, before any computation)

- **Scope and claims checked:**
  1. **Primary-source fidelity:** Re-hash `err4b.textxt`, re-read entry 83 (line 615), fetch `fasc6a.ps.gz` fresh and verify its SHA-256 against `sources/registry.tsv`, render p.107 independently (`gs` + `pdftotext`), and check all 390 entries of `research/verify/zarankiewicz-table-5/data/printed-pf6a.tsv` and `SHA256SUMS` against the rendered primary text and files on disk.
  2. **Disputed entry `Z(13,22) = 70` vs printed `80` (`err4b.textxt:83`):**
     - Independently verify both recorded 69-one lower-bound witnesses (from `data/witnesses.tsv` / `data/m2-results.tsv` and from `data/m3-anneal.tsv`) using clean-room solver-free Python code that checks exact dimensions `13 x 22`, strict `{'0','1'}` alphabet on every row, exact one-count `69`, and absence of any `2 x 2` all-ones submatrix.
     - Independently check the upper-bound proof that `80` (and in fact any `r >= 71`) fails the elementary pair-counting bound, and that `r = 70` is impossible via (a) a complete algebraic proof of all three lemmas (column-size uniqueness `4^4 3^18`, row-degree parity in the 4-columns, and non-existence of even-degree four 4-blocks via double counting) requiring zero search, plus (b) an independent clean-room finite enumeration cross-checking `tools/e83_lemma.py`.
  3. **Full 390-entry solver-free audit of PR #210:**
     - Clean-room re-verification of all 390 witnesses in `data/witnesses.tsv` (and all witnesses across `m2-results.tsv`, `m2-constructions.tsv`, `m3-anneal.tsv`).
     - Clean-room re-computation of the elementary double-counting upper bound for all 390 `(m, n)` pairs (`m = 2..16`, `n = 2..27`).
     - Clean-room re-computation of feasible column-size multisets and row-type multisets for all 85 entries not settled by elementary counting, identifying every entry ruled out with zero feasible cases (solver-free arithmetic).
     - Clean-room code and schema audit of PR #210's tools (`zsat.py`, `zcols.py`, `ztypes.py`, `final.py`, `compare.py`, `e83_lemma.py`) and OEIS pin cross-check (`data/oeis-pin.tsv`).
  4. **Independent certification of SAT-dependent upper bounds:**
     - For every entry whose upper bound in PR #210 depended on an uncertified CaDiCaL 1.5.3 UNSAT verdict (not settled by elementary counting, algebraic proof, or zero feasible row-type cases), attempt independent certification using a clean-room CNF generator (independent of PySAT and PR #210's code, using sequential-counter cardinality constraints and sound block-wise symmetry breaking), CaDiCaL 1.7.4 emitting `--lrat` proof certificates, and an independent clean-room LRAT proof checker written in Python/C that verifies every derivation step down to the empty clause without trusting the SAT solver.
     - Record an explicit entry-by-entry certification ledger (`data/certification-ledger.tsv`) distinguishing:
       - `certified:counting` (elementary pair-counting bound + verified witness),
       - `certified:algebraic` (hand/algebraic proof + verified witness),
       - `certified:row-type-empty` (zero feasible row-type multisets + verified witness),
       - `certified:lrat` (clean-room CNF + verified LRAT UNSAT proofs for every case + verified witness),
       - `solver-dependent:uncertified` (exceeded LRAT budget; still rests on PR #210's uncertified CaDiCaL 1.5.3 UNSAT verdict).
- **Agreement criterion:** Exact equality on every integer entry, hash, witness check, and LRAT proof check. Any defect, schema mismatch, or disagreement found in PR #210 is recorded explicitly with exact line numbers and evidence; nothing in PR #210's frozen directory is silently edited.
- **Budget:** 30 minutes wall clock total for all verification and LRAT certification runs (per-entry LRAT cap: 30 seconds; per-case cap: 15 seconds). Any entry exceeding budget is recorded honestly as `solver-dependent:uncertified` rather than relaxing the rule.

## Results (2026-12-09 02:25–02:51Z)

Every mathematical value in PR #210 (`389` agreements with `pf6a` p.107 Table 5 and `1` disagreement `Z(13,22) = 70` vs printed `80`, confirming `err4b.textxt:83`) is **independently confirmed**, and the upper-bound certification coverage is upgraded from `308/390` certified (`82` uncertified CaDiCaL 1.5.3 verdicts) to **`390/390` certified (`0` uncertified solver verdicts)** inside the frozen budget.

### 1. Primary sources and PR #210 artifact integrity

- **`sources/knuth/errata/err4b.textxt`:** SHA-256 `bb2ae47e307982105b3a3745e99953cff9568a13f0dd2270ae4b92cac0318994` matches `sources/registry.tsv` row 54. Entry 83 (line 615) reads `\bugonpage 4b.291 in Table 5, entry for {$Z(13,22)$} (26.03.17)` with change `\ninepoint 80 \becomes 70`.
- **`fasc6a.ps.gz`:** fetched fresh from Knuth's site (`https://www-cs-faculty.stanford.edu/~knuth/fasc6a.ps.gz`), SHA-256 `a200492143d9717988041b83cbc1ceab9ee837d8c8f2e393b91d9dbe9e634cbf` matches `sources/registry.tsv` row 63. Draft page 107 (PostScript page 115, `%%Page: 107 115`) rendered independently with Ghostscript 10.02.1 + `pdftotext` 24.02.0: all **390/390** entries match `research/verify/zarankiewicz-table-5/data/printed-pf6a.tsv` (`0` mismatches). On p.107, `(13, 22)` prints `80` between `(13, 21) = 68` and `(13, 23) = 72`, the sole row-monotonicity violation in the printed table; all symmetric pairs `(m, n), (n, m)` with `2 <= m, n <= 16` agree.
- **PR #210 `SHA256SUMS`:** all `18/18` file digests match on disk.

### 2. Disputed entry `Z(13,22) = 70` vs printed `80` (`err4b.textxt:83`)

- **Lower bound (`max >= 69`, solver-free certified):** `tools/verify_independent.py` independently verified BOTH recorded `13 x 22` witnesses at `69` ones (strictly checking 13 rows, every row of length 22, alphabet `{'0','1'}`, exact 1-count 69, and zero `2 x 2` all-1 submatrices):
  - M2 witness (`data/witnesses.tsv` / `data/m2-results.tsv`): column-size histogram `4^3 3^19` (75/78 row pairs covered), row-size histogram `6^4 5^9` (150/231 col pairs covered).
  - M3 annealing witness (`data/m3-anneal.tsv`): column-size histogram `4^4 3^17 2^1` (76/78 row pairs covered), row-size histogram `6^4 5^9` (150/231 col pairs covered).
  The two witnesses are non-isomorphic (distinct column-size multisets).
- **Upper bound (`max <= 69`, purely algebraic zero-search proof — strengthens `e83_lemma.py`):**
  1. *Counting bound excludes `80` and every `r >= 71`:* for `r = 71` in `22` columns, balanced sizes `4^5 3^17` give `5·6 + 17·3 = 81 > 78 = C(13, 2)` (and `r = 80` gives `14·6 + 8·3 = 108 > 78`).
  2. *Column-size uniqueness at `r = 70`:* using the identity `C(c, 2) - (3c - 6) = (c - 3)(c - 4)/2 >= 0` (with equality iff `c in {3, 4}`), summing over `22` columns with `sum c_j = 70` yields
     `sum C(c_j, 2) = 3·70 - 6·22 + sum (c_j - 3)(c_j - 4)/2 = 78 + sum (c_j - 3)(c_j - 4)/2 <= C(13, 2) = 78`.
     Hence every `c_j in {3, 4}` (uniquely `4^4 3^18`) and equality `78 = C(13, 2)` holds: every pair of the 13 rows shares **exactly one** column.
  3. *Row parity:* a row lying in `a_i` columns of size 4 and `b_i` columns of size 3 satisfies `3 a_i + 2 b_i = 12`, forcing `a_i in {0, 2, 4}` (even) for all 13 rows.
  4. *Four 4-blocks lemma (algebraic, independent of `m = 13`):* restrict to the 4 columns of size 4, and let `n_k` be the number of rows of degree `k` in these 4 columns (`k in {0, 1, 2, 3, 4}`). Total incidence gives `n_1 + 2 n_2 + 3 n_3 + 4 n_4 = 16`, while pairwise `<= 1` column intersection gives `n_2 + 3 n_3 + 6 n_4 <= C(4, 2) = 6`. Subtracting twice the second inequality from the first gives
     `n_1 >= 4 + 3 n_3 + 8 n_4 >= 4`.
     Thus every pairwise `<= 1`-intersecting family of four 4-subsets (in ANY ground set size `m`) has at least **4** points of degree 1 (hence at least 4 odd-degree points), contradicting `n_1 = n_3 = 0` (`n_2 + 6 n_4 <= 6` vs `n_2 + 2 n_4 = 8`).
  - *Cross-checks:* (a) Independent finite enumeration in `verify_independent.py` over all `3,273,760` pairwise `<= 1`-intersecting 4-packings of four 4-subsets of `{0..12}` fixing `B_1 = {0,1,2,3}` confirms `0` even-degree packings and exact minimum `4` odd-degree points (matching `n_1 >= 4` and `tools/e83_lemma.py`). (b) Extra LRAT cross-check (`tools/certify_lrat.py`): `5/5` row-type cases LRAT-certified in `1.16s` (`9,991` RUP steps, `0` RAT steps).

### 3. Complete 390-entry certification ledger (`data/certification-ledger.tsv`)

- **Lower bounds:** `390/390` witnesses in `data/witnesses.tsv` pass strict clean-room verification (plus `377/377` in `m2-results.tsv`, `12/12` in `m2-constructions.tsv`, `390/390` in `m3-anneal.tsv`; `0` failures).
- **Upper bounds — before (PR #210) vs after (second reader):**

| Upper-bound standing | PR #210 | Second reader | Notes |
|---|---:|---:|---|
| Elementary pair-counting bound (`certified:counting`) | 305 | 305 | Independently recomputed (`0` mismatches) |
| Pure algebraic hand proof (`certified:algebraic`) | 1 (`hand+bruteforce`) | 1 (`zero-search`) | `Z(13,22) = 70`; also LRAT cross-checked (`9,991` steps) |
| Zero feasible row-type multisets (`certified:row-type-empty` + transpose) | 2 | **26** (`19` direct + `7` transpose) | 24 additional entries proved solver-free using defect conservation `sum((m-1)-load_i) = 2*slack` |
| Machine-checked LRAT proof (`certified:lrat` + transpose) | 0 | **58** (`46` direct + `12` transpose) | Clean-room Sinz sequential-counter CNF + CaDiCaL 1.7.3 `--lrat` + standalone C checker `tools/lrat_check.c` |
| Uncertified SAT solver verdict (`solver-dependent:uncertified`) | **82** | **0** | Eliminated completely within frozen 30s/entry, 15s/case caps |
| **Total** | **390** | **390** | **390/390 certified** |

- **LRAT certification summary (`data/lrat-certification.json`):** `47/47` canonical entries (`46` required + `(13,22)` cross-check) certified in `111.46s` wall time (`max` single entry `17.61s` for `(16,17)`, strictly under the frozen `30s/entry`, `15s/case` caps): `538` CNF cases (`533` required + `5` for `(13,22)`), `67` column-size multisets pruned as row-type empty, `1,766,773` LRAT derivation steps (`0` RAT steps, 100% pure RUP), every step verified down to the empty clause by `tools/lrat_check.c` (unit-tested to reject bad hints, missing empty clauses, and use of deleted clauses). Both clean-room CNF encoders (`exact_k` Sinz sequential counter and `lex_geq`) were exhaustively unit-tested on small widths before certification.

### 4. Code, schema, and summary audit of PR #210

PR #210's mathematical arguments (column-size splitting in `zcols.py`, row-type splitting in `ztypes.py`, block-wise doubly-lexical symmetry breaking via strict increase of column-major order, and Tseitin `lex_geq` in `zsat.py`) are **sound**. Four concrete record/code defects were found (recorded here without altering PR #210's frozen directory):

1. **TSV header/column mismatch (`tools/final.py:70-71, 84-87` and `data/results.tsv`):** `results.tsv` has an 11-column header (omitting `lower_by` between `lower_max` and `upper_max`), while all 390 data rows have 12 columns. Any header-driven TSV parser (`csv.DictReader`) silently shifts `upper_max`, `upper_by`, `computed_Z`, `A376167`, `A001197`, and `verdict` right by one column.
2. **README witness-source count drift (`README.md:32`):** reports `388` M2+M3, `1` M2-only (`13x22`), `1` M3-only (`16x23`), whereas `data/results.tsv` records `389` M2+M3 (`13x22` already updated to `M2+M3`), `0` M2-only, and `1` M3-only (`16x23`).
3. **OEIS overlap off-by-one (`README.md:42` and PR #210 body):** states `A376167` covers `n + k <= 14` and overlaps the table together with `A001197` in `88` entries. In fact `A376167`'s 78 pinned terms cover `n + k <= 15` (including diagonal `(7,7)`), so its union with `A001197`'s 15 table diagonals `(2,2)..(16,16)` has `78 + 15 - 6 = 87` distinct table entries (all 87 agree; `A400558` matches all 78).
4. **Minor witness-validator input gap (`tools/compare.py:12-18`):** `quad_free_ones` checks only `len(rows[0])` rather than every row's length and does not reject non-binary characters. Benign on the actual files (all witnesses pass our strict check).

### 5. What this does and does not establish

- Establishes with machine-checked certificates (zero uncertified SAT verdicts) all 390 entries of `pf6a` p.107 Table 5 and confirms `err4b.textxt:83` (`Z(13,22) = 70` vs printed `80`).
- Trusted computing base for the 58 LRAT-certified entries is reduced to: (i) the algebraic validity of column-size / row-type splitting and block-wise doubly-lexical symmetry breaking, (ii) the clean-room CNF generator (`tools/certify_lrat.py`, unit-tested), and (iii) the 310-line standalone C LRAT checker (`tools/lrat_check.c`). CaDiCaL is completely outside the TCB.
- Does not establish which printed impressions of hardcover Volume 4B carry `80` vs `70` (hardcover not freely available). No inventory files were modified, and no new discrepancy against Knuth's published errata was found (`needs_louis` empty).
