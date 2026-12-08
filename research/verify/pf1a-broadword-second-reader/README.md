# reproduce-and-verify--pf1a-broadword-second-reader

Append-only investigation record. Acquired 2026-12-08 ~01:11Z (session df99ebc98dc1) as a fresh
peer in swarm run 20261208T002616Z-793c27, told `take one` with a preference for reproducing and
second-reading provisional concept content and relations.

## Frozen before computing or reading the first reading's tools

**Claims under test.** The 24 content items of `inventory/concepts/*.toml` defined in pf1a whose
`standing` is `provisional` and whose evidence names no second reading, at master 2e90db2841
(listed with their keys in `data/items.tsv`). They were written by four first readings
(`research/inventory/{broadword-operative-readback,swar-byte-comparison,nim-field-operative,
benes-operative-readback}`) and each rests on one run of that reading's tools.

**Method.** For each item, (a) an independent computation written here from the printed
definitions and the item's own wording, sharing no code with those four tools directories (I do
not open them before my own result exists; I may read their output files afterwards to compare);
and (b) a read of every printed value or formula the item cites, on the pinned
`sources/registry.tsv:fasc1a.ps.gz` (sha256 9c86bfde..., fetched afresh 2026-12-08 into a cache
outside the repository, digest checked), text layer via ps2pdf + pdftotext -layout. Printed page
p = PDF page p + 5 (printed p.6 is PDF page 11; checked on the running heads).

**Verdicts per item.** `agrees` = every number or property the item asserts is reproduced exactly
by (a), and every printed value it cites is read at the cited page by (b); `agrees-in-part` = some
parts reproduced, the rest not attempted within budget (named); `disagrees` = a reproduced value
differs: re-run once by a second method before reporting, both values recorded, nothing
"corrected" unless the print settles it.

**Standing rule.** An item is raised to `observed` only where its whole assertion is a value or
property the source prints and I read it there. Items asserting our own derivations, executions,
counterexamples, interpretations or conventions stay `provisional` whatever the agreement: a
second independent computation makes them reproduced, not observed; their evidence gains the
reproduction note. A confirmed falsity in a printed answer is a candidate erratum; reporting to
Knuth is outward and goes to needs_louis with a recommendation, not acted on.

**Budget.** About 2.5 hours of one session; each computation within minutes on the container's
cores; network only for Knuth's site. No paid services.

## Attempt 1 (01:20-01:45Z): ruler function, Lynch, sideways sums, Fredman-Willard, routing

`tools/check_a.py` (2 s, `data/check_a-output.txt`, 33 of 33). Formulas typed from 130 dpi renders
of pp.10-14, 19, 22 and 88 (the text layer loses operators and the glyph c). The printed (53)
decode table equals the table derived from Martin's constant; my own depth-first count of valid
de Bruijn multipliers gives 2, 4, 32, 4096 for d = 2..5 (brute force agrees for d <= 4), in two
equal top-bit classes; prefer-one from 000000 gives #03f79d71b4cb0a89 and first differs from the
printed constant at bit 47 from the top. (58) exhaustively on 10-bit pairs; (62), (63), (61);
(95) for all 16-bit x at g = 4 and answer 106's 2^lambda variant; (86); and a Beneš router written
from the record's own procedure, which with the largest-element-in-place rule reproduces the
example's masks #11 #00 #02 #13 #05 and routes random permutations for d = 1..6.

## Attempt 2 (01:45-02:00Z): SWAR, zero bytes, answer 94

`tools/check_b.c` (25 s, `data/check_b-output.txt`, 13 of 13). Generic b-bit fields: every
formula exhaustively in the radix-16 three-field model, every byte pair at every position of a
64-bit word, adversarial and random words. The answer-94 counts (6011904; 1069531136; 16513
exact constants; 16384 of 131072 in the byte model) and the replacement theorem (zero failures for
(3,3), (4,3), (8,2)) reproduce exactly. **One wording slip in our own record:** bytewise#8 said
"L = 129, x = 0 gives t = 0"; in fact t_0 = 0 while the word t is #8000 in two bytes
(#8080808080808000 at 64 bits), since the borrow flags every higher byte. Checked by hand
(0 - 129 mod 2^64 = #ff...ff7f) as the second method; the first reading's own run line says
"first counterexample (L, x, field) = (129, 0, 0)", i.e. field 0, so the record's prose, not its
computation, was wrong. Text corrected to t_0.

## Attempt 3 (02:00-02:10Z): Conway's field and second-order nim

`tools/check_c.py` (13 s, `data/check_c-output.txt`, 22 of 22). Two ground truths that share no
reasoning with the items: the mex definition (x, y < 64) and a multiplier from Fermat 2-power
rules. Against these: the item's half-word recursion, bytewise action of byte constants, the
printed Q_1..Q_3 from the printed recursion and the row-vector convention (column reading fails
from n = 2), the printed MXOR constants q_1..q_7 byte by byte, answer 12's division, exercise 13's
characterisation (after one bug of mine: I first omitted a_2 from the first condition; fixed, no
inference drawn from the failed run) and the MDS reading.

## Verdicts and standing (frozen rule applied)

`data/verdicts.tsv`: 24 items attempted; 22 agree, 2 agree in part (bytewise#8 with its wording
corrected; bytewise#11, whose 2016 forms, Juffa's remark and answers 97-98 were not attempted).
None is raised to `observed`: every one asserts our own execution, derivation, counterexample,
convention or interpretation, so a second computation makes it reproduced, not observed. Each
item's evidence gains a dated note naming this record. Five observed items whose printed values I
re-read (nim-multiplication#4, #5, #7; nim#4; permutation-network#6) gain a re-read note.
No disagreement with the print. Answer 94's general clause is now falsified by two independent
computations; it is a 2008 draft, the printed Volume 4A wording is unknown, and the first reading
found no erratum; reporting it to Knuth would be an outward action and is not taken here (see
findings.tsv).
