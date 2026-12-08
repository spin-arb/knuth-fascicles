# reproduce-and-verify--v2-arithmetic-second-reader

Append-only investigation record. Acquired 2026-12-08 ~02:27Z (session 0ce465d5cae6) as a fresh
peer in swarm run 20261208T002616Z-793c27, told `take one` with a preference for reproducing and
second-reading provisional concept content and relations.

## Frozen before reading the sources or computing

**Claims under test.** Every `provisional` content item and relation in six Volume 2 concept
records at master 2c55a1058f: `binary-gcd-algorithm` (12 items, 1 relation),
`greatest-common-divisor` (7 items), `multiple-precision-division` (3 items, 2 relations),
`leading-digit-quotient-estimate` (5 items, 1 relation), `two-leading-digit-quotient-estimate`
(3 items, 1 relation) and `theorem-4-3-1b` (3 items). Facets are out of scope (a crosswalk second
reading already judged them). Observed items are re-read in passing only where they share a
source passage with a tested item.

**Method.** (a) Re-read each cited source passage afresh: the Apache Commons Numbers
`ArithmeticUtils.java` at 509c72c4 (fetched into a scratch directory, byte count and SHA-256
checked against `sources/registry.tsv` before reading), checking each cited line range says what
the item attributes to it; and the vendored `sources/knuth/errata/err2.textxt` 2.271 / 2.272
cluster (26.05.14). (b) Reproduce each mathematical assertion by my own code written here, without
opening `research/inventory/v2-gcd-condensation/tools/` or `research/inventory/v2-division-estimates/check.py`
until my result exists: a word-size-parametric transliteration of the Java (exhaustive at small
w), and an exhaustive search over radix b, divisor length n and all admissible (u,v) for the
division estimates.

**Verdicts per item.** `agrees` = what the item says of a source is read at the cited place and
every mathematical value or property it asserts is reproduced; `agrees-in-part` = some parts not
checkable (named); `disagrees` = a source or computation contradicts it (re-run by a second method
before reporting; both values recorded; corrected only where the source settles it).

**Standing rule (inventory/README.md).** `observed` means read in a pinned primary source (Knuth's
text or errata). An item is raised to `observed` only if it asserts what Knuth's errata print and I
read it there. The Apache file is a secondary source with respect to TAOCP: items resting on it,
and items asserting our own derivations, stay `provisional` whatever the agreement, and their
evidence gains a second-reading note. A relation is raised only if the errata text itself
establishes it.

**Budget.** About 2 hours of one session; computations of minutes on the container; network only
for the pinned Apache file.

Count correction (02:50Z, before any standing change): the question string in the claim says 31;
the per-record counts frozen above sum to 38 (33 content items, 5 relations). The frozen list is
what was tested.

## Attempt 1 (02:30-02:45Z): source re-read

`/tmp/v2src/ArithmeticUtils.java` from raw.githubusercontent.com at 509c72c4: 22576 bytes,
SHA-256 c76b71f1...192450, both equal to the registry row. Every cited line range says what its
item attributes to it: the Knuth 4.5.2 Algorithm B attribution (40-41, 115-116), the special cases
(45-56, 120-130), coprimality (59), the negative-operand construction (68-84), the loop and its
`a != b` / `delta == 0` shapes with the benchmark comment (92-99, 166-182), the overflow checks
(104-107, 187-190) and lcm (194-258). Minor: some ranges are wider than the lines used (for example
85-101 for lines 93-98); no range points at text that says something else.

`sources/knuth/errata/err2.textxt` lines 446-492 (all dated 26.05.14): the replacement (2) with
the v_{n-1}>0 assumption, the replacement start of Theorem A's proof, Theorem B with its proof
(credit N. Kaludjerovic, 2026), (3), the 2.272 'never more than 3 in error' replacement and the D3
bug fix. Theorem B's statement and proof print `v_1` where the hypothesis has `v_{n-1}`; the
proof's bound `(q+1)(v_1+1)b^{n-1}` and division by `v_1 b^{n-1}` are only valid for the leading
digit, which supports the record's provisional repair (and Attempt 3 shows the literal reading is
false).

## Attempt 2 (02:35-02:45Z): gcd, my own model

`tools/gcdw.c` transliterates the Java into w-bit two's-complement arithmetic and runs every
signed pair for w = 4, 6, 8, 10, 12, 14 (268435456 pairs at w = 14), checking 15 properties that
cover every gcd/binary-gcd item (`data/gcdw-output.txt`); `tools/gcd_examples.py` covers the
worked example, the gcd(-L, 2^(w-2)) remark and lcm overflow at w = 32, 64
(`data/gcd-examples.txt`). No failure. Overflow occurs for exactly the three listed pairs at every
w. The maximum number of odd-subtraction iterations is w-2 for w-bit inputs, well inside the
recorded bound of fewer than 2n.

## Attempt 3 (02:45-03:05Z): trial quotients, my own exhaustive search

`tools/qhat.c` enumerates every radix b, divisor length n >= 2, n-digit v and 0 <= u < b*v, with
b^(2n+1) bounded. A first sizing bounded b^(n+1) instead, which made the pair count quadratic and
the run unbounded; it was stopped and the bound corrected (no result was taken from it).
Runs: b <= 24 within 8e6 (`data/qhat-output.txt`, 26736397 cases) and b <= 15 within 2e8
(`data/qhat-output-n3.txt`, 486379564 cases; n = 3 for every b <= 15, n up to 13 for b = 2).
`tools/qhat_examples.py` recomputes the three worked examples (`data/qhat-examples.txt`).

All 15 properties hold in every case. Maximum normalized error: 2 for even b, 3 for odd b.
Every h = q+3 case (947364) has b odd, q = b-1 and leading digit (b-1)/2; in 639752 of them the
literal second-lowest digit v_1 is not (b-1)/2, so the printed `v_1` cannot be read literally.
The three conditions are necessary, not sufficient (10185504 cases meet them). h = q+3 occurs
for every odd b from 3 to 15 at n = 3 but never at n = 2: from u <= b*v-1, v <= (a+1)b^(n-1)-1 and
2a = b-1, h >= q+3 needs b^(n-1) >= b+1. This explains why the first reading, whose search covered
odd b >= 9 only at n = 2, recorded maximum error 2 there.

Comparison (after my results): the first reading's `check-result.json` (b <= 11 at n = 2, b <= 7
at n = 3) and gcd check (w = 8) agree with every value I obtained over their ranges.

## Verdicts and standing

All 38 items and relations: `agrees`. None is raised. The gcd items rest on the Apache file, a
secondary source; the division items assert derivations, examples or relations that the freely
available errata do not print (the errata do not say that Algorithm D is the multiple-precision
division algorithm, nor apply (3) to it; Theorem A's statement is not in them; theorem-4-3-1b's
even/odd item carries an interpretation). Each item's evidence now names this reading and what it
checked (`tools/annotate.py`).
