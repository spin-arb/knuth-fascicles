"""Second reading: the 1764/868 trace, the gcd(-L, 2^(W-2)) example and the existence of
lcm overflow after a representable gcd, for W = 32 and 64 (Java int/long)."""
from math import gcd
def odd(z):
    while z % 2 == 0: z //= 2
    return z
def v2(z):
    c = 0
    while z % 2 == 0: z //= 2; c += 1
    return c
x, y = 1764, 868
s = min(v2(x), v2(y)); x, y = odd(x), odd(y)
trace = [(x, y)]
while x != y:
    big, small = max(x, y), min(x, y)
    x, y = odd(big - small), small
    trace.append((x, y))
print("1764,868: s=%d, pairs %s, result %d, math.gcd %d" % (s, trace, 2**s * x, gcd(1764, 868)))
for W in (32, 64):
    L = 2**(W-1)
    print("W=%d gcd(-L, 2^(W-2)) = %d = 2^(W-2): %s" % (W, gcd(-L, 2**(W-2)), gcd(-L, 2**(W-2)) == 2**(W-2)))
    p, q = 2**(W//2) + 1, 2**(W//2) - 1   # coprime odd pair, gcd representable
    l = abs((p // gcd(p, q)) * q)
    print("W=%d lcm(%d,%d)=%d exceeds L-1: %s (gcd=%d representable)" % (W, p, q, l, l > L - 1, gcd(p, q)))
