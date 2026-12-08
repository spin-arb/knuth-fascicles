# Program P (v1f1 p.33) steps P1-P8, lines 19-33: mems and oops by Table 1 (p.20, p.22)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from progp import run
prime, c = run()
d, s, p4, to4, to2, p8 = c['div'], c['p2'], c['p4'], c['p6_to_p4'], c['p7_to_p2'], c['p8']
o = 2 + s + s + (s - 1 + 3)              # 19,20 SET; 21 STWU; 22 INCL; 23 BZ (taken once)
o += p4 + p4                              # 24 INCL; 25 SET
o += d + 60 * d + d                       # 26 LDWU; 27 DIV; 28 GET
o += (d - to4) + 3 * to4                  # 29 BZ, taken (mispredicted) to4 times
o += (d - to4) + (p8 + 3 * to2)           # 30 CMP; 31 BNP
o += p8 + p8                              # 32 INCL; 33 JMP
print('P1-P8: counts', c)
print('P1-P8: mems', s + d, 'oops', o)
print('prime[50] =', prime[50], 'prime[500] =', prime[500])
