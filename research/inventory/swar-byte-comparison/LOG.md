# Investigation log: fascicle-inventory--swar-byte-comparison

Append-only. Session 29a1e34d7023 acquired the slug 2026-12-06 ~15:20Z (lease to 19:20Z), also
entering `errata-resolution`. Draws on `research/inventory/pf1a-bitwise@f18c5b9`. A concurrent peer
holds `fascicle-inventory--broadword-operative-readback` (rho, lambda, nu, zero-byte-test.toml,
...); this investigation does not write those records and leaves the (90)/(91) zero-byte record to
that hold. Its scope is SWAR arithmetic and bytewise *comparison*: eqs. (87)-(89), (92)-(93),
exercises/answers 88-98, the general-constant clause of answer 94 (a comparison with an arbitrary
constant), and the 2016 replacements in the Volume 4A errata.

## Frozen at acquisition (2026-12-06 ~15:20Z)

**Question.** Can a reader execute the SWAR arithmetic and byte-comparison repertoire of pf1a
pp.19-21 and answers 88-98 from the records; are the printed formulas exactly right; which bytes
does the borrow test h & (x - L) & ~x flag for an arbitrary constant L (answer 94's general clause)
and for L = c*l (p.21); and what did Knuth later change (all4a-pre: new (93), answers 96, 98, 99)?

**Sources allowed.** `sources/registry.tsv`: `fasc1a.ps.gz` (sha256 9c86bfde..., fetched and
digest-matched 2026-12-06), `all4a-pre.ps.gz` (b2926739...), `err4a.textxt` (31d42478...),
`err4f1.textxt` (6ba89ce3...), all digest-matched 2026-12-06. Reading aids as in pf1a-bitwise
(glyph repair, gs pdfwrite, pdftotext); formulas whose glyphs the text layer loses (bars, medians,
shifts) are read from 130-150 dpi page renders. Nothing derived from the sources is committed.

**Completeness and accuracy rule.** Every formula copied into a record is executed: field-local
formulas exhaustively over all byte (or byte-pair) values plus a no-cross-field-interaction
argument and at least 10^5 random 64-bit words; borrow/carry-propagating formulas exhaustively in a
reduced radix model (b-bit fields, n fields, 2^(bn) words) and randomly at 64 bits. Source facts are
`observed` with page; anything we derived (a characterisation, a probability, a counterexample) is
`provisional`, says it is ours, and cites the check. A claimed Knuth error needs a concrete
counterexample executed at full 64-bit width and a check that no admitted erratum already
corrects it; the printed final text (not freely available) stays `unknown`. No prose, step text or
exercise text transcribed.

**Budget.** About 2.5 hours of one session; no paid services; network only for Knuth's site.

## Attempt 1 (~15:05-15:25Z, partly before acquisition, read-only): locate and choose

Searched pf1a for rank/select (absent from the 2008 draft: no "select" operation, only preorder
rank in sideways heaps), then read pp.19-21 and exercises/answers 88-98. Answer 94's second
paragraph asserts a general rule for an arbitrary constant l; a hand derivation of the borrow chain
suggested it fails for l_j >= 128. Errata checked for any correction: err4f1.textxt (no entry for
the zero-byte or comparison answers), err4a.textxt (none), all4a-pre.ps.gz (the 30 Jun 2016
replacement of (93) by Juffa's formula, new answers 96 and 98, a wording change in answer 99; no
change to answer 94). The overlapping peer hold (broadword-operative-readback, owning
zero-byte-test.toml) led to the narrower slug and paths above.

## Attempt 2 (~15:25-16:00Z): execute everything, derive, check

`tools/swar.py` renders each formula executably for n fields of b bits. Formulas whose glyphs the
text layer loses were read from renders first: (93) (a complement over the median, z = (x|h) -
(y&hbar)), answers 88, 96, 97, 98 (2008), the 2016 (93), answers 96 and 98. Results
(`data/swar-run.txt`, 59 of 59 checks, 2m16s):

- every printed formula (87), (88), (89), answers 88, 90, 92, 93, 95, 96 (both forms), 97, 98
  (2008 and 2016), the 2016 (93) and Juffa's rounded-up-average remark is exact: exhaustive over
  2^24 word pairs (b = 4, n = 3), every byte pair at every 64-bit byte position with random
  context, and 2*10^5 random 64-bit pairs; (94)'s multiplier separates all 256 flag words.
- answer 94 first paragraph (L = l) is exact. Its general-constant clause is false: 1069531136
  field mismatches over all two-byte x and L; first counterexample L = 129, x = 0 (field 0); at
  64 bits, L = 128*l, x = 0 gives t = #80, not h.
- our exact rule (field j flagged iff x_j < 2^(b-1) and 0 < L_j - X_j <= 2^(b-1) 2^(bj)) has zero
  mismatches for (b,n) = (3,3), (4,3), (8,2), all x and all L; the clause is exact for all x iff
  each l_j < 2^(b-1) or (l_j = 2^(b-1) and lower L zero) (16513 of 65536 two-byte L); the
  existence test is exact iff every l_j <= 2^(b-1), so p.21's c <= 128 is sharp.
- (91) with c*l is exact for c = 1..128 and fails for c = 129.
- ours, about (90) with L = l: for n uniform radix-R digits the leftmost flag misses the leftmost
  zero with probability sum_{i=0}^{n-2} R^-2 ((R-1)/R)^i, exactly the words whose leftmost zero
  digit has a 1 directly above it; exhaustive agreement for (b,n) = (2,4), (3,4), (4,4), (2,8);
  for eight bytes it is 1947384830818561/2^64 ~ 1.0557e-4. Left in findings (zero-byte-test.toml
  belongs to the peer hold).

Accuracy re-check (stop test): 21 of 21 page locators re-read against per-page text of the
repaired PDF (pp.19, 20, 21, 59, 60, 85, 86, 87); the four Volume 4A change entries re-read in
renders of all4a-pre pp.10, 26, 27. All agree.

Verdict (frozen): the SWAR comparison repertoire is operative from the records; one printed clause
(answer 94, general l) is refuted with an exact replacement; the printed Volume 4A wording of that
answer stays unknown.
