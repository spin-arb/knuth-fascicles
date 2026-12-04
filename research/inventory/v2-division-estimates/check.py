#!/usr/bin/env python3
"""Independent exact-integer checks of the stated bounded digit-division contract."""
import json
cases = 0
maxima = {}
sharp = None
index_counterexample = None
for b in range(2, 12):
    for n in (2, 3):
        if n == 3 and b > 7:
            continue
        scale = b ** (n - 1)
        for v in range((b // 2) * scale, b ** n):
            a = v // scale
            for u in range(b * v):
                q, r = divmod(u, v)
                h = (u // scale) // a
                d = v // (b ** (n - 2))
                hh = (u // (b ** (n - 2))) // d
                assert q <= h <= q + 3
                assert hh - 1 <= q <= hh
                if h == q + 3:
                    assert b % 2 == 1 and q == b - 1 and a == (b - 1) // 2
                    if sharp is None:
                        sharp = (b, n, u, v, q, h, hh)
                    if n > 2 and (v // b) % b != (b - 1) // 2:
                        index_counterexample = index_counterexample or (b, n, u, v, q, h, (v // b) % b, a)
                if b % 2 and h == b + 2:
                    assert q == b - 1
                # A derived correction scheme, not a transcription of Algorithm D.
                candidate = min(h, b - 1)
                residue = u - candidate * v
                corrections = 0
                while residue < 0:
                    candidate -= 1
                    residue += v
                    corrections += 1
                assert candidate == q and residue == r and corrections <= 3
                maxima[str(b)] = max(maxima.get(str(b), 0), h-q)
                cases += 1
assert cases < 5_000_000
# Without leading-digit normalization the +3 guarantee fails.
b, n, u, v = 10, 2, 189, 19
assert u // v == 9 and (u // 10) // (v // 10) == 18
print(json.dumps({'cases': cases, 'coverage': 'b=2..11,n=2; b=2..7,n=3; all normalized v and 0<=u<b*v', 'max_error_by_radix': maxima, 'first_error_three': sharp, 'literal_v1_counterexample': index_counterexample, 'unnormalized_counterexample': [b,n,u,v,9,18]}, indent=2))
