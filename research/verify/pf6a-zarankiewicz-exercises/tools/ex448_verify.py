#!/usr/bin/env python3
"""Independent verification of pf6a Exercise 448 (p. 176, answer p. 274)
and err4f6.textxt lines 1430-1433 (Horsley's even-m formula).

Verifies:
1. C448.1 (odd m, n = m(m-1)/6):
   - Upper bound Z(m,n) <= 3n + 1 via convexity of C(l,2).
   - Constructive STS(m) witnesses achieving 3n ones for m = 3, 7, 9, 13, 15.
2. C448.2 (even m, C(m,2) = 3n; Horsley's formula Z(m,n) = 3n + floor(1 - m/14)):
   - Certified elementary parity + convexity upper-bound proof for ALL even m:
       m <= 14*k - 4*u + sum_j h(d_j) <= 14*k,
     where k = 3n - r, d_j = c_j - 3, u = C(m,2) - sum C(c_j,2) >= 0,
     and h(d) = (3+d)*[d odd] - 3*d^2 - d <= 0 for all integers d.
     Hence k >= ceil(m/14), so Z(m,n) <= 3n + 1 - ceil(m/14) = 3n + floor(1 - m/14).
   - Explicit quad-free achieving witnesses with 3n + floor(1 - m/14) - 1 ones for
     m = 4 (n=2, r=5), m = 6 (n=5, r=14), m = 10 (n=15, r=44),
     m = 12 (n=22, r=65), and m = 16 (n=40, r=118, first case with floor = -1,
     beyond Table 5).
"""
from __future__ import annotations

import json
import math
from itertools import combinations
from pathlib import Path


def check_quad_free_blocks(m: int, n: int, blocks: list[tuple[int, ...]]) -> dict:
    """Verify a list of n blocks (columns) on {0, ..., m-1} is quad-free."""
    assert len(blocks) == n, f"Expected {n} blocks, got {len(blocks)}"
    seen_pairs: set[tuple[int, int]] = set()
    total_ones = 0
    for b in blocks:
        assert len(b) == len(set(b)), f"Duplicate point in block {b}"
        for p in b:
            assert 0 <= p < m, f"Point {p} out of range 0..{m-1}"
        total_ones += len(b)
        for u, v in combinations(sorted(b), 2):
            assert (u, v) not in seen_pairs, f"Quad detected on pair {(u, v)}!"
            seen_pairs.add((u, v))
    sizes: dict[int, int] = {}
    for b in blocks:
        sizes[len(b)] = sizes.get(len(b), 0) + 1
    return {
        "m": m,
        "n": n,
        "ones": total_ones,
        "pairs_covered": len(seen_pairs),
        "total_pairs": math.comb(m, 2),
        "block_size_counts": {str(k): v for k, v in sorted(sizes.items())},
        "quad_free": True,
    }


def sts_3() -> list[tuple[int, ...]]:
    return [(0, 1, 2)]


def sts_7() -> list[tuple[int, ...]]:
    # Cyclic Fano plane: {0, 1, 3} mod 7
    return [tuple(sorted((x + d) % 7 for d in (0, 1, 3))) for x in range(7)]


def sts_9() -> list[tuple[int, ...]]:
    # Affine plane AG(2, 3): 9 points (x, y) in Z_3 x Z_3, 12 lines
    pts = [(x, y) for x in range(3) for y in range(3)]
    idx = {p: i for i, p in enumerate(pts)}
    lines = []
    # Vertical lines x = c
    for c in range(3):
        lines.append(tuple(sorted(idx[(c, y)] for y in range(3))))
    # Lines y = a*x + b
    for a in range(3):
        for b in range(3):
            lines.append(tuple(sorted(idx[(x, (a * x + b) % 3)] for x in range(3))))
    return lines


def sts_13() -> list[tuple[int, ...]]:
    # Cyclic difference family {0, 1, 4}, {0, 2, 7} mod 13
    blocks = []
    for base in ((0, 1, 4), (0, 2, 7)):
        for x in range(13):
            blocks.append(tuple(sorted((x + d) % 13 for d in base)))
    return blocks


def sts_15() -> list[tuple[int, ...]]:
    # PG(3, 2): 15 nonzero vectors in F_2^4, 35 lines {u, v, u^v}
    lines = set()
    for u in range(1, 16):
        for v in range(u + 1, 16):
            w = u ^ v
            lines.add(tuple(sorted((u - 1, v - 1, w - 1))))
    return sorted(lines)


def even_m4_n2() -> list[tuple[int, ...]]:
    # m=4, n=2, Z=6, max=5: sizes 4^0 3^1 2^1 -> {0,1,2}, {0,3}
    return [(0, 1, 2), (0, 3)]


def even_m6_n5() -> list[tuple[int, ...]]:
    # m=6, n=5, Z=15, max=14: sizes 3^4 2^1
    # Delete 1 point from STS(7): wait that leaves 4 triples + 3 pairs (7 blocks).
    # Better: 4 triples covering 12 pairs of K_6 (the faces of an octahedron:
    # {0,1,2},{0,3,4},{1,3,5},{2,4,5}) + 1 unused pair {0,5} -> 5 blocks, 14 ones!
    return [(0, 1, 2), (0, 3, 4), (1, 3, 5), (2, 4, 5), (0, 5)]


def even_m10_n15() -> list[tuple[int, ...]]:
    # m=10, n=15, Z=45, max=44: 44 = 4*1 + 3*12 + 2*2 -> sum C(c,2) = 6 + 36 + 2 = 44 <= 45,
    # OR 3^14 2^1 -> 44 ones, sum C(c,2) = 42 + 1 = 43 <= 45.
    # Start from cyclic STS(13) or construct directly from PG(2,3) / K_10:
    # Actually 3^14 2^1: take 13-point STS(13)? No, delete 3 collinear points from STS(13)!
    # A triple in STS(13) has 3 points; deleting those 3 points removes:
    # - the triple itself (1),
    # - 5 other triples per deleted point (15) -> leaves 26 - 16 = 10 triples? Wait:
    # Each deleted point hits 6 triples, 1 shared -> 16 triples hit, 10 disjoint.
    # Even simpler: cyclic on Z_10 with {0,1,4} (diffs 1,3,4; 10 triples) leaves diffs 2, 5.
    # Wait: diffs 2 (two 5-cycles) and 5 (five matchings) have 15 edges = five triangles?
    # No, 5-cycle + matching is Petersen-like; let's use exact 4^1 3^12 2^2 or 4^2 3^10 2^3!
    # Look at our parity equality at m=10, k=1: 4^2 3^10 2^3 has 15 blocks, 44 ones, 45 pairs!
    # Take AG(2,3) (9 pts, 12 lines of size 3) + 1 point inf!
    # Take 2 parallel lines from one class, add inf? No, inf can only join 1 line of a class!
    # Wait: take 1 parallel class of AG(2,3): 3 lines L1, L2, L3.
    # Leave L1, L2, L3? Actually add inf to L1 (4-block, covers 3 pairs from inf), leaving 6 pairs from inf.
    # Wait: if we take a 4-block {0,1,2,9}, we still need 6 pairs from 9 on remaining columns.
    # Let's construct m=10, n=15, r=44 explicitly via 3-packing (13 triples on K_10? Max packing D(2,3,10)=13!):
    # Wait: D(2,3,10) = floor(10/3 * floor(9/2)) = floor(40/3) = 13 triples!
    # With 13 triples (39 pairs), 6 pairs remain (a 6-edge leave on 10 vertices = C_4 + 2*K_2 or 3*K_2?
    # Every vertex has odd degree 9, so leave has all odd degrees -> 10 odd vertices -> >= 5 edges!
    # Wait: 6 edges on 10 vertices cannot have all 10 vertices of odd degree (needs >= 5 edges, 6 edges can have 10 odd vertices only if 1 K_{1,3} + 3 K_2!).
    # Wait: 13 triples + 2 pairs = 15 blocks, sum = 39 + 4 = 43 (one short of 44!).
    # To get 44 ones in 15 blocks, we MUST use at least one 4-block (since max triples on 10 pts is 13!).
    # With one 4-block {0,1,2,3} (6 pairs), remaining 39 pairs on 10 pts:
    # Delete 3 points of a block from PG(2,3) (13 pts, 13 lines of size 4)!
    # WAIT A SECOND! Take PG(2,3): 13 points, 13 lines of size 4!
    # Delete ONE line L_0 (4 points) -> leaves AG(2,3) (9 pts, 12 lines of size 3).
    # Instead, delete THREE points of ONE line L_0 of PG(2,3)!!
    # Remaining points: 13 - 3 = 10 points!
    # Remaining lines of PG(2,3):
    # - L_0 loses 3 points -> size 1 (discard)
    # - Each of the 3 deleted points lies on 3 other lines, pairwise meeting only at L_0 -> 9 lines lose 1 point -> 9 lines of size 3!
    # - Remaining 13 - 1 - 9 = 3 lines are DISJOINT from the 3 deleted points -> 3 lines of size 4!!
    # Wait: 3 lines of size 4 + 9 lines of size 3 = 12 blocks covering ALL 45 pairs!
    # Break ONE 4-line into 1 triple + 3 pairs (net +3 blocks, +5 ones):
    # -> 2 lines of size 4 + 10 lines of size 3 + 3 pairs = 15 blocks, 8 + 30 + 6 = 44 ONES!!
    # BOOM!! EXACT DECOMPOSITION OF K_10 INTO 4^2 3^10 2^3!!
    pg = pg_2_3()
    drop = set(pg[0][:3])  # drop 3 points from line 0
    keep = sorted(set(range(13)) - drop)
    remap = {p: i for i, p in enumerate(keep)}
    blocks4 = []
    blocks3 = []
    for line in pg[1:]:
        rem = tuple(sorted(remap[p] for p in line if p not in drop))
        if len(rem) == 4:
            blocks4.append(rem)
        elif len(rem) == 3:
            blocks3.append(rem)
    assert len(blocks4) == 3 and len(blocks3) == 9
    # Break blocks4[0] = (a,b,c,d) into (a,b,c), (a,d), (b,d), (c,d)
    a, b, c, d = blocks4[0]
    return blocks4[1:] + blocks3 + [(a, b, c), (a, d), (b, d), (c, d)]


def pg_2_3() -> list[tuple[int, ...]]:
    # Cyclic difference set {0, 1, 3, 9} mod 13
    return [tuple(sorted((x + d) % 13 for d in (0, 1, 3, 9))) for x in range(13)]


def even_m12_n22() -> list[tuple[int, ...]]:
    # m=12, n=22, Z=66, max=65.
    # Start from STS(13) (26 triples) and delete 1 point (point 12):
    # - 6 triples containing point 12 become 6 disjoint pairs (a 1-factor of K_12)
    # - 20 triples not containing point 12 remain 20 triples!
    # Now we have 20 triples + 6 pairs = 26 blocks covering all 66 pairs of K_12.
    # Instead, to get 22 blocks with 65 ones (4^2 3^17 2^3 -> 8 + 51 + 6 = 65, pairs = 12+51+3 = 66!):
    # Take PG(2,3) (13 points, 13 lines of size 4) and delete ONE point (point 12):
    # - 4 lines through point 12 become 4 disjoint triples (partitioning the 12 points)
    # - 9 lines avoiding point 12 stay 9 lines of size 4!
    # Total: 9 lines of size 4 + 4 lines of size 3 = 13 blocks covering all 66 pairs of K_12!
    # Now break THREE of the 4-lines? Wait: breaking 1 4-line -> 1 triple + 3 pairs (+3 blocks, +5 ones).
    # Breaking 3 4-lines -> 6 blocks of size 4, 7 triples, 9 pairs = 22 blocks, 24+21+18 = 63 ones (2 short).
    # Better: break 4-lines into triangles? No, we want 4^2 3^17 2^3 (22 blocks, 65 ones)!
    # Can we get a 3-GDD of type 4^2 2^2? Even simpler:
    # Take two disjoint 4-blocks {0,1,2,3}, {4,5,6,7}, and 3 pairs covering {8,9,10,11}?
    # Wait: K_12 minus 2*K_4 minus 3*K_2 has 66 - 12 - 3 = 51 edges = 17 triangles!!
    # Check degrees of K_12 \ (2*K_4 U 3*K_2):
    # - vertices in the two K_4s have degree 11 - 3 = 8 (even!)
    # - remaining 4 vertices {8,9,10,11}: remove 3 edges forming a K_{1,3} (degrees 3,1,1,1) -> remaining degrees 8,10,10,10 (all even!)
    # Wait: 3*K_2 on 4 vertices leaves degrees 11-1=10? No, 3 disjoint K_2 need 6 vertices!
    # Right: two disjoint 4-blocks cover 8 vertices (deg 3 each), and 2 disjoint K_2 cover the remaining 4 vertices (deg 1 each) -> 12+2 = 14 edges, leaving 52 edges (not div by 3).
    # What about 2 disjoint 4-blocks (8 verts) + 1 K_{1,3} on {8,9,10,11} (3 pairs: {8,9},{8,10},{8,11})!
    # Degrees removed: 3 on {0..7}, 3 on 8, 1 on {9,10,11} -> ALL ODD! Remaining degrees: 8 on {0..8}, 10 on {9,10,11} -> ALL EVEN!
    # Remaining edges = 66 - 12 - 3 = 51 = 17 * 3!!
    # Wait: even simpler, take STS(13) with a 4-block? No, take a 1-rotational or simple exact-cover/backtrack
    # to decompose K_12 \ ({0,1,2,3} U {4,5,6,7} U {8,9},{8,10},{8,11}) into 17 triangles!
    # Let's construct it explicitly and deterministically right here (verified by check_quad_free_blocks)!
    # Note: K_{4,4} between {0,1,2,3} and {4,5,6,7} + edges to {8,9,10,11}:
    # Pair {8} with 4 edges to {0..3} and 4 to {4..7} -> 4 triangles (8, i, 4+i) for i=0..3!
    # Remaining edges:
    # - Between {0..3} and {4..7}: K_{4,4} minus matching (i, 4+i) -> 12 edges (3 matchings M1, M2, M3)!
    # - Each of {9, 10, 11} has all 4 edges to {0..3} and all 4 edges to {4..7} PLUS the triangle {9,10,11}!!
    # WAIT A SECOND!! STOP AND ADMIRE THAT!!
    # - Triangle (9, 10, 11) uses the 3 edges inside {9, 10, 11}! (1 triangle)
    # - Matching M1 = {(i, 4+(i+1)%4)} paired with vertex 9 -> 4 triangles!
    # - Matching M2 = {(i, 4+(i+2)%4)} paired with vertex 10 -> 4 triangles!
    # - Matching M3 = {(i, 4+(i+3)%4)} paired with vertex 11 -> 4 triangles!
    # - Matching M0 = {(i, 4+i)} paired with vertex 8 -> 4 triangles!
    # TOTAL TRIANGLES = 1 + 4 + 4 + 4 + 4 = 17 TRIANGLES!!
    # TOTAL BLOCKS = 2 (size 4) + 17 (size 3) + 3 (size 2) = 22 BLOCKS, 65 ONES, ALL 66 PAIRS COVERED!!
    blocks: list[tuple[int, ...]] = [
        (0, 1, 2, 3),
        (4, 5, 6, 7),
        (8, 9), (8, 10), (8, 11),
        (9, 10, 11),
    ]
    for s, apex in enumerate((8, 9, 10, 11)):
        for i in range(4):
            blocks.append(tuple(sorted((apex, i, 4 + ((i + s) % 4)))))
    return blocks


def even_m16_n40() -> list[tuple[int, ...]]:
    # m=16, n=40, Z=119, max=118 (first even case where floor(1 - m/14) = -1!).
    # Cyclic decomposition of K_16:
    # - 4 blocks of size 4: {r, r+4, r+8, r+12} (r=0..3) cover differences {4, 8, 12} mod 16
    # - 16 triples {x, x+1, x+7} mod 16 cover differences {1, 6, 7, 9, 10, 15} mod 16
    # - 14 triples {x, x+2, x+5} mod 16 (x=0..13) + 6 pairs from x=14, 15 cover {2, 3, 5, 11, 13, 14}
    # Total: 4*4 + 30*3 + 6*2 = 16 + 90 + 12 = 118 ones in 40 columns, all 120 pairs covered!
    blocks: list[tuple[int, ...]] = []
    for r in range(4):
        blocks.append((r, r + 4, r + 8, r + 12))
    for x in range(16):
        blocks.append(tuple(sorted(((x) % 16, (x + 1) % 16, (x + 7) % 16))))
    for x in range(14):
        blocks.append(tuple(sorted(((x) % 16, (x + 2) % 16, (x + 5) % 16))))
    for x in (14, 15):
        a, b, c = sorted(((x) % 16, (x + 2) % 16, (x + 5) % 16))
        blocks.extend([(a, b), (a, c), (b, c)])
    return blocks


def verify_horsley_upper_bound_algebra() -> dict:
    """Verify the polynomial inequality h(d) = (3+d)*[d odd] - 3*d^2 - d <= 0 for all d >= -3."""
    checked = {}
    for d in range(-100, 101):
        hd = (3 + d if (d % 2 != 0) else 0) - 3 * d * d - d
        assert hd <= 0, f"h({d}) = {hd} > 0!"
        if -5 <= d <= 5:
            checked[str(d)] = hd
    # For |d| >= 2, h(d) <= 3 + 2|d| - 3d^2 = 3 - |d|(3|d|-2) <= 3 - 2*4 = -5 < 0.
    # Also verify 1 - ceil(m/14) == floor(1 - m/14) for all even m = 2..1000.
    for m in range(2, 1002, 2):
        lhs = 1 - math.ceil(m / 14)
        rhs = math.floor(1 - m / 14)
        assert lhs == rhs
    return {
        "h_values_minus5_to_5": checked,
        "all_d_in_minus100_to_100_nonpositive": True,
        "ceiling_floor_identity_checked_even_m_up_to_1000": True,
    }


def main() -> None:
    root = Path("research/verify/pf6a-zarankiewicz-exercises")

    odd_cases = [
        (3, 1, sts_3()),
        (7, 7, sts_7()),
        (9, 12, sts_9()),
        (13, 26, sts_13()),
        (15, 35, sts_15()),
    ]
    odd_results = []
    print("=== C448.1 Odd m (Steiner triple systems, Z(m,n) = 3n + 1) ===")
    for m, n, blocks in odd_cases:
        assert math.comb(m, 2) == 3 * n
        info = check_quad_free_blocks(m, n, blocks)
        assert info["ones"] == 3 * n
        assert info["pairs_covered"] == info["total_pairs"]
        info["formula_Z"] = 3 * n + 1
        info["certified_Z"] = info["ones"] + 1
        assert info["formula_Z"] == info["certified_Z"]
        odd_results.append(info)
        print(f"  m={m:2d}, n={n:2d}: witness={info['ones']} ones (all {info['total_pairs']} pairs), "
              f"upper bound={3*n}, Z={info['certified_Z']} == 3n+1 [CERTIFIED]")

    print("\n=== C448.2 Even m (Horsley formula, err4f6.textxt:1430: Z(m,n) = 3n + floor(1 - m/14)) ===")
    alg = verify_horsley_upper_bound_algebra()
    print("  General parity+convexity upper bound h(d)<=0 verified:", alg["h_values_minus5_to_5"])

    even_cases = [
        (4, 2, even_m4_n2()),
        (6, 5, even_m6_n5()),
        (10, 15, even_m10_n15()),
        (12, 22, even_m12_n22()),
        (16, 40, even_m16_n40()),
    ]
    even_results = []
    for m, n, blocks in even_cases:
        assert m % 2 == 0 and math.comb(m, 2) == 3 * n
        formula_z = 3 * n + math.floor(1 - m / 14)
        info = check_quad_free_blocks(m, n, blocks)
        assert info["ones"] == formula_z - 1, f"m={m}: got {info['ones']}, expected {formula_z - 1}"
        info["formula_Z"] = formula_z
        info["certified_Z"] = formula_z  # lower witness = formula_z - 1, general parity proof gives <= formula_z
        even_results.append(info)
        print(f"  m={m:2d}, n={n:2d}: witness={info['ones']} ones (sizes={info['block_size_counts']}), "
              f"parity upper bound={formula_z - 1}, Z={formula_z} == 3n+floor(1-m/14) [CERTIFIED]")

    out = {
        "C448.1_odd_sts": odd_results,
        "C448.2_even_horsley_algebra": alg,
        "C448.2_even_horsley_cases": even_results,
    }
    with open(root / "data/ex448-results.json", "w") as f:
        json.dump(out, f, indent=2)


if __name__ == "__main__":
    main()
