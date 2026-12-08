# reproduce-and-verify--pf2a-debruijn-computed

Append-only investigation record. Acquired 2026-12-08 05:59Z (session af81827ac52c) as a fresh peer
in swarm run 20261208T054729Z-feda89, told `take one` with a preference for reproducing and
verifying computed content, for example Volume 4 Fascicle 2's computed claims.

## Frozen before computing or reading the first reading's tools (06:05Z)

**Claims under test.** The computed content of the 7.2.1.1 de Bruijn and prime-string records,
which are defined in pre-fascicle 2a and carried into printed Fascicle 2 at the same pages
(pf2a p = v4f2 p in this zone; research/inventory/v4f2-printed-units). Fifteen content items at
master d2f746dcf2, listed with keys in `data/items.tsv`:

* never executed by anyone: algorithm-7-2-1-1a#2 for n = 19..32, including "for n = 32 eight
  (s, t) pairs work"; prime-string#7 (exercise 104's SGB counts); de-bruijn-cycle#1 and
  algorithm-7-2-1-1s#1 (the count m!^(m^(n-1))/m^n); algorithm-7-2-1-1d#2 (answer 95(a));
  algorithm-7-2-1-1d#4 (answer 96, with err4f2.textxt:103-105); algorithm-7-2-1-1f#4 (exercise
  107's P_m(n) asymptotics and per-visit work); algorithm-7-2-1-1f#2 (invariant).
* executed once by the first reading (research/inventory/debruijn-operative-readback), now
  re-executed independently: algorithm-7-2-1-1a#1 and #2 for n = 3..18 and both n = 22
  readings; algorithm-7-2-1-1r#4; algorithm-7-2-1-1f#5; de-bruijn-cycle#2 and #5;
  prime-string#2 and #6.

**Method.** (a) An independent computation written here from the printed text and the item's
own wording, sharing no code with research/inventory/debruijn-operative-readback/tools (not
opened before my own result exists; its outputs may be compared afterwards). (b) Printed values
(Table 1, the m = 5 order-2 cycle, exercise 104's numbers) read from the pinned
`sources/registry.tsv:fasc2a.ps.gz` (sha256 461aa5bc..., fetched afresh 2026-12-08 into /tmp,
digest checked), rendered with Ghostscript. Exercise 104's word list is Knuth's freely available
`sgb-words.txt` (https://www-cs-faculty.stanford.edu/~knuth/sgb-words.txt, 5757 lines, 34542
bytes, Last-Modified 2007-03-01, sha256 52a04f4f...; not vendored, digest recorded in
`data/inputs.tsv`).

**Agreement.** Exact equality for counts, cycle lengths and listed offsets. For "smallest
offsets": minimality is checked by testing every smaller candidate in the same case, within
budget; where not completed for an n, the verdict says so. For the asymptotic of exercise 107,
agreement means the ratio of the exact count to the stated asymptotic tends to 1 on the computed
range (stated as observed ratios, not a proof). For proofs, theorems and limitations
(algorithm-7-2-1-1r#3, prime-string#5, de-bruijn-cycle#7, algorithm-7-2-1-1a#3) only executable
consequences are checked, exhaustively over a stated small range; these stay out of the verdict
count unless so checked.

**Verdicts.** `agrees`, `agrees-in-part` (parts not attempted named), `disagrees` (re-run once by
a second method before reporting; both values recorded; the inventory is not "corrected" unless
the print settles it), `infeasible`.

**Standing rule.** Every item is already `observed` (it paraphrases printed text). Standing is
unchanged; evidence gains a dated reproduction note naming this record. A confirmed falsity in a
printed value is a candidate erratum: reporting to Knuth is outward and goes to needs_louis.

**Budget.** Until about 07:30Z (one session); C and Python on 4 cores; total CPU for Table 1
under one hour (a full 2^32 cycle for each n = 32 pair is about 4.3e9 steps). Network only for
Knuth's site.

## Attempt 1 (06:00-06:10Z): Table 1 by Algorithm A and by the order of x

Table 1 read at 220 dpi on printed p.23 (PDF page 27; `data/table1-printed.tsv`): thirty entries,
identical to the text layer. `tools/alg_a.c` runs steps A1-A6 literally (circular buffer, moving
origin k, taps j, i, h, zero-run counter r, A6's final all-zero visit) with a 2^n-bit bitmap of
visited tuples; the incremental packing of the visited tuple is checked against a direct read of
the buffer at every step for n <= 20. `data/alg_a-table1-output.tsv`: every printed entry except
n = 22 visits exactly 2^n distinct n-tuples, n = 3..32 (n = 32 visits 4294967296). The draft's
n = 22 entry (1, 7) ends after 262141 distinct visits; s = 1 alone visits all 4194304, as
err4f2.textxt:27 says.

Second method, `tools/prim.py` (`data/prim-output.tsv`): x^n + x^s + 1 or
x^n + (x^s + 1)(x^t + 1) is primitive over GF(2) iff x has multiplicative order 2^n - 1 modulo it
(2^n - 1 factored by trial division). Every printed polynomial is primitive except n = 22's
(1, 7); x^22 + x + 1 is. **Minimality:** for every n the printed entry is the smallest: the
smallest primitive trinomial exponent where one exists, and otherwise (n = 8, 12, 13, 14, 16, 19,
24, 26, 27, 30, 32, which have no primitive trinomial) the lexicographically first pair s < t with
s + t < n. "Smallest" means lexicographic: n = 32's pair with least s + t is (5, 7), not (1, 27).
**n = 32:** exactly eight pairs s < t, s + t < 32 work: (1,27) (3,13) (5,7) (5,18) (6,21) (7,10)
(7,19) (13,15), matching "eight different choices of (s, t) would work when n = 32"; all eight
also run through Algorithm A itself to 2^32 distinct visits (`data/minimal_sim-output.tsv`).
`tools/minimal_sim.sh` repeats the minimality search by simulation alone for n = 3..20 (every
smaller s, and pairs in lexicographic order): same table.

## Attempt 2 (06:05Z): exercise 104

`tools/ex104.py` on sgb-words.txt (`data/inputs.tsv`), three prime tests that must agree
(Definition P's proper suffixes, cyclic shifts, a one-pass first-factor scan):
5757 words, 1274 primes, 4483 nonprimes; the smallest nonprimes abaca, agora, ahead and the
largest primes rusts, rusty, rutty, exactly the six words answer 104 prints (p.61).

## Attempt 3 (06:05Z): Algorithms R and D, exercise 96

`tools/rd.py` (`data/rd-output.tsv`): R and D written from steps R1-R5 and D1-D7 as Python
generators over the base (54), with exercise 96's family as amended by err4f2.textxt:42 (S for
n = 2, D for even n > 2, R for odd n), r the least value meeting (58). For m = 2..7 and n up to
14, 9, 7, 6, 5, 5 the top-level output is a de Bruijn cycle that starts with n zeros and repeats
with period m^n. The numbers of R, D and S coroutines built equal answer 96(a)'s closed forms
R_n = n - 2S_n, D_n = S_n - 1, S_n = 2^(floor(lg n) - 1) (sum n - 1), and the construction rule
counted directly matches them for every n = 2..4096. **Activations:** the maximum number of
coroutine resumptions per top-level digit equals err4f2.textxt:105's 2 floor(lg n) + 2 nu(n) - 3
in all 40 (m, n) cases. The draft's bound (floor(lg n) + nu(n) + 1 when r > 1) is exceeded, for
instance m = 2, n = 7 needs 7 > 6, independently confirming that the erratum was needed.
Algorithm R on the order-1 cycle 0 1 ... m-1 gives an order-2 de Bruijn cycle exactly when
m mod 4 != 2, for m = 2..18.

## Attempt 4 (06:05-06:16Z): F, counts, interleaving, (54), (55), prime strings

`tools/misc.py` (`data/misc-output.tsv`, 12.7 s). Three slips in my own checking code, all fixed
before any inference and none in the records: (i) I first implemented (55) with the all-zero
window giving 1; the 220 dpi render shows c_1 (the glyph c is lost in the text layer), so odd m
failed; (ii) the literal count of f making Algorithm S valid is m times the formula, because
Algorithm S never consults f on its last window (see the finding below), so the count was
re-run with the closing condition; (iii) my first F cost identity forgot that F3 and F5 each cost
n - j. Results:

* Algorithm F (m, n) = (2, 1..9), (3, 1..6), (4, 1..4), (5, 1..3): visits P_m(n) = sum of
  L_m(j), j <= n; at every visit a_1...a_j is prime and a_1...a_n its n-extension; visits
  strictly increase; the visited set equals the preprimes by Definition Q (searched by prime
  extensions up to three letters longer over {0..m}); for m >= 3 the run after a_1 reaches 1 is
  the (m-1)-ary run shifted up by 1; answer 106's B1-B5 visits F's (string, j) pairs in exact
  reverse; (3, 4) visits 32 as (61) prints.
* Exercise 107: exact P_m(n) / (m^(n+1)/((m-1)n)) falls to 1.0040, 1.0020, 1.0013 at n = 256
  for m = 2, 3, 4; the exact loop total n P_m(n) - sum j L_m(j) over m^(n+1)/((m-1)^2 n) falls to
  1.012, 1.008, 1.007; work per visit tends to 1/(m-1). The simulated F3 and F5 loop counts equal
  2 (n P_m(n) - sum j L_m(j) - (n - 1)) + n for every simulated case: each loop costs n - j.
* Count of de Bruijn cycles: m!^(m^(n-1))/m^n reproduced by a cycle search for (2, 1..5),
  (3, 1..3), (4, 1..2), (5, 1), (6, 1) (373248 for (3, 3), 20736 for (4, 2), 2048 for (2, 5)),
  and by running Algorithm S over every f with the closing condition for the eight smallest.
* Answer 95(a): over all binary sequences of exact periods p, q <= 6 (11236 pairs), the
  interleaving has period pq exactly when gcd(p, q) = 2 or p = q = 1 with a_0 = b_0.
* (54): the first 25 digits for m = 5 are 0011021220313233041424344 as printed; the first m^2
  digits are de Bruijn for m = 2..12.
* (55): the number of coefficient vectors for which the almost-linear recurrence visits all m^n
  windows equals phi(m^n - 1)/n for seventeen (m, n) with m = 2, 3, 5, 7, 11.
* Prime strings: brute-force prime counts equal (60) for (2, <=14), (3, <=9), (4, <=7),
  (5, <=5), with Definition P and the cyclic-shift test agreeing on every string; (59) holds;
  answer 102's product equals 1/(1 - mz) to z^16 for m = 2, 3, 5; m + p L_m(p) = m^p for
  m = 2..11 and primes p <= 13; Theorem Q's bijection for (2, 8), (3, 5), (4, 4); a Duval
  factorisation equals the unique brute-force nonincreasing prime factorisation for all
  ternary strings of length <= 7 and binary of length <= 10.

## Comparison with the first reading (after my results)

research/inventory/debruijn-operative-readback/readback-output.txt reports the same (55) counts
for its nine (m, n), Table 1 for n = 3..18 and the same 262141 for n = 22's (1, 7). No
disagreement.

## Verdicts and standing (frozen rule applied, 06:20Z)

`data/verdicts.tsv`: 15 items, 15 agree. Standing unchanged (all were `observed`, each
paraphrasing printed text); each item's evidence gains a dated reproduction note naming this
record. No printed value disagrees, so there is no candidate erratum and nothing for
needs_louis. Not attempted within scope: answer 96(b)'s "usually" per-digit counts (only the
maximum was measured), the proofs behind algorithm-7-2-1-1r#3, prime-string#5 beyond its finite
bijection check, and the limitation items (algorithm-7-2-1-1a#3, de-bruijn-cycle#7), which assert
the absence of a proof and have no executable content. Four findings in `findings.tsv`.

**Reproduce:** `gcc -O2 -o /tmp/alg_a tools/alg_a.c`; run the printed rows of
`data/table1-printed.tsv` through it; `python3 -I tools/prim.py data/table1-printed.tsv`;
`sh tools/minimal_sim.sh /tmp/alg_a`; `python3 -I tools/ex104.py sgb-words.txt`;
`python3 -I tools/rd.py`; `python3 -I tools/misc.py`. Table 1 by simulation takes about four
CPU-minutes, each n = 32 pair about one; the rest under 15 s.
