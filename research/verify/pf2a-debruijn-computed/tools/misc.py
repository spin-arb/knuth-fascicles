"""Remaining computed claims of the pf2a 7.2.1.1 de Bruijn / prime-string records.

reproduce-and-verify--pf2a-debruijn-computed; no code shared with
research/inventory/debruijn-operative-readback. Each section prints TSV rows; a final 'summary'
row per section says whether every case agreed.
usage: python3 -I misc.py
"""
from itertools import product
from math import gcd


# ---------- strings (Definition P: prime = nonempty and less than all proper suffixes) ----------
def prime_suffix(s):
    return len(s) > 0 and all(s < s[i:] for i in range(1, len(s)))


def prime_rot(s):
    return len(s) > 0 and all(s < s[i:] + s[:i] for i in range(1, len(s)))


def n_ext(l, n):
    return [l[i % len(l)] for i in range(n)]


def mobius(n):
    r, d, k = 1, 2, n
    while d * d <= k:
        if k % d == 0:
            k //= d
            if k % d == 0:
                return 0
            r = -r
        d += 1
    return -r if k > 1 else r


def L(m, n):
    return sum(mobius(d) * m ** (n // d) for d in range(1, n + 1) if n % d == 0) // n


rows = []


def out(*f):
    print("\t".join(str(x) for x in f))


# ---------- Algorithm F literally (F1-F5), with work counters ----------
def alg_F(m, n):
    a = [-1] + [0] * n  # a0 = -1 sentinel
    j = 1
    visits, work = [], 0
    while True:
        visits.append((tuple(a[1:]), j))  # F2
        j = n  # F3
        while a[j] == m - 1:
            j -= 1
            work += 1
        if j == 0:  # F4
            break
        a[j] += 1
        for k in range(j + 1, n + 1):  # F5
            a[k] = a[k - j]
            work += 1
    return visits, work


def alg_B(m, n):
    """Answer 106 steps B1-B5 (renamed E1-E5 by err4f2.textxt:110)."""
    a = [None] + [m - 1] * n + [-1]  # B1: a_{n+1} = -1
    j = 1
    visits = []
    while True:
        visits.append((tuple(a[1:n + 1]), j))  # B2
        if a[j] == 0:  # B3
            break
        a[j] -= 1
        for k in range(j + 1, n + 1):
            a[k] = m - 1
        j, k = 1, 2  # B4
        while True:  # B5
            if a[k - j] > a[k]:
                break
            if a[k - j] < a[k]:
                j = k
            k += 1
    return visits


def preprime_brute(s, m):
    # Definition Q: a nonempty prefix of a prime (letters may exceed m-1): search primes over
    # {0..m} of length len(s)+1..len(s)+3 with prefix s
    n = len(s)
    for extra in range(1, 4):
        for tail in product(range(m + 1), repeat=extra):
            if prime_suffix(list(s) + list(tail)):
                return True
    return False


def section_F():
    ok_all = True
    out("section", "m", "n", "visits", "sum_L_le_n", "prime_and_ext_at_every_visit", "increasing",
        "preprime_set_equals_definitionQ", "shift_property", "B_is_reverse_of_F", "printed_61_32")
    for m, nmax in [(2, 9), (3, 6), (4, 4), (5, 3)]:
        for n in range(1, nmax + 1):
            vis, _ = alg_F(m, n)
            P = sum(L(m, j) for j in range(1, n + 1))
            inv = all(prime_suffix(list(s[:j])) and list(s) == n_ext(list(s[:j]), n) for s, j in vis)
            inc = all(vis[i][0] < vis[i + 1][0] for i in range(len(vis) - 1))
            if m ** n <= 1024:
                allpp = {t for t in product(range(m), repeat=n) if preprime_brute(t, m)}
                dq = int(allpp == {s for s, _ in vis})
            else:
                dq = "-"
            # after a1 rises from 0 to 1: the rest is the (m-1)-ary run shifted up by 1
            if m >= 3:
                tail = [tuple(x - 1 for x in s) for s, j in vis if s[0] >= 1]
                ref = [s for s, j in alg_F(m - 1, n)[0]]
                sh = int(tail == ref)
            else:
                sh = "-"
            rev = int(alg_B(m, n) == vis[::-1])
            p61 = int(len(vis) == 32) if (m, n) == (3, 4) else "-"
            good = len(vis) == P and inv and inc and dq in (1, "-") and sh in (1, "-") and rev and p61 in (1, "-")
            ok_all &= bool(good)
            out("F", m, n, len(vis), P, int(inv), int(inc), dq, sh, rev, p61)
    out("F", "summary", int(ok_all))


def section_F_cost():
    ok_all = True
    out("section", "m", "n", "P_exact", "P/(m^(n+1)/((m-1)n))", "work_formula", "work_simulated",
        "work/(m^(n+1)/((m-1)^2 n))", "work_per_visit", "1/(m-1)")
    for m in (2, 3, 4):
        for n in (4, 8, 12, 16, 24, 32, 48, 64, 128, 256):
            P = sum(L(m, j) for j in range(1, n + 1))
            W = n * P - sum(j * L(m, j) for j in range(1, n + 1))
            sim = "-"
            if m ** n <= 70000:
                _, w = alg_F(m, n)
                sim = w
                # simulated F3 decrements plus F5 assignments: each loop costs n - j for every
                # prime of length j reached at F4 (all primes but the initial 0), plus the final
                # F3 scan of n steps down to j = 0; so w = 2 (W - (n - 1)) + n
                ok_all &= (w == 2 * (W - (n - 1)) + n)
            out("Fcost", m, n, P, f"{P / (m ** (n + 1) / ((m - 1) * n)):.6f}", W, sim,
                f"{W / (m ** (n + 1) / ((m - 1) ** 2 * n)):.6f}", f"{W / P:.6f}", f"{1 / (m - 1):.6f}")
    out("Fcost", "summary", int(ok_all))


# ---------- de Bruijn counts: Algorithm S over every f, and Hamiltonian-cycle enumeration ----------
def alg_S_valid(f, m, n, closed):
    N = m ** n
    win = (0,) * n
    seen = {win}
    for k in range(1, N):
        nxt = f[win]
        win = win[1:] + (nxt,)
        if win in seen:
            return False
        seen.add(win)
    if closed:
        return win[1:] + (f[win],) == (0,) * n
    return True


def count_by_S(m, n, closed):
    # closed = False: f valid for Algorithm S as literally stated (m^n distinct visits);
    # closed = True: additionally f's value on the last visited window returns to 0^n, i.e. f is
    # the successor function of a cycle (p.22: 'every function f that makes Algorithm S valid
    # corresponds to a cycle')
    tuples = list(product(range(m), repeat=n))
    c = 0
    for vals in product(range(m), repeat=len(tuples)):
        f = dict(zip(tuples, vals))
        if alg_S_valid(f, m, n, closed):
            c += 1
    return c


def count_cycles(m, n):
    # number of cyclic sequences of length m^n containing every n-tuple, by depth-first search
    # over sequences starting with n zeros (each cycle has exactly one such rotation)
    N = m ** n
    seen = set()
    seq = [0] * n
    seen.add(tuple(seq))
    count = 0

    def dfs():
        nonlocal count
        if len(seen) == N:
            # closing windows must be new too (they wrap round)
            ext = seq + seq[: n - 1]
            ws = {tuple(ext[i:i + n]) for i in range(N)}
            if len(ws) == N:
                count += 1
            return
        for d in range(m):
            w = tuple(seq[len(seq) - n + 1:] + [d]) if n > 1 else (d,)
            if w not in seen:
                seen.add(w)
                seq.append(d)
                dfs()
                seq.pop()
                seen.discard(w)

    dfs()
    return count


def fact(k):
    r = 1
    for i in range(2, k + 1):
        r *= i
    return r


def section_count():
    ok_all = True
    out("section", "m", "n", "formula", "by_alg_S_closed_f", "by_alg_S_literal_f", "literal_over_formula", "by_cycle_search", "agree")
    for m, n in [(2, 1), (2, 2), (2, 3), (2, 4), (3, 1), (3, 2), (4, 1), (5, 1), (2, 5), (4, 2), (6, 1), (3, 3)]:
        formula = fact(m) ** (m ** (n - 1)) // m ** n
        small = m ** (m ** n) <= 70000
        byS = count_by_S(m, n, True) if small else "-"
        byL = count_by_S(m, n, False) if small else "-"
        ratio = byL // formula if small else "-"
        byC = count_cycles(m, n)
        ag = byC == formula and byS in (formula, "-") and ratio in (m, "-")
        ok_all &= ag
        out("count", m, n, formula, byS, byL, ratio, byC, int(ag))
    out("count", "summary", int(ok_all))


# ---------- answer 95(a): interleaving ----------
def min_period(seq):
    L_ = len(seq)
    for p in range(1, L_ + 1):
        if L_ % p == 0 and all(seq[i] == seq[i % p] for i in range(L_)):
            return p


def section_interleave():
    ok_all, cases = True, 0
    for p in range(1, 7):
        for q in range(1, 7):
            for a in product(range(2), repeat=p):
                if min_period(list(a)) != p:
                    continue
                for b in product(range(2), repeat=q):
                    if min_period(list(b)) != q:
                        continue
                    T = 2 * p * q
                    c = []
                    for k in range(p * q):
                        c += [a[k % p], b[k % q]]
                    r = min_period(c)
                    claim = (gcd(p, q) == 2) or (p == q == 1 and a[0] == b[0])
                    ok_all &= ((r == p * q) == claim)
                    cases += 1
    out("section", "pairs_tested", "period_pq_iff_gcd2_or_trivial")
    out("interleave", cases, int(ok_all))


# ---------- (54) and (55) ----------
def base54(m):
    seq = [0]
    for k in range(1, m):
        for j in range(k):
            seq += [j, k]
        seq.append(k)
    return seq


def is_db(seq, m, n):
    N = m ** n
    if len(seq) != N:
        return False
    ext = seq + seq[: n - 1]
    return len({tuple(ext[i:i + n]) for i in range(N)}) == N


def phi(k):
    r, d, x = k, 2, k
    while d * d <= x:
        if x % d == 0:
            while x % d == 0:
                x //= d
            r -= r // d
        d += 1
    if x > 1:
        r -= r // x
    return r


def section_54_55():
    ok = True
    s5 = "".join(map(str, base54(5)[:25]))
    out("section", "check", "value")
    out("54", "m5_first25", s5, int(s5 == "0011021220313233041424344"))
    ok &= s5 == "0011021220313233041424344"
    for m in range(2, 13):
        good = is_db(base54(m)[: m * m], m, 2)
        ok &= good
        out("54", f"m{m}_debruijn", int(good))
    out("54", "summary", int(ok))
    ok = True
    out("section", "m", "n", "valid_coefficient_vectors", "phi(m^n-1)/n", "agree")
    for m, n in [(2, 2), (2, 3), (2, 4), (2, 5), (2, 6), (2, 7), (2, 8), (2, 9), (2, 10), (3, 2), (3, 3), (3, 4), (3, 5), (5, 2), (5, 3), (7, 2), (11, 2)]:
        N = m ** n
        cnt = 0
        for c in product(range(m), repeat=n):
            # (55): f(x1..xn) = 1 if all zero; 0 if (1,0,...,0); else sum c_i x_i mod m;
            # x1 = oldest digit of the window
            win = [0] * n
            seen = {tuple(win)}
            okc = True
            for _ in range(N - 1):
                if all(v == 0 for v in win):
                    nxt = c[0]  # (55): the all-zero window yields c1 (glyph lost in the text layer)
                elif win[0] == 1 and all(v == 0 for v in win[1:]):
                    nxt = 0
                else:
                    nxt = sum(ci * xi for ci, xi in zip(c, win)) % m
                win = win[1:] + [nxt]
                t = tuple(win)
                if t in seen:
                    okc = False
                    break
                seen.add(t)
            cnt += okc
        want = phi(N - 1) // n
        ok &= cnt == want
        out("55", m, n, cnt, want, int(cnt == want))
    out("55", "summary", int(ok))


# ---------- prime strings: (59), (60), answers 102-103, Theorem Q, Duval ----------
def cfl_brute(s):
    # factorisation into nonincreasing primes, by trying every split (unique by exercise 101)
    if not s:
        return [[]]
    res = []
    for i in range(1, len(s) + 1):
        if prime_suffix(s[:i]):
            for rest in cfl_brute(s[i:]):
                fs = [s[:i]] + rest
                if all(fs[k] >= fs[k + 1] for k in range(len(fs) - 1)):
                    res.append(fs)
    return res


def duval(s):
    # repeated first-factor search as in B4-B5: j = candidate length, compare s[k-j] with s[k]
    fs = []
    while s:
        j, k = 1, 1
        while k < len(s) and s[k - j] <= s[k]:
            if s[k - j] < s[k]:
                j = k + 1
            k += 1
        reps = k // j
        fs += [s[:j]] * reps
        s = s[reps * j:]
    return fs


def section_primes():
    ok = True
    out("section", "m", "n", "brute_primes", "formula60", "suffix_eq_rotation", "sum_dL_eq_m^n")
    for m, nmax in [(2, 14), (3, 9), (4, 7), (5, 5)]:
        for n in range(1, nmax + 1):
            bp, agree_def = 0, True
            for s in product(range(m), repeat=n):
                a, b = prime_suffix(s), prime_rot(s)
                agree_def &= a == b
                bp += a
            f60 = L(m, n)
            s59 = sum(d * L(m, d) for d in range(1, n + 1) if n % d == 0) == m ** n
            ok &= bp == f60 and agree_def and s59
            out("primes", m, n, bp, f60, int(agree_def), int(s59))
    # answer 102: 1/(1 - m z) = prod (1 - z^n)^(-L_m(n)), coefficients to z^16
    for m in (2, 3, 5):
        Nz = 16
        poly = [1] + [0] * Nz
        for n in range(1, Nz + 1):
            # multiply by (1 - z^n)^(-Ln) = sum_k C(Ln + k - 1, k) z^(kn)
            Ln = L(m, n)
            ser = [0] * (Nz + 1)
            c = 1
            for k in range(0, Nz // n + 1):
                if k > 0:
                    c = c * (Ln + k - 1) // k
                ser[k * n] = c
            poly = [sum(poly[i] * ser[e - i] for i in range(e + 1)) for e in range(Nz + 1)]
        g = poly == [m ** i for i in range(Nz + 1)]
        ok &= g
        out("primes", m, "genfn_to_z16", int(g))
    # answer 103: m + p L_m(p) = m^p for primes p
    f = all(m + p * L(m, p) == m ** p for m in range(2, 12) for p in (2, 3, 5, 7, 11, 13))
    ok &= f
    out("primes", "fermat_m+pL=m^p", "m2..11,p<=13", int(f))
    # Theorem Q: preprimes of length n <-> primes of length <= n, each the n-extension of a unique prime
    tq = True
    for m, n in [(2, 8), (3, 5), (4, 4)]:
        pre = [s for s in product(range(m), repeat=n) if preprime_brute(s, m)]
        primes_le = [p for k in range(1, n + 1) for p in product(range(m), repeat=k) if prime_suffix(p)]
        ext = {}
        for p in primes_le:
            ext.setdefault(tuple(n_ext(list(p), n)), []).append(p)
        # every preprime arises from exactly one prime, and only preprimes arise
        tq &= sorted(ext) == sorted(pre) and all(len(v) == 1 for v in ext.values())
    ok &= tq
    out("primes", "theoremQ_bijection", "(2,8),(3,5),(4,4)", int(tq))
    # Duval vs brute factorisation, all ternary strings up to length 7 and binary up to 10
    dv = True
    for m, nmax in [(3, 7), (2, 10)]:
        for n in range(1, nmax + 1):
            for s in product(range(m), repeat=n):
                b = cfl_brute(list(s))
                dv &= len(b) == 1 and b[0] == duval(list(s))
    ok &= dv
    out("primes", "duval_eq_unique_brute_factorisation", "m3n<=7,m2n<=10", int(dv))
    out("primes", "summary", int(ok))


if __name__ == "__main__":
    section_F()
    print()
    section_F_cost()
    print()
    section_count()
    print()
    section_interleave()
    print()
    section_54_55()
    print()
    section_primes()
