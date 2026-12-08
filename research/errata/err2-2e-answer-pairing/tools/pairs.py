"""Candidate A1 pairs: answer-page row naming answer N and a text-page row naming exercise N with the
same date. Prints a TSV for review; the reviewed table is data/pairs.tsv (manual exclusions listed
in EXCLUDE with reasons)."""
import csv, glob, re, sys
ROWS = 'inventory/errata/err2-2e.ps.gz/*.tsv'
# (answer ord, text ord) pairs rejected on topic after reading both entries
EXCLUDE = {(668, 310): 'answer 40 on p.633 (1996-08-29) is about candidate factors modulo p^e; '
                       'the 4.5.3 exercise 40 change of that date renames the Stern-Brocot tree'}
def load():
    rows = []
    for f in sorted(glob.glob(ROWS)):
        rows += list(csv.DictReader(open(f), delimiter='\t'))
    return rows
def nums(r):
    m = re.search(r':ex-(\d+)|:ans-(\d+)', r['item'])
    n = int(m.group(1) or m.group(2)); s = {n}
    m2 = re.search(r'(?:exercises|answers) (\d+) and (\d+)', r['summary'], re.I)
    if m2: s |= {int(m2.group(1)), int(m2.group(2))}
    return s
def ordn(r): return int(r['id'].split(':')[1])
def candidates(rows):
    txt = [r for r in rows if r['page'].isdigit() and int(r['page']) < 516 and ':ex-' in r['item']]
    ans = [r for r in rows if r['page'].isdigit() and 516 <= int(r['page']) <= 658 and ':ans-' in r['item']]
    out = []
    for a in ans:
        for t in txt:
            if nums(t) & nums(a) and t['date'] == a['date'] and (ordn(a), ordn(t)) not in EXCLUDE:
                out.append((a, t, sorted(nums(t) & nums(a))))
    return out
if __name__ == '__main__':
    w = csv.writer(sys.stdout, delimiter='\t', lineterminator='\n')
    w.writerow(['answer_row', 'text_row', 'section', 'answer_page', 'exercise', 'date', 'text_summary', 'answer_summary'])
    for a, t, n in candidates(load()):
        w.writerow([a['id'], t['id'], t['unit'].split(':')[1], a['page'], ','.join(map(str, n)), a['date'], t['summary'], a['summary']])
