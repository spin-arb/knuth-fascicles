#!/usr/bin/env python3
"""List bold runs (cmbx10 at 10pt, or any given TeX font) in a dvips PostScript file, by page.

dvips labels each bitmap font it downloads (`%DVIPSBitmapFont: Fx cmbx10 10 N`) and selects it in
the page stream by that id. Computer Modern text fonts encode letters as ASCII, so the strings
shown while the bold font is current are the bold words themselves (ligatures and kerning
aside). This locates Knuth's run-in subsection headings, which the PDF text layer cannot
distinguish because every Type 3 font there is anonymous.

Usage: psbold.py FILE.ps [texfont@size ...]   (default cmbx10@10)
Output TSV: pdf_page, run (strings joined, no inter-string spacing), next_font_text (context).
Reads a local, digest-checked copy; transcribes nothing but the bold run itself.
"""
import re
import sys

def tokens(body):
    i, n = 0, len(body)
    while i < n:
        c = body[i]
        if c == '(':
            depth, j, out = 1, i + 1, []
            while j < n and depth:
                d = body[j]
                if d == '\\':
                    e = body[j + 1]
                    if e.isdigit():
                        k = j + 1
                        while k < n and k < j + 4 and body[k].isdigit():
                            k += 1
                        out.append(chr(int(body[j + 1:k], 8)))
                        j = k
                        continue
                    out.append({'n': '\n', 'r': '\r', 't': '\t', 'b': '\b', 'f': '\f'}.get(e, e))
                    j += 2
                    continue
                if d == '(':
                    depth += 1
                elif d == ')':
                    depth -= 1
                    if depth == 0:
                        break
                out.append(d)
                j += 1
            yield ('s', ''.join(out))
            i = j + 1
        elif c.isspace():
            i += 1
        else:
            j = i
            while j < n and not body[j].isspace() and body[j] not in '()':
                j += 1
            yield ('t', body[i:j])
            i = j

LIG = {'\x0b': 'ff', '\x0c': 'fi', '\x0d': 'fl', '\x0e': 'ffi', '\x0f': 'ffl', '\x7b': '–',
       '\x7c': '—', '\x22': '”', '\x5c': '“', '\x27': '’', '\x60': '‘'}

def main():
    path = sys.argv[1]
    want = set(sys.argv[2:]) or {'cmbx10@10'}
    data = open(path, 'rb').read().decode('latin-1')
    fonts = {}
    for m in re.finditer(r'%DVIPSBitmapFont: (F\S+) (\S+) (\S+)', data):
        fonts[m.group(1)] = f'{m.group(2)}@{m.group(3)}'
    # real dvips pages only: embedded EPS figures carry their own '%%Page: 1 1' comments
    pages = re.split(r'\n%%Page: \S+ (\d+)\n(?=TeXDict begin)', data)
    cur = None
    for k in range(1, len(pages), 2):
        pdfp, body = int(pages[k]), pages[k + 1]  # dvips ordinal = PDF page index
        run, after = None, None
        for kind, v in tokens(body):
            if kind == 't' and v in fonts:
                if run is not None and fonts[v] not in want:
                    after = ''
                cur = v
                continue
            if kind == 's':
                if fonts.get(cur) in want:
                    if run is None:
                        run = ''
                    run += ''.join(LIG.get(ch, ch if ' ' <= ch <= '~' else '?') for ch in v)
                elif run is not None:
                    after = (after or '') + ''.join(ch if ' ' <= ch <= '~' else '?' for ch in v)
                    if len(after) >= 12:
                        print(f'{pdfp}\t{run}\t{after[:12]}')
                        run, after = None, None
        if run is not None:
            print(f'{pdfp}\t{run}\t{after or ""}')
            run = None

if __name__ == '__main__':
    main()
