# oeis-facets-second-reader

Investigation `classification-crosswalk--oeis-facets-second-reader` (across reproduce-and-verify),
master `77ad5ddd3`. A second reading of the OEIS work merged on 7 December 2026: the 7 facets and
35 run verdicts of `classification-crosswalk--oeis-named-sequences` (#87) and the 2 OEIS facets of
`classification-crosswalk--facetless-first-placements` (#88). Both deltas say their checks were the
author's own; neither had a second reader.

## Question

Do those 9 OEIS facets and 35 verdicts agree with freshly fetched OEIS entries and with the
pre-fascicle pages they cite, read by a different participant with tools that do not reuse the
first readers' code?

## Rule (frozen 2026-12-07 before any OEIS request or page read)

Disclosure: before freezing this rule I had seen the first readers' verdict labels and facet list
(`data/verdicts.tsv`, `data/facets.tsv`), not their per-run detail or their page readings.

1. **Facets, entry side.** Each of the 9 entries is fetched again by id
   (`https://oeis.org/search?q=id:Annnnnn&fmt=json`), pinned in `data/oeis/` with SHA-256 in
   `authorities.tsv`. Agreement: the entry name in the facet evidence is a prefix of the fresh name;
   every term the facet says it compared occurs contiguously in the fresh `data`, at the index the
   first reader states where they state one (offset from the fresh entry).
2. **Facets, source side.** The numbers the facet's evidence rests on are looked up in the cited
   pre-fascicle (the pinned `fasc*.ps.gz`, digest checked against `sources/registry.tsv`, text
   recovered from its PostScript show-strings) on the cited page. Agreement: the numbers are
   printed there and the context says what the record says they count. Where the PostScript text
   cannot be recovered legibly, the item is `not read`, never assumed.
3. **Facets, match strength.** Judged against the first reader's own frozen rule 3 (#87 README)
   and the SKOS meanings in inventory/README.md. A strength that breaks that rule is a
   disagreement; a strength within it that I would have chosen differently is recorded as a
   difference of judgement and not changed.
4. **Verdicts.** For each of the 35 concepts I re-extract the runs of five or more integers from the
   record myself and classify each as sequence or example data by #87 rule 1, before reading the
   first reader's detail column; then compare. For every run that either reader calls a sequence
   with no entry found, I make one fresh OEIS search on a different window of the run (dropping the
   first term, or the leading trivial terms) to test the negative.
5. **Corrections.** A facet that fails 1 or 2 is corrected or removed in its concept record (only
   the `facets` array), with evidence naming this reading. A new entry found in 4 that satisfies
   #87 rule 3 is added as a facet with standing `observed` for the terms and the strength stated
   as a judgement. Raising a first reader's `provisional` to `observed` only where 1 and 2 pass.
6. **Budget.** At most 60 OEIS requests, at least 1.5 s apart; the pre-fascicle files already
   pinned; one session. Success: every facet and verdict carries agree / disagree / not read with
   its evidence in `data/reading.tsv`, and every disagreement is corrected or explained.

## Result

**9/9 facets agree with fresh entries on terms and offsets; 7/9 agree outright with the cited
page, one cited the wrong page (corrected) and one rested on an unstated inference (clarified).** All 35 run verdicts agree, and 14 fresh
searches on shifted windows confirm every "no entry found". Details per item in
`data/reading.tsv`; deviations in LOG.md.

- **Corrected:** backtracking/A272435 cited pf5b p.34; the counts are printed in answer 76 on
  p.52. **Clarified:** binary-decision-diagram/A007341: pf1b p.10 prints the z^63 coefficient
  of the 8x8 grid's connectedness polynomial but does not itself call it the spanning-tree count
  or name OEIS; the evidence now says the identification is an inference (and a sound one).
- **Raised to observed:** the two #88 facets (algorithm-7-2-2-8p/A023052, fullswap/A001147),
  both sides having passed.
- **Not changed (outside facets, or judgement):** the content rows of backtracking (pf5b:p34)
  and sat-restarts (pf6a:p76 for text printed on p.77) carry the same kind of locator slip;
  krom-function/A109457 `closeMatch` is within the first reader's rule and the inventory's
  precedent (A000170, A014552), though the schema's `counts` relation fits count-of-class better.
- **Leads:** A182105's OEIS citation of pf6a eq. (97) is to an older draft (now (130)), and it
  gives Volume 4B p.264 for eq. (130); algorithm-7-2-2-1z quotes 31!! = A001147(16).

**Standing.** A full second reading of these 9 facets and 35 verdicts. It does not test the
other 71 OEIS facets in the inventory, nor whether records outside the 35 quote sequences.
