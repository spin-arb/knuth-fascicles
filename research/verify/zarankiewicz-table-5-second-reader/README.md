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
