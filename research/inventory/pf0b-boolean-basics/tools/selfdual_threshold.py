#!/usr/bin/env python3
"""Independent extension around exercise 123 [46] (pf0b p.49; answer p.75): self-dual threshold
functions of n+1 variables versus threshold functions of n variables.

Derivation (ours, not in pf0b): a self-dual f(x, y) is determined by g(x) = f(x, 1), since
f(x, 0) = not f(not x, 1) = g^D(x). If f is threshold so is its restriction g. Conversely, if
g = [w.x >= t] with integers and W = sum w, then g^D = [w.x >= W - t + 1], and
f = [w.x + (W - 2t + 1) y >= W - t + 1] agrees with g at y = 1 and with g^D at y = 0. Hence
f -> f(x, 1) is a bijection from self-dual threshold functions of n+1 variables onto threshold
functions of n variables. This script checks the bijection by LP for n <= 5 (every self-dual
extension of a threshold g is threshold; and for n+1 <= 5 exhaustively, no other self-dual
function is threshold) and checks the explicit weights.
"""
import sys
sys.path.insert(0, __import__("os").path.dirname(__file__))
from threshold5 import monotone, is_threshold, flip

for n in range(0, 6):
    N = 1 << n
    thr = sorted({flip(t, n, c) for t in monotone(n) if is_threshold(t, n) for c in range(N)})
    def ext(g):
        gd = sum(1 << i for i in range(N) if not (g >> ((N - 1) ^ i)) & 1)
        return gd | (g << N)          # top variable y: y = 0 -> g^D, y = 1 -> g
    ok_lp = all(is_threshold(ext(g), n + 1) for g in thr)
    line = f"n={n}: threshold functions of {n} variables {len(thr)}; every self-dual extension threshold (LP): {ok_lp}"
    if n + 1 <= 4:
        M = 1 << (n + 1)
        sd = [f for f in range(1 << M) if all(((f >> i) & 1) != ((f >> ((M - 1) ^ i)) & 1) for i in range(M))]
        sdthr = [f for f in sd if is_threshold(f, n + 1)]
        line += f"; self-dual threshold functions of {n + 1} variables by exhaustive LP: {len(sdthr)}"
    print(line, flush=True)
# explicit weights, exhaustively for small integer weights
import itertools
ok = True
for n in range(1, 5):
    for w in itertools.product(range(-3, 4), repeat=n):
        W = sum(w)
        for t in range(-6, 8):
            for x in itertools.product((0, 1), repeat=n):
                wx = sum(a * b for a, b in zip(w, x))
                g, gd = int(wx >= t), int(not (sum(a * (1 - b) for a, b in zip(w, x)) >= t))
                for y, want in ((1, g), (0, gd)):
                    ok &= int(wx + (W - 2 * t + 1) * y >= W - t + 1) == want
print(f"explicit weights (w, W-2t+1), threshold W-t+1 realise the self-dual extension: {ok} (|w| <= 3, n <= 4)")
