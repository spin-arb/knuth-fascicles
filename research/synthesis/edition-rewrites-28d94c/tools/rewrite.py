#!/usr/bin/env python3
"""Edition-rewrite synthesis (read-only). Usage: rewrite.py REPO OUTDIR [--observed-only]

Relates Knuth's old-edition change lists (err1-2e, err2-2e, err3-1e) to the page growth between
editions and to the errata the new editions drew afterwards. Rules frozen in ../LOG.md.
Standard library only.
"""
import csv, glob, os, random, sys
from collections import defaultdict

VOLS = {
    '1': dict(old='v1e2', new='v1', old_list='err1-2e', early=['all1-prepre'], late=['all1-pre', 'err1'],
              old_contents='research/errata/err1-2e-answer-pairing/data/contents-v1e2.tsv',
              new_contents='research/errata/v1-v3-contents-units/data/contents-v1.tsv'),
    '2': dict(old='v2e2', new='v2', old_list='err2-2e', early=['all2-prepre'], late=['all2-pre', 'err2'],
              old_contents='research/errata/archival-edition-changes/data/contents-v2e2.tsv',
              new_contents='research/errata/v1-v3-contents-units/data/contents-v2.tsv'),
    '3': dict(old='v3e1', new='v3', old_list='err3-1e', early=['all3-prepre'], late=['all3-pre', 'err3'],
              old_contents='research/errata/v3e1-contents-units/data/contents-v3e1.tsv',
              new_contents='research/errata/v1-v3-contents-units/data/contents-v3.tsv'),
}


def tsv(path):
    with open(path, newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def spans(path):
    rows = tsv(path)
    out, ans = {}, None
    for i, r in enumerate(rows):
        if r['unit'] == 'answers':
            ans = int(r['start'])
        if i + 1 < len(rows):
            out[r['unit']] = (int(r['start']), int(rows[i + 1]['start']))
    return out, ans


def rows_of(repo, name):
    out = []
    for p in sorted(glob.glob(os.path.join(repo, 'inventory/errata', name + '.*', '*.tsv'))):
        out += tsv(p)
    return out


def ranks(xs):
    order = sorted(range(len(xs)), key=lambda i: xs[i])
    r = [0.0] * len(xs)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and xs[order[j + 1]] == xs[order[i]]:
            j += 1
        for k in range(i, j + 1):
            r[order[k]] = (i + j) / 2 + 1
        i = j + 1
    return r


def pearson(a, b):
    n = len(a)
    ma, mb = sum(a) / n, sum(b) / n
    sab = sum((x - ma) * (y - mb) for x, y in zip(a, b))
    sa = sum((x - ma) ** 2 for x in a) ** .5
    sb = sum((y - mb) ** 2 for y in b) ** .5
    return sab / (sa * sb) if sa and sb else 0.0


def resid(y, x):
    n = len(y)
    mx, my = sum(x) / n, sum(y) / n
    sxx = sum((v - mx) ** 2 for v in x)
    beta = sum((a - mx) * (b - my) for a, b in zip(x, y)) / sxx if sxx else 0
    return [b - my - beta * (a - mx) for a, b in zip(x, y)]


def stat(x, y, z, vols):
    # pooled ranks within volume would hide level differences; rank pooled (frozen: pooled).
    rx, ry = ranks(x), ranks(y)
    if z is None:
        return pearson(rx, ry)
    rz = ranks(z)
    return pearson(resid(rx, rz), resid(ry, rz))


def perm_test(x, y, z, vols, n=10000, seed=28):
    obs = stat(x, y, z, vols)
    rnd = random.Random(seed)
    groups = defaultdict(list)
    for i, v in enumerate(vols):
        groups[v].append(i)
    ge = le = 0
    for _ in range(n):
        xp = list(x)
        for idx in groups.values():
            vals = [x[i] for i in idx]
            rnd.shuffle(vals)
            for i, v in zip(idx, vals):
                xp[i] = v
        s = stat(xp, y, z, vols)
        ge += s >= obs - 1e-12
        le += s <= obs + 1e-12
    return obs, (ge + 1) / (n + 1), (le + 1) / (n + 1)


def main():
    repo, outdir = sys.argv[1], sys.argv[2]
    observed_only = '--observed-only' in sys.argv
    os.makedirs(outdir, exist_ok=True)
    table, prov = [], defaultdict(lambda: [0, 0])
    for vol, c in VOLS.items():
        osp, oans = spans(os.path.join(repo, c['old_contents']))
        nsp, nans = spans(os.path.join(repo, c['new_contents']))
        cnt = defaultdict(lambda: defaultdict(int))

        def tally(listname, work, ans, period):
            for r in rows_of(repo, listname):
                if observed_only and r['standing'] != 'observed':
                    continue
                u = r['unit']
                if not u.startswith(work + ':'):
                    continue
                s = u.split(':', 1)[1]
                try:
                    pg = int(r['page'])
                except ValueError:
                    continue
                if pg >= ans:
                    cnt[s][period + '_ans_rows'] += 1
                    continue
                cnt[s][period + '_' + r['kind']] += 1
                prov[listname][r['standing'] == 'observed'] += 1

        tally(c['old_list'], c['old'], oans, 'old')
        for l in c['early']:
            tally(l, c['new'], nans, 'early')
        for l in c['late']:
            tally(l, c['new'], nans, 'late')
        for s in osp:
            if s not in nsp or s in ('answers',) or not s[0].isdigit():
                continue
            po, pn = osp[s][1] - osp[s][0], nsp[s][1] - nsp[s][0]
            if po <= 0 or pn <= 0:
                continue
            k = cnt[s]
            table.append(dict(
                volume=vol, section=s, old_pages=po, new_pages=pn, growth=pn / po,
                old_amend=k['old_amendment'], old_bug=k['old_bug'], old_plan=k['old_plan'],
                early_bug=k['early_bug'], early_rework=k['early_amendment'] + k['early_improvement'],
                late_bug=k['late_bug'], late_rework=k['late_amendment'] + k['late_improvement'],
                amend_old=k['old_amendment'] / po, bug_old=k['old_bug'] / po,
                bug_early=k['early_bug'] / pn, bug_late=k['late_bug'] / pn,
                rework_early=(k['early_amendment'] + k['early_improvement']) / pn,
                old_ans_rows=k['old_ans_rows'], early_ans_rows=k['early_ans_rows']))
    suffix = '-observed' if observed_only else ''
    cols = list(table[0])
    with open(os.path.join(outdir, f'sections{suffix}.tsv'), 'w') as f:
        f.write('\t'.join(cols) + '\n')
        for r in table:
            f.write('\t'.join(f'{r[c]:.4f}' if isinstance(r[c], float) else str(r[c]) for c in cols) + '\n')
    vols = [r['volume'] for r in table]
    g = lambda k: [r[k] for r in table]
    tests = [
        ('H1', 'amend_old', 'growth', None),
        ('H2', 'amend_old', 'bug_early', None),
        ('H2-partial', 'amend_old', 'bug_early', 'bug_old'),
        ('H3', 'amend_old', 'rework_early', None),
        ('H4-partial', 'amend_old', 'bug_late', 'bug_early'),
        ('aux-growth-bug_early', 'growth', 'bug_early', None),
        ('aux-growth-bug_early|bug_old', 'growth', 'bug_early', 'bug_old'),
        ('aux-bug_old-bug_early', 'bug_old', 'bug_early', None),
    ]
    lines = [f'entries\t{len(table)}\t' + ' '.join(f'v{v}:{vols.count(v)}' for v in '123')]
    for name, x, y, z in tests:
        rho, p_hi, p_lo = perm_test(g(x), g(y), g(z) if z else None, vols)
        lines.append(f'{name}\t{x}~{y}' + (f'|{z}' if z else '') + f'\trho={rho:.3f}\tp_pos={p_hi:.4f}\tp_neg={p_lo:.4f}')
        for v in '123':
            idx = [i for i, w in enumerate(vols) if w == v]
            sub = lambda k: [table[i][k] for i in idx]
            r = stat(sub(x), sub(y), sub(z) if z else None, None)
            lines[-1] += f'\tv{v}={r:.3f}'
    for l, (np_, no) in sorted(prov.items()):
        lines.append(f'standing\t{l}\tobserved={no}\tprovisional={np_}')
    with open(os.path.join(outdir, f'tests{suffix}.txt'), 'w') as f:
        f.write('\n'.join(lines) + '\n')
    print('\n'.join(lines))


if __name__ == '__main__':
    main()
