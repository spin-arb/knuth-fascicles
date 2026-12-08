# classification-crosswalk--mpr-facets-second-reader: log

Append-only. Times UTC.

## 2026-12-08 05:15 frozen before reading

**Range.** The 195 facets (MSC2020 72, ACM CCS 2012 39, Wikidata 44, Wikipedia 40) that
classification-crosswalk--mpr-first-placements (#148, master `4d2a68b440`) placed on the 37 concept
records defined in pre-fascicle 5a (Mathematical Preliminaries Redux): ace-now, almost-surely,
cantelli-inequality, chebyshevs-inequality, combinatorial-nullstellensatz, conditional-expectation,
conditional-expectation-inequality, conditional-probability, coupling-of-random-variables,
doob-martingale, fair-sequence, first-moment-principle, fkg-inequality, four-functions-theorem,
hoeffding-azuma-inequality, importance-sampling, jensens-inequality, k-wise-independence,
kolmogorovs-inequality, markovs-inequality, martingale, maximal-inequality,
method-of-bounded-differences, minwise-independent-permutations, nontransitive-dice,
optional-stopping-principle, paley-zygmund-inequality, polya-urn-model, probability-space,
quite-surely, random-variable, relative-entropy, second-moment-principle, stopping-rule,
submartingale, union-inequality, wald-equation. Every facet is `provisional` with one reader, who
reasoned from the records' summaries rather than the draft pages. Relations, content statements,
unit records and OEIS placements are outside this claim.

**Sources.** `fasc5a.ps.gz` from its registry URL (digest must equal the registry pin
81293c62…), rendered with ghostscript and pdftotext as a reading aid, not committed; printed page n
is form-feed page n+6 of the rendered text. MSC2020 `MSC_2020.csv` (pin f7c88935…) and ACM CCS 2012
SKOS (`acm_ccs2012-1626988337597.xml`, pin 49f79117…), freshly fetched and digest-checked.
Wikidata: one fresh Query Service query by this reader for every QID used (label, English
description, enwiki sitelink), answer saved in `data/`.

**Rule.** (The rule of research/crosswalk/pf7a-facets-second-reader, extended to Wikidata and
Wikipedia.)
- An MSC2020 or CCS facet goes from `provisional` to `observed` only if (a) its code and label or
  path are found by this reader in the pinned authority file, (b) a page of the draft that this
  reader cites says what the placement assumes about the concept, and (c) this reader agrees with
  the match strength after reading the page.
- A Wikidata facet goes to `observed` only if (a) this reader's own query returns the item with a
  label and description naming the subject the placement assumes, and (b), (c) as above. A
  Wikipedia facet goes to `observed` only if its title is the enwiki sitelink of that item in this
  reader's answer, and (b), (c) as above.
- The evidence string then names the checked file or answer and the page, and keeps the words
  "match strength is a classification judgement".
- A disagreement corrects the match or code and leaves the facet `provisional`; a facet whose
  basis is not on the pages stays `provisional` with a note.
- New facets are written only from a code verified in the pinned file or this reader's answer and
  are `provisional`.
- Nothing is guessed; what cannot be checked stays as it is and is listed.
- Before integration, all written facets are re-checked by script against the authority files.

**Budget.** At most about ninety minutes of reading (custody deadline 07:03Z); one Wikidata query
plus at most one follow-up.
