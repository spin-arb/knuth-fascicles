"""Append this second reading's verdict to the evidence of each provisional item/relation
of the six records (one TOML line per item). Standing is not changed: see README standing rule."""
import sys, re
R = "second reading 2026-12-08 agrees (research/verify/v2-arithmetic-second-reader)"
A = "Apache file re-read at the cited lines (bytes and SHA-256 match the registry)"
G = "own exhaustive model of the Java for all signed w-bit pairs, w=4..14 (data/gcdw-output.txt)"
Q = "own exhaustive search, b=2..15 with n=2,3 and n up to 13 for small b, 486379564 (u,v) cases (data/qhat-output-n3.txt)"
E = "errata 2.271-2.272 cluster re-read in sources/knuth/errata/err2.textxt"
notes = {
 'binary-gcd-algorithm': [
  f"{R}: {A} (identifies the algorithm with Knuth 4.5.2 Algorithm B at lines 39-42, 113-116); {G}",
  f"{R}: {A}; {G}: overflow occurs for exactly the three listed pairs, (0,0) alone returns 0",
  f"{R}: {A}; {G}: replacement of the larger magnitude by the odd part of the difference matches the Java trace step by step",
  f"{R}: {G}: a,b negative odd and 2^s*gcd(-a,-b)=gcd(|p|,|q|) at every iteration",
  f"{R}: {G}: ctz(-z)=v2(z) for every 0<z<=2^(w-1)",
  f"{R}: {A} (lines 93-95, 177-178); {G}",
  f"{R}: {G}: no zero reaches a trailing-zero shift; restoring 2^s gives the gcd",
  f"{R}: {G}: 0<z<x/2 and the operand product more than halves at every iteration",
  f"{R}: {G}: iterations < 2n for n-bit magnitudes (observed maximum w-2 for w-bit inputs, so the bound holds with room)",
  f"{R}: {G}: delta and -delta stay in signed w-bit range in every iteration",
  f"{R}: {A} (javadoc lines 45-51, 120-125; checks 104-107, 187-190); {G}; gcd(-2^(w-1),2^(w-2))=2^(w-2) for w=32,64 (data/gcd-examples.txt)",
  f"{R}: recomputed trace (441,217),(7,217),(105,7),(49,7),(21,7),(7,7) and 4*7=28 (data/gcd-examples.txt)",
  f"{R}: {A} (line 92; lines 166-175 including the benchmark comment at 170-173); {G}: both loop shapes return identical results",
 ],
 'greatest-common-divisor': [
  f"{R}: {A} (lines 39-40, 55-56)",
  f"{R}: {A} (lines 52-54, 59); {G}",
  f"{R}: {G} (invariant 2^s*gcd of odd parts)",
  f"{R}: {G}",
  f"{R}: {G} (each odd-subtraction step preserves the gcd)",
  f"{R}: {G}",
  f"{R}: {A} (lines 197, 216-219, 249-252); {G} for nonzero pairs; lcm(2^16+1,2^16-1) and lcm(2^32+1,2^32-1) exceed the int and long ranges with gcd 1 (data/gcd-examples.txt)",
 ],
 'multiple-precision-division': [
  f"{R}: {Q}: 0<=q<=b-1 and 0<=r<v in every case",
  f"{R}: {Q}: the capped subtract-and-correct loop ends at q and r in every case",
  f"{R}: {Q}",
  f"{R}: {E} (2.272 step D3 uses q-hat; that Algorithm D is the multiple-precision division algorithm is not stated in the freely available text, so not raised)",
  f"{R}: {E}; the errata give (3) but do not apply it to Algorithm D, so not raised",
 ],
 'leading-digit-quotient-estimate': [
  f"{R}: {Q}: q<=h in every case, normalized or not; errata 2.271 replacement proof of Theorem A assumes only v_(n-1)>0, but the statement of Theorem A is not in the freely available text",
  f"{R}: {Q}: h=floor(u/(a*b^(n-1))) in every case",
  f"{R}: {Q}: at most three corrections, two for even b",
  f"{R}: {Q}: h=b+2 occurs only with b odd and q=b-1",
  f"{R}: recomputed q=9, h=18 (data/qhat-examples.txt); {Q}: maximum unnormalized overestimate 15 in this range",
  f"{R}: {E} (2.272 step D3 uses q-hat; the algorithm's subject is not stated in the freely available text, so not raised)",
 ],
 'two-leading-digit-quotient-estimate': [
  f"{R}: {Q}: H=floor(u/(d*C)) and d>=b in every normalized case",
  f"{R}: {Q}: one correction always suffices",
  f"{R}: recomputed H=3, q=2, remainder -3 -> 13 (data/qhat-examples.txt)",
  f"{R}: {E}; the errata give (3) but do not apply it to Algorithm D, so not raised",
 ],
 'theorem-4-3-1b': [
  f"{R}: {E} (statement and proof print v_1, the proof's (v_1+1)b^(n-1) and v_1 b^(n-1) fit only the leading digit); {Q}: no even-b case exceeds q+2; every h=q+3 case has b odd, q=b-1 and v_(n-1)=(b-1)/2, while 639752 of 947364 such cases have the literal v_1 different from (b-1)/2; also h=q+3 never occurs for n=2 (needs b^(n-1)>=b+1)",
  f"{R}: {Q}: h<q+1+(q+1)/a in every case",
  f"{R}: recomputed q=2, r=13, h=5, v_2=1, v_1=2 (data/qhat-examples.txt)",
 ],
}
for f, ns in notes.items():
    p = f'inventory/concepts/{f}.toml'
    lines = open(p).read().split('\n'); k = 0
    for i, l in enumerate(lines):
        if 'standing = "provisional"' in l and ('kind =' in l or 'rel =' in l):
            m = re.search(r'evidence = "(.*)" \}', l); assert m, l
            assert R not in l
            lines[i] = l[:m.end(1)] + '; ' + ns[k] + l[m.end(1):]; k += 1
    assert k == len(ns), (f, k, len(ns))
    open(p, 'w').write('\n'.join(lines))
print('ok')
