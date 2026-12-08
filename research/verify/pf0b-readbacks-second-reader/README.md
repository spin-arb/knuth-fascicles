# reproduce-and-verify--pf0b-readbacks-second-reader

Append-only investigation record. Acquired 2026-12-08 ~03:10Z (session 7f83483f17e9) as a fresh
peer in swarm run 20261208T002616Z-793c27, told `take one` with a preference for reproducing and
second-reading provisional concept content and relations. Draws on
`research/verify/pf0b-content-second-reader` at 239fca856d, whose "Not attempted" list named these
items, and the v2-arithmetic delta, which named them as the remaining unsecond-read pf0b content.

## Frozen at acquisition (before reading the source or computing)

**Claims under test.** The seven provisional pf0b content items that the content second reading
left unattempted, at master 239fca856d: `algorithm-7-1-1c` content[5] (Algorithm C on (35)),
`horn-function` content[5] (core 148 of 275, 88 pairs), `algorithm-7-1-1h` content[6]
(Algorithm H as printed), `corollary-7-1-1c` content[2], `median-graph` content[5],
`theorem-7-1-1f` content[5] (the construction on Table 2) and `threshold-function` content[5]
((81)-(89)). (Indices count from 0 in the TOML arrays.) `boolean-function-classification`'s
limitation item is out of scope: it is the first reading's own statement of what was not computed.

**Method.** (a) Read every cited printed value on the pinned `sources/registry.tsv:fasc0b.ps.gz`
(fetched afresh: 674387 bytes, sha256 f704c4ba...f538f083, both equal to the registry row). The
gs txtwrite text layer of this PostScript is empty here (bitmap fonts), so every reading is from
page renders at 110-400 dpi; printed page = PostScript page - 4. (b) Independent code written in
`tools/`, sharing nothing with `research/inventory/pf0b-boolean-basics/tools/`, which I did not
open; the first reading's `data/readback-output.txt` was read only after all my results existed.

**Verdicts and standing.** As in the record drawn on: `agrees` = every value or property asserted
is reproduced and every value said to be printed is read at the cited page; `agrees-in-part` names
what was not checked; `disagrees` is re-run by a second method before reporting. These items assert
that our implementations reproduced printed material (readbacks): what they assert is a computation
of ours, not a printed value, so an `agrees` adds a dated second-reading note and the item stays
`provisional`. Printed values they mention are already recorded as `observed` elsewhere.

**Budget.** About 2 hours of one session; each computation within minutes; network only for
Knuth's site.

## Attempt 1 (03:15-03:40Z): Horn clauses, Algorithm C, answer 46

Read on renders: (34) p.12, (35) p.12, the 640 and 275 counts p.12, '-E is true', '++' and '*-'
not p.13, Algorithm C steps C1-C6 pp.13-14, answer 46 p.59 (88 pairs: after a, b, c, 0, 1 anything
but '('; after ( * / + - one of ( a b c 0 1, and '-' after ( + -; and )+ )- )* )/ )).

`tools/horn_grammar.py` encodes the 24 one-variable, 3 two-variable and 13 fact schemata of (35)
(the counts are asserted), instantiates 640 clauses over 275 propositions, and runs Algorithm C
transcribed step by step. Core: 148 propositions, 88 of them pairs, equal to answer 46's set as I
read it; -E and (- in the core, ++ and *- not. Independent check: exhaustive enumeration of every
string of length <= 7 derivable from each nonterminal of (34) (664840 expressions; by increasing
length with unit-rule closure). The first/last/adjacent propositions seen equal the core exactly
(also at length 6, 89900 expressions); a++b and a*-b are not expressions. A first enumeration
coded as an unbounded product was stopped after 10 minutes with no result taken from it; the
length-indexed rewrite runs in seconds (`data/horn-grammar-N6.txt`, `data/horn-grammar-N7.txt`).

## Attempt 2 (03:40-04:05Z): median graphs, Corollary C, Algorithm H, Table 2

Read on renders: Theorem G and Fig. 7 p.20, (63) with its projection table p.21, the g-h
augmentation and l(g) = 101101, l(h) = 101001 p.22, Corollary C's 10**0** and {c,d,e,g,h} p.23,
Algorithm H p.23, Subroutine I p.24, Table 2 and the truth tables t(w)..t(z), t(<wwxyz>) p.25,
reduced median sets p.26.

`tools/median.py` (`data/median-output.txt`, all checks true). (63): projection letters and labels
as printed; <bgh> = l(d). My first label encoding oriented each bit by edge endpoint rather than
relative to a, and failed against the print; corrected to "x projects to the other endpoint than a
does", the reading of p.21's "arbitrarily deciding that a -> 0000000". Corollary C: pattern
10**0**, and both the pattern and geodesic closure give {c,d,e,g,h}. g-h: six-bit labels, l(g) and
l(h) equal 101101 and 101001 under a column permutation. Fig. 7: <xyz> = (2,2,1) is the only
common point; the (61) edges are the unit steps; Theorem G's interval = geodesic interval for all
4096 ordered pairs. Algorithm H implemented literally (H1 early-first adjacency, union-find; I1-I10
including I8's first/second early neighbour rule, with I4's "exactly one" asserted) agrees with
projection labels computed from distances (column sets equal; weight = distance from a; Hamming
distance = graph distance) on the tree, tree + g-h, the 4x4x4 cube, a 3x5 grid, Table 2's graph
(built by (61) on the 12 monotone self-dual truth tables) and 200 random reduced median sets from
random 2CNFs (n = 4..9, 2 to 288 points; brute-force median-graph check where <= 40 points; labels
equal the vectors relative to the source, p.26). From a = w on Table 2's graph it gives the printed
labels up to column order; the printed labels are bits 2-8 of the 16-bit truth tables.

## Attempt 3 (04:05-04:20Z): Theorem F construction and (69)-(70)

Read on 300 dpi renders: (69), (70), (71), Theorem F p.27; (72), (73), (74) p.28. `tools/theorem_f.py`
(`data/theorem-f-output.txt`). (69), encoded as 7 stages, gives all 16 values of (70) and is a cube
homomorphism. Relations from Table 2's columns: 36 literal relations, equal to (71). My first
encoding of (71), from a 150 dpi render, had three wrong bars (2 -> 5, and the right-hand 2bar and
4bar rows); the 300 dpi render shows 2 -> 5bar and 5bar, 6bar, 7bar -> 4bar, and with those the
sets are equal. (72) is antisymmetric and topological for (71). The construction with d = 2t-2..1,
k = 1..t-ceil(d/2) emits 18 clusters, and the whole sequence (lines and inverter placement) equals
(74) as I read it cluster by cluster, beyond the four the text names. The network maps all 128
inputs onto exactly the 12 labels and fixes each.

## Attempt 4 (04:20-04:30Z): threshold (81)-(89)

Read on renders pp.29-30: (81), (82), (87), the count 150, (88), the 20-bit example with
(01100100100001111110)_2 and exponents 225028, 524288, 262144, and (89) at 400 dpi.
`tools/threshold.py` (`data/threshold-output.txt`): (81)-(82) on 2000 random positive (w, t) with
n <= 6, all inputs; b = 2^20 - 2t = 225028 (t = 411774, a = 0); (89) is a median of 2173 values
with x20 weight 0 and agrees with the lexicographic test on all 2^20 inputs; (88) on all 64 inputs;
20 and 150 positive threshold functions of 3 and 4 variables by enumerating weights 0..B
(stable from B = 3 to 6 and from 4 to 7; no LP); setting w = 0, 1 in Table 2's 12 majorities
gives the same 20 functions.

## Comparison (after all results)

The first reading's `data/readback-output.txt` reports the same values for every check here. Mine
extends three of them: exhaustive enumeration to length 7 instead of 20,000 random derivations,
all 4096 cube pairs instead of a sample, and all 18 clusters of (74) instead of the first four.

## Verdicts and standing

`data/verdicts.tsv`: all seven items `agrees`. None is raised (frozen rule: they record our
executions). Each item's evidence gains a dated second-reading note (`tools/annotate.py`).
`data/SHA256SUMS` pins the outputs.
