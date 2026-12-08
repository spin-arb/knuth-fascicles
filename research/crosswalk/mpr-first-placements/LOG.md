# classification-crosswalk--mpr-first-placements: log

Append-only. Times UTC.

## 2026-12-08 04:15 frozen before lookup

**Range.** The 37 concept records in `inventory/concepts/` whose `facets` array was empty at
master `fe398aa2b7`, all defined in pf5a (Mathematical Preliminaries Redux, the probability primer
that opens Volume 4B) by fascicle-inventory--pf5a-mpr-concepts: ace-now, almost-surely,
cantelli-inequality, chebyshevs-inequality, combinatorial-nullstellensatz, conditional-expectation,
conditional-expectation-inequality, conditional-probability, coupling-of-random-variables,
doob-martingale, fair-sequence, first-moment-principle, fkg-inequality, four-functions-theorem,
hoeffding-azuma-inequality, importance-sampling, jensens-inequality, k-wise-independence,
kolmogorovs-inequality, markovs-inequality, martingale, maximal-inequality,
method-of-bounded-differences, minwise-independent-permutations, nontransitive-dice,
optional-stopping-principle, paley-zygmund-inequality, polya-urn-model, probability-space,
quite-surely, random-variable, relative-entropy, second-moment-principle, stopping-rule,
submartingale, union-inequality, wald-equation.

**Schemes.** MSC2020, ACM CCS 2012, Wikidata, Wikipedia (en). OEIS only where a page located in
this investigation prints numbers an entry lists; no pages are read here, so no OEIS facet.

**Authorities.** The same pins as classification-crosswalk--facetless-first-placements: MSC2020
`https://msc2020.org/MSC_2020.csv` (sha256 f7c88935…d3c78c) and the ACM CCS 2012 SKOS file
(sha256 49f79117…c868dc045), both fetched afresh into gitignored `sources/cache/` today and
digest-checked; Wikidata Query Service (queries and JSON answers in `data/`).

**Rule.** Every concept gets at least one MSC2020 placement; Wikidata and Wikipedia where an item
or enwiki article exists whose subject is the concept or a stated broader, narrower or related
subject; ACM CCS where a CCS concept's scope covers it. Every facet names scheme, exact code,
SKOS match strength, standing and evidence. `tools/apply.py` writes a facet only after finding the
code in the pinned file or saved answer; a Wikipedia facet only through an enwiki sitelink returned
by Wikidata. All `standing = "provisional"` (classification judgements). No `exactMatch` to an MSC
or CCS class. No guessed QIDs. The basis column of `data/proposals.tsv` reasons from the record's
own summary and aliases, which carry the located pf5a content.

**Budget.** About two hours; at most two Wikidata queries per batch plus one re-check query.

## 2026-12-08 04:35 lookups and placements

- Wikidata enwiki-title query for 51 candidate titles (`data/wikidata-enwiki-titles.rq`, 42 found,
  answer `data/wikidata-enwiki-titles-2026-12-08.json`). Not found by exact title: Combinatorial
  Nullstellensatz, Nontransitive dice, First moment method, Harris inequality, Efron's dice,
  Tail probability (redirects or no article).
- Entity search (`data/wikidata-entitysearch.rq`) for nine labels: "Nontransitive dice" and
  "Intransitive dice" both find Q591254 (enwiki Intransitive dice). "Combinatorial
  Nullstellensatz" finds only Q64117603, an item with no label or sitelink in the answer, not used.
  Nothing for Ace Now, Say Red, fair sequence, maximal inequality, four functions theorem, first
  moment method.
- `data/proposals.tsv`: 195 facets for the 37 concepts (MSC2020 72, ACM CCS 39, Wikidata 44,
  Wikipedia 40). `tools/apply.py --check` verified 195/195, then wrote them. No concept in the
  range is left facet-less; combinatorial-nullstellensatz has MSC and CCS only.

## 2026-12-08 04:45 re-verification and checks

- Live re-query of 14 QIDs (`data/recheck.rq`, answer `data/recheck-2026-12-08.json`): all 14
  items resolve and each enwiki sitelink equals the Wikipedia facet title written beside it
  (15 Wikidata/Wikipedia pairs agree, 0 disagree).
- All 72 MSC codes and 39 CCS ids re-found by `apply.py --check` against the digest-checked files.
- `frontier.py check`: 0 errors, 0 warnings. The MSC codes extract is regenerated under its own
  investigation (classification-crosswalk--msc-codes-extract-mpr).
