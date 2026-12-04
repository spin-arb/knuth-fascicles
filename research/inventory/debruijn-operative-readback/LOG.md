# Investigation log: fascicle-inventory--debruijn-operative-readback

Append-only. Session 0689711cf6f5 acquired the slug 2026-12-04 15:49Z (pref swarm 2 peer, shared
preference: operative mathematical extraction, docs/journal/2026-12-04-operative-extraction-preference/).
The Beneš example named in the preference was acquired one minute earlier by a sibling
(`benes-operative-readback`); this investigation chose a distinct neighbourhood whose records were
only existential. Checkpoint branch `inventory/debruijn-operative`.

## Frozen before reading (15:50Z)

**Neighbourhood.** The de Bruijn / prime-string mathematics of Section 7.2.1.1 in pre-fascicle 2a
(`sources/registry.tsv:fasc2a.ps.gz`, sha256 461aa5bc..., digest re-checked on fetch: match):
pp.22-28 (shift-register sequences, Algorithms S, A, R, D, Definitions P and Q, Theorems P and Q,
eqs. (53)-(62), Algorithm F) and the exercises and answers that carry their machinery (92-108,
answers pp.58-62). Errata for the printed fascicle: `inventory/errata/err4f2.textxt`.

**Question.** Can a reader, from the inventory alone, (i) enumerate m-ary prime strings,
(ii) build an m-ary de Bruijn cycle of order n by each of the section's constructions,
(iii) know when each construction applies and what it costs? Where not, recover the bridge from
the source and condense it.

**Completeness and accuracy rule.** Every constructive item in the neighbourhood gets a contract and
an own-words method outline sufficient for a paper execution, plus at least one source-printed value
to check against; theorems get hypotheses, conclusion and proof idea; every item carries page,
standing and evidence; draft statements later corrected by err4f2 are flagged with the erratum.
Accuracy: every worked value the text prints for these constructions is reproduced by an
independent execution written from the records (tools/readback.py); any disagreement is recorded,
not smoothed. No transcription of steps or exercises. Budget: one session, about 2 hours.

## Attempt 0: readback from the records alone (15:50Z)

Records at base 879be222: prime-string, de-bruijn-cycle, algorithm-7-2-1-1f/r/d had summaries,
locators, relations and facets but **no `content`**. Attempted uses and where they stopped:

| attempted use | obstruction (missing bridge) |
|---|---|
| test whether a string is prime | definition only as a phrase in a summary; no Theorem P, no factorization, no Duval scan |
| count primes of length n | absent: (59), (60) |
| run Algorithm F | no contract, no meaning of the index j, no update rule, no n-extension definition |
| build a de Bruijn cycle "through prime strings" | which primes? (only those with length dividing n), in which order, why it works: absent |
| run Algorithm R / D | inputs must start with n zeros; R needs n >= 2; D needs r with (58); initial values; no method: absent |
| shift-register construction | Algorithms S and A had no records; (55), (56), Table 1 absent |
| limitations, costs, corrected statements | absent (Table 1 erratum, superseded activation bound) |

Level reached: existential (the inventory said such constructions exist and where).

## Attempt 1: source reading and condensation (15:52-15:58Z)

Text from gs -> pdfwrite -> pdfium (research/inventory/v1f1-mmix-draft/tools/pagetext.py) as a
reading aid; nothing derived is committed. Relational glyphs (>=, <=, arrows) are lost in the text
layer; those in steps R1, D1 and D6 were confirmed on a page-image rendering of p.24 and, for all
steps, by reproducing the printed traces exactly (Attempt 2). Condensed into content entries:
prime-string 8, algorithm-7-2-1-1f 6, de-bruijn-cycle 8, algorithm-7-2-1-1r 6,
algorithm-7-2-1-1d 6, new algorithm-7-2-1-1s 2 and algorithm-7-2-1-1a 5 (41 in all).

Bridges recovered (each was a reconstruction the reader had to make before):
- the de Bruijn property needs *only primes whose length divides n*, in increasing order (p.27, ex.108);
- F's j is the length of the prime whose n-extension is the visit; output a1..aj when j | n;
- R and D require input cycles *beginning with n zeros* and preserve that property (so they stack);
  R: n >= 2, or n = 1 iff m mod 4 != 2 (answer 93); D: r from (58), r = 1 odd m, r = 2 even m;
- the initial values of t (R) and t, t' (D) are never read before being set (found by execution;
  the source states only x = 0 for R and x = x' = m for D);
- (55): x1 is the *oldest* window digit (orientation found by execution, consistent with (56));
- (61) is printed column-major (a reader comparing row-wise sees a false mismatch);
- the order-2 cycle (54) has block structure 0 | 01 1 | 02 12 2 | ... (a first misreading failed);
- err4f2.textxt:27 (Table 1, n = 22) and :103-105 (answer 96) supersede the draft.

## Attempt 2: independent execution (tools/readback.py, 15:52-15:56Z)

31 checks, 0 failed (readback-output.txt). Two first-run failures were in the checking code's
reading of the printed examples ((61) layout, (54) block form), not in the condensed mathematics;
both recorded above as reader traps. Highlights: (62), (53), Martin's complement, R's 27-cycle,
D's 81-cycle, exercise 94, answer 97(a)'s three binary R&D cycles, 101(e)'s factorization,
108(d)'s six locations, Algorithm B = F reversed, Table 1 n = 3..18, the count phi(m^n-1)/n of
valid (55) coefficient vectors for nine (m, n), and **an independent confirmation of
err4f2.textxt:27**: with the draft's (s, t) = (1, 7) for n = 22 the run closes after 262141
vectors; s = 1 alone visits all 2^22.

## Residual gaps (named, not filled)

1. Answers 97(b)-(e), 98, 99: the direct k-th-bit formula and the locating algorithm for binary R&D
   cycles are named, not condensed; the draft's answers 97-98 carry four math errors corrected by
   err4f2.textxt:106-109, so condensing them needs the errata applied line by line.
2. Exercise 108's proof is recorded as an idea only; the full case analysis (108(b)-(c)) is not.
3. The count m!^(m^(n-1))/m^n (exercise 2.3.4.2-23) and the non-prime-m algebraic construction
   (exercise 3.2.2-21) live in Volumes 1-2, not in a freely available pinned source: unknown here.
4. Exercise 109-110 (de Bruijn tori) untouched (outside the frozen neighbourhood).
5. inventory/units/pf2a/7.2.1.1.toml `defines` does not yet list algorithm-7-2-1-1s and
   algorithm-7-2-1-1a (the unit file was not a declared path of this investigation).
6. Answer 92 (an infinite sequence whose first m^n digits are de Bruijn for all m) not condensed.

## Readback after condensation

From the records alone the attempted uses in Attempt 0 now go through: tools/readback.py's
implementations follow the content entries' contracts and outlines (initial values, orientation,
applicability and the dividing-length rule all stated), and every value it checks is cited in the
records. Level reached: operative for F, prime concatenation, R, D, A, Duval/B, (54), (55);
constructive for the R&D random-access property (gap 1).
