# Program P (v1f1 p.34) steps P9-P11, lines 38-62: mems and oops by Table 1 (p.20, p.22)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from progp import run
prime, _ = run()
P = prime[1:]
D = sum(len(str(p)) for p in P)          # executions of the digit loop, lines 48-53
T = 5                                     # TRAP costs 5 oops in Table 1
o = 1 + T + 1 + 50 * (1 + 1 + T) + 500 * (1 + 1 + 1)
o += D * (60 + 1 + 1 + 1 + 1) + (D - 500) * 1 + 500 * 3
o += 500 * (1 + T + 1) + 450 * 1 + 50 * 3
o += 50 * (1 + T + 1) + 49 * 1 + 1 * 3 + T
m = 500 + 500 + D
print('P9-P11: digit-loop executions', D, 'mems', m, 'oops', o)
