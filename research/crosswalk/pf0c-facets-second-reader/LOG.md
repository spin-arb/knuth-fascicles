# classification-crosswalk--pf0c-facets-second-reader: log

Append-only. Times UTC.

## 2026-12-08 00:50 frozen before reading

**Range.** The 14 concept records whose `defined_in` is pre-fascicle 0c (Section 7.1.2, Boolean
evaluation) at master `3e8e4702e8`: algorithm-7-1-2l, binary-decoder, boolean-chain,
boolean-complexity-lower-bounds, cost-seven-s-box, footprint-heuristic, full-adder,
functional-decomposition, minimum-memory-computation, partial-boolean-function, theorem-7-1-2l,
theorem-7-1-2s, tic-tac-toe-boolean-player, top-down-bottom-up-chain-search. All 44 facets in them
(MSC2020, Wikidata, Wikipedia; every one `provisional`, placed by the first inventory reader in
research/inventory/pf0c-boolean-evaluation and not read against the draft by a second participant).
The records carry no provisional relations; their 21 observed relations are re-checked only where a
facet reading passes the same page. Content statements, unit records and exercise tables are
outside this claim.

**Sources.** `fasc0c.ps.gz` from its registry URL (digest must equal the registry pin
413e1f3b…), rendered with ghostscript and pdftotext as a reading aid, not committed; printed page
n is form-feed page n+5 of the rendered text (title and preface pages precede). MSC2020
`MSC_2020.csv` (pin f7c88935…) and ACM CCS 2012 SKOS (`acm_ccs2012-1626988337597.xml`, pin
49f79117…), freshly fetched and digest-checked. Wikidata and Wikipedia only through the answer
saved by the first reader (research/inventory/pf0c-boolean-evaluation/data/
wikidata-enwiki-titles-2026-12-06.json); no fresh call.

**Rule.** (Same rule as research/crosswalk/pf8a-second-reader and pf7a-facets-second-reader.)
- A facet goes from `provisional` to `observed` only if (a) its code, label or sitelink is found by
  this reader in the pinned authority file or saved authority answer, (b) a page of the draft that
  this reader cites says what the placement assumes about the concept, and (c) this reader agrees
  with the match strength after reading the page. The evidence string then names the checked file
  and page and keeps the words "match strength is a classification judgement".
- A disagreement corrects the match or code and leaves the facet `provisional`.
- New facets are written only from a verified code and are `provisional` (one reader).
- Nothing is guessed; what cannot be checked stays as it is and is listed.

**Budget.** This session, at most about two hours of reading; no fresh Wikidata call.

## 2026-12-08 01:15 reading and verdicts

- Fetched `fasc0c.ps.gz`, `MSC_2020.csv` and the CCS SKOS file; all three digests equal their pins
  (413e1f3b…, f7c88935…, 49f79117…). None of the 44 facets is a CCS facet; the CCS file is
  digest-checked only because the shared checking tool requires it.
- Check (a), `tools/check.py`: 44/44 facet codes found with the labels and sitelinks quoted
  (`data/check-a.tsv`); the Wikidata and Wikipedia codes in the first reader's saved answer.
- Check (b), reading pp.0-33 of the draft: every placement's basis is on the page cited in
  `data/facet-verdicts.tsv`. Check (c): this reader agrees with 41 match strengths and disagrees
  with 3, all on direction or strength, none on the code:
  - boolean-complexity-lower-bounds, MSC 68Q17 `closeMatch` -> `broadMatch`: the record is lower
    bounds on Boolean chain cost (pp.26-29); 68Q17 covers lower bounds in every model together with
    completeness and approximation hardness, so it contains the concept.
  - cost-seven-s-box, Wikidata Q748364 and en:S-box `narrowMatch` -> `broadMatch`: the record is
    the class of 4x4-bit S-boxes whose four coordinates all cost 7 (exercise 58, p.33); the
    substitution-box entry is the general notion and so broader. inventory/README.md fixes the
    direction ("broadMatch says the MSC class is broader"), and the first reader's direction was
    reversed.
  The three corrected facets stay `provisional` (one reader for the corrected match) with the
  reason appended to their evidence.
- `tools/apply.py` raised the 41 agreed facets to `observed` with evidence naming the checked file
  and page and keeping the match strength a judgement, corrected the 3 others, and re-parsed every
  record comparing all other fields. Relations untouched (all 21 already observed; the facet
  readings on pp.1, 4-7, 11-13, 15-19, 21-22, 26, 33 pass their located pages and agree).
- Validator: 0 problems, 12 accepted by the baseline. `frontier.py check`: 0 errors, 0 warnings.

## 2026-12-08 01:20 re-check sample

After writing, `tools/probe.py` re-found 25 phrases on their stated pages of the rendered draft
(`data/probe.txt`, 25/25), covering every page cited by a verdict. One first-draft phrase (p.28)
failed only because the rendering drops the "fi" ligature and interleaves margin index terms; it was
replaced by a phrase from the same paragraph.
