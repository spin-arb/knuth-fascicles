"""Second reader's entry-side check (rule 1): terms read from the pinned oeisdata .seq files
(%S/%T/%U lines, offset from %O), independent of the first readers' JSON and code.
usage: python3 -I tools/compare.py DIR  (DIR = this investigation)"""
import os, re, sys
D = sys.argv[1]
def seq(a):
    L = open(os.path.join(D, 'data', 'oeis', a + '.seq')).read().splitlines()
    data = ''.join(l.split(' ', 2)[2] for l in L if l[:2] in ('%S', '%T', '%U'))
    off = int([l for l in L if l.startswith('%O')][0].split()[2].split(',')[0])
    name = [l for l in L if l.startswith('%N')][0].split(' ', 2)[2]
    return [int(x) for x in data.strip(',').split(',')], off, name
# (concept, code, terms as read in the draft by this reader, first index or None, mode)
CHECKS = [
 ('krom-function', 'A109457', [2,4,16,166,4170,224716,24445368], 0, 'run'),
 ('krom-function', 'A109458', [2,4,12,48,308,3028,49490], 0, 'run'),
 ('tamari-lattice', 'A027686', [1,1,2,9,98,2981,340549], None, 'run'),
 ('backtracking', 'A272435', [1,4,22,113,571,2816,13616,64678,302574], 1, 'run'),
 ('backtrack-cost-estimation', 'A002449', [1,2,6,26,166,1626], 1, 'run'),
 ('sat-restarts', 'A182105', [1,1,2,1,1,2,4,1,1,2,1,1,2,4,8,1,1,2,1,1,2,4,1,1,2], 1, 'run'),
 ('binary-decision-diagram', 'A007341', [126231322912498539682594816], 8, 'run'),
 ('algorithm-7-2-2-8p', 'A023052', [153,370,371,407,8208], None, 'members'),
 ('fullswap', 'A001147', [7905853580625], 13, 'run'),
]
bad = 0
for c, a, q, i, mode in CHECKS:
    t, off, name = seq(a)
    if mode == 'members':
        ok = all(x in t for x in q); where = 'all members' if ok else 'missing ' + str([x for x in q if x not in t])
    else:
        pos = [k + off for k in range(len(t) - len(q) + 1) if t[k:k + len(q)] == q]
        ok = bool(pos) and (i is None or i in pos); where = f'at n={pos}'
    bad += not ok
    print('AGREE' if ok else 'DISAGREE', c, a, f'offset={off}', where, '|', name[:90])
sys.exit(1 if bad else 0)
