"""Recover rough per-page text from a dvips PostScript file without a renderer.

usage: python3 -I pstext.py FILE.ps PAGE [PAGE ...]   (PAGE = the first label of %%Page:)

Joins the show-strings of each page (with the usual dvips escapes) and prints them. Ligatures and
math glyphs are lost; digit runs survive. Output is for locating numbers, not for quoting."""
import re, sys

def pages(path):
    data = open(path, 'rb').read().decode('latin-1')
    parts = re.split(r'\n%%Page: (\S+) (\S+)\n', data)
    for i in range(1, len(parts) - 2, 3):
        yield parts[i], parts[i + 2]

def strings(body):
    out, i, n = [], 0, len(body)
    while i < n:
        if body[i] == '(':
            depth, j, s = 1, i + 1, []
            while j < n and depth:
                c = body[j]
                if c == '\\' and j + 1 < n:
                    d = body[j + 1]
                    m = re.match(r'[0-7]{1,3}', body[j + 1:j + 4])
                    if m:
                        s.append(chr(int(m.group(), 8))); j += 1 + len(m.group()); continue
                    s.append({'n': '\n', 't': ' '}.get(d, d)); j += 2; continue
                if c == '(':
                    depth += 1
                elif c == ')':
                    depth -= 1
                    if not depth:
                        break
                s.append(c); j += 1
            out.append(''.join(s)); i = j + 1
        else:
            i += 1
    return out

if __name__ == '__main__':
    want = set(sys.argv[2:])
    for label, body in pages(sys.argv[1]):
        if label in want:
            print(f'=== page {label}')
            print(' '.join(strings(body)))
