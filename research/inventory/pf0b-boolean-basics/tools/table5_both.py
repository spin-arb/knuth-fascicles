#!/usr/bin/env python3
"""Table 5 'both' row (pf0b p.33) at n <= 5: the class 'monotone and self-dual' is not closed under
complementing variables, so its Table 5 count must be the number of NPN orbits that MEET the class
(boolcount.c's canonical test, which needs the canonical member inside the class, gives 0 at n=5).
Also computed: NPN orbits of self-dual threshold functions, a class that is closed under the group.
"""
import sys
sys.path.insert(0, __import__("os").path.dirname(__file__))
from tables_small import transforms, self_dual, monotone, threshold_lp
from threshold5 import monotone as mono_list

PR = [0, 1, 1, 2, 3, 7]
for n in range(0, 6):
    T = transforms(n, True)
    full = (1 << (1 << n)) - 1
    def orbit(t):
        o = set()
        for m in T:
            u = sum(1 << m[i] for i in range(1 << n) if (t >> i) & 1)
            o |= {u, u ^ full}
        return frozenset(o)
    ms = [t for t in mono_list(n) if self_dual(t, n)]
    meet = {orbit(t) for t in ms}
    sdthr = {orbit(t) for t in ms if threshold_lp(t, n)}   # every SD threshold fn is NPN-equivalent to a monotone one
    print(f"n={n}: monotone self-dual {len(ms)}; NPN orbits meeting them {len(meet)}; "
          f"NPN orbits of self-dual threshold functions {len(sdthr)}; printed {PR[n]}")


def n6():
    """n = 6: the two readings differ. A monotone f and f with some variables complemented are both
    monotone only if those variables are inessential, so NPN orbits meeting the monotone self-dual
    class correspond to S6 orbits of it (30 in Table 4); self-dual threshold classes are fewer."""
    n = 6
    m5 = mono_list(5)
    dual5 = lambda t: sum(1 << i for i in range(32) if not (t >> (31 ^ i)) & 1)
    ms = [f0 | (dual5(f0) << 32) for f0 in m5 if f0 & ~dual5(f0) == 0]
    assert len(ms) == 2646 and all(self_dual(t, 6) for t in ms[:50])
    T = transforms(6, False)
    def canon(t):
        return min(sum(1 << m[i] for i in range(64) if (t >> i) & 1) for m in T)
    perm_orbits = {canon(t) for t in ms}
    thr = [t for t in ms if threshold_lp(t, 6)]
    thr_orbits = {canon(t) for t in thr}
    print(f"n=6: monotone self-dual {len(ms)}, S6 orbits {len(perm_orbits)} (Table 4 prints 30); "
          f"of them threshold {len(thr)} in {len(thr_orbits)} S6 orbits = NPN orbits of self-dual threshold "
          f"functions (Table 5 prints 21)")


n6()
