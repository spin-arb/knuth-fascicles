#!/usr/bin/env python3
"""Read only the pinned even-m certificate; independently check row intersections."""
import hashlib
import json
import subprocess
from itertools import combinations
from math import comb
from pathlib import Path

PIN = 'd9a34cdbd462ab6e00aba93f14f916615462a275'
PATH = 'research/verify/pf6a-zarankiewicz-exercises/tools/ex448_verify.py'
source = subprocess.check_output(['git', 'show', f'{PIN}:{PATH}'])
namespace = {'__name__': 'certificate_readback'}
exec(compile(source, PATH, 'exec'), namespace)
rows = []
for m in (4, 6, 10, 12, 16):
    n = comb(m, 2) // 3
    blocks = namespace[f'even_m{m}_n{n}']()
    assert len(blocks) == n
    assert all(len(set(b)) == len(b) and all(0 <= x < m for x in b) for b in blocks)
    masks = [sum(1 << j for j, b in enumerate(blocks) if i in b) for i in range(m)]
    intersections = [(a & b).bit_count() for a, b in combinations(masks, 2)]
    assert max(intersections) <= 1
    r = sum(a.bit_count() for a in masks)
    k = 3*n-r
    u = intersections.count(0)
    ds = [len(b)-3 for b in blocks]
    h = [(3+d if d%2 else 0)-3*d*d-d for d in ds]
    assert 2*u == 5*k-sum(d*d for d in ds)
    parity_cover = sum(len(b) for b in blocks if len(b)%2 == 0)+2*u
    assert m <= parity_cover == 14*k-4*u+sum(h) <= 14*k
    z = 3*n+1-((m+13)//14)
    assert r+1 == z
    rows.append(dict(m=m,n=n,ones=r,uncovered_pairs=u,Z=z,quad_free=True))
print(json.dumps({'pin':PIN,'certificate_sha256':hashlib.sha256(source).hexdigest(),
                  'even_cases':rows,'general_equality':'not certified by finite witnesses'},indent=2))
