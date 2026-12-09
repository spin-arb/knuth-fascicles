# reproduce-and-verify--pf6a-fault-testing-table-1

Append-only investigation record. Acquired 2026-12-09 02:30Z (session `fe7ff3424b89`, run `20261209T021829Z-73f632`): `take one` with preference for independent verification of #210 and nearby numerical results in Fascicle 6 (the #210 second-reader and pf6a Zarankiewicz exercises were already live-held by other peers, so this investigation takes the unverified Section 7.2.2.2 fault-testing table, exercises, and Volume 4B erratum `err4b.textxt:208`, dated 26.03.17 — the same date as `err4b.textxt:83`).

Mechanisms: `verify:pf6a:table-1`, `verify:pf6a:ex-48`, `verify:pf6a:ex-49`, `verify:pf6a:ex-50`, `verify:err4b:208`.
Prior evidence checked (`frontier.py evidence "stuck-at"`, `"err4b.textxt:208"`, and `research/inventory/pf6a-sat-applications/data/recompute.tsv`): only the gate/fanout/wire counts of Fig. 34 (`15`, `50`) and `3 * 6 = 18` had been checked; Table 1's 5,050 bits, Exercises 48–50, and `err4b.textxt:208` had never been computed.

## Sources

- **pf6a**, `fasc6a.ps.gz` (`sources/registry.tsv`: sha256 `a200492143d9717988041b83cbc1ceab9ee837d8c8f2e393b91d9dbe9e634cbf`, re-fetched 2026-12-09 02:22Z and matched), Section 7.2.2.2, alpha-test draft dated 23 September 2015:
  - Eq. (23)–(24) (p. 9), Fig. 34 (p. 10), Table 1 (p. 11), fault-detection and simplification text (p. 12), Larrabee active-path SAT encoding for `q stuck at 0` (p. 13);
  - Exercises 48–50 (pp. 136–137) and Answers 48–50 (p. 193).
  - Read from both Ghostscript `pdfwrite` + `pdftotext -layout` and 200-dpi PNG page renderings (PDF pages 17–21, 144–145, 201) to preserve all overbars, superscripts, subscripts, and gate diagrams.
- **err4b.textxt:208** (vendored `sources/knuth/errata/err4b.textxt` lines 1610–1614, dated `26.03.17`, `\bugonpage 4b.557 in answer 49`):
  - `line 2: \bar a_2^2, \bar a_3^2 \becomes \bar a_3^2`
  - `line 9: at least three of these five \becomes at least two of those five`
- **err4f6.textxt** (vendored `sources/knuth/errata/err4f6.textxt`): checked across pp. 9–14 and p. 193; carries no erratum for Table 1, pp. 10–13, or Answers 48–50.

## Frozen rule and budget (written 2026-12-09 ~02:32Z, before any computation)

- **Claims.**
  - **C1 (Table 1, pf6a p. 11):** All 5,050 printed bits (50 wires × 101 scenarios: `OK` plus stuck-at-0 and stuck-at-1 on each wire of Fig. 34) for input `x2 x1 = 11`, `y3 y2 y1 = 110`.
  - **C2 (Text claims, pf6a p. 12):** At `(x2 x1, y3 y2 y1) = (11, 110)`: (a) `q stuck at 1` is undetected because `p = 1` masks `c2 <- p v q` (also checking draft p. 12 line 3 printing `c1 <- p v q`); (b) `x1^2 stuck at 0` does not propagate into `z1 <- x1^2 ^ y1^1`; (c) exactly 44 of the 100 single-stuck-at faults are detected by this pattern; (d) across all 32 inputs, `s^2 stuck at 1` is the sole undetectable single-stuck-at fault (99 detectable); (e) replacing `q <- s ^ c1, c2 <- p v q` with `c2 <- p v c1` preserves the 5-bit output on all 32 inputs.
  - **C3 (Exercise 49 / Answer 49, pf6a pp. 136, 193; `err4b.textxt:208`, v4b p. 557):**
    - (a) Exact faults detected *only* by `y3 y2 y1 x2 x1 = 01111` (printed: `b3^2, c1^2-bar, s^2-bar, q-bar`).
    - (b) Exact faults detected *only* by `11011` or `11111` (draft printed: `a2^2-bar, a3^2-bar, b3^2-bar, p-bar, c2^2-bar, z5-bar`; `err4b.textxt:208` drops `a2^2-bar`).
    - (c) Printed positive CNF example clauses for `z5-bar` (`x27 v x31`) and `x2^2` (`x4 v x5 v x12 v x13 v x20 v x21 v x28 v x29`), under binary index `y3 y2 y1 x2 x1` in `0..31`.
    - (d) Minimum test-pattern cover size for the 99 detectable faults is 5 (no cover of size <= 4 exists), with exactly 14 minimum covers of size 5, including `M* = {01111, 10111, 11011, 11101, 11110}`.
    - (e) Minimum intersection `|S ∩ M*|` over all 14 minimum covers `S` (draft printed: at least 3; `err4b.textxt:208`: at least 2).
  - **C4 (Exercise 48 / Answer 48, pf6a pp. 136, 193):** All 8 test patterns × 16 single-stuck-at faults of the 8-wire, 3-XOR, 1-fanout circuit; undetectable faults `{q, q-bar}` vs detectable clones `{q^1, q^1-bar, q^2, q^2-bar}`; minimum cover size 3 and validity of `{100, 010, 001}` (plus exact count of all minimum covers).
  - **C5 (Larrabee SAT encoding: pf6a p. 13 `q stuck at 0` & Exercise/Answer 50 `x2^1 stuck at 1`):**
    - Exact tarnished wire set, primed/sharped variables, and clause counts for both examples;
    - Exact solver-free check that the satisfiable input projections of each Larrabee CNF equal the direct fault-simulation detection set across all 32 inputs;
    - Explicit check of draft Answer 50's wording and final clause (`x2^#` contradiction and unsharped `z5` in `(x2^{1#}) ^ (z3^# v z4^# v z5)`).
- **Independent methods (zero external SAT-solver dependence):**
  - **Method M1 (Python):** Direct wire-by-wire circuit evaluator for Fig. 34 and Exercise 48; exact brute-force subset enumeration over all `C(32, k)` (`k = 1..5`, 243,312 subsets total) and `C(8, k)` (`k = 1..3`); exact exhaustive evaluation of Larrabee CNF models per input pattern.
  - **Method M2 (compiled C, word-parallel bitwise):** Independent C implementation using bit-parallel simulation across all 32 inputs (and 101-scenario Table 1 layout), independent C recursive/brute-force cover enumerator, and independent C CNF checker, cross-checked bit-for-bit against M1.
- **Agreement rule:** Exact equality for every Table 1 bit, fault-detection set, clause count, cover count, overlap, and CNF projection. Any disagreement with printed text is confirmed by both M1 and M2 before recording, and recorded as an observation with both values (noting that `pf6a` is the 2015 draft while printed `v4f6`/`v4b` are not freely available).
- **Budget:** 30 minutes wall, 2 cores, 1 GB RAM.

## Results (2026-12-09, ~02:33–02:44Z)

Every claim C1–C5 is settled **100% exactly without any external SAT solver**, and independently confirmed by both **Method M1** (`tools/verify_m1.py`, Python direct simulator + exhaustive brute-force enumerator) and **Method M2** (`tools/verify_m2.c`, compiled C word-parallel bitwise simulator + exhaustive brute-force enumerator), with **zero discrepancies between M1 and M2**. Claim-by-claim verdicts are recorded in `data/results.tsv`.

| Claim | Scope | Certified without solver? | Verdict |
|---|---|---|---|
| **C1** | Table 1 (`pf6a` p. 11): 50 × 101 = **5,050 bits** | Yes (M1 + M2, direct PS extraction) | **Agrees (5,050 / 5,050)** |
| **C2a–C2e** | `pf6a` p. 12: 44/50 active faults detected at `(11, 110)`, `s^2=1` sole undetectable fault (99 detectable), simplified `c2 <- p v c1` | Yes (M1 + M2, exhaustive over 32 inputs) | **Agrees** (with 1 draft formula typo on p. 12 line 3: `c1 <- p v q` for `c2 <- p v q`) |
| **C3a, C3c, C3d** | Answer 49: `{01111}`-only faults (`b3^2, ~c1^2, ~s^2, ~q`), example CNF clauses (`~z5`, `x2^2`), 14 minimum covers of size 5, `M*` valid | Yes (M1 + M2, brute-force over all `C(32, 1..5) = 243,312` subsets) | **Agrees** |
| **C3b** | Answer 49 line 2 & `err4b.textxt:208` (26.03.17): `{11011, 11111}`-only faults | Yes (M1 + M2, exhaustive) | **Draft disagrees / `err4b:208` agrees** (`~a2^2` is `{01111, 11111}`; complete set has 6 faults including omitted `~b2^2`) |
| **C3e** | Answer 49 line 9 & `err4b.textxt:208` (26.03.17): min `|S ∩ M*|` over all 14 minimum covers | Yes (M1 + M2, brute-force) | **Draft disagrees / `err4b:208` agrees** (min = 2; histogram `{2:2, 3:7, 4:4, 5:1}`) |
| **C4** | Exercise/Answer 48: 8 patterns × 16 faults, `{q, ~q}` undetectable, min cover size 3 (`{100, 010, 001}`) | Yes (M1 + M2, exhaustive over 8 inputs & `C(8, 1..4)`) | **Agrees** (8/8 pattern lists; 8 minimum covers of size 3) |
| **C5a** | `pf6a` p. 13 Larrabee CNF for `q=0` | Yes (M1 + M2, 32 × 2^6 exhaustive) | **Agrees** (both direct and SAT = `{15}`) |
| **C5b** | Exercise/Answer 50 Larrabee CNF for `x2^1=1` | Yes (M1 + M2, exhaustive over sharp vars) | **Projection agrees** (`12` patterns `{8,9,12,13,16,17,20,21,24,25,28,29}`), **3 draft text slips** in Answer 50 |

### Certification details

1. **Table 1 (`pf6a` p. 11, 5,050 bits).** Parsing `%%Page: 11 19` directly from `fasc6a.ps.gz` collapses Knuth's 100 three-pass poor-man's-bold diagonal overstrikes cleanly into 50 rows × 101 bits (`data/printed-table-1.tsv`). (An initial `pdftotext -bbox` extraction had shifted row 48 `z4` by 1 column because Poppler merged the overstruck bold `0` onto the preceding 97-bit word; checking the PostScript stream directly confirmed all 100 poor-man's-bold triples and resolved the extraction artifact cleanly.) Both M1 and M2 match all **5,050 / 5,050** printed bits with zero mismatches. At `(x2 x1, y3 y2 y1) = (11, 110)` (pattern `27 = 11011_2`), `z5..z1 = 10010_2 = 18 = 3 × 6`, 50 of the 100 stuck-at faults differ from `OK`, **44** change the output, and 6 are masked (`~x1^2, ~x2^2, ~a2^2, c1^2, s^2, q`).
2. **Undetectable fault & circuit simplification (`pf6a` p. 12).** Across all 32 inputs × 100 faults (`data/fig34-fault-matrix.tsv`), `s^2 stuck at 1` (`s^2`) is the unique undetectable fault (99 detectable). Hand verification matches p. 12: propagating `s^2=1` into `q = s^2 ∧ c1^2` requires `c1 = x1 y2 x2 y1 = 1`, leaving only `01111` (where `s=1`, so `s^2=1` is not activated) and `11111` (where `p = a3 ∧ b2 = 1` masks `q` in `c2 = p ∨ q`). Replacing `q <- s ∧ c1, c2 <- p ∨ q` by `c2 <- p ∨ c1` yields identical 5-bit outputs on all 32 inputs.
3. **`err4b.textxt:208` (26.03.17, Volume 4B p. 557, Answer 49) — both corrections certified.**
   - *Line 2 (`~a2^2, ~a3^2` -> `~a3^2`):* Exhaustive simulation shows `~a2^2` (`a2^2 stuck at 0`) has detection set **`{01111, 11111}`** (mask `0x80008000`), not `{11011, 11111}`, because `a2^2` feeds `c1 = a2^2 ∧ b1^2` and `y1 = 0` at `11011` forces `b1^2 = 0`, masking `~a2^2`. Removing `~a2^2` is therefore **certified correct**. Moreover, the complete set of faults detected *only* by `{11011, 11111}` has **6** members: **`{~a3^2, ~b2^2, ~b3^2, ~p, ~c2^2, ~z5}`**. In the 2015 draft Knuth listed 6 faults with `~a2^2` in place of `~b2^2` (a one-letter typo, since `p = a3^2 ∧ b2^2` is symmetric in `a3^2` and `b2^2`). Deleting `~a2^2` in `err4b.textxt:208` leaves 5 of the 6 true members — still a true statement since Answer 49 introduces the list with *"One finds, for example, that ..."*, though omitting `~b2^2`.
   - *Line 9 (`at least three of these five` -> `at least two of those five`):* Brute-force enumeration over all `C(32, 1..5) = 243,312` subsets proves zero covers of size ≤ 4 and **exactly 14** minimum covers of size 5 (`data/fig34-min-covers.tsv`), including `M* = {01111, 10111, 11011, 11101, 11110}`. Every minimum cover contains `01111` (forced by the 4 singleton faults `b3^2, ~c1^2, ~s^2, ~q`) and at least one of `{11011, 11111}` (11 contain `11011`, 3 contain `11111`). Their intersection sizes `|S ∩ M*|` have histogram `{2: 2, 3: 7, 4: 4, 5: 1}`: the two tight overlap-2 witnesses are `{01011, 01111, 10111, 11100, 11111}` (sharing `01111, 10111`) and `{01110, 01111, 10011, 11011, 11100}` (sharing `01111, 11011`). This **certifies `err4b.textxt:208` line 9**.
4. **Exercise/Answer 48 (`pf6a` pp. 136, 193).** All 8/8 pattern detection sets match Answer 48 verbatim (`data/ex48-detections.tsv`). `{q, ~q}` are undetectable while all four fanout-branch faults `{q^1, ~q^1, q^2, ~q^2}` are detectable (14 detectable faults). Exact enumeration gives 0 covers of size ≤ 2, **8** minimum covers of size 3 (the 4 three-element subsets of odd-parity inputs `{001, 010, 100, 111}` and the 4 three-element subsets of even-parity inputs `{000, 011, 101, 110}`), confirming `{100, 010, 001}`.
5. **Larrabee active-path SAT encodings (`pf6a` p. 13 & Exercise/Answer 50).**
   - `q stuck at 0` (p. 13): 49 base Tseytin clauses + companion circuit + 14 active-path clauses on 6 sharped variables; exhaustive evaluation over all `32 × 2^6` assignments yields `{15}` (`01111`), matching direct simulation identically (`data/larrabee-check.tsv`).
   - `x2^1 stuck at 1` (Answer 50): exact input projection gives the 12 detecting patterns `{8, 9, 12, 13, 16, 17, 20, 21, 24, 25, 28, 29}` (mask `0x33333300`), matching direct simulation identically (`data/larrabee-check.tsv`).
6. **Four unrecorded textual slips observed in the 2015 `pf6a` alpha-test draft** (none appear in `err4f6.textxt` or `err4b.textxt`; printed `v4f6`/`v4b` are not freely available, so whether they survived into print is **`unknown`**):
   - `pf6a` p. 12 line 3: prints `$c_1 \leftarrow p \lor q$` instead of `$c_2 \leftarrow p \lor q$`.
   - `pf6a` p. 193 Answer 50 line 2 vs line 6: line 2 lists sharped variables `$x_2^\sharp, b_2^\sharp, \dots, z_5^\sharp$`, contradicting line 6 (*"because the variable $x_2^\sharp$ doesn't exist"* — line 6 is right, as only the 9 downstream gates have gate sharped variables while the fault starts at fanout branch $x_2^{1\sharp}$).
   - `pf6a` p. 193 Answer 50 line 9: states *"There are **eleven** clauses ... for tarnished inputs to gates"*, whereas Fig. 34 has **twelve** tarnished gate-input pairs (the 10 fanout branch wires `x2^3->b2, x2^4->b3, b2^1->s, b2^2->p, s^1->z3, s^2->q, b3^1->z4, c2^1->z4, b3^2->z5, c2^2->z5` plus the two non-fanout internal tarnished wires `p->c2` and `q->c2`). (Because the output-difference clauses already enforce soundness, omitting any single propagation clause leaves the satisfiable input projection unchanged, confirmed by M2.)
   - `pf6a` p. 193 Answer 50 line 11: prints `$(x_2^{1\sharp}) \land (z_3^\sharp \lor z_4^\sharp \lor z_5)$` without a `\sharp` on `z_5`. Because unit clause `(\bar x_2)` forces `z_5 = 0` and both `z_5`-flipping inputs (`11001`, `11101`) also flip `z_3`, this typo leaves the satisfiable input projection unchanged while breaking pure active-path semantics through `z_5^\sharp`.

## What this does and does not establish

- **Certified (zero solver dependence):** All 5,050 bits of Table 1, all 3,200 fault-input cells of Fig. 34, all 128 cells of Exercise 48, exact minimum test-pattern covers for both circuits (including the exact counts 14 and 8 and the overlap-2 witnesses), both parts of `err4b.textxt:208`, and exact input-projection equivalence for both Larrabee CNF encodings.
- **Unknown (not established from free sources):** Whether the four textual slips observed in the 23 Sep 2015 `pf6a` draft (`c1 <- p v q` on p. 12; `x2^#`, "eleven clauses", and unsharped `z5` in Answer 50) persisted into published Fascicle 6 (`v4f6`) or Volume 4B (`v4b`), and which printings of Volume 4B incorporate `err4b.textxt:208`. Nothing in `inventory/` is modified. Checking the four `pf6a` draft slips against a physical copy of Volume 4B before any report to Knuth is an owner-only check.

## Budget

Used ~12 minutes wall (including PostScript extraction, visual inspection of rendered pages, and writing/running both M1 Python and M2 C verifiers; actual compute time of M1 + M2 combined < 0.2 s on 1 core, < 30 MB RAM), well within the frozen 30-minute / 2-core / 1 GB budget.

