# classification-crosswalk--pf7a-facets-second-reader: log

Append-only. Times UTC.

## 2026-12-08 06:40 frozen before reading

**Range.** The 16 concept records whose `defined_in` is in pre-fascicle 7a (Section 7.2.2.3,
constraint satisfaction) at master `66f125d9c8`: algorithm-7-2-2-3c, -3d, -3s,
constraint-satisfaction-problem, csp-direct-encoding, csp-log-encoding, csp-order-encoding,
csp-sat-translation, csp-support-encoding, dancing-cells, definition-7-2-2-3v, dom-wdeg-heuristic,
domain-filtering, generalized-arc-consistency, mcc-sparse-set-method, xcc-supports. All 50 facets
in them (every one `provisional`; none had been read against the draft by a second participant)
and the 5 provisional relations; the 37 observed relations are re-checked only for their page
locators where a facet reading passes the same page. Content statements, unit records and
exercise tables are outside this claim.

**Sources.** `fasc7a.ps.gz` from its registry URL (digest must equal the registry pin
24ab2d89…), rendered with ghostscript and pdftotext as a reading aid, not committed; printed page
n is form-feed page n+13 of the rendered text (roman pages precede). The rendering drops the
letter pair "c" in some ligatures ("Se tion"), so scripted probes compare with that letter removed
from both sides. MSC2020 `MSC_2020.csv` (pin f7c88935…) and ACM CCS 2012 SKOS
(`acm_ccs2012-1626988337597.xml`, pin 49f79117…), freshly fetched and digest-checked. Wikidata and
Wikipedia only through answers already saved in the repository; no fresh call.

**Rule.** (Same rule as research/crosswalk/pf8a-second-reader, applied to this range.)
- A facet goes from `provisional` to `observed` only if (a) its code, label, path or sitelink is
  found by this reader in the pinned authority file or saved authority answer, (b) a page of the
  draft that this reader cites says what the placement assumes about the concept, and (c) this
  reader agrees with the match strength after reading the page. The evidence string then names
  the checked file and page and keeps the words "match strength is a classification judgement".
- A disagreement corrects the match or code and leaves the facet `provisional`.
- A relation goes from `provisional` to `observed` only if the located page states it in the
  meaning inventory/README.md gives it; otherwise it stays `provisional` with the reason recorded.
- New facets are written only from a verified code and are `provisional` (one reader).
- Nothing is guessed; what cannot be checked stays as it is and is listed.

**Budget.** This session, at most about two hours of reading; no fresh Wikidata call.

## 2026-12-08 07:20 reading and verdicts

- Fetched `fasc7a.ps.gz`, `MSC_2020.csv` and the CCS SKOS file; all three digests equal their
  pins (24ab2d89…, f7c88935…, 49f79117…). The draft is dated 5 December 2024 on every page.
- Correction to the frozen range: the 16 records carry 3 provisional relations, not 5
  (42 relations in all). The rule is unchanged.
- Check (a), `tools/check.py`: 50/50 facet codes found with the labels, paths and sitelinks quoted
  (`data/check-a.tsv`); the Wikidata and Wikipedia codes of dancing-cells in the saved answers of
  research/crosswalk/facetless-first-placements/data/ (the entity-search answer gives the enwiki
  URI rather than a title, so the loader reads both shapes).
- Check (b), reading pp.38-79: every placement's basis is on the page cited in
  `data/facet-verdicts.tsv`; check (c): this reader agrees with all 50 match strengths (no
  corrections). Two judgement notes: the five CSP-to-SAT encoding records use CCS 'Theorem proving
  and SAT solving', the only SAT concept in CCS 2012, which sits under Hardware validation (the
  same call as research/crosswalk/pf6a-msc-ccs-second-reading); Algorithm D's MSC 68W40 is
  relatedMatch only because p.53 discusses the redundant work of revise calls.
- Relations (`data/relation-verdicts.tsv`): all 39 observed relations re-read on their located
  pages and agree; the 3 provisional ones stay provisional with the reason now in their evidence:
  Algorithm D 'solves' the CSP (it filters to domain consistency or wipeout, p.52, and computes no
  solutions); the CSP 'requires' reversible memory (p.57 calls the trail one common solver
  approach); domain filtering 'requires' Horn functions (p.49 offers dual Horn clauses as 'one way
  to understand' propagation; the observed link to Algorithm 7.1.1C already records the identity).
- `tools/apply.py` raised the 50 facets to `observed` with evidence naming the checked file and
  page and keeping the match strength a judgement; the 6 dancing-cells facets also cite the earlier
  agreeing reader (research/verify/facetless-placements-second-reader). No new facets: no saved
  Wikidata answer covers these concepts and this run made no fresh call.
- Validator: 0 problems, 12 accepted by the baseline. `frontier.py check`: 0 errors, 0 warnings.

## 2026-12-08 07:25 re-check sample

After writing, `tools/probe.py` re-found 25 phrases on their stated pages of the rendered draft
(`data/probe.txt`, 25/25), covering every page cited by a promoted facet's basis except pp.46 and 54,
read directly. Four first-draft probe phrases failed only because the rendering drops fi/fl
ligatures and interleaves margin index terms; they were replaced by phrases from the same
sentences before the final run.
