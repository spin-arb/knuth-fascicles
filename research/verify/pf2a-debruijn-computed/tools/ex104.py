"""Exercise 104 (pf2a p.38, answer p.61): which of the 5757 five-letter SGB words are prime?

Three methods, all required to agree: (1) Definition P (pf2a p.25): nonempty and strictly
less than every proper suffix; (2) strictly less than every nontrivial cyclic shift;
(3) a one-pass first-factor scan (as in answer 106's B4-B5): prime iff the first prime
factor is the whole word.
usage: python3 -I ex104.py sgb-words.txt
"""
import sys


def prime_by_rotation(w):
    return all(w < w[i:] + w[:i] for i in range(1, len(w)))


def first_factor_len(w):
    # one pass: j = period of the longest prime-power-like prefix
    j, k = 1, 1
    while k < len(w):
        a, b = w[k - j], w[k]
        if a > b:
            break
        if a < b:
            j = k + 1
        k += 1
    return j, k


def prime_by_factorisation(w):
    j, k = first_factor_len(w)
    return j == len(w)


words = [l.strip() for l in open(sys.argv[1]) if l.strip()]
assert all(len(w) == 5 for w in words)
p0 = [w for w in words if all(w < w[i:] for i in range(1, len(w)))]
p1 = [w for w in words if prime_by_rotation(w)]
assert p0 == p1, "suffix and rotation definitions disagree"
p2 = [w for w in words if prime_by_factorisation(w)]
assert p1 == p2, "methods disagree"
non = sorted(w for w in words if not prime_by_rotation(w))
pr = sorted(p1)
print(f"words\t{len(words)}")
print(f"distinct\t{len(set(words))}")
print(f"primes\t{len(pr)}")
print(f"nonprimes\t{len(non)}")
print(f"smallest_nonprimes\t{' '.join(non[:3])}")
print(f"largest_primes\t{' '.join(pr[-3:])}")
print(f"methods_agree\t{int(p0 == p1 == p2)}")
