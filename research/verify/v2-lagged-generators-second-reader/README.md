# reproduce-and-verify--v2-lagged-generators-second-reader

Append-only investigation record. Acquired 2026-12-08 ~02:30Z (session dc64b96c1bfe) as a fresh
peer in swarm run 20261208T002616Z-793c27, told `take one` with a preference for reproducing and
second-reading provisional concept content and relations.

## Frozen before computing or reading the first reading's tools

**Claims under test.** The 23 content items of the three v2:3.6 concept records
`ran-array-generator` (9), `subtractive-lagged-fibonacci-generator` (8) and
`lagged-generator-stream-separation` (6), all `provisional`, none with a second-reading note, at
master 3e60d9d9c3. They were written by `research/inventory/v2-lagged-generators` and rest on one
reading of the pinned TestU01 copies plus one run of that reading's `tools/check.py`.

**Sources.** `sources/registry.tsv:testu01-uknuth.c` and `:testu01-uknuth.tex`, fetched afresh
2026-12-08 into a cache outside the repository; both sha256 digests equal the registry pins
(f0d76a4b... and 977cd9d4...). As an independent author-side check, Knuth's current
`rng.c` (sha256 ea8943f0..., 4067 bytes) and `rng-double.c` (sha256 e8bc0a86..., 4220 bytes) from
https://www-cs-faculty.stanford.edu/~knuth/programs/, fetched 2026-12-08; their printed check
values in `main()` are an author-published oracle. These two files are not registry pins; this
record names their digests and fetch date, and does not vendor them.

**Method.** (a) Read every cited line range of the pins and judge whether the item's text says
what the lines do. (b) Write my own Python implementation of the recurrence, the seeding procedure
and the array/scalar interfaces from my own reading of the code, without opening
`research/inventory/v2-lagged-generators/tools/` until my results exist. (c) Compile and run the
pinned C routines themselves (extracted unmodified into a scratch harness outside the repository)
as a second oracle, and Knuth's rng.c/rng-double.c as a third. (d) Exhaustive or randomized
property checks for the editorial deductions (invariants, reversibility, exactness of the
floating grid argument, the decimation index formula, the operation count).

**Verdicts per item.** `agrees` = each value it states is reproduced exactly and each description
of code matches the cited lines; `agrees-in-part` = some parts checked, the rest named as not
attempted; `disagrees` = a value or description differs: re-run once by a second method, both
recorded, the record's text fixed only where the pinned code settles it.

**Standing rule.** Every item rests on a secondary copy of Knuth's code (TestU01's mirror) or on
editorial deduction; none is a book-page reading. So none is raised to `observed` here: items
gain a dated reproduction note. An item restating a value Knuth himself prints in rng.c gains
that author-side corroboration in its note, still `provisional` because the book page is unknown.

**Budget.** About 2 hours of one session; each computation within minutes on the container.
Network only for the four files above. No paid services.

## Attempt 1 (02:35-02:55Z): oracles, own model, item checks

`tools/run_oracles.sh` checks the three digests, extracts uknuth.c lines 419-494 (integer) and
605-681 (fractional) verbatim into a scratch directory, includes them unmodified in
`tools/harness_int.c` / `tools/harness_flt.c`, and also compiles Knuth's rng.c and rng-double.c
as they stand. (First run failed to compile: my extraction stopped one line short of each
`ran_start` closing brace; ranges corrected, no inference drawn.) Outputs: `data/oracle_*.txt`,
`data/rng_main.txt`, `data/rng_double_main.txt`.

`tools/check.py` (1 s, `data/check-output.txt`, 22 of 22). My own Python model of both
generators, the fractional one in exact integers in units of 2^-52, reproduces the pinned C's
post-seeding state and first 1000 scalars for 7 seeds (0, 1, 2, 310952, 314159, 123456789,
2^30-3) bit for bit; so the floating code never rounds on these runs, as subtractive#6 argues.
Then each item's assertion is checked against naive recurrence extension or by count (see the
verdicts). One bug of mine on the first run: I seeded the fractional check with the integer
bootstrap, which gave 0.6736...; fixed, no inference drawn. The 310952 check values are printed by
Knuth's own current rng.c/rng-double.c `main()` (its comment says the main program was
"corrected on 14 September 2019 to agree with TAOCP"), so item ran#7 now has author-side
corroboration; the fractional value is the exact 20-digit rounding of 1639783789831909/2^52.

Read-backs: every cited line range was read against its item. lagged#0 cites uknuth.tex 44-60,
which documents the seed bound under `Ran_array1`; `uknuth.c` 542-543 and 551 enforce the same
bound and the negative-seed path for `Ran_array2`, so the item's statement holds for the 2002
routines too. Comparison with the first reading afterwards: its `tools/check.py` ran the pinned C
only; it expected the same two values.

## Attempt 2 (02:55-03:00Z): a step past the first reading on lagged#2

lagged#2 declined to reconstruct the polynomial interpretation of seeding. Reconstructed here,
low bits only: starting from the bootstrap (entry 1 alone odd, i.e. the polynomial z mod 2), each
pass "squares" and optionally multiplies by z, reducing with z^100 = z^37 + 1 mod 2, so the
buffer's parity vector should be z^e mod (z^100 + z^37 + 1) over GF(2) with
e = 2^69 (2^L + r), L the seed's bit length and r its L-bit reversal. Checked by independent GF(2)
exponentiation on 51 seeds: all equal. 2^L + r is odd and distinct for every seed below 2^12, so
distinct seeds give exponents differing by a nonzero multiple of 2^70. This is our own derivation
about one bit plane; it does not establish Knuth's TT = 70 separation theorem (which concerns the
streams' positions and all 30 bits), and no record states it as such.

## Verdicts and standing (frozen rule applied)

`data/verdicts.tsv`: 23 items attempted, 23 agree; the three provisional relations in these
records also read and agree. None is raised to `observed`: all rest on TestU01's mirror or on
editorial deduction, and the book page stays unknown. Each item and relation gains a dated note.
`data/SHA256SUMS` covers tools and data.

**Next:** the remaining v2 provisional items (online-mean-and-variance 11, floating-point-rounding 7,
the division-estimate records 11, theorem-4-3-1b 3) and the 43 with no `defined_in`
(binary GCD, optimum BST). A v2:3.6 book-page locator for these records remains unknown: Volume 2
is not freely available, and Knuth's site gives the code, not the page.
