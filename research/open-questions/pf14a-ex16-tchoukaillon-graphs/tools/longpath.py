#!/usr/bin/env python3
"""Print one augmenting path longer than the shortest, per round, for a matrix sequence."""
import sys, tch
def long_path(s, adj, gm, L):
    bm = {b: g for g, b in gm.items()}
    def dfs(g, path, ug, ub, ubl):
        for b in sorted(adj[g]):
            if b in ub or gm.get(g) == b: continue
            if b not in bm:
                if len(path) > L:
                    return 'g%d' % path[0] + ''.join(' -b%d=g%d' % (x, y) for x, y in zip(ubl, path[1:])) + ' -b%d' % b
            else:
                g2 = bm[b]
                if g2 in ug: continue
                ug.add(g2); ub.add(b); ubl.append(b); path.append(g2)
                r = dfs(g2, path, ug, ub, ubl)
                if r: return r
                ug.discard(g2); ub.discard(b); ubl.pop(); path.pop()
    for g0 in range(1, s + 1):
        if g0 not in gm:
            r = dfs(g0, [g0], {g0}, set(), [])
            if r: return r
if __name__ == '__main__':
    s = 16; mats = tch.KNUTH16
    adj = tch.adj_of(s, tch.edges_of_sequence(s, mats))
    for (L, f), rows in zip(tch.f_sequence(s), mats):
        print('L=%d' % L, long_path(s, adj, tch.matching_of(s, rows), L))
