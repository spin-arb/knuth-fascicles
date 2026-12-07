"""List every run of >=5 integers quoted in concept records that lack an OEIS facet."""
import glob, re, sys, tomllib, json
SEQ = re.compile(r'(?<![\w.])(\d{1,12}(?:,\s*\d{1,12}){4,})')
rows = []
for f in sorted(glob.glob('inventory/concepts/*.toml')):
    d = tomllib.load(open(f, 'rb'))
    if any(x['scheme'] == 'oeis' for x in d.get('facets', [])):
        continue
    parts = [('summary', d.get('summary', ''), '')] + [
        (c.get('kind', ''), c.get('text', ''), c.get('at', '')) for c in d.get('content', [])]
    for kind, txt, at in parts:
        for m in SEQ.finditer(txt):
            s, e = m.span()
            rows.append(dict(id=d['id'], field=kind, at=at, run=m.group(1),
                             context=txt[max(0, s-160):e+60]))
json.dump(rows, sys.stdout, indent=1)
