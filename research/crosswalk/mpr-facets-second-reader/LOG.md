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

## 2026-12-08 05:50 reading and verdicts

- Fetched `fasc5a.ps.gz`, `MSC_2020.csv` and the CCS SKOS file; all three digests equal their
  pins (81293c62…, f7c88935…, 49f79117…). The draft is dated 11 September 2019.
- Correction to the frozen note on sources: printed page n is form-feed page n+5 of the rendered
  text, not n+6 (page 4's running head is on form-feed page 9). The probes use n+5.
- Wikidata: one query for all 41 QIDs used (`data/wikidata-items.rq`, answer
  `data/wikidata-items-2026-12-08.json`): 41/41 resolve, each with a label and description naming
  the subject the placement assumes and an enwiki sitelink equal to every Wikipedia facet beside it.
  One follow-up entity search (`data/wikidata-entitysearch.rq`) for "submartingale" and
  "supermartingale" finds only two unlabelled items, not usable.
- Check (a), `tools/check.py`: 195/195 codes found (`data/check-a.tsv`).
- Checks (b) and (c), reading the pages in `data/facet-verdicts.tsv` (pp.1-25 and answers
  pp.34-45): 190 agree; 2 disagree; 3 held.
  - Disagree: submartingale's Wikidata Q534112 ('martingale') and Wikipedia 'Martingale
    (probability theory)' were broadMatch, but every martingale is a submartingale (p.8), so the
    target is narrower; corrected to relatedMatch, left provisional for a further reader.
  - Held (basis not on the pages, left provisional with a note): combinatorial-nullstellensatz MSC
    11C08 (the first reader's Cauchy–Davenport basis is absent; pf5a's application, answer 116 on
    p.45, is a graph theorem mod p); k-wise-independence MSC 68W20 and CCS 'Pseudorandomness and
    derandomization' (pf5a defines k-wise independence on pp.1 and 13 but never ties it to
    randomized algorithms or derandomisation).
  - Judgement notes on agreed facets: fair-sequence's exactMatch to 'Martingale difference
    sequence' is supported by MPR's own margin entry on p.7 ('martingale differences, see fair
    sequences'); four-functions-theorem's exactMatch to the Ahlswede–Daykin inequality by answer
    59 on p.35, which credits Ahlswede and Daykin; coupling's CFTP facets by answer 101 on p.42;
    minwise-independent-permutations' retrieval and Jaccard facets by answer 111 on p.44 (Broder's
    web-page similarity, minhash).
- `tools/apply.py` wrote the 195 verdicts (re-parsed, compared field by field; the first reader's
  evidence kept in front).
- After writing: `tools/check.py` on the written records gives the same 195/195 codes
  (`data/recheck-after-write.tsv`); 53/53 scripted page probes found (`data/probe.txt`);
  validate.py 0 problems; frontier.py check 0 errors.

## 2026-12-08 05:12 timestamp correction

- The two headings above carry wrong times: the frozen rule was written at about 05:06 and the
  reading entry at about 05:10 UTC (clock read after writing). Their content is unchanged.
