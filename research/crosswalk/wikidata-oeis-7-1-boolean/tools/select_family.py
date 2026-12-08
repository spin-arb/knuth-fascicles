#!/usr/bin/env python3
"""Select the family: non-merged concept records naming a 7.1.1-7.1.4 unit, with no wikidata facet. Run from the repo root."""
import tomllib,glob
out=[]
for f in sorted(glob.glob('inventory/concepts/*.toml')):
    d=tomllib.load(open(f,'rb'))
    if d.get('merged_into'): continue
    secs={u.split(':',1)[1] for u in d.get('defined_in',[])+d.get('occurs_in',[]) if ':' in u}
    if any(s in ('7.1.1','7.1.2','7.1.3','7.1.4') or s.startswith(('7.1.1:','7.1.2:','7.1.3:','7.1.4:')) for s in secs) and not any(x['scheme']=='wikidata' for x in d.get('facets',[])):
        out.append(d['id'])
print('\n'.join(out))
