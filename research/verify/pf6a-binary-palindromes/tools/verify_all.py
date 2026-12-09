#!/usr/bin/env python3
"""Independent pure-Python verifier for pf6a-binary-palindromes (Exercises 43, 44, 46).

Uses arbitrary-precision Python arithmetic and string reversal only; shares no
code with the C enumerators.
"""
import csv
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"


def is_bin_pal(v: int, bits: int) -> bool:
    s = format(v, f"0{bits}b")
    return len(s) == bits and s == s[::-1]


def verify_ex43() -> None:
    # 1. Verify parametric family for n = 8..64
    for n in range(8, 65):
        x = 3 * ((1 << (n - 2)) + 1)
        y = 7 * ((1 << (n - 3)) + 1)
        assert x & 1 and y & 1
        assert is_bin_pal(x, n), f"x not {n}-bit pal"
        assert is_bin_pal(y, n), f"y not {n}-bit pal"
        z = x * y
        assert z == (21 << (2 * n - 5)) + (63 << (n - 3)) + 21
        assert is_bin_pal(z, 2 * n), f"xy not {2*n}-bit pal for n={n}"

    # 2. Pure Python exhaustive cross-check for n = 2..18 against ex43-counts.tsv
    c_rows = {}
    with open(DATA / "ex43-counts.tsv") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            c_rows[int(row["n"])] = {k: int(v) for k, v in row.items()}

    for n in range(2, 19):
        half = (n + 1) // 2
        pals = []
        for h in range(1 << (half - 1)):
            lo = format((h << 1) | 1, f"0{half}b")
            s = lo[::-1] + (lo if n % 2 == 0 else lo[1:])
            pals.append(int(s, 2))
        unord_2n = ord_2n = self_2n = unord_2nm1 = ord_2nm1 = 0
        for i, x in enumerate(pals):
            for j in range(i, len(pals)):
                z = x * pals[j]
                s = bin(z)[2:]
                if s == s[::-1]:
                    if len(s) == 2 * n:
                        unord_2n += 1
                        if i == j:
                            ord_2n += 1
                            self_2n += 1
                        else:
                            ord_2n += 2
                    elif len(s) == 2 * n - 1:
                        unord_2nm1 += 1
                        ord_2nm1 += 1 if i == j else 2
                    else:
                        raise AssertionError(f"Unexpected bit length {len(s)} for n={n}")
        r = c_rows[n]
        assert r["odd_pals"] == len(pals)
        assert r["unordered_2n"] == unord_2n
        assert r["ordered_2n"] == ord_2n
        assert r["self_2n"] == self_2n
        assert r["unordered_2n_minus_1"] == unord_2nm1
        assert r["ordered_2n_minus_1"] == ord_2nm1

    # 3. Verify every single witness in ex43-n32-witnesses.tsv
    seen = set()
    with open(DATA / "ex43-n32-witnesses.tsv") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            assert int(row["n"]) == 32
            assert int(row["prod_bits"]) == 64
            x = int(row["x_dec"])
            y = int(row["y_dec"])
            assert x < y
            assert x == int(row["x_hex"], 16)
            assert y == int(row["y_hex"], 16)
            assert x & 1 and y & 1
            assert is_bin_pal(x, 32) and is_bin_pal(y, 32)
            z = x * y
            assert z == int(row["z_hex"], 16)
            assert is_bin_pal(z, 64)
            seen.add((x, y))

    assert len(seen) == 293, f"Expected 293 distinct n=32 witnesses, got {len(seen)}"
    assert c_rows[32]["unordered_2n"] == 293
    assert c_rows[32]["ordered_2n"] == 586
    assert c_rows[32]["unordered_2n_minus_1"] == 0

    # Check all three specific named pairs at n=32
    fam_32 = (3 * ((1 << 30) + 1), 7 * ((1 << 29) + 1))
    pf6a_2015 = (3227518467, 3758194695)
    err4f6_2018 = (0xC4466223, 0xE26E7647)
    assert fam_32 in seen, "Parametric family member missing at n=32"
    assert pf6a_2015 in seen, "pf6a 2015 example missing at n=32"
    assert err4f6_2018 in seen, "err4f6 2018 example missing at n=32"
    print("E43 OK: parametric family n=8..64, Python cross-check n=2..18, all 293 n=32 witnesses verified.")


def verify_ex44() -> None:
    N = sum(math.comb(32, k) for k in range(26, 33))
    pairs = N * (N + 1) // 2
    assert N == 1149017
    assert pairs == 660120607653

    x = (1 << 32) - (1 << 26) - (1 << 22) - (1 << 11) - (1 << 8) - (1 << 4) - 1
    y = (1 << 32) - (1 << 11) + (1 << 8) - (1 << 4) + 1
    z_claimed = (1 << 64) - (1 << 58) - (1 << 54) - (1 << 44) - (1 << 33) - (1 << 8) - 1
    z = x * y
    assert 0 <= x < (1 << 32) and 0 <= y < (1 << 32)
    assert z == z_claimed
    ones = x.bit_count() + y.bit_count() + z.bit_count()
    zeros = (32 - x.bit_count()) + (32 - y.bit_count()) + (64 - z.bit_count())
    assert ones == 112 and zeros == 16

    # Pure Python cross-check of ex44-small-n.tsv for n=4..10
    with open(DATA / "ex44-small-n.tsv") as f:
        lines = [ln for ln in f.read().splitlines() if ln and not ln.startswith("Running")]
    rows = {int(r["n"]): r for r in csv.DictReader(lines, delimiter="\t")}
    for n in range(4, 11):
        lim = 1 << n
        best_z = 999
        for a in range(lim):
            za = n - a.bit_count()
            for b in range(a, lim):
                zb = n - b.bit_count()
                if za + zb >= best_z:
                    continue
                zz = 2 * n - (a * b).bit_count()
                if za + zb + zz < best_z:
                    best_z = za + zb + zz
        assert int(rows[n]["min_zeros_brute"]) == best_z
        assert int(rows[n]["max_ones_brute"]) == 4 * n - best_z
    # Verify Case 1 and Case 2 exact combinatorial counts and certification output
    c1_expected = sum(math.comb(64, k) for k in range(5)) - sum(math.comb(33, k) for k in range(5))
    assert c1_expected == 632183
    c2_expected = 0
    for a in range(1, 6):
        for b in range(a, 11 - a):
            na, nb = math.comb(32, a), math.comb(32, b)
            c2_expected += na * (na + 1) // 2 if a == b else na * nb
    assert c2_expected == 91964756644
    cert_txt = (DATA / "ex44-certify32.txt").read_text()
    assert f"z_checked={c1_expected}" in cert_txt
    assert f"pairs_checked={c2_expected}" in cert_txt
    assert "OVERALL hits_le_15 = 0" in cert_txt

    # Verify the new Case 1 optimal 112-one witness (4, 10, 2 zeros)
    x2, y2 = 4290637759, 4290904001
    z2 = x2 * y2
    assert 0 <= x2 < (1 << 32) and 0 <= y2 < (1 << 32)
    assert (32 - x2.bit_count(), 32 - y2.bit_count(), 64 - z2.bit_count()) == (4, 10, 2)
    assert x2.bit_count() + y2.bit_count() + z2.bit_count() == 112

    print("E44 OK: scouting count, 32x32 witness (112 ones / 16 zeros), Case 1/2 certification counts, (4,10,2) witness, and small-n cross-check (n=4..10) verified.")


def verify_ex46() -> None:
    pals = []
    with open(DATA / "ex46-square-pals.tsv") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            idx = int(row["index"])
            bits = int(row["bits"])
            x = int(row["x"])
            x2 = int(row["x2"])
            x2_bin = row["x2_bin"]
            assert x * x == x2
            assert x2.bit_length() == bits
            assert bin(x2)[2:] == x2_bin
            assert x2_bin == x2_bin[::-1]
            pals.append((idx, bits, x, x2))

    # Strictly increasing
    for i in range(1, len(pals)):
        assert pals[i][2] > pals[i - 1][2]

    # Check Schoenfield / Knuth claims
    up_to_95 = [p for p in pals if p[1] <= 95]
    assert len(up_to_95) == 30  # +1 for x=0 gives 31 solutions up to 2^95
    lt_100 = [p for p in pals if p[1] <= 100]
    assert len(lt_100) == 32
    assert lt_100[-2][2] == 285000288617375 and lt_100[-2][1] == 97
    assert lt_100[-1][2] == 301429589329949 and lt_100[-1][1] == 97
    assert not any(98 <= p[1] <= 100 for p in pals)
    assert pals[-1][2] == 1178448744881657 and pals[-1][1] == 101

    # Pure Python brute-force cross-check for x < 2^16 (L <= 32)
    bf = [x for x in range(1, 1 << 16) if (s := bin(x * x)[2:]) == s[::-1]]
    got_le_32 = [p[2] for p in pals if p[1] <= 32]
    assert bf == got_le_32, f"Brute force mismatch for L<=32: {bf} vs {got_le_32}"

    # Cross-check against pinned OEIS A003166
    oeis = []
    with open(DATA / "oeis-pin.tsv") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            oeis.append((int(row["index"]), int(row["value"]), int(row["x2_bits"])))
    assert oeis[0] == (1, 0, 1)
    oeis_le_101 = [val for idx, val, bits in oeis if val > 0 and bits <= 101]
    assert [p[2] for p in pals] == oeis_le_101
    print(f"E46 OK: all {len(pals)} positive solutions (L<=101, +0 = 34) verified and match OEIS A003166 exactly.")


if __name__ == "__main__":
    verify_ex43()
    verify_ex44()
    verify_ex46()
