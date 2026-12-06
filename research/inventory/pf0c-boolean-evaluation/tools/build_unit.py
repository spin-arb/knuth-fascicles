#!/usr/bin/env python3
"""Write inventory/units/pf0c/7.1.2.exercises.tsv from the text layer of the pinned source.

Reading aid only: fasc0c.ps.gz (sources/registry.tsv) -> research/inventory/pf1a-bitwise/tools/
repair_glyphs.py -> gs pdfwrite -> pdftotext -layout. PDF page i (1-based) is printed page i-6.
Exercise heads '[n.] [rating]' are read on pp.29-36, answer heads 'n.' on pp.38-57; a leading
'x' in the text layer is the recommended-exercise triangle. Open markers are words in the
exercise or answer text ('open', 'unknown', 'conjecture'); they are leads, read in context.
Usage: build_unit.py TEXT.txt OUT.tsv
"""
import re, sys

SRC = 'sources/registry.tsv:fasc0c.ps.gz'


def main():
    pages = open(sys.argv[1]).read().split('\f')
    ex, extext = {}, {}
    cur = None
    for i in range(34, 43):  # PDF pages 35-43 = printed 29-37
        for l in pages[i].split('\n'):
            m = re.match(r'\s*(x\s+)?(\d+)\.\s+\[([^\]]*)\]', l)
            if m and int(m.group(2)) == len(ex) + 1:
                cur = int(m.group(2)); ex[cur] = (i - 5, m.group(3).replace(' ', ''), bool(m.group(1))); extext[cur] = ''
            if cur:
                extext[cur] += l + '\n'
    ans, anstext = {}, {}
    cur = None
    for i in range(43, 63):  # printed 38-57
        for l in pages[i].split('\n'):
            m = re.match(r'\s*(\d+)\.\s', l)
            if m and int(m.group(1)) == len(ans) + 1:
                cur = int(m.group(1)); ans[cur] = i - 5; anstext[cur] = ''
            if cur:
                anstext[cur] += l + '\n'
    assert sorted(ex) == list(range(1, 89)) and sorted(ans) == list(range(1, 89)), (len(ex), len(ans))
    rows = ['\t'.join(['item', 'n', 'page', 'rating', 'level', 'recommended', 'answer_page', 'research_level',
                       'knuth_lists', 'open_markers', 'standing', 'evidence'])]
    for n in range(1, 89):
        page, rating, rec = ex[n]
        level = int(re.sub(r'\D', '', rating))
        marks = []
        for where, txt, pg in (('exercises', extext[n], page), ('answers', anstext[n], ans[n])):
            for w in re.findall(r'\b(open|unknown|conjectur\w*)\b', txt):
                marks.append('%s p.%d: %s' % (where, pg, w))
        rows.append('\t'.join(['pf0c:7.1.2:ex-%d' % n, str(n), str(page), rating, str(level), str(rec).lower(),
                               str(ans[n]), str(level >= 40).lower(), '', '; '.join(marks), 'observed',
                               '%s p.%d; answer p.%d' % (SRC, page, ans[n])]))
    open(sys.argv[2], 'w').write('\n'.join(rows) + '\n')
    print(len(rows) - 1, 'rows;', sum(e[2] for e in ex.values()), 'recommended;',
          [(n, ex[n][1]) for n in ex if int(re.sub(r'\D', '', ex[n][1])) >= 40])


if __name__ == '__main__':
    main()
