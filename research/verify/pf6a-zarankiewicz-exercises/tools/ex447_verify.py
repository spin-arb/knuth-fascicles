#!/usr/bin/env python3
"""Independent verification of pf6a Exercise 447 (p. 176, answer p. 274).

Verifies:
1. C447.1: 6-cycle clause count equals m^{underline 3} * n^{underline 3} / 3!.
2. C447.2: Knuth's illustrated 19-edge graph on p. 274 is a subgraph of K_{8,8}
   with 19 edges and exact girth 8 (no 4-cycle or 6-cycle).
3. C447.3: Exhaustive solver-free certification (ex447_certify.c) that no
   20-edge subgraph of K_{8,8} has girth >= 8, cross-checked against brute
   force on smaller K_{m,n}.
"""
from __future__ import annotations

import json
import math
import subprocess
import tempfile
from collections import deque
from itertools import combinations, permutations
from pathlib import Path


def girth_and_bipartition(vertices: list[str], edges: list[tuple[str, str]]) -> dict:
    adj: dict[str, set[str]] = {v: set() for v in vertices}
    for u, v in edges:
        assert u != v and v not in adj[u], f"Invalid/duplicate edge {(u, v)}"
        adj[u].add(v)
        adj[v].add(u)

    # 2-coloring check
    color: dict[str, int] = {}
    for s in vertices:
        if s in color:
            continue
        color[s] = 0
        q = deque([s])
        while q:
            u = q.popleft()
            for w in adj[u]:
                if w not in color:
                    color[w] = 1 - color[u]
                    q.append(w)
                elif color[w] == color[u]:
                    raise AssertionError("Graph is not bipartite!")

    part0 = sorted(v for v, c in color.items() if c == 0)
    part1 = sorted(v for v, c in color.items() if c == 1)

    # Exact girth via BFS from every vertex
    best_girth = math.inf
    for s in vertices:
        dist = {s: 0}
        parent = {s: None}
        q = deque([s])
        while q:
            u = q.popleft()
            for w in adj[u]:
                if w not in dist:
                    dist[w] = dist[u] + 1
                    parent[w] = u
                    q.append(w)
                elif parent[u] != w:
                    best_girth = min(best_girth, dist[u] + dist[w] + 1)

    # Convert to 8x8 incidence matrix (rows = part0, cols = part1)
    idx1 = {v: j for j, v in enumerate(part1)}
    mat = []
    for u in part0:
        row = ["1" if v in adj[u] else "0" for v in part1]
        mat.append("".join(row))
    del idx1

    return {
        "n_vertices": len(vertices),
        "n_edges": len(edges),
        "part_sizes": [len(part0), len(part1)],
        "part0": part0,
        "part1": part1,
        "exact_girth": int(best_girth),
        "degree_sequence": sorted((len(adj[v]) for v in vertices), reverse=True),
        "biadjacency_matrix": mat,
    }


def check_6cycle_count() -> dict:
    checks = []
    for m in range(3, 8):
        for n in range(3, 8):
            # Count distinct unordered 6-cycles in K_{m,n}
            cycles = set()
            for rows in combinations(range(m), 3):
                i, ip, ipp = rows
                for j, jp, jpp in permutations(range(n), 3):
                    # Cycle edges: (i,j)-(ip,j)-(ip,jp)-(ipp,jp)-(ipp,jpp)-(i,jpp)-(i,j)
                    e = frozenset({
                        (i, j), (ip, j), (ip, jp), (ipp, jp), (ipp, jpp), (i, jpp)
                    })
                    cycles.add(e)
            formula = math.perm(m, 3) * math.perm(n, 3) // math.factorial(3)
            # Also check Knuth's indexing: 1 <= i < i' < i'' <= m and distinct (j, j', j'')
            knuth_count = math.comb(m, 3) * math.perm(n, 3)
            assert len(cycles) == formula == knuth_count
            checks.append({"m": m, "n": n, "cycles": len(cycles), "formula": formula})
    return {"all_match": True, "checked_pairs": len(checks), "sample_8x8": math.perm(8, 3) ** 2 // 6}


def matrix_girth(rows: list[str]) -> int:
    m, n = len(rows), len(rows[0])
    verts = [f"r{i}" for i in range(m)] + [f"c{j}" for j in range(n)]
    edges = [(f"r{i}", f"c{j}") for i in range(m) for j in range(n) if rows[i][j] == "1"]
    return girth_and_bipartition(verts, edges)["exact_girth"]


def brute_force_max_girth8(m: int, n: int) -> int:
    """Brute-force max edges in girth >= 8 subgraph of K_{m,n} for small m, n."""
    from itertools import product

    best = 0
    for bits in product((0, 1), repeat=m * n):
        e = sum(bits)
        if e <= best:
            continue
        rows = ["".join(str(bits[i * n + j]) for j in range(n)) for i in range(m)]
        # Quick check girth >= 8 via no C4, no C6
        # Build column co-occurrence
        ok = True
        adj = [0] * n
        for r in range(m):
            mask = sum((1 << j) for j in range(n) if bits[r * n + j])
            # Check no pair in mask is adjacent or at dist 2 in adj
            for c1 in range(n):
                if not (mask & (1 << c1)):
                    continue
                for c2 in range(c1 + 1, n):
                    if not (mask & (1 << c2)):
                        continue
                    if (adj[c1] & (1 << c2)) or (adj[c1] & adj[c2]):
                        ok = False
                        break
                if not ok:
                    break
            if not ok:
                break
            for c1 in range(n):
                if mask & (1 << c1):
                    adj[c1] |= mask ^ (1 << c1)
        if ok:
            best = e
    return best


def main() -> None:
    root = Path("research/verify/pf6a-zarankiewicz-exercises")

    # 1. Clause count formula
    c447_1 = check_6cycle_count()
    print("C447.1 clause count formula:", c447_1)

    # 2. Knuth's illustrated 19-edge graph on pf6a p. 274 (PDF p. 282)
    # 3 inner vertical paths of 4 vertices: a0-a1-a2-a3, b0-b1-b2-b3, c0-c1-c2-c3
    # Top horizontals: a0-b0, b0-c0; bottom horizontals: a3-b3, b3-c3
    # Left outer path: c0-L1-L2-a3; Right outer path: a0-R1-R2-c3
    verts = [
        "a0", "a1", "a2", "a3",
        "b0", "b1", "b2", "b3",
        "c0", "c1", "c2", "c3",
        "L1", "L2", "R1", "R2",
    ]
    edges = [
        ("a0", "a1"), ("a1", "a2"), ("a2", "a3"),
        ("b0", "b1"), ("b1", "b2"), ("b2", "b3"),
        ("c0", "c1"), ("c1", "c2"), ("c2", "c3"),
        ("a0", "b0"), ("b0", "c0"),
        ("a3", "b3"), ("b3", "c3"),
        ("c0", "L1"), ("L1", "L2"), ("L2", "a3"),
        ("a0", "R1"), ("R1", "R2"), ("R2", "c3"),
    ]
    c447_2 = girth_and_bipartition(verts, edges)
    assert c447_2["n_vertices"] == 16
    assert c447_2["n_edges"] == 19
    assert c447_2["part_sizes"] == [8, 8]
    assert c447_2["exact_girth"] == 8
    print("C447.2 printed 19-edge graph PASSED: parts=", c447_2["part_sizes"],
          "edges=", c447_2["n_edges"], "exact_girth=", c447_2["exact_girth"])

    # 3. Compile and run C exhaustive certifier + brute-force cross-check
    with tempfile.TemporaryDirectory() as td:
        exe = Path(td) / "ex447_certify"
        subprocess.run(
            ["gcc", "-O3", "-Wall", "-Wextra", str(root / "tools/ex447_certify.c"), "-o", str(exe)],
            check=True,
        )

        # Cross-check against pure brute force on K_{3,3}, K_{3,4}, K_{4,4}, K_{4,5}
        bf_checks = []
        for m, n in [(3, 3), (3, 4), (4, 4), (4, 5)]:
            bf_max = brute_force_max_girth8(m, n)
            r_sat = subprocess.check_output([str(exe), str(m), str(n), str(bf_max)], text=True)
            r_unsat = subprocess.check_output([str(exe), str(m), str(n), str(bf_max + 1)], text=True)
            assert "solutions=0" not in r_sat and "solutions=0" in r_unsat
            bf_checks.append({"m": m, "n": n, "max_edges": bf_max, "match": True})
        print("C447.3 brute-force cross-checks PASSED:", bf_checks)

        # Certify K_{8,8} at E=20 (UNSAT) and E=19 (SAT)
        out20 = subprocess.check_output([str(exe), "8", "8", "20"], text=True).strip()
        out19 = subprocess.check_output([str(exe), "8", "8", "19"], text=True).strip()
        print("K_{8,8} E=20:", out20)
        print("K_{8,8} E=19:", out19)
        assert "solutions=0" in out20
        witness_line = [l for l in out19.splitlines() if l.startswith("WITNESS:")][0]
        w_rows = witness_line.split()[1:]
        assert sum(r.count("1") for r in w_rows) == 19
        assert matrix_girth(w_rows) >= 8

    res = {
        "C447.1_clause_count": c447_1,
        "C447.2_printed_graph": c447_2,
        "C447.3_exhaustive": {
            "brute_force_crosschecks": bf_checks,
            "K8_8_E20": out20,
            "K8_8_E19": out19,
            "witness_19_exact_girth": matrix_girth(w_rows),
        },
    }
    with open(root / "data/ex447-results.json", "w") as f:
        json.dump(res, f, indent=2)


if __name__ == "__main__":
    main()
