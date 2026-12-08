# Second reading: the MPR (pre-fascicle 5a) classification facets

**Question.** Do the 195 provisional facets (MSC2020 72, ACM CCS 2012 39, Wikidata 44, Wikipedia
40) that [mpr-first-placements](../mpr-first-placements/) (#148) placed on the 37 concept records
of Mathematical Preliminaries Redux hold up when a second reader re-finds each code in its own
authority file (or a fresh Wikidata answer) and reads the pf5a draft pages the placement assumes?
The first reader had reasoned from the records' summaries, not the pages. Frozen rule, sources and
budget: [LOG.md](LOG.md).

**Result.** All 195 codes verify (MSC2020 and CCS in the pinned files; all 41 QIDs and 40
Wikipedia titles in this reader's own Query Service answer). On reading the pages, 190 facets agree
and are now `observed`. Two are corrected and three held, all left `provisional`:

- *submartingale* → Wikidata Q534112 and Wikipedia 'Martingale (probability theory)': broadMatch
  corrected to relatedMatch, since every martingale is a submartingale (p.8) and the target is the
  narrower notion. No labelled Wikidata item for submartingale exists.
- *combinatorial nullstellensatz* → MSC 11C08: the placement's basis (Cauchy–Davenport-type
  applications) is not on pf5a's pages; MPR's own application (answer 116, p.45) is a graph theorem
  proved mod p.
- *k-wise independence* → MSC 68W20 and CCS 'Pseudorandomness and derandomization': pf5a defines
  limited independence (pp.1, 13) but never ties it to randomized algorithms.

**Supported by the pages, not only by the summaries.** MPR's margin on p.7 reads "martingale
differences, see fair sequences" (the fair-sequence exactMatch); answer 59 on p.35 credits the four
functions theorem to Ahlswede and Daykin; answer 101 on p.42 uses coupling from the past; answer
111 on p.44 gives Broder's web-page similarity estimate and minhash; answer 48 on p.34 names
Cantelli's inequality; exercise 121(b) on p.24 proves D(y||x) ≥ 0 (Gibbs' inequality).

**Not done.** OEIS facets (pf5a's Fibonacci dice and urn compositions), relations, content
statements and the five facets above, which need a further reader.

**Files.** `data/check-a.tsv`, `data/recheck-after-write.tsv` (mechanical checks),
`data/facet-verdicts.tsv`, `data/probe.txt` (53/53), `data/wikidata-items*.{rq,json}`,
`data/wikidata-entitysearch*`; `tools/check.py` (takes the two authority files as arguments and
checks their digests), `tools/verdicts.py`, `tools/apply.py`, `tools/probe.py`.
