# Investigation log: fascicle-inventory--v1f1-concepts

Append-only. Acquired 2026-12-08 01:49Z (lease 6 h, session 8a7a634a9223) by a fresh peer of swarm run
20261208T002616Z-793c27, told `take one` with a preference for locating fascicle sections and
concepts not yet recorded. Choice: a census of unit `defines` lists showed Volume 1 Fascicle 1
(MMIX) as the only work with complete unit records and no concept record at all (all eight
v1f1 units had `defines = []`, "concept records not yet written"). The pf7a units also have empty
`defines` but 18 concept records already point at pf7a, so v1f1 was the larger gap.

## Frozen at acquisition (before writing records)

**Range.** Volume 1 Fascicle 1, Knuth's free 16 Feb 2004 draft: Sections 1.3´-1.4.3´, main text
pp.2-93, with exercises and answers consulted where the text points to them or where an answer
states a checkable fact about a recorded concept.

**Question.** Which concepts does this fascicle define that the inventory has not recorded, and
what located content, relations and facets do they carry?

**Completeness rule.** One record for each concept a section introduces as its subject or with a
defining occurrence and that has no record: the MMIX machine, its timing model, its interrupts,
its register stack, the assembly language MMIXAL, the two lettered algorithms (P and E),
subroutines, coroutines, interpretive routines and the MMIX simulator of 1.4.3´. Finer notions
(wyde/tetra/octa, segments, local symbols, PREFIX, multipass algorithms, trace routines, MemFind)
are content items of a parent record. Programs M and H are examples inside `mmixal`; Algorithm
1.2.10M belongs to Volume 1 Section 1.2.10 and gets no record here. 1.3.3´ is a placeholder in
this draft and 1.4´ a heading, so they define nothing. Every assertion carries page, standing
and evidence; nothing unestablished is stated.

**Accuracy rule.** Every printed number a record repeats is recomputed by a tool here or marked as
read only. At least 10 assertions re-read on page renders before integration.

**Budget.** One session, about three hours of wall time; no paid or rate-limited service beyond
one fetch each of the draft and the MSC2020 file.

**Sources.** `sources/registry.tsv:fasc1.ps.gz` (sha256 7df3c023...a9253, refetched 2026-12-08 and
digest-matched); reading aids: Ghostscript pdfwrite, `research/inventory/v1f1-mmix-draft/tools/pagetext.py`
(printed page n = PDF page n+5), renders by gs png16m for checks. MSC2020 file (sha256
f7c88935...d3c78c, digest-matched) for codes. Wikipedia/Wikidata lookups were attempted and failed
(the API returned no JSON from this container), so no Wikidata or Wikipedia facet is recorded.

## Work

- Read 1.3´-1.3.1´ (pp.2-24), 1.3.2´ (pp.28-43, exercise 32-33 p.49-50, answers 11, 32-33
  pp.100, 111), 1.4.1´ (pp.52-64), 1.4.2´ (pp.66-73), 1.4.3´ (pp.73-93).
- Wrote 11 concept records: mmix-computer, mmix-timing-model, mmix-interrupts,
  mmix-register-stack, mmixal, algorithm-1-3-2p, algorithm-1-3-2e, subroutine, coroutine,
  interpretive-routine, mmix-simulator. Claimed but unused (1.3.3´ turned out to be a placeholder):
  date-of-easter (folded into algorithm-1-3-2e), algorithm-1-3-3a/b/i/j,
  permutation-cycle-notation, inverse-permutation.
- Filled `defines`/`uses` in all eight v1f1 unit records (1.3.3´ and 1.4´ annotated as defining
  nothing).
- Checks (`data/checks-run.txt`, tools in `tools/`, all `python3 -I`):
  - Algorithm P as printed: 9538 divisions (printed 9538); 500th prime 3571, 50th 229 (table).
  - Program P lines 19-33 under Table 1: 641543 oops (printed 641543) and 10037 mems (printed
    10036); lines 38-62: 124559 oops (printed 124559) and 2803 mems (printed 2804). Totals
    12840 mems agree with the printed sum and with the simulated rC on p.76.
  - rC #0000 3228 000b b091 = 12840 mems + 766097 oops (printed); 766097 = 641543 + 124559 - 5,
    i.e. everything except the final TRAP 0,Halt,0 (our explanation: the simulator halts before
    charging that trap; provisional).
  - Algorithm E as printed: answer 33's first failing year 10317; near misses 10108 + 19k,
    0 <= k <= 10 (quantity -6, true epact 24); year 14250 gives G = 1, X = 95, Z = 40 and -24 vs 6
    (exercise 33); over 5,700,000 consecutive years from 1583: April 19 220400, March 22 27550,
    April 25 42000, every count a multiple of 25, earliest March 22 and latest April 25 (answer
    33). Periodicity itself checked on a 20,000-year sample (Easter(Y) = Easter(Y + 5,700,000)).
  - Coroutine example: (1) translates to (2) exactly; '1.' gives '.'.
  - 28126/14 = 2009; ASCII 'MMIX' = #4d4d4958; formula (3) gives 0 and 1 for k = 2, m = 3, 4.
- Re-read on renders (gs png16m, 90-110 dpi), 12 assertions: p.79 ring offsets are alpha, beta,
  gamma with ring size rho (the text layer shows ligature glyphs; records use the rendered
  letters); p.92 exercise 20's group starts with lambda; p.92 SAVE's final octabyte is
  2^56 rG + rA, **corrected before commit** (the text layer had flattened it to '256rG + rA');
  p.37 the three Program P statistics (9538; 10036mu + 641543upsilon; 2804mu + 124559upsilon);
  p.53 formula (3), the m + k + 1 count and the k = 2, m > 3 remark; p.111 answer 33 (10317,
  10108 + 19k, 5,700,000, 220400, 27550, 42000, multiple of 25). 11 agree as first written, 1
  corrected.

## Finding

The printed split of Program P's memory references, 10036 mems for steps P1-P8 and 2804 for
P9-P11, differs by one from a count under Table 1's own rule (one mem per load or store): line
21's STWU runs 499 times and line 26's LDWU 9538 times (10037), while lines 44, 46 and 51 run
500, 500 and 1803 times (2803). The oops figures match exactly and the total mems (12840) equal
both the printed sum and the p.76 rC. err1f1 has no erratum for p.37's statistics (its only p.37
entry, err1f1.textxt:44, is a wording change at line -17). Whether a later printing changed these
numbers is unknown (the printed fascicle is not freely available); recorded as an observation,
not a correction.
