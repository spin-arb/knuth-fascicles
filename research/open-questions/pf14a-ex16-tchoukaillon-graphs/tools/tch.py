#!/usr/bin/env python3
"""Tchoukaillon graphs (pf14a, 7.5.1, exercises 15-16): checker, literal Algorithm H, search.

Conventions. Pairs 1..s; the designated perfect matching is g_k -- b_k. A matrix
row (x0,...,x_{L-1}) stands for the alternating path g_{x0} - b_{x0} = g_{x1} - b_{x1}
... - b_{x_{L-1}}: current matching edges b_{x_i} = g_{x_{i+1}}, g_{x0} free, b_{x_{L-1}} free.
Pairs absent from the matrix are matched g_k = b_k.  Written for this investigation from
the exercise text; nothing transcribed.
"""
import sys, itertools, random

def f_sequence(s):
    """f values by round: dag L=2,3,...; f <- floor(L f/(L+1))."""
    f = s // 2; L = 2; out = []
    while f > 0:
        out.append((L, f)); f = (L * f) // (L + 1); L += 1
    return out

def matching_of(s, rows):
    """girl -> boy dict from matrix rows (pairs outside rows matched perfectly)."""
    used = set(x for r in rows for x in r)
    gm = {k: k for k in range(1, s + 1) if k not in used}
    for r in rows:
        for a, b in zip(r, r[1:]):
            gm[b] = a          # boy b_a matched to girl g_b
    return gm

def adj_of(s, edges):
    adj = {g: set() for g in range(1, s + 1)}
    for g, b in edges:
        adj[g].add(b)
    return adj

def edges_of_sequence(s, mats):
    E = set((k, k) for k in range(1, s + 1))
    for rows in mats:
        for g, b in matching_of(s, rows).items():
            E.add((g, b))
    return E

# ---------- generic matching facts on graph (adj: girl -> boys) ----------
def bfs_layers(s, adj, gm, banned=frozenset()):
    """Shortest augmenting path length in boys (0 if none), Hopcroft-Karp layering."""
    bm = {b: g for g, b in gm.items()}
    free = [g for g in range(1, s + 1) if g not in gm and ('g', g) not in banned]
    dist = {g: 0 for g in free}; frontier = free; level = 0
    seenb = set()
    while frontier:
        level += 1; nxt = []; found = False
        for g in frontier:
            for b in adj[g]:
                if b in seenb or ('b', b) in banned: continue
                if gm.get(g) == b: continue
                seenb.add(b)
                if b not in bm: found = True
                else:
                    g2 = bm[b]
                    if g2 not in dist and ('g', g2) not in banned:
                        dist[g2] = level; nxt.append(g2)
        if found: return level
        frontier = nxt
    return 0

def all_aug_lengths(s, adj, gm, cap=10**6):
    """Set of lengths (in boys) of all simple augmenting paths (exhaustive DFS)."""
    bm = {b: g for g, b in gm.items()}
    lengths = set(); count = [0]
    def dfs(g, usedg, usedb, k):
        for b in adj[g]:
            if b in usedb or gm.get(g) == b: continue
            count[0] += 1
            if count[0] > cap: raise RuntimeError('cap')
            if b not in bm: lengths.add(k + 1)
            else:
                g2 = bm[b]
                if g2 in usedg: continue
                usedg.add(g2); usedb.add(b)
                dfs(g2, usedg, usedb, k + 1)
                usedg.discard(g2); usedb.discard(b)
    for g in range(1, s + 1):
        if g not in gm:
            dfs(g, {g}, set(), 0)
    return lengths

def is_maximal(s, adj, gm):
    bm = set(gm.values())
    return all(not (g not in gm and any(b not in bm for b in adj[g])) for g in range(1, s + 1))

def sym_diff_paths(s, gmA, gmB):
    """Components of A xor B as vertex lists; returns list of (girls, boys) sets."""
    ea = set(gmA.items()); eb = set(gmB.items())
    d = ea ^ eb
    nbr = {}
    for g, b in d:
        nbr.setdefault(('g', g), []).append(('b', b)); nbr.setdefault(('b', b), []).append(('g', g))
    seen = set(); comps = []
    for v in nbr:
        if v in seen: continue
        st = [v]; comp = []
        seen.add(v)
        while st:
            u = st.pop(); comp.append(u)
            for w in nbr[u]:
                if w not in seen: seen.add(w); st.append(w)
        comps.append(comp)
    return comps

def check_sequence(s, mats, edges=None, exhaustive=True):
    """Phase-level Tchoukaillon conditions for matrices mats[0..] (L = 2,3,...).
    Condition (a'): M xor M* is f paths with exactly L boys each (by construction of rows)
    and the shortest augmenting path has L boys.  Returns (ok, messages); ok means every
    phase-level condition holds; messages (if exhaustive) list rounds where the literal
    15(a) hypothesis, that every augmenting path has L boys, fails."""
    E = edges if edges is not None else edges_of_sequence(s, mats)
    adj = adj_of(s, E)
    seq = f_sequence(s)
    msgs = []
    if len(mats) != len(seq):
        return False, ['expected %d matrices, got %d' % (len(seq), len(mats))]
    gms = [matching_of(s, rows) for rows in mats] + [{k: k for k in range(1, s + 1)}]
    for gm in gms:
        for g, b in gm.items():
            if (g, b) not in E: return False, ['matching edge not in graph']
        if len(set(gm.values())) != len(gm): return False, ['not a matching']
    if not is_maximal(s, adj, gms[0]):
        return False, ['initial matching not maximal']
    for i, ((L, f), rows) in enumerate(zip(seq, mats)):
        gm = gms[i]
        if s - len(gm) != f or len(rows) != f or any(len(r) != L for r in rows):
            return False, ['round L=%d: shape/f mismatch' % L]
        sl = bfs_layers(s, adj, gm)
        if sl != L: return False, ['round L=%d: shortest augmenting path has %d boys' % (L, sl)]
        if exhaustive:
            ls = all_aug_lengths(s, adj, gm)
            if ls != {L}: msgs.append('round L=%d: augmenting path lengths %s (literal 15(a) hypothesis fails)' % (L, sorted(ls)))
        # augmenting set P = gm xor next
        nxt = gms[i + 1]
        comps = sym_diff_paths(s, gm, nxt)
        want = f - (len(mats[i + 1]) if i + 1 < len(mats) else 0)
        need = -(-f // (L + 1))
        if want != need: return False, ['round L=%d: f sequence mismatch' % L]
        if len(comps) != need:
            return False, ['round L=%d: %d components in M xor M\', want %d' % (L, len(comps), need)]
        banned = set()
        for c in comps:
            nb = sum(1 for v in c if v[0] == 'b'); ng = sum(1 for v in c if v[0] == 'g')
            if nb != L or ng != L: return False, ['round L=%d: component with %d boys %d girls' % (L, nb, ng)]
            banned |= set(c)
        # maximality: no shortest augmenting path avoiding the used vertices
        if bfs_layers(s, adj, gm, frozenset(banned)) == L:
            return False, ['round L=%d: chosen SAP set not maximal' % L]
    return True, msgs   # phase-level (a') conditions hold; msgs lists literal-(a) failures

KNUTH16 = [
    [(2*r+1, 2*r+2) for r in range(8)],
    [(1,2,4),(3,5,6),(7,8,10),(9,11,12),(13,14,16)],
    [(1,2,4,6),(3,5,8,10),(7,9,11,12)],
    [(1,2,4,6,10),(3,7,9,11,12)],
    [(1,2,4,6,10,12)],
]
KNUTH16_EXTRA = [(2,1),(4,3),(6,5),(8,7),(10,9),(12,11),(14,13),(16,15),
                 (4,2),(5,3),(10,8),(11,9),(16,14),(6,4),(8,5),(9,7),(10,6),(7,3),(12,10)]  # (girl, boy)

# ---------- literal Algorithm H (answer 6 edge nodes, answer 7 for H1) ----------
def algorithm_h(M, N, elist):
    """Run Algorithm H on edge input list [(g,b)...]; return list of (L, f_before, saps, matching)."""
    E = len(elist)
    GTIP = [0]*(E+1); BTIP = [0]*(E+1); GNEXT = [0]*(E+1); BNEXT = [0]*(E+1)
    GLINK = [0]*(M+1); BLINK = [0]*(N+1)
    for e, (g, b) in enumerate(elist, 1):
        GTIP[e] = g; BTIP[e] = b; GNEXT[e] = GLINK[g]; GLINK[g] = e
    GMATE = [0]*(M+1); BMATE = [0]*(N+1); QUEUE = [0]*(M+1); IQUEUE = [0]*(M+1)
    MARK = [0]*(N+1); MARKED = [0]*(N+1); BOY = [0]*(min(M, N)+2)
    f = 0
    for g in range(M, 0, -1):
        e = GLINK[g]
        while e > 0 and BMATE[BTIP[e]] > 0: e = GNEXT[e]
        if e > 0:
            b = BTIP[e]; GMATE[g] = b; BMATE[b] = g
        else:
            GMATE[g] = 0; QUEUE[f] = g; IQUEUE[g] = f; f += 1
    rounds = [('H1', f, None, GMATE[:])]
    while True:
        t = i = l = r = 0; q = f; L = 0
        # H3..H10
        while True:
            qq = q
            while i != qq:
                g = QUEUE[i]; i += 1; e = GLINK[g]
                while e:
                    b = BTIP[e]
                    if MARK[b] == 0:
                        if not (L > 0 and BMATE[b] != 0):
                            MARK[b] = l + 1; MARKED[t] = b; t += 1; BLINK[b] = e; BNEXT[e] = 0
                            if BMATE[b] != 0:
                                QUEUE[q] = BMATE[b]; q += 1
                            elif L == 0:
                                L = l + 1; r = 1; q = qq
                            else:
                                r += 1
                    elif MARK[b] > l:
                        BNEXT[e] = BLINK[b]; BLINK[b] = e
                    e = GNEXT[e]
            if q != qq:
                l += 1; continue
            break
        if L == 0:
            return rounds
        f0 = f; saps = 0
        # H11..H17
        while True:
            if r == 0:
                for k in range(t): MARK[MARKED[k]] = 0
                break
            b = MARKED[t - r]; r -= 1; l = L
            BOY[l] = b
            while True:  # H13
                e = BLINK[b]
                if e == 0:
                    # H15
                    l += 1
                    if l > L: break
                    b = BOY[l]; continue
                BLINK[b] = BNEXT[e]; g = GTIP[e]
                if MARK[GMATE[g]] < 0: continue
                b = GMATE[g]
                if b == 0:
                    # H16
                    saps += 1
                    f -= 1; k = IQUEUE[g]; i2 = QUEUE[f]; QUEUE[k] = i2; IQUEUE[i2] = k
                    b = BOY[1]
                    while True:  # H17
                        MARK[b] = -1; g2 = BMATE[b]; BMATE[b] = g; GMATE[g] = b
                        if g2 != 0:
                            g = g2; l += 1; b = BOY[l]
                        else: break
                    break
                l -= 1; BOY[l] = b
            # back to H11
        rounds.append((L, f0, saps, GMATE[:]))
