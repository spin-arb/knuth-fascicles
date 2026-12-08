"""Group statistics for the errata-convergence verdict (read-only).

Usage: python3 -I research/synthesis/errata-convergence-feda89/tools/verdict.py DATA_DIR
Reads pairs.tsv and confounds.tsv written by classify.py; prints the comparisons quoted in LOG.md.
Groups are fixed by fascicle exposure as in R1: long = window >= 4.8 y (Fascicles 2-4), short = < 3 y
(Fascicles 0, 1, 5); Fascicle 6 (6.7 y, window truncated by today) is reported apart.
"""
import csv, math, os, statistics as st, sys
d = sys.argv[1]
P = list(csv.DictReader(open(os.path.join(d, 'pairs.tsv')), delimiter='\t'))
C = {r['fascicle_unit']: r for r in csv.DictReader(open(os.path.join(d, 'confounds.tsv')), delimiter='\t')}
def grp(r):
    w = float(r['window_years']); return 'F6' if r['fascicle_unit'].startswith('v4f6') else ('long' if w >= 4.8 else 'short')
def show(label, key, src=None, sel=lambda r: True):
    out = []
    for g in ('long', 'short', 'F6'):
        v = sorted(float((src or {}).get(r['fascicle_unit'], r)[key]) for r in P if grp(r) == g and sel(r)
                   if (src or {}).get(r['fascicle_unit'], r)[key] not in ('unknown', ''))
        if v: out.append(f"{g} n={len(v)} median={st.median(v):.2f} range={v[0]:.2f}-{v[-1]:.2f}")
    print(f"{label}: " + '; '.join(out))
show('bug ratio (R1)', 'bug_ratio')
show('carried-only bug ratio', 'carried_bug_ratio')
show('carried-only, pairs with <=25% unknown hc rows', 'carried_bug_ratio',
     sel=lambda r: int(r['hc_rows_unknown']) <= 0.25 * int(r['hc_rows']))
show('bug ratio within 4A only', 'bug_ratio', sel=lambda r: r['hardcover_unit'].startswith('v4a'))
show('fixed 640-day window bug ratio', 'fixed_window_bug_ratio', C)
show('fascicle text pages', 'fascicle_text_pages', C)
show('fascicle bugs per page', 'fascicle_bugs_per_page', C)
show('hardcover bugs per page (pair window)', 'hardcover_bugs_per_page', C)
show('fascicle amendment share', 'amendment_share', C)
show('hardcover answer share', 'answer_share', C)
# Spearman rank correlation, exposure vs carried-only ratio, 16 pairs
def ranks(x):
    o = sorted(range(len(x)), key=lambda i: x[i]); r = [0.0] * len(x); i = 0
    while i < len(o):
        j = i
        while j + 1 < len(o) and x[o[j + 1]] == x[o[i]]: j += 1
        for k in range(i, j + 1): r[o[k]] = (i + j) / 2 + 1
        i = j + 1
    return r
def spear(a, b):
    ra, rb = ranks(a), ranks(b); ma, mb = st.mean(ra), st.mean(rb)
    num = sum((x - ma) * (y - mb) for x, y in zip(ra, rb))
    return num / math.sqrt(sum((x - ma) ** 2 for x in ra) * sum((y - mb) ** 2 for y in rb))
w = [float(r['window_years']) for r in P]
for k in ('bug_ratio', 'carried_bug_ratio'):
    print(f"Spearman(window_years, {k}) over 16 pairs = {spear(w, [float(r[k]) for r in P]):.2f}")
pg = [float(C[r['fascicle_unit']]['fascicle_text_pages']) for r in P]
print(f"Spearman(fascicle pages, bug_ratio) = {spear(pg, [float(r['bug_ratio']) for r in P]):.2f}")
print(f"Spearman(window_years, fascicle_first_year) = {spear(w, [float(C[r['fascicle_unit']]['fascicle_first_year']) for r in P]):.2f}")
# repair begets repair: hardcover exercise errata on fascicle-touched exercises versus the base rate
ex = sum(int(r['hc_exercise_rows']) for r in P); ext = sum(int(r['hc_exercise_rows_on_touched']) for r in P)
al = sum(int(r['aligned_exercises']) for r in P); alt = sum(int(r['aligned_exercises_touched_in_fascicle']) for r in P)
p0 = alt / al; z = (ext - ex * p0) / math.sqrt(ex * p0 * (1 - p0))
print(f"exercise rows on fascicle-touched exercises: {ext}/{ex} = {ext/ex:.2f}; base rate {alt}/{al} = {p0:.2f}; z = {z:.1f}")
car = sum(int(r['hc_rows_carried']) for r in P)
print(f"hardcover rows: {sum(int(r['hc_rows']) for r in P)}; carried {car}; new {sum(int(r['hc_rows_new']) for r in P)}; unknown {sum(int(r['hc_rows_unknown']) for r in P)}")
