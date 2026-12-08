"""Second reading: the worked examples of the division-estimate records."""
def digits(x, b, k):
    return [(x // b**i) % b for i in range(k)]          # little-endian
def est(u, v, b, n):
    ud, vd = digits(u, b, n + 1), digits(v, b, n)
    h = (ud[n] * b + ud[n-1]) // vd[n-1]
    H = (ud[n] * b * b + ud[n-1] * b + ud[n-2]) // (vd[n-1] * b + vd[n-2])
    return ud, vd, u // v, u % v, h, H
for (u, v, b, n) in [(189, 19, 10, 2), (45, 16, 3, 3)]:
    ud, vd, q, r, h, H = est(u, v, b, n)
    print(f"b={b} n={n} u={u} digits(u, high first)={ud[::-1]} v={v} digits(v)={vd[::-1]} u<b*v:{u < b*v}"
          f" q={q} r={r} h={h} (h-q={h-q}) H={H} (H-q={H-q}) R=u-H*v={u-H*v} -> {u-H*v+v if u-H*v<0 else u-H*v}"
          f" v_(n-1)={vd[n-1]} v_1={vd[1]} (b-1)/2={(b-1)/2} normalized={vd[n-1] >= b//2}")
