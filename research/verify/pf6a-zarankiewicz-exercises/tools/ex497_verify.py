#!/usr/bin/env python3
"""Independent exact solver-free / BDD-free verification of pf6a Exercise 497.

Computes:
1. The exact generating function sum_{r=0}^{m*n} a_r z^r of m x n binary matrices
   with both rows and columns in nondecreasing lexicographic order (<=), via
   column-by-column DP over (prev_col, row_tie_mask).
2. Independent cross-check:
   - Brute-force enumeration over all 2^(m*n) matrices for small (m, n) up to 4 x 4.
   - Independent row-by-row nonincreasing (>=) DP for 8 x 8, checking that
     a_r(nondecreasing) == b_{64-r}(nonincreasing) for all 0 <= r <= 64.
3. Exact Polya/Burnside enumeration of inequivalent n x n binary matrices under
   S_n x S_n, and comparison against all printed integers in pf6a Answer 497 (p. 284).
"""
from __future__ import annotations

import json
import math
import time
from collections import Counter
from itertools import product


def poly_add_shifted(dst: list[int], src: list[int], shift: int) -> None:
    need = len(src) + shift
    if len(dst) < need:
        dst.extend([0] * (need - len(dst)))
    for k, v in enumerate(src):
        if v:
            dst[k + shift] += v


def dp_nondecreasing_col_by_col(m: int, n: int) -> list[int]:
    """Column-by-column DP for rows <= and cols <= (MSB = row 0 / col 0)."""
    full_tie = (1 << (m - 1)) - 1
    num_cols = 1 << m
    num_ties = 1 << (m - 1)

    # Precompute valid (col, new_tie, popcount) for each tie mask.
    transitions: list[list[tuple[int, int, int]]] = [[] for _ in range(num_ties)]
    popcounts = [c.bit_count() for c in range(num_cols)]
    for tie in range(num_ties):
        row_bits = [((c >> (m - 1 - i)) & 1) for c in range(num_cols) for i in ()]
        del row_bits
        for col in range(num_cols):
            ok = True
            new_tie = 0
            for i in range(m - 1):
                if (tie >> i) & 1:
                    b0 = (col >> (m - 1 - i)) & 1
                    b1 = (col >> (m - 2 - i)) & 1
                    if b0 > b1:
                        ok = False
                        break
                    if b0 == b1:
                        new_tie |= 1 << i
            if ok:
                transitions[tie].append((col, new_tie, popcounts[col]))

    # dp[tie][col] = polynomial list in z
    dp: dict[tuple[int, int], list[int]] = {}
    for col, new_tie, pc in transitions[full_tie]:
        poly = [0] * (pc + 1)
        poly[pc] = 1
        dp[(new_tie, col)] = poly

    for _step in range(1, n):
        # Group active states by tie mask and build prefix sums over prev_col
        by_tie: dict[int, list[list[int] | None]] = {}
        for (tie, col), poly in dp.items():
            arr = by_tie.get(tie)
            if arr is None:
                arr = [None] * num_cols
                by_tie[tie] = arr
            arr[col] = poly

        next_dp: dict[tuple[int, int], list[int]] = {}
        for tie, arr in by_tie.items():
            # Build prefix sums over col = 0..num_cols-1
            pref: list[list[int]] = []
            running: list[int] = []
            for c in range(num_cols):
                p = arr[c]
                if p is not None:
                    running = running[:]  # copy before mutating
                    poly_add_shifted(running, p, 0)
                pref.append(running)

            for col, new_tie, pc in transitions[tie]:
                p = pref[col]
                if not p:
                    continue
                key = (new_tie, col)
                dst = next_dp.get(key)
                if dst is None:
                    dst = []
                    next_dp[key] = dst
                poly_add_shifted(dst, p, pc)
        dp = next_dp

    total = [0] * (m * n + 1)
    for poly in dp.values():
        for k, v in enumerate(poly):
            total[k] += v
    return total


def dp_nonincreasing_row_by_row(m: int, n: int) -> list[int]:
    """Independent row-by-row DP for rows >= and cols >= (185)-(186)."""
    full_tie = (1 << (n - 1)) - 1
    num_rows = 1 << n
    num_ties = 1 << (n - 1)
    popcounts = [r.bit_count() for r in range(num_rows)]

    transitions: list[list[tuple[int, int, int]]] = [[] for _ in range(num_ties)]
    for tie in range(num_ties):
        for row in range(num_rows):
            ok = True
            new_tie = 0
            for j in range(n - 1):
                if (tie >> j) & 1:
                    b0 = (row >> (n - 1 - j)) & 1
                    b1 = (row >> (n - 2 - j)) & 1
                    if b0 < b1:  # columns must be nonincreasing: col j >= col j+1
                        ok = False
                        break
                    if b0 == b1:
                        new_tie |= 1 << j
            if ok:
                transitions[tie].append((row, new_tie, popcounts[row]))

    dp: dict[tuple[int, int], list[int]] = {}
    for row, new_tie, pc in transitions[full_tie]:
        poly = [0] * (pc + 1)
        poly[pc] = 1
        dp[(new_tie, row)] = poly

    for _step in range(1, m):
        by_tie: dict[int, list[list[int] | None]] = {}
        for (tie, row), poly in dp.items():
            arr = by_tie.get(tie)
            if arr is None:
                arr = [None] * num_rows
                by_tie[tie] = arr
            arr[row] = poly

        next_dp: dict[tuple[int, int], list[int]] = {}
        for tie, arr in by_tie.items():
            # Suffix sums over prev_row >= row (since rows are nonincreasing)
            suff: list[list[int]] = [[] for _ in range(num_rows)]
            running: list[int] = []
            for r in range(num_rows - 1, -1, -1):
                p = arr[r]
                if p is not None:
                    running = running[:]
                    poly_add_shifted(running, p, 0)
                suff[r] = running

            for row, new_tie, pc in transitions[tie]:
                p = suff[row]
                if not p:
                    continue
                key = (new_tie, row)
                dst = next_dp.get(key)
                if dst is None:
                    dst = []
                    next_dp[key] = dst
                poly_add_shifted(dst, p, pc)
        dp = next_dp

    total = [0] * (m * n + 1)
    for poly in dp.values():
        for k, v in enumerate(poly):
            total[k] += v
    return total


def brute_force_nondecreasing(m: int, n: int) -> list[int]:
    """Direct brute-force count over all 2^(m*n) binary matrices."""
    counts = [0] * (m * n + 1)
    for bits in product((0, 1), repeat=m * n):
        rows = [bits[i * n : (i + 1) * n] for i in range(m)]
        if any(rows[i] > rows[i + 1] for i in range(m - 1)):
            continue
        cols = [tuple(rows[i][j] for i in range(m)) for j in range(n)]
        if any(cols[j] > cols[j + 1] for j in range(n - 1)):
            continue
        counts[sum(bits)] += 1
    return counts


def integer_partitions(n: int, max_part: int | None = None) -> list[tuple[int, ...]]:
    if max_part is None:
        max_part = n
    if n == 0:
        return [()]
    res: list[tuple[int, ...]] = []
    for p in range(min(n, max_part), 0, -1):
        for rest in integer_partitions(n - p, p):
            res.append((p,) + rest)
    return res


def conjugacy_class_size(n: int, part: tuple[int, ...]) -> int:
    denom = 1
    for length, mult in Counter(part).items():
        denom *= (length ** mult) * math.factorial(mult)
    return math.factorial(n) // denom


def polya_binary_matrices(m: int, n: int) -> int:
    """Exact Burnside/Polya count of S_m x S_n orbits on m x n 0-1 matrices."""
    parts_m = [(p, conjugacy_class_size(m, p)) for p in integer_partitions(m)]
    parts_n = [(q, conjugacy_class_size(n, q)) for q in integer_partitions(n)]
    total = 0
    for p, cp in parts_m:
        for q, cq in parts_n:
            cycles = sum(math.gcd(a, b) for a in p for b in q)
            total += cp * cq * (1 << cycles)
    denom = math.factorial(m) * math.factorial(n)
    assert total % denom == 0
    return total // denom


def main() -> None:
    t0 = time.perf_counter()

    # 1. Brute-force sanity check on small sizes
    small_checks = []
    for m, n in [(1, 1), (2, 2), (2, 3), (3, 2), (3, 3), (3, 4), (4, 3), (4, 4)]:
        bf = brute_force_nondecreasing(m, n)
        d1 = dp_nondecreasing_col_by_col(m, n)
        d2 = dp_nonincreasing_row_by_row(m, n)
        assert bf == d1, f"Mismatch BF vs DP1 on {m}x{n}"
        assert bf == list(reversed(d2)), f"Mismatch BF vs rev(DP2) on {m}x{n}"
        small_checks.append((m, n, sum(bf)))
    print("Small brute-force checks PASSED:", small_checks)

    # 2. Exact 8x8 computation by both independent DPs
    t1 = time.perf_counter()
    gf_le = dp_nondecreasing_col_by_col(8, 8)
    t2 = time.perf_counter()
    gf_ge = dp_nonincreasing_row_by_row(8, 8)
    t3 = time.perf_counter()

    assert gf_le == list(reversed(gf_ge)), "DP1 (<=) and rev(DP2 >=) disagree on 8x8!"
    total_8x8 = sum(gf_le)
    polya_8x8 = polya_binary_matrices(8, 8)

    # Printed values from pf6a Answer 497 (p. 284, PDF p. 292)
    printed = {
        "total": 818_230_288_201,
        "a_0": 1,
        "a_1": 1,
        "a_2": 3,
        "a_3": 8,
        "a_4": 25,
        "a_24": 21_472_125_415,
        "a_25": 31_108_610_146,
        "a_39": 10_268_721_131,
        "a_40": 6_152_836_518,
        "a_60": 24,
        "a_61": 8,
        "a_62": 3,
        "a_63": 1,
        "a_64": 1,
        "polya_8x8": 14_685_630_688,
    }
    computed = {
        "total": total_8x8,
        "a_0": gf_le[0],
        "a_1": gf_le[1],
        "a_2": gf_le[2],
        "a_3": gf_le[3],
        "a_4": gf_le[4],
        "a_24": gf_le[24],
        "a_25": gf_le[25],
        "a_39": gf_le[39],
        "a_40": gf_le[40],
        "a_60": gf_le[60],
        "a_61": gf_le[61],
        "a_62": gf_le[62],
        "a_63": gf_le[63],
        "a_64": gf_le[64],
        "polya_8x8": polya_8x8,
    }
    print(f"DP1 (col-by-col <=): {t2-t1:.3f}s; DP2 (row-by-row >=): {t3-t2:.3f}s; total: {t3-t0:.3f}s")
    all_ok = True
    for k, pv in printed.items():
        cv = computed[k]
        ok = pv == cv
        all_ok &= ok
        print(f"  {k:10s}: printed={pv:>15d}  computed={cv:>15d}  match={ok}")
    print("ALL 16 PRINTED INTEGERS IN ANSWER 497 MATCH:", all_ok)

    # Save full generating function
    out = {
        "m": 8,
        "n": 8,
        "total_lex_nondecreasing": total_8x8,
        "polya_inequivalent_8x8": polya_8x8,
        "polya_series_n_1_to_8": [polya_binary_matrices(k, k) for k in range(1, 9)],
        "gf_nondecreasing": gf_le,
        "printed_comparison": {
            k: {"printed": printed[k], "computed": computed[k], "match": printed[k] == computed[k]}
            for k in printed
        },
        "all_match": all_ok,
    }
    with open("research/verify/pf6a-zarankiewicz-exercises/data/ex497-results.json", "w") as f:
        json.dump(out, f, indent=2)


if __name__ == "__main__":
    main()
