# First placements for the 37 facet-less MPR concepts

Every concept record from Mathematical Preliminaries Redux (pf5a, Volume 4B's probability primer)
had `facets = []`. This investigation gives each its first placements in MSC2020, ACM CCS 2012,
Wikidata and Wikipedia. Rule, sources and budget are frozen in [LOG.md](LOG.md).

**Result.** 195 facets on 37 concepts (MSC2020 72, ACM CCS 39, Wikidata 44, Wikipedia 40), every
code verified against the pinned authority file or a saved query answer by
[tools/apply.py](tools/apply.py), all `provisional`. Wikidata matches: 18 exactMatch, 12
closeMatch, 5 broadMatch, 2 narrowMatch, 7 relatedMatch. The inventory again has no facet-less
concept.

**Placements worth a second look.**
- *union inequality* → Boole's inequality (exactMatch): MPR's name differs, the statement is the same.
- *four functions theorem* → Ahlswede–Daykin inequality (exactMatch); MSC 05A20 with 06D99 and 60E15 related.
- *fair sequence* → Martingale difference sequence (exactMatch), from the record's own alias.
- *Hoeffding-Azuma inequality* → Azuma's inequality (closeMatch) and Hoeffding's inequality (relatedMatch).
- *method of bounded differences* → McDiarmid's inequality (closeMatch).
- *maximal inequality* → Doob's martingale inequality (closeMatch).
- *almost surely*: MPR's a.s. means Pr(An) → 1 as n → ∞, so it maps to "With high probability"
  (closeMatch); the measure-theoretic "Almost surely" (probability 1) is only relatedMatch.
  *quite surely* (Knuth's own term) is relatedMatch to the same article.
- *nontransitive dice* → Q591254 "intransitive dice", found by entity search.
- *combinatorial Nullstellensatz*: MSC2020's own 05D40 label names it (broadMatch).

**Not settled.** No Wikidata item or enwiki article for the combinatorial Nullstellensatz (entity
search found only an unlabelled item), Ace Now / Say Red (placed relatedMatch to Optimal
stopping), the first moment method (broadMatch to Probabilistic method), Ross's conditional
expectation inequality (relatedMatch to Second moment method). No OEIS facet: no page was read
here; Fibonacci dice sizes and the Pólya urn's uniform compositions are leads for a reader with the
pf5a pages. All facets lack a second reader.
