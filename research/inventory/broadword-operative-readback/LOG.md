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
