#!/usr/bin/env python3
"""Independent solver-free verification of pf6a Exercise 449 (p. 176, answer p. 274).

Verifies:
1. C449.1: All 9 printed n x n matrices (8 <= n <= 16) in Answer 449:
   dimensions, total ones = Z(n,n) - 1, quad-free, exact (185) and (186),
   leading-4 lex order, and symmetry (x_{ij} = x_{ji}).
   (Flags the n=14 discrepancy: printed matrix violates (185)/(186) at rows/cols 5-6,
   satisfying only leading-4 lex.)
2. C449.2: Symmetric (x_{ij}=x_{ji}) maximum quad-free matrices obeying (185)-(186):
   - Cross-checks ex449_sym_certify.c against brute force over all 2^(n(n+1)/2)
     symmetric matrices for n = 2..6.
   - Certifies existence/nonexistence for n = 8..16 and top-row weight k=5 for n=15,16.
   - Cross-checks exact solution counts on n = 8..13 with the completely independent
     ex449_sym_crosscheck.c (and optionally n=15 k=5 with --full-crosscheck).
   - Independently checks every witness (including valid full-lex symmetric n=14
     and the counterexample witness for n=16, R=67, k=5 — total 18 solutions!).
   - Certifies explicit non-lex symmetric maximum quad-free matrices for n=9, 12, 13
     (showing the impossibility at n=9, 12, 13 is specifically due to (185)-(186)).
3. C449.3: Verifies n=13 printed matrix is an incidence matrix of PG(2, 3) with
   q=3, m=n=q^2+q+1=13, Z(13,13)=(q+1)n+1=53.
"""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path


Z_DIAG = {8: 25, 9: 30, 10: 35, 11: 40, 12: 46, 13: 53, 14: 57, 15: 62, 16: 68}

# Explicit non-lex symmetric (x_{ij} = x_{ji}) maximum quad-free witnesses for n=9, 12, 13
NONLEX_SYM_9 = [
    "000111000",
    "001100011",
    "011001000",
    "110100000",
    "100001001",
    "101010100",
    "000001110",
    "010000101",
    "010010010",
]

NONLEX_SYM_12 = [
    "011000000100",
    "101000001010",
    "110100010000",
    "001001110000",
    "000000010111",
    "000100100010",
    "000101001100",
    "001110000001",
    "010000101001",
    "100010100100",
    "010011000010",
    "000010011000",
]


def hankel_pg23() -> list[str]:
    """Symmetric incidence matrix of PG(2, 3) via cyclic polarity i+j in {0,1,3,9} mod 13."""
    dset = {0, 1, 3, 9}
    return ["".join("1" if (i + j) % 13 in dset else "0" for j in range(13)) for i in range(13)]


def verify_matrix(rows: list[str], expected_n: int, expected_r: int) -> dict:
    assert len(rows) == expected_n and all(len(r) == expected_n for r in rows)
    ones = sum(r.count("1") for r in rows)
    masks = [int(r, 2) for r in rows]
    quads = 0
    for i in range(expected_n):
        for j in range(i + 1, expected_n):
            ov = (masks[i] & masks[j]).bit_count()
            quads += ov * (ov - 1) // 2
    row_lex = all(rows[i] >= rows[i + 1] for i in range(expected_n - 1))
    cols = ["".join(rows[i][j] for i in range(expected_n)) for j in range(expected_n)]
    col_lex = all(cols[j] >= cols[j + 1] for j in range(expected_n - 1))
    lead4_row = all(rows[i][:4] >= rows[i + 1][:4] for i in range(expected_n - 1))
    lead4_col = all(cols[j][:4] >= cols[j + 1][:4] for j in range(expected_n - 1))
    sym = all(rows[i][j] == rows[j][i] for i in range(expected_n) for j in range(expected_n))
    lex_violations = [
        {"row_1idx": i + 1, "row_a": rows[i], "row_b": rows[i + 1]}
        for i in range(expected_n - 1)
        if rows[i] < rows[i + 1]
    ]
    return {
        "n": expected_n,
        "ones": ones,
        "expected_ones": expected_r,
        "ones_match": ones == expected_r,
        "quads": quads,
        "row_lex_185": row_lex,
        "col_lex_186": col_lex,
        "leading4_lex": lead4_row and lead4_col,
        "symmetric": sym,
        "top_row_ones": rows[0].count("1"),
        "row_weights": [r.count("1") for r in rows],
        "lex_violations": lex_violations,
    }


def brute_force_sym_lex_count(n: int) -> dict[int, int]:
    """Count ALL symmetric quad-free n x n matrices obeying (185)-(186) by total ones R."""
    counts: dict[int, int] = {}
    pairs = [(i, j) for i in range(n) for j in range(i, n)]
    m = len(pairs)
    for mask in range(1 << m):
        rows = [0] * n
        ones = 0
        for bit_idx, (i, j) in enumerate(pairs):
            if (mask >> bit_idx) & 1:
                rows[i] |= 1 << (n - 1 - j)
                if i == j:
                    ones += 1
                else:
                    rows[j] |= 1 << (n - 1 - i)
                    ones += 2
        if ones == 0:
            continue
        if any(rows[i] < rows[i + 1] for i in range(n - 1)):
            continue
        ok = True
        for i in range(n):
            for j in range(i + 1, n):
                if (rows[i] & rows[j]).bit_count() > 1:
                    ok = False
                    break
            if not ok:
                break
        if ok:
            counts[ones] = counts.get(ones, 0) + 1
    return counts


def parse_certify_output(out: str) -> dict:
    lines = out.strip().splitlines()
    hdr = lines[0]
    parts = dict(tok.split("=") for tok in hdr.split() if "=" in tok)
    wit = lines[2:] if len(lines) > 2 and lines[1] == "WITNESS:" else None
    return {
        "N": int(parts["N"]),
        "R": int(parts["R"]),
        "only_k": int(parts["only_k"]),
        "solutions": int(parts["solutions"]),
        "nodes": int(parts["nodes"]),
        "witness": wit,
    }


def main() -> None:
    full_cc = "--full-crosscheck" in sys.argv
    root = Path("research/verify/pf6a-zarankiewicz-exercises")

    # 1. C449.1: Check all 9 printed matrices
    printed_mats = json.loads((root / "data/ex449-printed-matrices.json").read_text())
    printed_checks = {}
    print("=== C449.1: Checking all 9 printed matrices (pf6a p. 274) ===")
    for n in range(8, 17):
        info = verify_matrix(printed_mats[str(n)], n, Z_DIAG[n] - 1)
        printed_checks[str(n)] = info
        assert info["ones_match"] and info["quads"] == 0
        status = "OK" if (info["row_lex_185"] and info["col_lex_186"]) else "LEX VIOLATION!"
        print(f"  n={n:2d}: ones={info['ones']:2d}/{Z_DIAG[n]-1} quads={info['quads']} "
              f"(185)={info['row_lex_185']} (186)={info['col_lex_186']} "
              f"lead4={info['leading4_lex']} sym={info['symmetric']} top_k={info['top_row_ones']} [{status}]")

    # 2. C449.3: Verify n=13 printed matrix is PG(2, 3)
    m13 = printed_mats["13"]
    assert all(r.count("1") == 4 for r in m13)
    assert all(sum(m13[i][j] == "1" for i in range(13)) == 4 for j in range(13))
    masks13 = [int(r, 2) for r in m13]
    for i in range(13):
        for j in range(i + 1, 13):
            assert (masks13[i] & masks13[j]).bit_count() == 1
    cmasks13 = [int("".join(m13[i][j] for i in range(13)), 2) for j in range(13)]
    for i in range(13):
        for j in range(i + 1, 13):
            assert (cmasks13[i] & cmasks13[j]).bit_count() == 1
    print("\n=== C449.3: n=13 printed matrix verified as PG(2, 3) (4 pts/line, 4 lines/pt, every pair meets in 1) ===")

    # 3. Compile both independent C verifiers
    with tempfile.TemporaryDirectory() as td:
        exe1 = Path(td) / "ex449_sym_certify"
        exe2 = Path(td) / "ex449_sym_crosscheck"
        subprocess.run(["gcc", "-O3", "-Wall", "-Wextra", str(root / "tools/ex449_sym_certify.c"), "-o", str(exe1)], check=True)
        subprocess.run(["gcc", "-O3", "-Wall", "-Wextra", str(root / "tools/ex449_sym_crosscheck.c"), "-o", str(exe2)], check=True)

        # Brute-force cross-check for n = 2..5 (and n=6 at key R values)
        print("\n=== Brute-force cross-check of ex449_sym_certify.c (n = 2..5 all R, n = 6 max R) ===")
        bf_checks = []
        for n in range(2, 6):
            bf = brute_force_sym_lex_count(n)
            max_r = max(bf)
            for r in range(1, max_r + 2):
                expected = bf.get(r, 0)
                out = parse_certify_output(subprocess.check_output([str(exe1), str(n), str(r), "0", "0"], text=True))
                assert out["solutions"] == expected, f"Mismatch at n={n}, R={r}: bf={expected}, c={out['solutions']}"
            bf_checks.append({"n": n, "max_R_sym_lex": max_r, "checked_R_range": [1, max_r + 1], "exact_match": True})
            print(f"  n={n}: exact solution-count match with brute force for all R in 1..{max_r+1}")
        bf6 = brute_force_sym_lex_count(6)
        for r in (14, 15, 16, 17):
            expected = bf6.get(r, 0)
            out = parse_certify_output(subprocess.check_output([str(exe1), "6", str(r), "0", "0"], text=True))
            assert out["solutions"] == expected
        bf_checks.append({"n": 6, "checked_R": [14, 15, 16, 17], "exact_match": True})
        print(f"  n=6: exact solution-count match with brute force for R in [14,15,16,17] (counts={[bf6.get(r,0) for r in (14,15,16,17)]})")

        # 4. Run ex449_sym_certify on n = 8..16 and k=5 for n=15, 16
        print("\n=== C449.2: Certifying symmetric (185)-(186) existence for n = 8..16 and k=5 (n=15,16) ===")
        cases = [
            (8, 24, 0, 0),
            (9, 29, 0, 0),
            (10, 34, 0, 0),
            (11, 39, 0, 0),
            (12, 45, 0, 0),
            (13, 52, 0, 0),
            (14, 56, 0, 1),
            (15, 61, 0, 1),
            (15, 61, 5, 0),
            (16, 67, 0, 1),
            (16, 67, 5, 0),
        ]
        sym_results = []
        for n, r, only_k, stop_first in cases:
            res = parse_certify_output(
                subprocess.check_output([str(exe1), str(n), str(r), str(only_k), str(stop_first)], text=True)
            )
            if res["witness"] is not None:
                wchk = verify_matrix(res["witness"], n, r)
                assert wchk["ones_match"] and wchk["quads"] == 0 and wchk["row_lex_185"] and wchk["col_lex_186"] and wchk["symmetric"]
                if only_k > 0:
                    assert wchk["top_row_ones"] == only_k
                res["witness_check"] = wchk
            sym_results.append(res)
            tag = "EXISTS" if res["solutions"] > 0 else "IMPOSSIBLE"
            print(f"  n={n:2d} R={r:2d} only_k={only_k}: {tag:10s} (solutions={res['solutions']}, nodes={res['nodes']})")

        # 5. Independent second C cross-check on n = 8..13 (and n=15 k=5 if --full-crosscheck)
        print("\n=== Independent C cross-check (ex449_sym_crosscheck.c) ===")
        cc_cases = [(8, 24, 0), (9, 29, 0), (10, 34, 0), (11, 39, 0), (12, 45, 0), (13, 52, 0)]
        if full_cc:
            cc_cases.append((15, 61, 5))
        cc_results = []
        for n, r, only_k in cc_cases:
            line = subprocess.check_output([str(exe2), str(n), str(r), str(only_k)], text=True).strip()
            parts = dict(tok.split("=") for tok in line.split() if "=" in tok)
            sols = int(parts["sols"])
            matching = [x for x in sym_results if x["N"] == n and x["R"] == r and x["only_k"] == only_k][0]
            assert sols == matching["solutions"], f"Crosscheck mismatch at {(n,r,only_k)}"
            cc_results.append({"N": n, "R": r, "only_k": only_k, "sols": sols, "nodes": int(parts["nodes"]), "match": True})
            print(f"  n={n:2d} R={r:2d} only_k={only_k}: sols={sols} (EXACT MATCH, nodes={parts['nodes']})")

    # 6. Verify non-lex symmetric witnesses for n = 9, 12, 13
    print("\n=== Non-lex symmetric (x_{ij}=x_{ji} WITHOUT (185)-(186)) witnesses for n = 9, 12, 13 ===")
    nonlex_checks = {}
    for n, r, mat in [(9, 29, NONLEX_SYM_9), (12, 45, NONLEX_SYM_12), (13, 52, hankel_pg23())]:
        info = verify_matrix(mat, n, r)
        assert info["ones_match"] and info["quads"] == 0 and info["symmetric"]
        nonlex_checks[str(n)] = {"matrix": mat, **info}
        print(f"  n={n:2d} R={r:2d}: symmetric=True quads=0 (185)={info['row_lex_185']} -> EXISTS without (185)-(186)!")

    out = {
        "C449.1_printed_matrices": printed_checks,
        "C449.2_brute_force_crosschecks": bf_checks,
        "C449.2_sym_lex_certification": sym_results,
        "C449.2_independent_crosscheck": cc_results,
        "C449.2_nonlex_symmetric_witnesses": nonlex_checks,
        "C449.3_n13_pg23_verified": True,
    }
    with open(root / "data/ex449-results.json", "w") as f:
        json.dump(out, f, indent=2)


if __name__ == "__main__":
    main()
