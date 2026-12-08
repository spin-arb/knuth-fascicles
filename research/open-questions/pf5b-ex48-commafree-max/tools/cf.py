#!/usr/bin/env python3
"""Commafree codes: checker, cycle classes and SAT encodings.

A set C of words of length n over {0..m-1} is commafree when no codeword
occurs at an interior offset 0 < i < n of a concatenation xy with x, y in C
(x = y allowed).  Words are tuples of ints.
"""
import itertools


def aperiodic_words(m, n):
    out = []
    for w in itertools.product(range(m), repeat=n):
        if all(w[d:] + w[:d] != w for d in range(1, n)):
            out.append(w)
    return out


def cycle_class(w):
    return min(w[d:] + w[:d] for d in range(len(w)))


def is_commafree(code):
    """Direct definition, independent of the SAT encodings."""
    code = [tuple(w) for w in code]
    s = set(code)
    if len(s) != len(code):
        return False, "duplicate"
    n = len(code[0])
    if any(len(w) != n for w in code):
        return False, "lengths"
    for x in code:
        for y in code:
            xy = x + y
            for i in range(1, n):
                if xy[i:i + n] in s:
                    return False, (x, y, i)
    return True, None


def fmt(w):
    return "".join("0123456789abcdefghijklmnopqrstuvwxyz"[c] for c in w)


def parse(t):
    return tuple(int(ch, 36) for ch in t)


def build(m, n, encoding="presuf"):
    """Return (clauses, var_of_word, class_vars, words, top).

    class_vars[k] is a variable true iff class k is represented.
    """
    words = aperiodic_words(m, n)
    var = {w: i + 1 for i, w in enumerate(words)}
    top = len(words)
    cls = {}
    for w in words:
        cls.setdefault(cycle_class(w), []).append(w)
    clauses = []
    classes = sorted(cls)
    cvar = []
    for c in classes:
        top += 1
        cv = top
        cvar.append(cv)
        members = [var[w] for w in cls[c]]
        clauses.append([-cv] + members)          # cv -> some member
        for a in members:
            clauses.append([-a, cv])             # member -> cv
        for a, b in itertools.combinations(members, 2):
            clauses.append([-a, -b])             # at most one (also implied)
    if encoding == "direct":
        for x in words:
            for y in words:
                xy = x + y
                for i in range(1, n):
                    z = xy[i:i + n]
                    if z in var:
                        clauses.append(sorted({-var[x], -var[y], -var[z]}))
    else:
        # S[s]: some codeword has proper suffix s; P[p]: some codeword has proper prefix p.
        S, P = {}, {}

        def sv(t):
            nonlocal top
            if t not in S:
                top += 1
                S[t] = top
            return S[t]

        def pv(t):
            nonlocal top
            if t not in P:
                top += 1
                P[t] = top
            return P[t]

        for w in words:
            for i in range(1, n):
                clauses.append([-var[w], sv(w[i:])])   # suffix of length n-i
                clauses.append([-var[w], pv(w[:i])])   # prefix of length i
        for z in words:
            for i in range(1, n):
                # z straddles x|y with z[:n-i] a suffix of x and z[n-i:] a prefix of y
                s, p = z[:n - i], z[n - i:]
                clauses.append([-var[z], -S[s] if s in S else -sv(s), -P[p] if p in P else -pv(p)])
    return clauses, var, cvar, words, top
