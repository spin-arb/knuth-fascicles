#!/usr/bin/env python3
"""Search for an edge-input order under which the literal Algorithm H (tch.algorithm_h)
follows the Tchoukaillon trajectory: H1 leaves floor(s/2) girls free, then rounds
L = 2, 3, ... remove exactly ceil(f/(L+1)) SAPs each, ending with a perfect matching.

usage: realise.py S MATRIXFILE [seconds] [seed]
MATRIXFILE: output of search.py (matrix lines '   a b / c d / ...').
Girl numbering matters (answer 7's H1 visits girls M, M-1, ..., 1), and so does each
girl's adjacency order (answer 6 builds GLINK by pushing, so the
last-listed edge of a girl comes first). Score = length of the matching prefix of the
round trajectory; hill climbing with random restarts over per-girl orders.
"""
import sys, time, random, tch

def target(s):
    return [('H1', s // 2)] + [(L, f, -(-f // (L + 1))) for L, f in tch.f_sequence(s)]

def trajectory(s, order, lab=None):
    """order: dict girl -> list of boys (first = first in GLINK list);
    lab: dict girl -> input girl number (H1 visits girls by decreasing number)."""
    lab = lab or {g: g for g in range(1, s + 1)}
    elist = []
    for g in range(1, s + 1):
        for b in reversed(order[g]): elist.append((lab[g], b))
    return tch.algorithm_h(s, s, elist), elist

def score(s, rounds, tgt):
    k = 0
    if rounds[0][1] != tgt[0][1]: return 0
    k = 1
    for (L, f0, saps, _), t in zip(rounds[1:], tgt[1:]):
        if (L, f0, saps) != t: break
        k += 1
    if k == len(tgt) and len(rounds) == len(tgt): k += 1   # exact length, terminates
    return k

def read_mats(path):
    mats = []
    for line in open(path):
        if line.startswith('   ') and '/' in line or (line.startswith('   ') and line.strip()[0].isdigit()):
            mats.append([tuple(map(int, r.split())) for r in line.strip().split('/')])
    return mats

def realise(s, mats, limit, seed):
    E = tch.edges_of_sequence(s, mats)
    adj = {g: sorted(b for (gg, b) in E if gg == g) for g in range(1, s + 1)}
    tgt = target(s); full = len(tgt) + 1
    rng = random.Random(seed); t0 = time.time(); evals = 0; best = (-1, None)
    m1 = tch.matching_of(s, mats[0])
    while time.time() - t0 < limit:
        # start: M_1 edge first for matched girls (so H1 can reproduce M_1), rest random
        order = {}
        for g in range(1, s + 1):
            bs = adj[g][:]; rng.shuffle(bs)
            if g in m1 and rng.random() < 0.9:
                bs.remove(m1[g]); bs.insert(0, m1[g])
            order[g] = bs
        # numbering: girls free in M_1 get the lowest numbers, so that H1 can reproduce M_1
        fr = [g for g in range(1, s + 1) if g not in m1]; mt = [g for g in range(1, s + 1) if g in m1]
        rng.shuffle(fr); rng.shuffle(mt)
        lab = {g: i + 1 for i, g in enumerate(fr + mt)}
        rounds, _ = trajectory(s, order, lab); sc = score(s, rounds, tgt); evals += 1
        stall = 0
        while stall < 300 and time.time() - t0 < limit:
            g = rng.randint(1, s)
            oldo = order[g][:]; oldl = dict(lab)
            if rng.random() < 0.3:      # swap numbers of two girls in the same M_1 class
                cls = fr if g not in m1 else mt
                if len(cls) < 2: continue
                a, b = rng.sample(cls, 2); lab[a], lab[b] = lab[b], lab[a]
            else:
                if len(order[g]) < 2: continue
                i, j = rng.sample(range(len(oldo)), 2)
                order[g][i], order[g][j] = order[g][j], order[g][i]
            rounds, elist = trajectory(s, order, lab); sc2 = score(s, rounds, tgt); evals += 1
            if sc2 >= sc:
                if sc2 > sc: stall = 0
                else: stall += 1
                sc = sc2
            else:
                order[g] = oldo; lab = oldl; stall += 1
            if sc > best[0]:   # record the accepted state, not a rejected mutation
                rounds, elist = trajectory(s, order, lab)
                best = (sc, [r[:3] for r in rounds], list(elist))
            if sc == full:
                return True, best, evals, time.time() - t0
    return False, best, evals, time.time() - t0

if __name__ == '__main__':
    s = int(sys.argv[1]); mats = read_mats(sys.argv[2])
    lim = float(sys.argv[3]) if len(sys.argv) > 3 else 60; seed = int(sys.argv[4]) if len(sys.argv) > 4 else 0
    ok, best, ev, dt = realise(s, mats, lim, seed)
    print(s, 'REALISED' if ok else 'NOT-REALISED-WITHIN-BUDGET', 'score %d/%d' % (best[0], len(target(s)) + 1), 'evals %d' % ev, '%.1fs' % dt)
    print('  target ', target(s))
    print('  rounds ', best[1])
    if ok: print('  edges  ', ' '.join('%d-%d' % e for e in best[2]))
