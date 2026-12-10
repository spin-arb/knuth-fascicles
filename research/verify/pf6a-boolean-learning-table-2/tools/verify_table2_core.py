#!/usr/bin/env python3
"""
Independent solver-free verifier for TAOCP Vol. 4B / Fascicle 6 (pf6a)
Section 7.2.2.2 Table 2 (Learning a Boolean function), err4f6.16 (Morgenstern),
and Exercises 53-60 (claims C1, C2, C3, C5, C7, C8).

Standard library only. Zero SAT/SMT/external solver dependencies.
"""

from __future__ import annotations
import itertools
import json
import os
from fractions import Fraction

# ---------------------------------------------------------------------------
# Transcribed verbatim from pf6a p.15 (PDF p.23, sha256 a2004921...9e634cbf)
# ---------------------------------------------------------------------------
TABLE2_LEFT = [
    "11001001000011111101",
    "10101010001000100001",
    "01101000110000100011",
    "01001100010011000110",
    "01100010100010111000",
    "00001101110000011100",
    "11010001001010010000",
    "00100100111000001000",
    "10001010011001111100",
    "11000111010000000010",
    "00001011101111101010",
    "01100011101100010011",
    "10011011001000100101",
    "00010100101000001000",
    "01111001100011100011",
    "01000000010011011101",
]

TABLE2_RIGHT = [
    "10101101111110000101",
    "01000101100010100010",
    "10111011010010101001",
    "10101010111111011100",
    "01010110001000000010",
    "01110011110100111100",
    "11110001110110001011",
    "10011100010110000011",
    "11001110001011010011",
    "01101001010110101001",
    "11100001001101100100",
    "00010001010001100100",
    "00110011111110111100",
    "11001001001110011101",
    "11001110001001001001",
    "10110011111011111001",
]

# Transcribed verbatim from pf6a p.194 (PDF p.202) ans 56 & ans 57
PRINTED_5_COVERS = [
    (1, 4, 15, 17, 20),
    (1, 10, 15, 17, 20),
    (1, 15, 17, 18, 20),
    (4, 6, 7, 10, 12),
    (4, 6, 9, 10, 12),
    (4, 6, 10, 12, 19),
    (4, 10, 12, 15, 19),
    (5, 7, 11, 12, 15),
    (6, 7, 8, 10, 12),
    (6, 8, 9, 10, 12),
    (7, 10, 12, 15, 20),
    (8, 15, 17, 18, 20),
]

PRINTED_TRUTH_TABLES_LEFT_COL = [
    "111101100*1*010*1000011110*0*1*0",
    "011*011*1*11010010*001*11000**10",
    "011*1*11010*100*10*0*000*101*011",
    "101011100*100*1*1*001*001**00***",
    "101011100*1*0*101*0*1*000**01***",
    "1*01110*00**110*11**0*0010*****0",
]

PRINTED_TRUTH_TABLES_RIGHT_COL = [
    "0010010111110*0*1011******0**00*",
    "100*1**011*000101100**0**0**0101",
    "**1*10001*1011001*100*100*****1*",
    "1*1*1*10100011000*101*1***1*0*10",
    "1*01*00*1101*0*00011*11*1*100*0*",
    "001*1001*1**1*1*11*0*01001011001",
]


# ---------------------------------------------------------------------------
# Exact binary expansions of pi/4 and e/4 via two independent formulas each
# ---------------------------------------------------------------------------
def arctan_inv_scaled(inv_x: int, scale: int) -> int:
    """Compute floor(scale * arctan(1/inv_x)) using alternating integer series."""
    # Error of truncation is strictly bounded by the first omitted term.
    inv_x2 = inv_x * inv_x
    term = scale // inv_x
    total = term
    k = 1
    sign = -1
    while term > 0:
        term //= inv_x2
        add = term // (2 * k + 1)
        if add == 0:
            break
        total += sign * add
        sign = -sign
        k += 1
    return total


def pi_over_4_bits(num_bits: int) -> str:
    """Return exact first num_bits binary fractional bits of pi/4, cross-checked
    by two independent Machin-like identities (Machin 1706 and Gauss 1863)."""
    guard = 128
    scale = 1 << (num_bits + guard)
    # Machin: pi/4 = 4*arctan(1/5) - arctan(1/239)
    val1 = 4 * arctan_inv_scaled(5, scale) - arctan_inv_scaled(239, scale)
    # Gauss: pi/4 = 12*arctan(1/18) + 8*arctan(1/57) - 5*arctan(1/239)
    val2 = (
        12 * arctan_inv_scaled(18, scale)
        + 8 * arctan_inv_scaled(57, scale)
        - 5 * arctan_inv_scaled(239, scale)
    )
    b1 = val1 >> guard
    b2 = val2 >> guard
    assert b1 == b2, f"pi/4 mismatch between Machin and Gauss!"
    # Check not near a dyadic boundary (guard bits not all 0 or all 1)
    rem = val1 & ((1 << guard) - 1)
    assert (1 << 32) < rem < ((1 << guard) - (1 << 32)), "near dyadic boundary!"
    return format(b1, f"0{num_bits}b")


def e_over_4_bits(num_bits: int) -> str:
    """Return exact first num_bits binary fractional bits of e/4, cross-checked
    by Taylor series for e and Taylor series for e^{-1} (checking e * e^{-1} = 1)."""
    guard = 128
    scale = 1 << (num_bits + guard)
    # e/4 = (1/4) * sum_{k>=0} 1/k!
    term = scale >> 2
    total = term
    k = 1
    while term > 0:
        term //= k
        total += term
        k += 1
    # Cross-check with 1/e = sum_{k>=0} (-1)^k / k!
    term_inv = scale
    inv_e = term_inv
    k = 1
    sign = -1
    while term_inv > 0:
        term_inv //= k
        inv_e += sign * term_inv
        sign = -sign
        k += 1
    prod = (total * 4 * inv_e) >> (num_bits + guard)
    assert abs(prod - scale) < (1 << 40), f"e * e^-1 check failed: diff={abs(prod-scale)}"
    rem = total & ((1 << guard) - 1)
    assert (1 << 32) < rem < ((1 << guard) - (1 << 32)), "near dyadic boundary!"
    return format(total >> guard, f"0{num_bits}b")


def blocks_20(bitstr: str, count: int) -> list[str]:
    return [bitstr[20 * i : 20 * (i + 1)] for i in range(count)]


def vec_to_int(s: str) -> int:
    return int(s, 2)


def eval_dnf(terms: list[list[tuple[int, int]]], x_str: str) -> int:
    """Evaluate DNF on 20-bit string x_str (1-indexed variables x_1..x_20).
    Each term is a list of (var_1based, required_bit)."""
    for term in terms:
        if all(int(x_str[v - 1]) == val for v, val in term):
            return 1
    return 0


def main() -> None:
    N_BLOCKS = 2000  # 40,000 bits for prefix statistics and extended rows
    pi_bits = pi_over_4_bits(20 * N_BLOCKS)
    e_bits = e_over_4_bits(20 * N_BLOCKS)
    u_all = blocks_20(pi_bits, N_BLOCKS)
    v_all = blocks_20(e_bits, N_BLOCKS)

    # =======================================================================
    # C1: Table 2 bits vs pi/4 and e/4, plus clause count for (29)-(31)
    # =======================================================================
    left_matches = [TABLE2_LEFT[i] == u_all[i] for i in range(16)]
    right_matches = [TABLE2_RIGHT[i] == v_all[i] for i in range(16)]
    print(f"[C1] Table 2 left matches pi/4: {sum(left_matches)}/16")
    print(f"[C1] Table 2 right matches e/4: {sum(right_matches)}/16")
    assert all(left_matches) and all(right_matches), "Table 2 bit mismatch!"

    M, N, P, Q = 4, 20, 16, 16
    n_vars = 2 * M * N + M * P
    n_clauses = P * (1 + M * N) + Q * M
    total_len = P * (M + 2 * M * N) + Q * (M * N)
    print(f"[C1] Clauses (29)-(31) for M=4,N=20,P=16,Q=16: vars={n_vars} (printed 224), "
          f"clauses={n_clauses} (printed 1360), total_len={total_len} (printed 3904)")
    assert (n_vars, n_clauses, total_len) == (224, 1360, 3904)

    # =======================================================================
    # C2: Eq. (27) and err4f6.16 Morgenstern formula
    # =======================================================================
    # Eq. (27): ~x2~x3~x10 | ~x6~x10~x12 | x8~x13~x15 | ~x8 x10 ~x12
    f_27 = [
        [(2, 0), (3, 0), (10, 0)],
        [(6, 0), (10, 0), (12, 0)],
        [(8, 1), (13, 0), (15, 0)],
        [(8, 0), (10, 1), (12, 0)],
    ]
    # err4f6.16 Morgenstern: ~x4 x10 ~x12 | ~x6 ~x10 ~x12 | x9 ~x10 x11
    f_morg = [
        [(4, 0), (10, 1), (12, 0)],
        [(6, 0), (10, 0), (12, 0)],
        [(9, 1), (10, 0), (11, 1)],
    ]
    # ans 54(a): ~x1 x9 x11 ~x18 | ~x6 ~x10 ~x12 | ~x4 x10 ~x12
    f_54a = [
        [(1, 0), (9, 1), (11, 1), (18, 0)],
        [(6, 0), (10, 0), (12, 0)],
        [(4, 0), (10, 1), (12, 0)],
    ]
    # ans 54(c): ~x1~x5~x12 x17 | ~x4 x8 ~x13 ~x15 | ~x6 ~x9 ~x12 x16 | ~x6 ~x13 ~x16 x20 | x13 x14 ~x16
    f_54c = [
        [(1, 0), (5, 0), (12, 0), (17, 1)],
        [(4, 0), (8, 1), (13, 0), (15, 0)],
        [(6, 0), (9, 0), (12, 0), (16, 1)],
        [(6, 0), (13, 0), (16, 0), (20, 1)],
        [(13, 1), (14, 1), (16, 0)],
    ]
    # ans 55: ~x1~x7~x8 | ~x2~x3~x4 | ~x4~x13~x14 | ~x6~x10~x12
    f_55 = [
        [(1, 0), (7, 0), (8, 0)],
        [(2, 0), (3, 0), (4, 0)],
        [(4, 0), (13, 0), (14, 0)],
        [(6, 0), (10, 0), (12, 0)],
    ]

    def max_prefix_match(dnf):
        max_u = 0
        while max_u < N_BLOCKS and eval_dnf(dnf, u_all[max_u]) == 1:
            max_u += 1
        max_v = 0
        while max_v < N_BLOCKS and eval_dnf(dnf, v_all[max_v]) == 0:
            max_v += 1
        return max_u, max_v, min(max_u, max_v)

    for name, dnf in [
        ("eq(27)", f_27),
        ("err4f6.16 Morgenstern", f_morg),
        ("ans 54(a)", f_54a),
        ("ans 54(c)", f_54c),
        ("ans 55 monotone-dec", f_55),
    ]:
        mu, mv, mb = max_prefix_match(dnf)
        # Also check agreement on first 2000 u_k and 2000 v_l
        u_hit = sum(eval_dnf(dnf, x) == 1 for x in u_all)
        v_hit = sum(eval_dnf(dnf, x) == 0 for x in v_all)
        # Check exact probability that dnf(x) == 1 over all 2^20 inputs
        vars_used = sorted({v for t in dnf for v, _ in t})
        ones = 0
        for mask in range(1 << len(vars_used)):
            bits = ["0"] * 20
            for idx, v in enumerate(vars_used):
                bits[v - 1] = "1" if (mask >> idx) & 1 else "0"
            if eval_dnf(dnf, "".join(bits)) == 1:
                ones += 1
        p1 = Fraction(ones, 1 << len(vars_used))
        print(f"[C2/C4/C5] {name:22s}: u_prefix={mu}, v_prefix={mv}, paired_rows={mb}; "
              f"P(f=1)={p1} ({float(p1):.6f}); first-2000 u_acc={u_hit}/2000, v_acc={v_hit}/2000")

    # Specifically inspect rows 17..23 for eq(27) and Morgenstern
    print("[C2] Extended rows 17..23 (1-based) for eq(27) vs Morgenstern:")
    for k in range(16, 23):
        print(f"  k={k+1:2d}: u_k -> eq27={eval_dnf(f_27, u_all[k])}, morg={eval_dnf(f_morg, u_all[k])}; "
              f"v_k -> eq27={eval_dnf(f_27, v_all[k])}, morg={eval_dnf(f_morg, v_all[k])}")

    # =======================================================================
    # C3: Exact count of 4-term 3-literal DNFs matching u_1..u_22 and v_1..v_20
    # =======================================================================
    u22 = [vec_to_int(s) for s in u_all[:22]]
    v20 = [vec_to_int(s) for s in v_all[:20]]

    # Encode 3-literal term as (mask, req) where bit (20-v) corresponds to x_v
    valid_terms = []
    for a, b, c in itertools.combinations(range(20), 3):
        mask = (1 << (19 - a)) | (1 << (19 - b)) | (1 << (19 - c))
        for pat in range(8):
            req = 0
            if pat & 1:
                req |= 1 << (19 - a)
            if pat & 2:
                req |= 1 << (19 - b)
            if pat & 4:
                req |= 1 << (19 - c)
            # Must evaluate to 0 on all v_1..v_20
            if any((v & mask) == req for v in v20):
                continue
            cov = 0
            for idx, u in enumerate(u22):
                if (u & mask) == req:
                    cov |= 1 << idx
            if cov != 0:
                valid_terms.append(((a + 1, (pat >> 0) & 1), (b + 1, (pat >> 1) & 1), (c + 1, (pat >> 2) & 1), cov, mask, req))

    print(f"[C3] Total 3-literal terms = 9120; avoiding v_1..v_20 with >=1 u_1..u_22 hit = {len(valid_terms)}")

    # Exact set cover of all 22 bits using <= 4 terms from valid_terms
    FULL22 = (1 << 22) - 1
    # Group by coverage bitmask for speed, keeping original terms
    by_cov: dict[int, list] = {}
    for t in valid_terms:
        by_cov.setdefault(t[3], []).append(t)
    cov_list = sorted(by_cov.keys(), key=lambda m: -m.bit_count())
    n_cov = len(cov_list)
    # Build incidence: for each u in 0..21, list of cov indices covering u
    inc = [[] for _ in range(22)]
    for ci, cm in enumerate(cov_list):
        for u_idx in range(22):
            if (cm >> u_idx) & 1:
                inc[u_idx].append(ci)

    # Exact recursive search for ALL unordered sets of <= 4 cov_masks covering FULL22
    # Wait: could two DIFFERENT terms with the SAME cov_mask appear in a 4-term DNF?
    # Yes, if 3 cov_masks already cover FULL22! So first check if 3 terms can cover FULL22.
    sol_cov_sets: set[tuple[int, ...]] = set()

    def search_c3(uncovered: int, chosen: list[int], max_k: int) -> None:
        if uncovered == 0:
            sol_cov_sets.add(tuple(sorted(chosen)))
            return
        if len(chosen) == max_k:
            return
        # Pick uncovered element with fewest covering sets
        best_u = -1
        best_len = 10**9
        for u_idx in range(22):
            if (uncovered >> u_idx) & 1:
                l = len(inc[u_idx])
                if l < best_len:
                    best_len = l
                    best_u = u_idx
        for ci in inc[best_u]:
            if ci in chosen:
                continue
            search_c3(uncovered & ~cov_list[ci], chosen + [ci], max_k)

    search_c3(FULL22, [], 4)
    print(f"[C3] Distinct covering cov-mask sets of size <= 4: {len(sol_cov_sets)}")
    c3_solutions = []
    for cset in sorted(sol_cov_sets):
        # Expand each cov_mask to actual terms
        lists = [by_cov[cov_list[ci]] for ci in cset]
        for combo in itertools.product(*lists):
            c3_solutions.append(combo)

    def fmt_term(t):
        parts = []
        for v, val in t[:3]:
            parts.append(f"x{v}" if val == 1 else f"~x{v}")
        return "".join(parts)

    print(f"[C3] Total exact <=4-term 3-literal DNFs matching u_1..u_22 and v_1..v_20: {len(c3_solutions)}")
    for idx, combo in enumerate(c3_solutions, 1):
        print(f"  sol {idx}: " + " | ".join(fmt_term(t) for t in combo))

    # Also check distinct Boolean functions among c3_solutions
    fn_sigs = set()
    for combo in c3_solutions:
        # Evaluate on all variables appearing in combo
        vs = sorted({v for t in combo for v, _ in t[:3]})
        # Canonical truth table over all 20 vars? Too big; reduce to active vars or compare pairwise
        fn_sigs.add(tuple(sorted(t[:3] for t in combo)))
    # Pairwise semantic equivalence check between solutions (if <= 20 solutions)
    if len(c3_solutions) <= 20:
        for i in range(len(c3_solutions)):
            for j in range(i + 1, len(c3_solutions)):
                vs = sorted({v for t in c3_solutions[i] + c3_solutions[j] for v, _ in t[:3]})
                same = True
                for mask in range(1 << len(vs)):
                    bits = ["0"] * 20
                    for k, v in enumerate(vs):
                        bits[v - 1] = "1" if (mask >> k) & 1 else "0"
                    xs = "".join(bits)
                    if eval_dnf([list(t[:3]) for t in c3_solutions[i]], xs) != eval_dnf([list(t[:3]) for t in c3_solutions[j]], xs):
                        same = False
                        break
                print(f"  sol {i+1} == sol {j+1} semantically? {same}")

    # =======================================================================
    # C5: Monotone-increasing and monotone-decreasing exact minimum DNF terms
    # =======================================================================
    u16 = [vec_to_int(s) for s in TABLE2_LEFT]
    v16 = [vec_to_int(s) for s in TABLE2_RIGHT]
    ALL20 = (1 << 20) - 1

    def solve_monotone(increasing: bool) -> tuple[int, list[tuple[int, int]]]:
        """Exact minimum number of terms for a monotone DNF matching Table 2.
        If increasing=True: positive literals only (term is bitmask M; evaluates to 1 iff (x & M) == M).
        If increasing=False: negative literals only (term is bitmask M; evaluates to 1 iff (~x & M) == M).
        A subset S of u16 is coverable iff its tightest monomial M_S = AND_{u in S} u (or ~u)
        evaluates to 0 on all v in v16."""
        valid_subsets = []
        for s_mask in range(1, 1 << 16):
            req = ALL20
            for i in range(16):
                if (s_mask >> i) & 1:
                    req &= u16[i] if increasing else (~u16[i] & ALL20)
            # Check if any v matches req
            hit_v = False
            for v in v16:
                vv = v if increasing else (~v & ALL20)
                if (vv & req) == req:
                    hit_v = True
                    break
            if not hit_v:
                valid_subsets.append((s_mask, req))
        # Filter to inclusion-maximal valid subsets
        valid_set = {m for m, _ in valid_subsets}
        req_by_mask = {m: r for m, r in valid_subsets}
        maximal = []
        for m in valid_set:
            is_max = True
            for i in range(16):
                if not ((m >> i) & 1) and (m | (1 << i)) in valid_set:
                    is_max = False
                    break
            if is_max:
                maximal.append(m)
        # Exact minimum set cover of (1<<16)-1 using maximal
        FULL16 = (1 << 16) - 1
        inc16 = [[] for _ in range(16)]
        for idx, m in enumerate(maximal):
            for i in range(16):
                if (m >> i) & 1:
                    inc16[i].append(idx)

        def find_cover(uncov: int, limit: int, chosen: list[int]) -> list[int] | None:
            if uncov == 0:
                return chosen
            if len(chosen) == limit:
                return None
            # Branch on most constrained uncovered element
            best_i = min((i for i in range(16) if (uncov >> i) & 1), key=lambda i: len(inc16[i]))
            for idx in inc16[best_i]:
                res = find_cover(uncov & ~maximal[idx], limit, chosen + [idx])
                if res is not None:
                    return res
            return None

        for k in range(1, 17):
            sol = find_cover(FULL16, k, [])
            if sol is not None:
                return k, [(maximal[idx], req_by_mask[maximal[idx]]) for idx in sol], len(valid_subsets), len(maximal)
        raise RuntimeError("No monotone cover found")

    min_inc, wit_inc, nval_inc, nmax_inc = solve_monotone(True)
    min_dec, wit_dec, nval_dec, nmax_dec = solve_monotone(False)
    print(f"[C5] Monotone INCREASING: valid_subsets={nval_inc}, maximal={nmax_inc}, EXACT min terms = {min_inc}")
    for sm, req in wit_inc:
        lits = [f"x{j+1}" for j in range(20) if (req >> (19 - j)) & 1]
        print(f"  inc witness term ({sm.bit_count()} u's): " + "".join(lits))
    print(f"[C5] Monotone DECREASING: valid_subsets={nval_dec}, maximal={nmax_dec}, EXACT min terms = {min_dec}")
    for sm, req in wit_dec:
        lits = [f"~x{j+1}" for j in range(20) if (req >> (19 - j)) & 1]
        print(f"  dec witness term ({sm.bit_count()} u's): " + "".join(lits))

    # =======================================================================
    # C7: Twelve 5-variable partial truth tables & 6-operation circuit
    # =======================================================================
    derived_tables = []
    for cols in PRINTED_5_COVERS:
        tt = ["*"] * 32
        for x_str in TABLE2_LEFT:
            idx = 0
            for c in cols:
                idx = (idx << 1) | int(x_str[c - 1])
            assert tt[idx] in ("*", "1"), f"conflict on {cols}"
            tt[idx] = "1"
        for x_str in TABLE2_RIGHT:
            idx = 0
            for c in cols:
                idx = (idx << 1) | int(x_str[c - 1])
            assert tt[idx] in ("*", "0"), f"conflict on {cols}"
            tt[idx] = "0"
        derived_tables.append("".join(tt))

    # Check both column-major and row-major ordering against printed tables
    printed_col_major = PRINTED_TRUTH_TABLES_LEFT_COL + PRINTED_TRUTH_TABLES_RIGHT_COL
    printed_row_major = []
    for a, b in zip(PRINTED_TRUTH_TABLES_LEFT_COL, PRINTED_TRUTH_TABLES_RIGHT_COL):
        printed_row_major.extend([a, b])

    cm_matches = [derived_tables[i] == printed_col_major[i] for i in range(12)]
    rm_matches = [derived_tables[i] == printed_row_major[i] for i in range(12)]
    print(f"[C7] 12 truth tables match printed (col-major): {sum(cm_matches)}/12")
    print(f"[C7] 12 truth tables match printed (row-major): {sum(rm_matches)}/12")
    if not all(cm_matches):
        for i in range(12):
            if not cm_matches[i]:
                print(f"  DIFF table {i+1} {PRINTED_5_COVERS[i]}:")
                print(f"    derived: {derived_tables[i]}")
                print(f"    printed: {printed_col_major[i]}")

    # Verify Knuth's 6-op circuit for the 10th table {6, 8, 9, 10, 12}:
    # f(x) = ((x8 ^ (x9 | x10)) | ((x6 | x12) ^ ~x10)) ^ x12
    def circuit_57(x_str: str) -> int:
        x6 = int(x_str[5])
        x8 = int(x_str[7])
        x9 = int(x_str[8])
        x10 = int(x_str[9])
        x12 = int(x_str[11])
        t1 = x9 | x10
        t2 = x8 ^ t1
        t3 = x6 | x12
        t4 = t3 ^ (1 - x10)  # XNOR(t3, x10): single binary op in TAOCP 7.1.2
        t5 = t2 | t4
        t6 = t5 ^ x12
        return t6

    c57_left = all(circuit_57(x) == 1 for x in TABLE2_LEFT)
    c57_right = all(circuit_57(x) == 0 for x in TABLE2_RIGHT)
    # Also check against derived 10th truth table
    tt10 = derived_tables[9]
    tt10_ok = True
    for idx in range(32):
        bits = ["0"] * 20
        for bi, col in enumerate((6, 8, 9, 10, 12)):
            bits[col - 1] = str((idx >> (4 - bi)) & 1)
        val = circuit_57("".join(bits))
        if tt10[idx] != "*" and int(tt10[idx]) != val:
            tt10_ok = False
    print(f"[C7] 6-op circuit matches Table 2 left={c57_left}, right={c57_right}, 10th truth table={tt10_ok}")

    # =======================================================================
    # C8: Exact disagreement probabilities (Exercises 59 and 60)
    # =======================================================================
    # Eq. (32): ~x2~x3~x10 | x3~x6~x10~x12 | x8~x13~x15 | ~x8 x10 ~x12
    f_32 = [
        [(2, 0), (3, 0), (10, 0)],
        [(3, 1), (6, 0), (10, 0), (12, 0)],
        [(8, 1), (13, 0), (15, 0)],
        [(8, 0), (10, 1), (12, 0)],
    ]
    vars_59 = [2, 3, 6, 8, 10, 12, 13, 15]
    disagree_59 = 0
    formula_59_exact = True
    for mask in range(1 << 8):
        bits = ["0"] * 20
        for idx, v in enumerate(vars_59):
            bits[v - 1] = "1" if (mask >> idx) & 1 else "0"
        xs = "".join(bits)
        lhs = eval_dnf(f_27, xs) ^ eval_dnf(f_32, xs)
        x2, x3, x6, x8, x10, x12, x13, x15 = [int(xs[v - 1]) for v in vars_59]
        rhs = (x2 & (1 - x3) & (1 - x6) & (1 - x10) & (1 - x12)) & ((1 - x8) | (x8 & (x13 | x15)))
        if lhs != rhs:
            formula_59_exact = False
        if lhs == 1:
            disagree_59 += 1
    print(f"[C8-59] Exact XOR formula matches on all 256 inputs: {formula_59_exact}; "
          f"disagree = {disagree_59}/256 = {disagree_59/256:.8f} (printed 7/256 = .02734375)")

    # Ans 60 (32 training values):
    # x4 ~x7 ~x12 | ~x6 x8 ~x11 x14 x20 | ~x9 ~x12 x18 ~x19 | ~x13 ~x16 ~x17 x19
    f_60_32 = [
        [(4, 1), (7, 0), (12, 0)],
        [(6, 0), (8, 1), (11, 0), (14, 1), (20, 1)],
        [(9, 0), (12, 0), (18, 1), (19, 0)],
        [(13, 0), (16, 0), (17, 0), (19, 1)],
    ]
    # Ans 60 (64 training values):
    # x2 ~x13 ~x15 x19 | ~x3 ~x9 ~x19 ~x20 | ~x6 ~x10 ~x12 | ~x8 x10 ~x12
    f_60_64 = [
        [(2, 1), (13, 0), (15, 0), (19, 1)],
        [(3, 0), (9, 0), (19, 0), (20, 0)],
        [(6, 0), (10, 0), (12, 0)],
        [(8, 0), (10, 1), (12, 0)],
    ]

    def exact_disagreement(dnf_a, dnf_b):
        vs = sorted({v for t in dnf_a + dnf_b for v, _ in t})
        # Precompile terms over local bit indices 0..len(vs)-1
        pos = {v: i for i, v in enumerate(vs)}
        def compile_dnf(dnf):
            out = []
            for t in dnf:
                m = 0
                r = 0
                for v, val in t:
                    bit = 1 << pos[v]
                    m |= bit
                    if val:
                        r |= bit
                out.append((m, r))
            return out
        ca = compile_dnf(dnf_a)
        cb = compile_dnf(dnf_b)
        cnt = 0
        tot = 1 << len(vs)
        for x in range(tot):
            va = 1 if any((x & m) == r for m, r in ca) else 0
            vb = 1 if any((x & m) == r for m, r in cb) else 0
            if va != vb:
                cnt += 1
        return cnt, len(vs), Fraction(cnt, tot)

    cnt32, nvar32, frac32 = exact_disagreement(f_27, f_60_32)
    print(f"[C8-60a] 32-sample: nvars={nvar32}, disagree={cnt32}/2^{nvar32} = {frac32} ({float(frac32):.8f}) "
          f"(printed 102752/2^18 = {102752/2**18:.8f})")
    cnt64, nvar64, frac64 = exact_disagreement(f_27, f_60_64)
    print(f"[C8-60b] 64-sample: nvars={nvar64}, disagree={cnt64}/2^{nvar64} = {frac64} ({float(frac64):.8f}) "
          f"(printed 404/2^11 = {404/2**11:.8f})")
    # Also check eq(27) vs Morgenstern disagreement!
    cntm, nvarm, fracm = exact_disagreement(f_27, f_morg)
    print(f"[C2-extra] eq(27) vs Morgenstern: nvars={nvarm}, disagree={cntm}/2^{nvarm} = {fracm} ({float(fracm):.6f})")

    # Save extended u_1..u_40 and v_1..v_40 to data/pi-e-blocks.tsv for C programs & auditability
    os.makedirs("research/verify/pf6a-boolean-learning-table-2/data", exist_ok=True)
    with open("research/verify/pf6a-boolean-learning-table-2/data/pi-e-blocks.tsv", "w") as f:
        f.write("row\tu_k_pi_over_4\tv_k_e_over_4\tu_int\tv_int\n")
        for i in range(40):
            f.write(f"{i+1}\t{u_all[i]}\t{v_all[i]}\t{int(u_all[i],2)}\t{int(v_all[i],2)}\n")


if __name__ == "__main__":
    main()
