#!/usr/bin/env python3
"""
Solver-free construction and verification of McGregor graphs G_n (n >= 3)
from TAOCP Section 7.2.2.2, pf6a pp. 134, 186-188 (answers 15-20).
"""
from __future__ import annotations
import json
import sys
from collections import deque
from typing import Dict, Iterable, List, Sequence, Set, Tuple

Vertex = Tuple[int, int]


def mcgregor_vertices(n: int) -> List[Vertex]:
    if n < 3:
        raise ValueError("McGregor graph G_n is defined for n >= 3")
    return [(j, k) for j in range(n + 1) for k in range(n)]


def mcgregor_graph(n: int) -> Tuple[List[Vertex], Dict[Vertex, Set[Vertex]], Set[Tuple[Vertex, Vertex]]]:
    """Build G_n directly from pf6a Answer 15 (p. 186)."""
    verts = mcgregor_vertices(n)
    vset = set(verts)
    adj: Dict[Vertex, Set[Vertex]] = {v: set() for v in verts}
    edges: Set[Tuple[Vertex, Vertex]] = set()

    def add_edge(u: Vertex, v: Vertex) -> None:
        if u not in vset or v not in vset:
            raise ValueError(f"Out-of-range edge endpoint for n={n}: {u} -- {v}")
        if u == v:
            return
        a, b = (u, v) if u < v else (v, u)
        edges.add((a, b))
        adj[u].add(v)
        adj[v].add(u)

    x = n // 2
    for j, k in verts:
        if (j, k) == (1, 0):
            for i in range(x, n):
                add_edge((1, 0), (n, i))
        else:
            if j < n and k < n - 1:
                add_edge((j, k), (j + 1, k + 1))
            if j < n and j != k:
                add_edge((j, k), (j + 1, k))
            if k < n - 1 and j != k + 1:
                add_edge((j, k), (j, k + 1))
            if j == 0:
                add_edge((j, k), (n, n - 1))
            if k < n - 1 and j == k:
                add_edge((j, k), (n - j, 0))
            if j > 0 and j == k:
                add_edge((j, k), (n + 1 - j, 0))
            if k == n - 1 and 0 < j < k:
                add_edge((j, k), (n - j, n - j - 1))
            if k == n - 1 and 0 < j < n:
                add_edge((j, k), (n + 1 - j, n - j))

    add_edge((0, 0), (1, 0))
    for i in range(1, x + 1):
        add_edge((0, 0), (n, i))

    return verts, adj, edges


def is_connected(verts: Sequence[Vertex], adj: Dict[Vertex, Set[Vertex]]) -> bool:
    seen = {verts[0]}
    q = deque([verts[0]])
    while q:
        u = q.popleft()
        for w in adj[u]:
            if w not in seen:
                seen.add(w)
                q.append(w)
    return len(seen) == len(verts)


def find_4_cliques(verts: Sequence[Vertex], adj: Dict[Vertex, Set[Vertex]]) -> List[Tuple[Vertex, ...]]:
    """Exact brute-force enumeration of all 4-cliques in G_n."""
    cliques: List[Tuple[Vertex, ...]] = []
    vlist = sorted(verts)
    for i, a in enumerate(vlist):
        na = [w for w in adj[a] if w > a]
        for j, b in enumerate(na):
            nab = [w for w in na if w > b and w in adj[b]]
            for c in nab:
                for d in nab:
                    if d > c and d in adj[c]:
                        cliques.append(tuple(sorted((a, b, c, d))))
    return sorted(set(cliques))


def is_induced_cycle(nodes: Set[Vertex], adj: Dict[Vertex, Set[Vertex]]) -> Tuple[bool, int]:
    """Return (True, len) iff the induced subgraph on `nodes` is a single simple cycle."""
    m = len(nodes)
    if m < 3:
        return False, m
    for u in nodes:
        deg = sum(1 for w in adj[u] if w in nodes)
        if deg != 2:
            return False, m
    start = next(iter(nodes))
    seen = {start}
    q = deque([start])
    while q:
        u = q.popleft()
        for w in adj[u]:
            if w in nodes and w not in seen:
                seen.add(w)
                q.append(w)
    return len(seen) == m, m


def check_ex16_neighborhoods(n: int) -> Tuple[List[Tuple[Vertex, ...]], List[Tuple[Vertex, bool, int]]]:
    verts, adj, _ = mcgregor_graph(n)
    cliques = find_4_cliques(verts, adj)
    # Check every vertex except (0,0) and (1,0) and the 4-clique?
    # Note: Answer 16 says "All other vertices, except (0,0) and (1,0), are surrounded by
    # neighbors that form an induced cycle of length 4 or more (usually 6)."
    # Here "All other vertices" means vertices outside the 4-clique {(0,n-2),(0,n-1),(1,n-1),(n,n-1)}.
    c4 = {(0, n - 2), (0, n - 1), (1, n - 1), (n, n - 1)}
    bad = []
    for v in verts:
        if v in c4 or v in {(0, 0), (1, 0)}:
            continue
        ok, deg = is_induced_cycle(adj[v], adj)
        if not ok or deg < 4:
            bad.append((v, ok, deg))
    return cliques, bad


def answer18_coloring(n: int) -> Dict[Vertex, int]:
    """Explicit 4-coloring construction from pf6a Answer 18 (p. 187), for n >= 4."""
    if n < 4:
        raise ValueError("Answer 18 construction assumes n >= 4")
    verts = mcgregor_vertices(n)
    col: Dict[Vertex, int] = {}
    for j, k in verts:
        if j <= k:
            col[(j, k)] = 1 + (j + k) % 3
        elif 2 * k < j:
            col[(j, k)] = 1 + (j + k + 1 - n) % 3
        else:
            col[(j, k)] = 1 + (j + k + 2 - n) % 3

    col[(1, 0)] = 2 if (n % 6 in (0, 5)) else 3
    col[(n, n - 1)] = 4

    c00 = col[(0, 0)]
    c10 = col[(1, 0)]
    for k in range(0, n - 1):
        if 2 * k <= n:
            if col[(n, k)] == c00:
                col[(n, k)] = 4
        else:
            if col[(n, k)] == c10:
                col[(n, k)] = 4

    r = n % 6
    for j in range(1, (n + 1) // 2):  # 1 <= j < n/2
        if r == 0:
            col[(2 * j, j - 1)] = 4
            col[(2 * j + 1, j)] = 1
        elif r == 1:
            col[(2 * j, j)] = 4
            col[(2 * j + 1, j)] = 2
        elif r == 2:
            col[(2 * j, j)] = 4
            col[(2 * j + 1, j)] = 1
        else:
            col[(2 * j + 1, j)] = 4

    if r == 2:
        col[(n, n - 2)] = 1
        col[(n - 1, n - 3)] = 4

    return col


def answer18_expected_counts(n: int) -> Tuple[int, int, int, int]:
    """Printed color distribution formula from pf6a Answer 18 (p. 187)."""
    base = (n * n) // 3
    k = n // 6
    offsets = [
        (0, 1, k, -1),
        (1, k, 1, 0),
        (-1, k + 1, 1, 2),
        (0, k, 1, 2),
        (1, k + 1, 1, 2),
        (0, 2, k + 1, 3),
    ]
    o = offsets[n % 6]
    return (base + o[0], base + o[1], base + o[2], 5 * k + o[3])


def verify_proper_4_coloring(n: int, col: Dict[Vertex, int]) -> Tuple[bool, str, Tuple[int, int, int, int]]:
    verts, _, edges = mcgregor_graph(n)
    if set(col.keys()) != set(verts):
        return False, "vertex set mismatch", (0, 0, 0, 0)
    counts = [0, 0, 0, 0]
    for v in verts:
        c = col[v]
        if c not in (1, 2, 3, 4):
            return False, f"invalid color {c} at {v}", (0, 0, 0, 0)
        counts[c - 1] += 1
    for u, v in edges:
        if col[u] == col[v]:
            return False, f"monochromatic edge {u}-{v} color {col[u]}", tuple(counts)
    return True, "ok", tuple(counts)


def verify_independent_set(n: int, ind: Set[Vertex]) -> Tuple[bool, str, int]:
    verts, _, edges = mcgregor_graph(n)
    vset = set(verts)
    if not ind.issubset(vset):
        return False, "unknown vertex in independent set", 0
    for u, v in edges:
        if u in ind and v in ind:
            return False, f"edge {u}-{v} inside set", len(ind)
    return True, "ok", len(ind)


def verify_double_coloring(n: int, masks: Dict[Vertex, int]) -> Tuple[bool, str, int, int]:
    """
    Verify a subset 4-coloring: masks[v] is a bitmask in 1..15 (bits 0..3 for colors 1..4).
    Adjacent vertices must have disjoint masks (masks[u] & masks[v] == 0).
    Returns (ok, msg, count_ge2, max_colors_on_vertex).
    """
    verts, _, edges = mcgregor_graph(n)
    if set(masks.keys()) != set(verts):
        return False, "vertex set mismatch", 0, 0
    ge2 = 0
    maxc = 0
    for v in verts:
        m = masks[v]
        if not (1 <= m <= 15):
            return False, f"invalid color mask {m} at {v}", 0, 0
        pc = m.bit_count()
        if pc >= 2:
            ge2 += 1
        if pc > maxc:
            maxc = pc
    for u, v in edges:
        if masks[u] & masks[v]:
            return False, f"shared color on edge {u}-{v}: {masks[u]} & {masks[v]}", ge2, maxc
    return True, "ok", ge2, maxc


def answer20_ordering(n: int) -> List[Vertex]:
    """Vertex ordering from pf6a Answer 20 (p. 188)."""
    order: List[Vertex] = []
    # (n, n-1)
    order.append((n, n - 1))
    # (0, n-1), (0, n-2), ..., (0, 0)
    # (1, n-1), (1, n-2), ..., (1, 1)
    # ...
    # (n-2, n-1), (n-2, n-2)
    for j in range(0, n - 1):
        for k in range(n - 1, j - 1, -1):
            order.append((j, k))
    # (n-1, n-2), (n-2, n-3), ..., (2, 1)
    for d in range(n - 1, 1, -1):
        order.append((d, d - 1))
    # (n-1, n-1)
    order.append((n - 1, n - 1))
    # (2, 0), (3, 1), ..., (n, n-2)  [diff j - k = 2]
    for k in range(0, n - 1):
        order.append((k + 2, k))
    # (3, 0), (4, 1), ..., (n, n-3)  [diff j - k = 3]
    for k in range(0, n - 2):
        order.append((k + 3, k))
    # (1, 0)
    order.append((1, 0))
    # (4, 0), ..., (n, n-4); ...; (n-1, 0), (n, 1); (n, 0)  [diff j - k = 4..n]
    for diff in range(4, n + 1):
        for k in range(0, n + 1 - diff):
            order.append((k + diff, k))
    verts = set(mcgregor_vertices(n))
    if len(order) != len(verts) or set(order) != verts:
        raise ValueError(f"Ordering mismatch for n={n}: len={len(order)} vs {len(verts)}")
    return order


def check_frontier_width(n: int) -> Tuple[int, int]:
    """Return (max_frontier_size, expected_bound = 2n-1) for Answer 20 ordering."""
    order = answer20_ordering(n)
    _, adj, _ = mcgregor_graph(n)
    seen: Set[Vertex] = set()
    max_f = 0
    for v in order:
        seen.add(v)
        frontier = [u for u in seen if any(w not in seen for w in adj[u])]
        if len(frontier) > max_f:
            max_f = len(frontier)
    return max_f, 2 * n - 1


def main() -> None:
    print("=== E15 & E16 (n = 3..30) ===")
    e15_ok = True
    e16_cliques_ok = True
    e16_nbr_notes = []
    for n in range(3, 31):
        verts, adj, edges = mcgregor_graph(n)
        N = n * (n + 1)
        conn = is_connected(verts, adj)
        if len(verts) != N or len(edges) != 3 * N - 6 or not conn:
            e15_ok = False
            print(f"E15 FAIL n={n}: N={len(verts)} E={len(edges)} expected={3*N-6} conn={conn}")
        cliques, bad_nbrs = check_ex16_neighborhoods(n)
        expected_c4 = tuple(sorted([(0, n - 2), (0, n - 1), (1, n - 1), (n, n - 1)]))
        if cliques != [expected_c4]:
            e16_cliques_ok = False
            print(f"E16 CLIQUE FAIL n={n}: got {cliques}")
        if bad_nbrs:
            e16_nbr_notes.append((n, bad_nbrs))
    print(f"E15 all 3..30 simple connected N=n(n+1), E=3N-6: {e15_ok}")
    print(f"E16 unique 4-clique for all 3..30 (err4f6.textxt:110): {e16_cliques_ok}")
    print(f"E16 induced-cycle neighborhood exceptions (outside C4, (0,0), (1,0)): {e16_nbr_notes}")

    print("\n=== E18 explicit coloring (n = 4..60) ===")
    e18_ok = True
    e18_dist_ok = True
    printed_f = {3: 2, 4: 2, 5: 3, 6: 4, 7: 5, 8: 7, 9: 7, 10: 7, 11: 8, 12: 9, 13: 10, 14: 12, 15: 12, 16: 12}
    printed_g = {3: 4, 4: 6, 5: 10, 6: 13, 7: 17, 8: 23, 9: 28, 10: 35, 11: 42, 12: 50, 13: 58, 14: 68, 15: 77, 16: 88}
    e18_matches_fg = True
    for n in range(4, 61):
        col = answer18_coloring(n)
        ok, msg, counts = verify_proper_4_coloring(n, col)
        exp = answer18_expected_counts(n)
        if not ok:
            e18_ok = False
            print(f"E18 INVALID n={n}: {msg}")
        if counts != exp:
            e18_dist_ok = False
            print(f"E18 DIST MISMATCH n={n}: got {counts}, expected {exp}")
        if n <= 16:
            if min(counts) != printed_f[n] or max(counts) != printed_g[n]:
                e18_matches_fg = False
                print(f"E18 F/G MISMATCH n={n}: min={min(counts)} vs {printed_f[n]}, max={max(counts)} vs {printed_g[n]}")
    print(f"E18 valid proper 4-coloring for all 4..60: {e18_ok}")
    print(f"E18 exact printed color distribution for all 4..60: {e18_dist_ok}")
    print(f"E18 achieves printed f(n) and g(n) for all 4..16: {e18_matches_fg}")

    print("\n=== E20 frontier width check (n = 3..12) ===")
    for n in range(3, 13):
        mf, bound = check_frontier_width(n)
        print(f"n={n:2d}: max |F_t| = {mf:2d}, 2n-1 = {bound:2d}, ok={mf <= bound}")


if __name__ == "__main__":
    main()
