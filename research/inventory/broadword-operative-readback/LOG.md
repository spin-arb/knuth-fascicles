# Investigation log: fascicle-inventory--broadword-operative-readback

Append-only. Session f240d1df5391 acquired the slug 2026-12-06 ~15:17Z (lease to 19:17Z) as a peer in
swarm run 20261206T151504Z-2ef453, told `take one` with a shared preference for deepening the operative
mathematical repertoire (broadword computation, rank/select, ...). Draws on `pf1a-bitwise` (the concept
records) and `debruijn-operative-readback` (7.2.1.1 de Bruijn machinery), both pinned at f18c5b9.
Checkpoint branch `inventory/broadword-operative`. Siblings `benes-operative-readback` and
`debruijn-operative-readback` (2026-12-04) set the pattern followed here.

## Frozen at acquisition (2026-12-06 ~15:20Z, before reading the source)

**Question.** Using only the inventory records sideways-addition, ruler-function,
binary-logarithm-function, fredman-willard-msb, zero-byte-test, scattered-accumulator,
submask-enumeration, rightmost-bit-operations and broadword-computing, can a reader execute the
broadword repertoire of Section 7.1.3? Every formula a reader must reconstruct, guess or look up is a
readback gap; recover it from pre-fascicle 1a, execute it at 64 bits (exhaustively where the domain is
small, otherwise on edge cases plus seeded random words), and condense the recovered contract into the
records with standing. Then pursue the new mathematics an executed construction opens (lead: the
de Bruijn-multiplication form of rho and its relation to the de Bruijn cycles of 7.2.1.1).

**Sources allowed.** `sources/registry.tsv:fasc1a.ps.gz` only (sha256 9c86bfde..., fetched and
digest-matched 2026-12-06 15:18Z). Reading aids exactly as in `pf1a-bitwise`: glyph repair
(`../pf1a-bitwise/tools/repair_glyphs.py`) -> gs pdfwrite -> pdftotext -layout; page renders where the
text layer loses operators. Nothing derived from the source is committed. OEIS only to check a
number we compute.

**Completeness and accuracy rule.** Each readback gap gets a located content item or an explicit
statement that the source does not supply it. Source facts are `observed` with printed page; our
reconstructions, computed values and theorems we prove are `provisional` (or `derived` text inside a
provisional item), name the check, and are distinguished from Knuth's mathematics. No prose, step text
or exercise text transcribed; formulas restated in our own notation. Every formula condensed into a
record is executed by `tools/broadword.py`, whose output is committed.

**Budget.** About 3 hours of this session; no paid services; network only for Knuth's site and OEIS.

## Attempt 1 (~15:25-15:35Z): readback from the inventory alone

The nine records are descriptive but not executable at these points:

1. ruler-function: names the de Bruijn multiplier and "a 64-byte decode table" but gives neither the
   rule that produces the table nor what (52) returns at x = 0; exercise 30's repair is only pointed at.
2. binary-logarithm-function: Algorithm B is described by (96) only; its six steps (field width,
   replication count, which mask goes in which field, the comparison, the flag gathering) are absent;
   Algorithm K (answer 110) is named, not described; answer 107's memory-free (56) is absent.
3. fredman-willard-msb: the 29 steps are paraphrased; constants a and b and the final combination are
   not stated, so (95) cannot be run.
4. zero-byte-test: (93) (bytewise x < y) and the meaning of the (94) multiplier are absent; answer 94's
   general-l characterisation is absent.
5. submask-enumeration: no inverse step (answer 79); its subcube example reads "10*1*01*".
6. Nothing states whether the draft contains broadword rank/select.

## Attempt 2 (~15:35-16:10Z): recover from pf1a, execute

Read pp.8-12, 18-22 and answers 30, 79, 94, 106-110 in the text layer; every formula whose operators
the layer drops ((49), (52), (91)-(95), Algorithm B, answers 94, 106-110) read on 150-170 dpi renders.
`tools/broadword.py` restates each formula and runs it (edge words plus seeded random words, exhaustive
where the domain allows). First pass 59 checks, 4 failures:

- answer 30 nibble repair gave rho 0 = 60: ours. "Replace the last two lines of (50)" means the mu_1 and
  mu_0 steps; we had also removed the mu_2 step. Corrected reading: 64, and rho elsewhere unchanged.
- "Martin's constant = prefer-one" and "= complemented FKM cycle, rotated": our hypotheses, both false.
  Kept as a finding (below), not a source error: the source only names the constant Martin's and cites
  exercise 3.2.2-17, which we cannot read.
- answer 94 general statement: a genuine disagreement with the source (below).

Everything printed as an algorithm ran correctly at the first attempt as soon as it was transcribed from
the page images into code: (95) for g = 4 on all 65535 x and for g = 8, 16 on random words, answer 106's
2^lambda variant, Algorithm B exhaustively for n = 8 and n = 24 and at n = 64, 160, Algorithm K for
n = 16, 256 on every x and for n = 65536 on 4696 values. Final run: `data/readback-run.txt`, 66 checks,
0 failures (38 s).

## Findings beyond extraction

1. **Answer 94's general-l statement is false as stated** (p.86). Per byte, (90) depends only on
   (x_j, l_j, b_j), b_j the borrow from below; enumerating all 131072 cases gives t_j != 0 iff
   x_j < 128 and x_j < l_j + b_j <= x_j + 128. The printed rule lacks the upper bound and disagrees in
   16384 cases, all with l_j >= 128 (at l_j = 128 only for x_j = 0 with a borrow). Counterexample
   x = 0, l = #c80a, byte 1. The text's own use (c*l, c <= 128, "is any byte below c") stays exact
   (2-byte exhaustive). err4f1 and err4a contain no entry for it (keyword and page search); whether the
   printed v4f1 still has it is unknown, since the printed answer pages are not freely available.
   This is a candidate erratum, not a resolved one; recorded provisional in zero-byte-test.
2. **Counting de Bruijn multipliers.** (52) works for a 2^d-bit multiplier iff a followed by d-1 zeros
   is a linearised order-d de Bruijn string; every cycle has two cut points ending in 0^(d-1), so there
   are 2^(2^(d-1)-d+1) multipliers (2^27 at 64 bits), half with top window 0 and half with top window 1.
   Proved above; checked exhaustively for d = 2-4 and by search for d = 5 (4096).
3. **"Martin's constant" is not Martin's greedy sequence.** It agrees with the prefer-one sequence on 47
   leading bits; the prefer-one constant #03f79d71b4cb0a89 is itself valid. Neither it nor the printed
   one is a rotation of the FKM cycle (7.2.1.1, Algorithm F, via debruijn-operative-readback), its
   complement, reversal or complemented reversal. The draft's naming is recorded as observed; what
   3.2.2-17 says is unknown.
4. **Errata linkage.** err4f1's amendment for 4f1 p.10 (2010-05-26) re-attributes (52) to Luther
   Woodrum, 1967; recorded in ruler-function. The pf1a record's attribution therefore describes the
   draft only.
5. **(94) is a flag-packing multiplier**: a = (1+2^7)(1+2^14)(1+2^28) exactly, and the top byte of a*t is
   the flag pattern itself, so the 256-byte table is indexed by the pattern.
6. **Record repair**: submask-enumeration's subcube example corrected to *10*1*01 (p.18 render).
7. **Not supplied**: no broadword rank/select in this draft (searched); recorded in sideways-addition.

## Condensed (2026-12-06 ~16:15Z)

26 new content items in ruler-function, binary-logarithm-function, fredman-willard-msb,
sideways-addition, zero-byte-test, submask-enumeration and scattered-accumulator, plus one corrected
item. Source facts `observed` with page and the execution file named; our derivations and execution
verdicts `provisional`. rightmost-bit-operations, broadword-computing and the de Bruijn records were
not changed. `software/validate/validate.py`: 0 problems (14 baseline); `frontier.py check`: 0 errors.
