#!/usr/bin/env python3
"""Self-test of tch.algorithm_h against a plain augmenting-path maximum matching on
random bipartite graphs: final size equal, GMATE a valid matching of graph edges,
L strictly increasing over rounds, and Theorem H's bound at every round end."""
import random, sys, tch
def kuhn(M, N, adj):
    bm = {}
    def tr(g, seen):
        for b in adj[g]:
            if b in seen: continue
            seen.add(b)
            if b not in bm or tr(bm[b], seen):
                bm[b] = g; return True
        return False
    return sum(tr(g, set()) for g in range(1, M + 1))
rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
n = 0
for trial in range(20000):
    M = rng.randint(1, 14); N = rng.randint(1, 14); p = rng.random() * 0.5
    el = [(g, b) for g in range(1, M + 1) for b in range(1, N + 1) if rng.random() < p]
    rng.shuffle(el)
    adj = {g: [b for (gg, b) in el if gg == g] for g in range(1, M + 1)}
    rounds = tch.algorithm_h(M, N, el)
    gm = rounds[-1][3]
    size = sum(1 for g in range(1, M + 1) if gm[g])
    assert size == kuhn(M, N, adj), (M, N, el)
    assert all(gm[g] == 0 or (g, gm[g]) in set(el) for g in range(1, M + 1))
    assert len(set(b for b in gm[1:] if b)) == size
    Ls = [r[0] for r in rounds[1:]]
    assert Ls == sorted(set(Ls)), Ls
    for r in rounds[1:]:
        L = r[0]; sz = sum(1 for g in range(1, M + 1) if r[3][g])
        assert sz * (L + 1) >= L * size, (r, size)
    n += 1
print('selftest ok', n, 'random graphs')
