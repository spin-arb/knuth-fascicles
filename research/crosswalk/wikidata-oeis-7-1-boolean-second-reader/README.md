# Second reading: the Section 7.1 Wikidata, Wikipedia and OEIS facets

**Question.** Do the 165 provisional facets (Wikidata 80, Wikipedia 80, OEIS 5) that
[wikidata-oeis-7-1-boolean](../wikidata-oeis-7-1-boolean/) (#161) placed on 70 concept records of
Sections 7.1.1-7.1.4 hold up when a second reader re-fetches every item and sequence by another
route and reads the pre-fascicle pages (pf0b, pf0c, pf1a, pf1b) the placements assume? Frozen
rule, sources and budget: [LOG.md](LOG.md).

**Result.** All 165 codes verify (42 QIDs and 80 sitelinks in a fresh Query Service answer; 5
OEIS entries in a fresh fetch, terms equal to pf0b p.33's Tables 3-5 as printed). 149 facets agree
and are now `observed`. Twelve are corrected and four held, all left `provisional`:

- *median-graph* → partial cube (Q7140363): relatedMatch → broadMatch. Median graphs are partial
  cubes (exercise 76, p.44) but not conversely: answer 80(b) on p.65 shows C2m is a partial cube
  whose vertices lack a median.
- *truth-table-bead* → truth table (Q219079): relatedMatch → broadMatch; a bead is a truth table
  that is not a square (pf1b p.2).
- *boolean-normal-forms* → DNF, CNF, canonical normal form, Blake canonical form: relatedMatch →
  narrowMatch; each item is one part of a record that covers both normal forms and the prime form.
- *permutation-network* (broadMatch) and *bit-permutation-by-delta-swaps* (relatedMatch) → Clos
  network (Q4418086): held. pf1a p.13 names Duguid, Le Corre, Slepian and Beneš, never Clos; the
  placement rests on enwiki's redirect from 'Beneš network'.

Each correction or hold covers the Wikidata facet and its Wikipedia mirror.

**Also found.** The median-graph record lists 'partial cube' as an alias, which answer 80(b)
contradicts; not changed here (aliases are outside this claim).

**Not done.** The 31 records the first reader found no item for were not searched again; the
held and corrected facets need a further reader.

**Files.** `data/check-a.tsv`, `data/recheck-after-write.tsv` (mechanical checks),
`data/facet-verdicts.tsv`, `data/probe.txt` (91/91), `data/wikidata-items*.{rq,json}`,
`data/oeis/`, `data/pins.sha256`; `tools/check.py`, `tools/probe.py` (checks the draft digests),
`tools/verdicts.py`, `tools/apply.py`.
