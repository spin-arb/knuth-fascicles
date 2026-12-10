"""Clean-room independent verification of PR #210 (zarankiewicz-table-5).

Imports nothing from research/verify/zarankiewicz-table-5/tools/.
Checks:
  1. Source pins (err4b.textxt SHA-256 and entry 83 at line 615) and PR #210 SHA256SUMS.
  2. Strict solver-free verification of all 390 witnesses in data/witnesses.tsv,
     plus all SAT/annealing witnesses in m2-results.tsv, m2-constructions.tsv, m3-anneal.tsv.
  3. Z(13,22) = 70 vs printed 80: both 69-one witnesses, elementary counting bound,
     algebraic proof of the 4^4 3^18 column-size lemma, row parity, and four 4-blocks
     lemma (plus independent finite enumeration cross-check).
  4. Independent 390-entry double-counting upper bound and row-type feasibility check
     (in both m x n and transposed n x m orientations) across all 85 non-counting entries.
  5. Audit of results.tsv schema/counts, OEIS pins, and symmetry/monotonicity.
"""
from __future__ import annotations

import csv
import hashlib
import itertools
import json
import os
import sys
from collections import Counter

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
PR210 = os.path.join(REPO, "research", "verify", "zarankiewicz-table-5")
OUT_DIR = os.path.join(os.path.dirname(__file__), "..", "data")


def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def c2(k: int) -> int:
    return k * (k - 1) // 2


def min_pair_sum(total: int, parts: int) -> int:
    if parts == 0:
        return 0 if total == 0 else 10**18
    q, rem = divmod(total, parts)
    return rem * c2(q + 1) + (parts - rem) * c2(q)


def double_counting_upper(m: int, n: int) -> int:
    """Largest r such that balanced column pairs <= C(m,2) and balanced row pairs <= C(n,2)."""
    r = 0
    max_col_pairs = c2(m)
    max_row_pairs = c2(n)
    while min_pair_sum(r + 1, n) <= max_col_pairs and min_pair_sum(r + 1, m) <= max_row_pairs:
        r += 1
    return r


def check_witness_strict(matrix_str: str, m: int, n: int, expected_ones: int) -> dict:
    """Strict clean-room verifier: checks shape m x n, alphabet {'0','1'}, exact ones, quad-free."""
    rows = matrix_str.split("/")
    if len(rows) != m:
        return {"ok": False, "reason": f"row count {len(rows)} != {m}"}
    masks = []
    ones = 0
    for idx, row in enumerate(rows):
        if len(row) != n:
            return {"ok": False, "reason": f"row {idx} len {len(row)} != {n}"}
        if any(ch not in ("0", "1") for ch in row):
            return {"ok": False, "reason": f"row {idx} contains non-binary char"}
        mask = int(row, 2)
        masks.append(mask)
        ones += mask.bit_count()
    if ones != expected_ones:
        return {"ok": False, "reason": f"ones {ones} != {expected_ones}"}
    # Pairwise row intersection check
    for i in range(m):
        mi = masks[i]
        for j in range(i + 1, m):
            if (mi & masks[j]).bit_count() >= 2:
                return {"ok": False, "reason": f"quad found in rows {i},{j}"}
    # Redundant column-pair check for small matrices or sanity
    col_sums = [sum(1 for r in rows if r[c] == "1") for c in range(n)]
    row_sums = [r.count("1") for r in rows]
    return {
        "ok": True,
        "ones": ones,
        "col_hist": dict(sorted(Counter(col_sums).items(), reverse=True)),
        "row_hist": dict(sorted(Counter(row_sums).items(), reverse=True)),
        "row_pairs_covered": sum(c2(c) for c in col_sums),
        "col_pairs_covered": sum(c2(r) for r in row_sums),
    }


def verify_err4b_and_sums() -> dict:
    reg_path = os.path.join(REPO, "sources", "registry.tsv")
    expected_err4b = None
    with open(reg_path, newline="") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            if row["id"] == "err4b.textxt":
                expected_err4b = row["sha256"]
    err_path = os.path.join(REPO, "sources", "knuth", "errata", "err4b.textxt")
    actual_err4b = sha256_file(err_path)

    with open(err_path) as f:
        lines = f.read().splitlines()

    # Count entry heads (\bugonpage, \amendpage, \improvepage, \planpage, etc.)
    heads = []
    for lineno, line in enumerate(lines, 1):
        if line.startswith(("\\bugonpage", "\\amendpage", "\\improvepage", "\\planpage", "\\addtopage")):
            heads.append((lineno, line))

    entry83 = heads[82] if len(heads) >= 83 else None
    entry83_block = lines[614:617]  # 1-indexed 615..617

    # Verify PR #210 SHA256SUMS
    sums_path = os.path.join(PR210, "SHA256SUMS")
    sum_ok = 0
    sum_fail = []
    with open(sums_path) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            digest, rel = line.split(None, 1)
            actual = sha256_file(os.path.join(PR210, rel))
            if actual == digest:
                sum_ok += 1
            else:
                sum_fail.append((rel, digest, actual))

    return {
        "err4b_sha256_expected": expected_err4b,
        "err4b_sha256_actual": actual_err4b,
        "err4b_sha256_match": expected_err4b == actual_err4b,
        "err4b_head_count": len(heads),
        "err4b_entry83_by_head_index": entry83,
        "err4b_lines_615_617": entry83_block,
        "pr210_sha256sums_ok": sum_ok,
        "pr210_sha256sums_fail": sum_fail,
    }


def verify_e83_upper_proof() -> dict:
    """Independently verify all finite lemmas in the Z(13,22)=70 upper-bound proof."""
    # 1. Elementary counting for 71 and 80
    cap = c2(13)  # 78
    pairs_70 = min_pair_sum(70, 22)
    pairs_71 = min_pair_sum(71, 22)
    pairs_80 = min_pair_sum(80, 22)

    # 2. Exhaustive enumeration of non-increasing 22-tuples summing to 70 with sum C(c,2) <= 78
    admissible = []

    def enum_cols(pref: list[int], rem_sum: int, rem_cols: int, max_c: int, cur_pairs: int):
        if rem_cols == 0:
            if rem_sum == 0 and cur_pairs <= cap:
                admissible.append((tuple(pref), cur_pairs))
            return
        # Safe lower/upper bounds on c
        lo = (rem_sum + rem_cols - 1) // rem_cols
        hi = min(max_c, rem_sum)
        for c in range(hi, lo - 1, -1):
            p = cur_pairs + c2(c)
            if p + min_pair_sum(rem_sum - c, rem_cols - 1) > cap:
                continue
            pref.append(c)
            enum_cols(pref, rem_sum - c, rem_cols - 1, c, p)
            pref.pop()

    enum_cols([], 70, 22, 13, 0)

    # Verify algebraic identity C(c,2) - (3c - 6) == (c-3)(c-4)//2 for all c in 0..13
    identity_ok = all(c2(c) - (3 * c - 6) == (c - 3) * (c - 4) // 2 and (c - 3) * (c - 4) // 2 >= 0 for c in range(14))

    # 3. Verify row parity: 3*a + 2*b = 12 for integers a in 0..4, b in 0..18
    row_solutions = [(a, b) for a in range(5) for b in range(19) if 3 * a + 2 * b == 12]

    # 4. Algebraic proof check for four 4-blocks:
    # Any even-degree vector (n_2, n_4) with 2*n_2 + 4*n_4 = 16 has n_2 + 6*n_4 >= 8 > 6 = C(4,2)
    algebraic_solutions = [
        (n2, n4)
        for n2 in range(14)
        for n4 in range(14)
        if 2 * n2 + 4 * n4 == 16 and n2 + 6 * n4 <= c2(4)
    ]

    # 5. Independent finite enumeration of four 4-subsets of {0..12} pairwise meeting in <= 1 point,
    # fixing B1 = {0,1,2,3} (justified by S_13 transitivity on 4-subsets) and computing min odd-degree count.
    b1 = 0b0000000001111  # {0,1,2,3}
    cand = []
    for comb in itertools.combinations(range(13), 4):
        mask = 0
        for v in comb:
            mask |= 1 << v
        if mask != b1 and (mask & b1).bit_count() <= 1:
            cand.append(mask)

    total_packings = 0
    even_degree_packings = 0
    min_odd_points = 13
    # Precompute adjacency bitsets for speed
    nc = len(cand)
    compat = [[] for _ in range(nc)]
    for i in range(nc):
        mi = cand[i]
        compat[i] = [j for j in range(i + 1, nc) if (mi & cand[j]).bit_count() <= 1]

    for i in range(nc):
        mi = cand[i]
        ci = compat[i]
        ci_set = set(ci)
        for idx_j, j in enumerate(ci):
            mj = cand[j]
            for k in compat[j]:
                if k not in ci_set:
                    continue
                mk = cand[k]
                total_packings += 1
                # Odd-degree points = XOR of the 4 masks!
                odd_mask = b1 ^ mi ^ mj ^ mk
                odd_cnt = odd_mask.bit_count()
                if odd_cnt < min_odd_points:
                    min_odd_points = odd_cnt
                if odd_cnt == 0:
                    even_degree_packings += 1

    return {
        "C_13_2": cap,
        "min_pairs_70": pairs_70,
        "min_pairs_71": pairs_71,
        "min_pairs_80": pairs_80,
        "algebraic_identity_ok": identity_ok,
        "admissible_col_multisets_at_70": admissible,
        "row_parity_solutions": row_solutions,
        "algebraic_even_degree_solutions": algebraic_solutions,
        "cand_blocks_meeting_b1_le_1": nc,
        "total_4_packings_fixing_b1": total_packings,
        "even_degree_4_packings": even_degree_packings,
        "min_odd_degree_points_across_all_4_packings": min_odd_points,
    }


def enumerate_col_multisets(m: int, n: int, r: int, max_out: int | None = 5000) -> tuple[list[tuple[int, ...]], bool]:
    """Clean-room enumeration of non-increasing column sizes in 0..m summing to r with sum C(c,2) <= C(m,2)."""
    cap = c2(m)
    out = []
    truncated = False

    def rec(pref: list[int], rem_sum: int, rem_cols: int, max_c: int, cur_pairs: int):
        nonlocal truncated
        if truncated:
            return
        if rem_cols == 0:
            if rem_sum == 0 and cur_pairs <= cap:
                out.append(tuple(pref))
                if max_out is not None and len(out) >= max_out:
                    truncated = True
            return
        lo = (rem_sum + rem_cols - 1) // rem_cols
        hi = min(max_c, rem_sum)
        for c in range(hi, lo - 1, -1):
            p = cur_pairs + c2(c)
            if p + min_pair_sum(rem_sum - c, rem_cols - 1) > cap:
                continue
            pref.append(c)
            rec(pref, rem_sum - c, rem_cols - 1, c, p)
            pref.pop()
            if truncated:
                return

    rec([], r, n, m, 0)
    return out, truncated


def enumerate_row_type_multisets(
    m: int, sizes: tuple[int, ...], limit: int | None = None, node_budget: int = 200_000
) -> tuple[list[int], list[tuple[tuple[int, ...], ...]], bool]:
    """Clean-room enumeration of feasible m-element row-type multisets for a fixed column-size multiset.

    Uses the exact double-counting identity:
      sum_{i=1}^m ((m - 1) - sum_s t_{i,s} (s - 1)) == 2 * (C(m, 2) - sum_j C(c_j, 2)) == 2 * slack.
    Returns (blocks, multisets, truncated). Handles s == 0 explicitly (forcing t_0 == 0).
    """
    slack = c2(m) - sum(c2(c) for c in sizes)
    if slack < 0:
        return [], [], False
    total_def = 2 * slack

    counts = Counter(sizes)
    blocks = sorted(counts.keys(), reverse=True)
    ks = [counts[s] for s in blocks]
    target = tuple(s * counts[s] for s in blocks)
    nb = len(blocks)

    # Generate all single-row feasible types t = (t_0, ..., t_{nb-1}) with 0 <= defect(t) <= total_def
    ranges = [range(1) if s == 0 else range(k + 1) for s, k in zip(blocks, ks)]
    types: list[tuple[int, tuple[int, ...]]] = []
    for t in itertools.product(*ranges):
        load = sum(ti * (s - 1) for ti, s in zip(t, blocks) if s > 0)
        d = (m - 1) - load
        if 0 <= d <= total_def:
            types.append((d, t))
    types.sort(key=lambda x: x[1], reverse=True)

    # Suffix coordinatewise maxima and defect min/max bounds
    nt = len(types)
    sufmax = [[0] * nb for _ in range(nt + 1)]
    sufmind = [10**9] * (nt + 1)
    sufmaxd = [0] * (nt + 1)
    for i in range(nt - 1, -1, -1):
        d, t = types[i]
        sufmax[i] = [max(sufmax[i + 1][b], t[b]) for b in range(nb)]
        sufmind[i] = min(sufmind[i + 1], d)
        sufmaxd[i] = max(sufmaxd[i + 1], d)

    out = []
    truncated = False
    nodes = 0

    def rec(i: int, left_rows: int, rem: tuple[int, ...], rem_def: int, acc: list[tuple[int, ...]]):
        nonlocal truncated, nodes
        if truncated:
            return
        nodes += 1
        if nodes > node_budget:
            truncated = True
            return
        if left_rows == 0:
            if rem_def == 0 and not any(rem):
                out.append(tuple(acc))
                if limit is not None and len(out) >= limit:
                    truncated = True
            return
        if i == nt:
            return
        if rem_def < left_rows * sufmind[i] or rem_def > left_rows * sufmaxd[i]:
            return
        if any(rem[b] > left_rows * sufmax[i][b] for b in range(nb)):
            return
        d, t = types[i]
        maxc = left_rows
        if d > 0:
            maxc = min(maxc, rem_def // d)
        for b in range(nb):
            if t[b]:
                maxc = min(maxc, rem[b] // t[b])
        for c in range(maxc, -1, -1):
            nrem = tuple(rem[b] - c * t[b] for b in range(nb))
            if c:
                acc.extend([t] * c)
            rec(i + 1, left_rows - c, nrem, rem_def - c * d, acc)
            if c:
                del acc[-c:]
            if truncated:
                return

    rec(0, m, target, total_def, [])
    return blocks, out, truncated


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    report: dict = {}

    # 1. Source pins & SHA256SUMS
    report["source_pins_and_sums"] = verify_err4b_and_sums()

    # 2. Audit results.tsv schema & parse raw rows
    results_path = os.path.join(PR210, "data", "results.tsv")
    with open(results_path) as f:
        res_lines = [line.rstrip("\n").split("\t") for line in f]
    res_header = res_lines[0]
    res_rows = res_lines[1:]
    col_counts = Counter(len(r) for r in res_rows)
    report["results_tsv_audit"] = {
        "header_columns": len(res_header),
        "header": res_header,
        "data_row_count": len(res_rows),
        "data_row_column_counts": dict(col_counts),
        "missing_header_column": "lower_by (between lower_max and upper_max)" if len(res_header) == 11 and col_counts == {12: 390} else None,
    }

    # Parse actual 12-column rows
    parsed_results = {}
    lower_by_hist = Counter()
    upper_by_hist = Counter()
    for r in res_rows:
        m, n = int(r[0]), int(r[1])
        rec = {
            "m": m,
            "n": n,
            "printed_Z": int(r[2]),
            "counting_max": int(r[3]),
            "lower_max": int(r[4]),
            "lower_by": r[5],
            "upper_max": int(r[6]),
            "upper_by": r[7],
            "computed_Z": int(r[8]),
            "A376167": r[9],
            "A001197": r[10],
            "verdict": r[11],
        }
        parsed_results[(m, n)] = rec
        lower_by_hist[rec["lower_by"]] += 1
        upper_by_hist[rec["upper_by"]] += 1

    report["results_tsv_audit"]["lower_by_counts"] = dict(lower_by_hist)
    report["results_tsv_audit"]["upper_by_counts"] = dict(upper_by_hist)

    # 3. Verify printed-pf6a.tsv consistency, symmetry, monotonicity
    printed_path = os.path.join(PR210, "data", "printed-pf6a.tsv")
    printed = {}
    with open(printed_path, newline="") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            printed[(int(row["m"]), int(row["n"]))] = int(row["printed"])
    printed_matches_results = all(printed[k] == parsed_results[k]["printed_Z"] for k in printed) and len(printed) == 390
    sym_violations = [
        (m, n, printed[(m, n)], printed[(n, m)])
        for m in range(2, 17)
        for n in range(m + 1, 17)
        if printed[(m, n)] != printed[(n, m)]
    ]
    row_mono_violations = [
        (m, n, printed[(m, n)], printed[(m, n + 1)])
        for m in range(2, 17)
        for n in range(2, 27)
        if printed[(m, n)] > printed[(m, n + 1)]
    ]
    col_mono_violations = [
        (m, n, printed[(m, n)], printed[(m + 1, n)])
        for m in range(2, 16)
        for n in range(2, 28)
        if printed[(m, n)] > printed[(m + 1, n)]
    ]
    report["printed_table_internal_checks"] = {
        "entries": len(printed),
        "matches_results_tsv": printed_matches_results,
        "symmetry_violations": sym_violations,
        "row_monotonicity_violations": row_mono_violations,
        "col_monotonicity_violations": col_mono_violations,
    }

    # 4. Strict clean-room witness verification across ALL witness files
    witnesses_path = os.path.join(PR210, "data", "witnesses.tsv")
    wit_ok = 0
    wit_fail = []
    wit_13_22 = None
    with open(witnesses_path, newline="") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            m, n, ones = int(row["m"]), int(row["n"]), int(row["ones"])
            chk = check_witness_strict(row["rows"], m, n, ones)
            expected_lo = parsed_results[(m, n)]["lower_max"]
            if chk["ok"] and ones == expected_lo:
                wit_ok += 1
            else:
                wit_fail.append((m, n, ones, expected_lo, chk))
            if (m, n) == (13, 22):
                wit_13_22 = {"source": "data/witnesses.tsv", "matrix": row["rows"], **chk}

    # Also check ALL SAT rows in m2-results.tsv, m2-constructions.tsv, m3-anneal.tsv
    extra_checks = {}
    # m2-results.tsv
    m2_ok, m2_fail = 0, []
    with open(os.path.join(PR210, "data", "m2-results.tsv"), newline="") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            if row["sat_verdict"] == "SAT":
                m, n, r = int(row["m"]), int(row["n"]), int(row["sat_at"])
                chk = check_witness_strict(row["witness"], m, n, r)
                if chk["ok"]:
                    m2_ok += 1
                else:
                    m2_fail.append((m, n, r, chk))
    extra_checks["m2-results.tsv"] = {"ok": m2_ok, "fail": m2_fail}

    # m2-constructions.tsv
    m2c_ok, m2c_fail = 0, []
    with open(os.path.join(PR210, "data", "m2-constructions.tsv")) as f:
        for line in f:
            parts = line.rstrip("\n").split("\t")
            if parts[4] == "SAT":
                m, n, r = int(parts[1]), int(parts[2]), int(parts[3])
                chk = check_witness_strict(parts[7], m, n, r)
                if chk["ok"]:
                    m2c_ok += 1
                else:
                    m2c_fail.append((m, n, r, chk))
    extra_checks["m2-constructions.tsv"] = {"ok": m2c_ok, "fail": m2c_fail}

    # m3-anneal.tsv
    m3_ok, m3_fail = 0, []
    m3_13_22 = None
    with open(os.path.join(PR210, "data", "m3-anneal.tsv"), newline="") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            if row["verdict"] == "SAT":
                m, n, r = int(row["m"]), int(row["n"]), int(row["r"])
                chk = check_witness_strict(row["witness"], m, n, r)
                if chk["ok"]:
                    m3_ok += 1
                else:
                    m3_fail.append((m, n, r, chk))
                if (m, n) == (13, 22):
                    m3_13_22 = {"source": "data/m3-anneal.tsv", "matrix": row["witness"], **chk}
    extra_checks["m3-anneal.tsv"] = {"ok": m3_ok, "fail": m3_fail}

    report["witness_verification"] = {
        "witnesses_tsv_ok": wit_ok,
        "witnesses_tsv_fail": wit_fail,
        "extra_files": extra_checks,
        "z_13_22_m2_witness": wit_13_22,
        "z_13_22_m3_witness": m3_13_22,
        "z_13_22_two_witnesses_distinct": (
            wit_13_22 is not None and m3_13_22 is not None and wit_13_22["matrix"] != m3_13_22["matrix"]
        ),
    }

    # 5. Z(13,22) upper-bound proof & small counting lemma
    report["e83_upper_proof"] = verify_e83_upper_proof()

    # 6. Independent 390-entry counting bound + row-type feasibility check on all non-counting entries
    counting_mismatches = []
    counting_settled = 0
    non_counting = []
    for (m, n), rec in sorted(parsed_results.items()):
        cu = double_counting_upper(m, n)
        if cu != rec["counting_max"]:
            counting_mismatches.append((m, n, cu, rec["counting_max"]))
        if cu == rec["lower_max"]:
            counting_settled += 1
        else:
            non_counting.append((m, n, rec["lower_max"], cu, rec["upper_by"]))

    # For all non-counting entries, check col-size multisets and row-type feasibility
    # in BOTH (m, n) and transposed (n, m) orientations!
    row_type_zero_entries = []
    non_counting_details = []
    for m, n, lo, cu, up_by in non_counting:
        target_r = lo + 1
        c_ms, c_trunc = enumerate_col_multisets(m, n, target_r, max_out=200)
        # Check row-type feasibility in (m, n)
        rt_total_mn = 0
        rt_trunc_mn = c_trunc or len(c_ms) > 25
        if not rt_trunc_mn:
            for sizes in c_ms:
                _, rts, trunc = enumerate_row_type_multisets(m, sizes, limit=50, node_budget=50_000)
                rt_total_mn += len(rts)
                if trunc:
                    rt_trunc_mn = True
                    break
        # Check row-type feasibility in transposed (n, m)
        c_ms_t, c_trunc_t = enumerate_col_multisets(n, m, target_r, max_out=200)
        rt_total_nm = 0
        rt_trunc_nm = c_trunc_t or len(c_ms_t) > 25
        if not rt_trunc_nm:
            for sizes in c_ms_t:
                _, rts, trunc = enumerate_row_type_multisets(n, sizes, limit=50, node_budget=50_000)
                rt_total_nm += len(rts)
                if trunc:
                    rt_trunc_nm = True
                    break
        info = {
            "m": m,
            "n": n,
            "lower_max": lo,
            "target_unsat": target_r,
            "counting_max": cu,
            "pr210_upper_by": up_by,
            "col_multisets_mn": f">={len(c_ms)}" if c_trunc else len(c_ms),
            "row_type_cases_mn": f">={rt_total_mn}" if rt_trunc_mn else rt_total_mn,
            "col_multisets_nm": f">={len(c_ms_t)}" if c_trunc_t else len(c_ms_t),
            "row_type_cases_nm": f">={rt_total_nm}" if rt_trunc_nm else rt_total_nm,
            "solver_free_empty_mn": (not rt_trunc_mn and rt_total_mn == 0),
            "solver_free_empty_nm": (not rt_trunc_nm and rt_total_nm == 0),
        }
        non_counting_details.append(info)
        if info["solver_free_empty_mn"] or info["solver_free_empty_nm"]:
            row_type_zero_entries.append((m, n, target_r, info["solver_free_empty_mn"], info["solver_free_empty_nm"], up_by))

    report["counting_and_row_type_audit"] = {
        "counting_mismatches_vs_pr210": counting_mismatches,
        "counting_settled_count": counting_settled,
        "non_counting_count": len(non_counting),
        "solver_free_row_type_zero_entries": row_type_zero_entries,
        "non_counting_details": non_counting_details,
    }

    # 7. OEIS pin cross-check
    pins = {}
    with open(os.path.join(PR210, "data", "oeis-pin.tsv"), newline="") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            pins[row["id"]] = [int(x) for x in row["data"].split(",")]

    # Antidiagonal unpacking for A376167 (Z = z+1) and A400558 (z)
    a376167_map = {}
    a400558_map = {}
    idx = 0
    s = 4
    while idx < len(pins["A376167"]):
        for a in range(2, s - 1):
            if idx >= len(pins["A376167"]):
                break
            b = s - a
            a376167_map[(a, b)] = pins["A376167"][idx]
            a400558_map[(a, b)] = pins["A400558"][idx]
            idx += 1
        s += 1
    a001197_map = {(k, k): v for k, v in enumerate(pins["A001197"], 2)}

    oeis_checked = 0
    oeis_mismatches = []
    for (m, n), rec in parsed_results.items():
        hit = False
        if (m, n) in a376167_map:
            hit = True
            if a376167_map[(m, n)] != rec["computed_Z"]:
                oeis_mismatches.append(("A376167", m, n, a376167_map[(m, n)], rec["computed_Z"]))
        if (m, n) in a400558_map:
            if a400558_map[(m, n)] + 1 != rec["computed_Z"]:
                oeis_mismatches.append(("A400558", m, n, a400558_map[(m, n)], rec["computed_Z"]))
        if (m, n) in a001197_map:
            hit = True
            if a001197_map[(m, n)] != rec["computed_Z"]:
                oeis_mismatches.append(("A001197", m, n, a001197_map[(m, n)], rec["computed_Z"]))
        if hit:
            oeis_checked += 1

    report["oeis_crosscheck"] = {
        "distinct_table_entries_covered": oeis_checked,
        "a376167_terms": len(pins["A376167"]),
        "a400558_terms": len(pins["A400558"]),
        "a001197_terms": len(pins["A001197"]),
        "mismatches": oeis_mismatches,
    }

    out_path = os.path.join(OUT_DIR, "independent-audit.json")
    with open(out_path, "w") as f:
        json.dump(report, f, indent=2)
    print(f"Wrote {out_path}")
    print("Source pins err4b match:", report["source_pins_and_sums"]["err4b_sha256_match"])
    print("PR210 SHA256SUMS ok/fail:", report["source_pins_and_sums"]["pr210_sha256sums_ok"], len(report["source_pins_and_sums"]["pr210_sha256sums_fail"]))
    print("results.tsv header cols vs data cols:", report["results_tsv_audit"]["header_columns"], report["results_tsv_audit"]["data_row_column_counts"])
    print("results.tsv lower_by_counts:", report["results_tsv_audit"]["lower_by_counts"])
    print("results.tsv upper_by_counts:", report["results_tsv_audit"]["upper_by_counts"])
    print("witnesses.tsv strict ok/fail:", wit_ok, len(wit_fail))
    print("extra witness checks:", {k: (v["ok"], len(v["fail"])) for k, v in extra_checks.items()})
    print("Z(13,22) two witnesses distinct:", report["witness_verification"]["z_13_22_two_witnesses_distinct"])
    print("e83 upper proof:", json.dumps(report["e83_upper_proof"], indent=2))
    print("counting settled / non-counting / mismatches:", counting_settled, len(non_counting), len(counting_mismatches))
    print("solver-free row-type-zero entries:", len(row_type_zero_entries), row_type_zero_entries)
    print("OEIS covered / mismatches:", oeis_checked, len(oeis_mismatches))


if __name__ == "__main__":
    main()
