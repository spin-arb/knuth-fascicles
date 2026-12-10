#!/usr/bin/env python3
"""
Independent forensic verification of:
  1. Answer 53 (pf6a p.193): exact count of 4-term DNFs of <=3 (and ==3) literals
     per term matching u_1..u_22 and v_1..v_20, with independent pi/4 & e/4 check
     via Decimal arithmetic and full term-by-term trace of all 3 solutions.
  2. Answer 60 (pf6a p.195): exact hand-algebraic and exhaustive check of the
     64-sample formula disagreement probability (402/2^11 vs printed 404/2^11).
  3. Answer 56 (pf6a p.194): exact clause/variable/length count of Bailleux-Boufkhad
     cardinality encoding (20)-(21) for sum_{j=1}^{20} x_j <= 5 (printed 396 clauses,
     total length 2894, 75 variables).

Standard library only. Zero solver dependencies.
"""

from __future__ import annotations
import decimal
import itertools
from fractions import Fraction


def pi_e_via_decimal(n_blocks: int = 40) -> tuple[list[str], list[str]]:
    """Independent computation of 20-bit blocks of pi/4 and e/4 using Decimal."""
    ctx = decimal.localcontext()
    with ctx:
        decimal.getcontext().prec = 350
        # Chudnovsky / Bellard or Machin in Decimal
        def dec_atan_inv(m: int) -> decimal.Decimal:
            m2 = m * m
            term = decimal.Decimal(1) / decimal.Decimal(m)
            total = term
            k = 1
            sign = -1
            while True:
                term /= m2
                add = term / (2 * k + 1)
                if add == 0:
                    break
                total += sign * add
                sign = -sign
                k += 1
            return total

        pi_over_4 = 4 * dec_atan_inv(5) - dec_atan_inv(239)
        e_over_4 = decimal.Decimal(1).exp() / decimal.Decimal(4)

        def to_blocks(x: decimal.Decimal) -> list[str]:
            out = []
            cur = x
            two20 = decimal.Decimal(1 << 20)
            for _ in range(n_blocks):
                cur *= two20
                blk = int(cur)
                cur -= blk
                out.append(format(blk, "020b"))
            return out

        return to_blocks(pi_over_4), to_blocks(e_over_4)


def check_ans53(u_str: list[str], v_str: list[str]) -> None:
    print("=================================================================")
    print("FORENSIC CHECK 1: Answer 53 (pf6a p.193)")
    print("=================================================================")
    u_int = [int(s, 2) for s in u_str]
    v_int = [int(s, 2) for s in v_str]

    def enumerate_4term_dnfs(k_u: int, k_v: int, max_lits: int, exact_lits: bool):
        U = u_int[:k_u]
        V = v_int[:k_v]
        # Build all candidate terms of size in [1..max_lits] (or == max_lits)
        sizes = [max_lits] if exact_lits else list(range(1, max_lits + 1))
        valid_terms = []
        for sz in sizes:
            for cols in itertools.combinations(range(20), sz):
                mask = 0
                for c in cols:
                    mask |= 1 << (19 - c)
                for pat in range(1 << sz):
                    req = 0
                    lits = []
                    for idx, c in enumerate(cols):
                        val = (pat >> idx) & 1
                        if val:
                            req |= 1 << (19 - c)
                        lits.append((c + 1, val))
                    if any((v & mask) == req for v in V):
                        continue
                    cov = 0
                    for ui, u in enumerate(U):
                        if (u & mask) == req:
                            cov |= 1 << ui
                    if cov != 0:
                        valid_terms.append((tuple(lits), cov, mask, req))

        by_cov: dict[int, list] = {}
        for t in valid_terms:
            by_cov.setdefault(t[1], []).append(t)
        cov_list = sorted(by_cov.keys(), key=lambda m: -m.bit_count())
        inc = [[] for _ in range(k_u)]
        for ci, cm in enumerate(cov_list):
            for ui in range(k_u):
                if (cm >> ui) & 1:
                    inc[ui].append(ci)

        full = (1 << k_u) - 1
        cov_sets: set[tuple[int, ...]] = set()

        def dfs(uncov: int, chosen: list[int], max_terms: int):
            if uncov == 0:
                cov_sets.add(tuple(sorted(chosen)))
                return
            if len(chosen) == max_terms:
                return
            best_u = min((ui for ui in range(k_u) if (uncov >> ui) & 1), key=lambda ui: len(inc[ui]))
            for ci in inc[best_u]:
                if ci in chosen:
                    continue
                dfs(uncov & ~cov_list[ci], chosen + [ci], max_terms)

        dfs(full, [], 4)
        sols = []
        for cs in sorted(cov_sets):
            lists = [by_cov[cov_list[ci]] for ci in cs]
            for combo in itertools.product(*lists):
                sols.append(combo)
        return len(valid_terms), sols

    for label, ku, kv, exact in [
        ("u1..u20, v1..v20 (==3 lits)", 20, 20, True),
        ("u1..u21, v1..v20 (==3 lits)", 21, 20, True),
        ("u1..u22, v1..v20 (==3 lits) [Knuth ans 53]", 22, 20, True),
        ("u1..u22, v1..v20 (<=3 lits)", 22, 20, False),
        ("u1..u23, v1..v20 (==3 lits)", 23, 20, True),
        ("u1..u23, v1..v20 (<=3 lits)", 23, 20, False),
    ]:
        nterms, sols = enumerate_4term_dnfs(ku, kv, 3, exact)
        print(f"  {label}: valid_terms={nterms}, solutions={len(sols)}")
        if len(sols) <= 10:
            for si, combo in enumerate(sols, 1):
                s = " | ".join(
                    "".join((f"x{v}" if val else f"~x{v}") for v, val in t[0])
                    for t in combo
                )
                # Also check behavior at u_23 and v_21
                u23_val = int(any((u_int[22] & t[2]) == t[3] for t in combo))
                v21_val = int(any((v_int[20] & t[2]) == t[3] for t in combo))
                nvars = len({v for t in combo for v, _ in t[0]})
                print(f"    sol {si} ({len(combo)} terms, {nvars} vars, f(u23)={u23_val}, f(v21)={v21_val}): {s}")

    # Explicit trace of sol3 on every u_1..u_24 and v_1..v_21
    sol3 = [
        [(2, 1), (6, 0), (12, 0)],
        [(2, 0), (8, 0), (12, 0)],
        [(7, 1), (8, 1), (10, 0)],
        [(6, 1), (10, 1), (20, 0)],
    ]
    print("\n  Explicit verification of sol3 = x2~x6~x12 | ~x2~x8~x12 | x7x8~x10 | x6x10~x20:")
    for k in range(24):
        s = u_str[k]
        hits = [ti + 1 for ti, t in enumerate(sol3) if all(int(s[v - 1]) == val for v, val in t)]
        print(f"    u_{k+1:2d} = {s} -> hits terms {hits} -> f={1 if hits else 0}")
    for l in range(21):
        s = v_str[l]
        hits = [ti + 1 for ti, t in enumerate(sol3) if all(int(s[v - 1]) == val for v, val in t)]
        print(f"    v_{l+1:2d} = {s} -> hits terms {hits} -> f={1 if hits else 0}")


def check_ans60() -> None:
    print("\n=================================================================")
    print("FORENSIC CHECK 2: Answer 60 (pf6a p.195) 64-sample formula")
    print("=================================================================")
    # f(x) from eq. (27):
    #   ~x2~x3~x10 | ~x6~x10~x12 | x8~x13~x15 | ~x8 x10 ~x12
    # f_hat(x) from ans 60 (64 training values):
    #   x2~x13~x15 x19 | ~x3~x9~x19~x20 | ~x6~x10~x12 | ~x8 x10 ~x12
    vars11 = [2, 3, 6, 8, 9, 10, 12, 13, 15, 19, 20]
    case1_x19_1 = 0
    case1_x19_0 = 0
    case2a = 0
    case2b = 0
    total = 0
    for bits in itertools.product((0, 1), repeat=11):
        x = dict(zip(vars11, bits))
        f = int(
            ((1 - x[2]) & (1 - x[3]) & (1 - x[10]))
            | ((1 - x[6]) & (1 - x[10]) & (1 - x[12]))
            | (x[8] & (1 - x[13]) & (1 - x[15]))
            | ((1 - x[8]) & x[10] & (1 - x[12]))
        )
        fhat = int(
            (x[2] & (1 - x[13]) & (1 - x[15]) & x[19])
            | ((1 - x[3]) & (1 - x[9]) & (1 - x[19]) & (1 - x[20]))
            | ((1 - x[6]) & (1 - x[10]) & (1 - x[12]))
            | ((1 - x[8]) & x[10] & (1 - x[12]))
        )
        if f != fhat:
            total += 1
            if x[10] == 0:
                if x[19] == 1:
                    case1_x19_1 += 1
                else:
                    case1_x19_0 += 1
            else:
                if x[8] == 0:
                    case2a += 1
                else:
                    case2b += 1

    print(f"  Case 1 (x10=0, x19=1): {case1_x19_1} (hand: 3 * 44 = 132)")
    print(f"  Case 1 (x10=0, x19=0): {case1_x19_0} (hand: 3 * 42 = 126)")
    print(f"  Case 2a (x10=1, x8=0): {case2a} (hand: 32)")
    print(f"  Case 2b (x10=1, x8=1): {case2b} (hand: 112)")
    print(f"  TOTAL disagreements  : {total} / 2^11 = {Fraction(total, 2048)} = {total/2048:.10f}")
    assert (case1_x19_1, case1_x19_0, case2a, case2b, total) == (132, 126, 32, 112, 402)


def check_ans56_bb_encoding(u_str: list[str], v_str: list[str]) -> None:
    """Verify Knuth's ans 56 SAT size claim: 'this gives 396 clauses of total
    length 2894, in 75 variables' using Bailleux-Boufkhad (20)-(21) for
    sum_{j=1}^{20} x_j <= 5 on top of the 256 covering clauses."""
    print("\n=================================================================")
    print("FORENSIC CHECK 3: Answer 56 (pf6a p.194) Bailleux-Boufkhad (20)-(21)")
    print("=================================================================")
    # Covering clauses: 256 clauses on 20 variables
    cover_clauses = 256
    cover_len = sum(
        sum(u_str[a][j] != v_str[b][j] for j in range(20))
        for a in range(16)
        for b in range(16)
    )
    # Bailleux-Boufkhad tree (pf6a eqs. (20)-(21)) for x_1 + ... + x_n <= r (n=20, r=5):
    # Complete binary tree with n leaves numbered n..2n-1, internal nodes 1..n-1.
    # For internal node k (1 <= k < n), let t_k = min(r, #leaves under k), except root k=1 has no output vars:
    # Node k has children 2k and 2k+1.
    # Actually at root k=1, eq. (21) directly forbids (b^{2}_j & b^{3}_{r+1-j}) for 0 <= j <= r (with j<=t_2, r+1-j<=t_3),
    # and for 2 <= k < n, eq. (20) introduces t_k variables b^k_1..b^k_{t_k} with clauses
    # (~b^{2k}_i | ~b^{2k+1}_j | b^k_{i+j}) for 0 <= i <= t_{2k}, 0 <= j <= t_{2k+1}, 1 <= i+j <= t_k,
    # plus for i+j == r+1: (~b^{2k}_i | ~b^{2k+1}_j)!
    # Wait: let's check both standard Knuth (20)-(21) counts!
    n, r = 20, 5
    # Leaf counts under node k in heap tree 1..2n-1
    leaves = [0] * (2 * n)
    for k in range(2 * n - 1, 0, -1):
        if k >= n:
            leaves[k] = 1
        else:
            leaves[k] = leaves[2 * k] + leaves[2 * k + 1]
    t = [min(r, leaves[k]) for k in range(2 * n)]
    aux_vars = sum(t[k] for k in range(2, n))  # internal nodes 2..n-1
    bb_clauses = 0
    bb_len = 0
    # Internal nodes 2..n-1: eq (20)
    for k in range(2, n):
        tl, tr = t[2 * k], t[2 * k + 1]
        for i in range(0, tl + 1):
            for j in range(0, tr + 1):
                s = i + j
                if 1 <= s <= t[k]:
                    # clause length: (i>0) + (j>0) + 1
                    clen = (1 if i > 0 else 0) + (1 if j > 0 else 0) + 1
                    bb_clauses += 1
                    bb_len += clen
                elif s == r + 1:
                    # (~b^{2k}_i | ~b^{2k+1}_j), both i,j >= 1 since tl,tr <= r
                    bb_clauses += 1
                    bb_len += 2
    # Root k=1: eq (21) forbids i + j = r + 1
    tl, tr = t[2], t[3]
    for i in range(0, tl + 1):
        j = r + 1 - i
        if 0 <= j <= tr:
            bb_clauses += 1
            bb_len += (1 if i > 0 else 0) + (1 if j > 0 else 0)

    print(f"  256 covering clauses: count={cover_clauses}, len={cover_len}")
    print(f"  Bailleux-Boufkhad (n=20, r=5): aux_vars={aux_vars}, clauses={bb_clauses}, len={bb_len}")
    print(f"  TOTAL: vars={20+aux_vars} (printed 75), clauses={cover_clauses+bb_clauses} (printed 396), "
          f"len={cover_len+bb_len} (printed 2894)")


def main() -> None:
    u_dec, v_dec = pi_e_via_decimal(40)
    # Cross-check against pi-e-blocks.tsv
    with open("research/verify/pf6a-boolean-learning-table-2/data/pi-e-blocks.tsv") as f:
        rows = [line.strip().split("\t") for line in f.readlines()[1:]]
    for i, r in enumerate(rows):
        assert r[1] == u_dec[i], f"u_{i+1} mismatch!"
        assert r[2] == v_dec[i], f"v_{i+1} mismatch!"
    print("[CROSSCHECK] All 40 blocks of pi/4 and e/4 match between integer Machin/Gauss and Decimal!")

    check_ans53(u_dec, v_dec)
    check_ans60()
    check_ans56_bb_encoding(u_dec, v_dec)


if __name__ == "__main__":
    main()
