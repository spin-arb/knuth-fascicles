#!/usr/bin/env python3
"""Depth-first search for Tchoukaillon graphs in Knuth's matrix model (answer 15(d)).

usage: search.py S [time_limit_seconds] [seed]
From an f x L matrix choose floor(L f/(L+1)) disjoint new rows of L+1 entries: start in
column 0, take L-1 rightward steps (column c -> c+1, any row) and exactly one step to a
different entry of the same column; entries left over become perfectly matched pairs.
After each round every earlier round is re-checked on the union graph (all conditions are
destroyed, never restored, by adding edges), so a branch is cut as soon as it fails.
A found sequence is re-verified from scratch by tch.check_sequence.
"""
import sys, time, random, tch

def cols_of(rows, L):
    pos = {}
    for r, row in enumerate(rows):
        for c, x in enumerate(row): pos[x] = (r, c)
    return pos

def gen_rows(rows, L, used, start, rng=None):
    """Yield new rows (tuples of L+1 entries) avoiding `used`, starting with entry `start`."""
    col = [[row[c] for row in rows] for c in range(L)]
    def rec(path, c, same_used):
        if len(path) == L + 1:
            if c == L - 1 and same_used: yield tuple(path)
            return
        last = path[-1]
        cands = []
        if c + 1 < L:   # rightward
            for x in col[c + 1]:
                if x not in used and x not in path: cands.append((x, c + 1, same_used))
        if not same_used:
            for x in col[c]:
                if x != last and x not in used and x not in path: cands.append((x, c, True))
        # prefer staying in the same row (Q-array-like), then small labels
        if rng is None:
            cands.sort(key=lambda t: (t[0] != nxt_same(last, t[1]), t[0]))
        else:   # randomised, still biased towards same-row continuation
            cands.sort(key=lambda t: (t[0] != nxt_same(last, t[1])) + 1.5 * rng.random())
        for x, c2, su in cands:
            path.append(x)
            yield from rec(path, c2, su)
            path.pop()
    rowpos = cols_of(rows, L)
    def nxt_same(x, c2):
        r, c = rowpos[x]
        return rows[r][c2] if c2 < L else None
    yield from rec([start], 0, False)

class Timeout(Exception): pass

import os
LITERAL_A = os.environ.get('LITERAL_A') == '1'   # also demand the literal 15(a) hypothesis

def search(s, limit=60.0, seed=None, verbose=False, node_cap=0):
    seq = tch.f_sequence(s)
    f0 = seq[0][1]
    first = [(2 * r + 1, 2 * r + 2) for r in range(f0)]
    t0 = time.time(); nodes = [0]
    rng = random.Random(seed) if seed is not None else None

    def ok_prefix(mats):
        E = tch.edges_of_sequence(s, mats)
        adj = tch.adj_of(s, E)
        if not tch.is_maximal(s, adj, tch.matching_of(s, mats[0])): return False
        for i in range(len(mats) - 1):
            L, f = seq[i]
            gm = tch.matching_of(s, mats[i]); nx = tch.matching_of(s, mats[i + 1])
            if tch.bfs_layers(s, adj, gm) != L: return False
            comps = tch.sym_diff_paths(s, gm, nx)
            if len(comps) != f - len(mats[i + 1]): return False
            banned = set()
            for c in comps:
                if sum(1 for v in c if v[0] == 'b') != L: return False
                banned |= set(c)
            if tch.bfs_layers(s, adj, gm, frozenset(banned)) == L: return False
            if LITERAL_A and tch.all_aug_lengths(s, adj, gm) != {L}: return False
        L, f = seq[len(mats) - 1]
        if tch.bfs_layers(s, adj, tch.matching_of(s, mats[-1])) != L: return False
        return True

    def round_choices(rows, L, fnew):
        starts = [row[0] for row in rows]
        if rng: starts = starts[:]; rng.shuffle(starts)
        chosen = []; used = set()
        def rec(si):
            if time.time() - t0 > limit: raise Timeout
            if len(chosen) == fnew:
                yield list(chosen); return
            if len(starts) - si < fnew - len(chosen): return
            for k in range(si, len(starts)):
                st = starts[k]
                if st in used: continue
                for nr in gen_rows(rows, L, used, st, rng):
                    nodes[0] += 1
                    if node_cap and nodes[0] > node_cap: raise Timeout
                    chosen.append(nr); used.update(nr)
                    yield from rec(k + 1)
                    chosen.pop(); used.difference_update(nr)
        yield from rec(0)

    def dfs(mats):
        i = len(mats) - 1
        if i == len(seq) - 1: return mats
        L, f = seq[i]; fnew = seq[i + 1][1]
        for new in round_choices(mats[-1], L, fnew):
            cand = mats + [sorted(new)]
            if ok_prefix(cand):
                r = dfs(cand)
                if r: return r
        return None

    if not ok_prefix([first]): return None, nodes[0], time.time() - t0
    try:
        r = dfs([first])
    except Timeout:
        return 'timeout', nodes[0], time.time() - t0
    return r, nodes[0], time.time() - t0

def restarts(s, limit, seed0, cap):
    """Randomised restarts: seeds seed0, seed0+1, ..., each with a node cap."""
    t0 = time.time(); seed = seed0; total = 0
    while time.time() - t0 < limit:
        r, n, dt = search(s, limit - (time.time() - t0), seed, node_cap=cap)
        total += n
        if r is not None and r != 'timeout':
            return r, total, time.time() - t0, seed
        seed += 1
    return 'timeout', total, time.time() - t0, seed

if __name__ == '__main__':
    s = int(sys.argv[1]); lim = float(sys.argv[2]) if len(sys.argv) > 2 else 60
    seed = int(sys.argv[3]) if len(sys.argv) > 3 else None
    cap = int(sys.argv[4]) if len(sys.argv) > 4 else 0
    if cap:
        r, n, dt, sd = restarts(s, lim, seed or 0, cap)
        print('# randomised restarts, node cap %d, successful seed %s' % (cap, sd))
    else:
        r, n, dt = search(s, lim, seed)
    if r is None: print(s, 'NONE (exhausted)', n, '%.1fs' % dt)
    elif r == 'timeout': print(s, 'TIMEOUT', n, '%.1fs' % dt)
    else:
        ok, msgs = tch.check_sequence(s, r, exhaustive=(s <= 40))
        print(s, 'FOUND' if ok else 'FOUND-BUT-RECHECK-FAILED', n, '%.1fs' % dt, 'literal(a) fails in %d rounds' % len(msgs) if msgs else 'literal(a) holds')
        for m in r: print('  ', ' / '.join(' '.join(map(str, row)) for row in m))
