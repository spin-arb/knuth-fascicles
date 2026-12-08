#!/usr/bin/env python3
"""Re-verify every recorded result from its data file and write data/summary.tsv."""
import os, sys, hashlib
sys.path.insert(0, os.path.dirname(__file__))
import tch, realise
D = os.path.join(os.path.dirname(__file__), '..', 'data')
out = ['s\trounds_n\tf_sequence\tphase_level\tliteral_a_rounds_failing\textra_edges\talgorithm_h\talgorithm_h_trajectory']
for s in range(2, 34):
    pa = os.path.join(D, 'phase-a', 's%d.txt' % s)
    head = open(pa).readline().split()
    seq = tch.f_sequence(s)
    fs = ','.join(str(f) for _, f in seq)
    if head[1] == 'FOUND':
        mats = realise.read_mats(pa)
        ok, msgs = tch.check_sequence(s, mats, exhaustive=True)
        assert ok
        E = tch.edges_of_sequence(s, mats)
        pl = 'found, re-verified'; la = str(len(msgs)); ne = str(len(E) - s)
    else:
        long = os.path.join(D, 'phase-a-long', '%d.txt' % s)
        pl = 'not found: %s' % (open(long).readline().strip() if os.path.exists(long) else ' '.join(head))
        la = ne = 'unknown'
    pb = os.path.join(D, 'phase-b', 's%d.txt' % s)
    if os.path.exists(pb):
        lines = open(pb).read().split('\n')
        if lines[0].split()[1] == 'REALISED':
            el = [tuple(map(int, x.split('-'))) for x in lines[3].split('edges')[1].split()]
            r = tch.algorithm_h(s, s, el)
            traj = [('H1', r[0][1])] + [x[:3] for x in r[1:]]
            assert traj == realise.target(s), (s, traj)
            assert len(el) == len(E) and sorted(sum(1 for e in el if e[0] == g) for g in range(1, s + 1)) == sorted(sum(1 for e in E if e[0] == g) for g in range(1, s + 1))
            ah = 'realised (edge order in data/phase-b), re-run'; tr = str(traj)
        else:
            ah = 'not realised within budget (%s)' % ' '.join(lines[0].split()[2:4]); tr = lines[2].split('rounds')[1].strip()
    else:
        ah = 'not attempted'; tr = ''
    out.append('\t'.join([str(s), str(len(seq)), fs, pl, la, ne, ah, tr]))
open(os.path.join(D, 'summary.tsv'), 'w').write('\n'.join(out) + '\n')
print('\n'.join(out))
