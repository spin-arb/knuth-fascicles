#!/usr/bin/env python3
"""Split a rendered archival errata list (pdftotext -layout) into entry bodies, in head order.

Head lines are lines starting (after at most two spaces) with 'Page' or the bug-flagged 'xPage';
the rendering sometimes garbles the rest of the head ('xPagep130 ...', a lone 'xPage'), so only
that prefix is used. The number of head lines must equal the number of heads in
research/errata/archival-edition-changes/data/<file>.heads.tsv, which are then paired in order;
each head's page number is checked to occur in its line or the next one where the line is not
garbled (mismatches reported on stderr). Body = lines up to the next head line.
Usage: segment.py RENDERED.txt HEADS.tsv  -> TSV ord<TAB>body (one line)
"""
import csv, re, sys

HEAD = re.compile(r'^\s{0,2}x?Page')

def segment(txt, heads):
    lines = open(txt).read().split('\n')
    hs = list(csv.DictReader(open(heads), delimiter='\t'))
    starts = [i for i, l in enumerate(lines) if HEAD.match(l)]
    if len(starts) != len(hs):
        raise SystemExit('%d head lines, %d heads' % (len(starts), len(hs)))
    out, bad = {}, 0
    for i, h in enumerate(hs):
        s = starts[i]
        if h['page'] not in (lines[s] + ' ' + lines[s + 1]):
            bad += 1
            sys.stderr.write('page not seen: ord %s %r\n' % (h['ord'], lines[s][:50]))
        end = starts[i + 1] if i + 1 < len(hs) else len(lines)
        out[int(h['ord'])] = ' '.join(l.strip() for l in lines[s:end] if l.strip())
    sys.stderr.write('%d heads, %d unconfirmed pages\n' % (len(hs), bad))
    return out

if __name__ == '__main__':
    for k, v in segment(sys.argv[1], sys.argv[2]).items():
        print('%d\t%s' % (k, v))
