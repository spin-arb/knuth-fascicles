# classification-crosswalk--pf8a-second-reader: log

Append-only. Times UTC.

## 2026-12-07 23:20 frozen before reading

**Range.** The 10 concept records whose `defined_in` is in pre-fascicle 8a (Section 7.2.2.4,
Hamiltonian paths and cycles) at master `03c305fad`: algorithm-7-2-2-4b, -4c, -4e, -4e-plus, -4f,
-4h, -4w, hamiltonian-cycle-problem, knights-tour, shift-and-save-or-bump-digraph. All 22
relations and all 42 facets in them. Unit records and exercise tables are outside this claim.

**Sources.** `fasc8a.ps.gz` from its registry URL (digest must equal the registry pin
edf5e819…), rendered with ghostscript and pdftotext as a reading aid, not committed; printed page
n is PDF page n+6, roman iv is PDF page 4. MSC2020 `MSC_2020.csv` (pin f7c88935…) and ACM CCS 2012
SKOS (pin 49f79117…), freshly fetched and digest-checked. Wikidata only through answers already
saved in the repository, plus at most one fresh call (the preference for this run is local sources
over rate-limited services). No Wikipedia API.

**Rule.**
- A relation goes from `provisional` to `observed` only if the located page states the relation
  in the meaning inventory/README.md gives it; a wrong page locator is corrected; a relation the
  page does not state in that meaning stays `provisional` with the reason in data/relations.tsv.
- A facet goes from `provisional` to `observed` only if (a) its code, label, path or sitelink is
  found by this reader in the pinned authority file or saved authority answer, (b) the TAOCP page
  its basis cites says what the basis says, and (c) this reader agrees with the match strength
  after reading the page. The evidence string then says what was checked and keeps the words
  "match strength is a classification judgement". Facets that a previous independent reader also
  checked (research/verify/facetless-placements-second-reader/data/verdicts.tsv) are noted as such.
- A disagreement corrects the match or code and leaves the facet `provisional`.
- New facets are written only from a verified code and are `provisional` (one reader).
- Nothing is guessed; what cannot be checked stays as it is and is listed.

**Budget.** This session, at most about two hours; one fresh Wikidata call.

## 2026-12-07 23:35 reading and verdicts

- Fetched `fasc8a.ps.gz`, `MSC_2020.csv` and the CCS SKOS file; all three digests equal their
  pins (edf5e819…, f7c88935…, 49f79117…). The draft is dated 8 May 2026 on every page.
- One fresh Wikidata call (wbgetentities for two enwiki titles) answered HTTP 429; not retried.
  Every Wikidata and Wikipedia check uses the saved Query Service answers in
  research/crosswalk/facetless-first-placements/data/, which also list 'Hamiltonian path problem'
  (Q987652), so the old title judgement on hamiltonian-cycle-problem could be checked locally.
- Check (a), `tools/check.py`: 42/42 facet codes found with the labels, paths and sitelinks quoted
  (`data/check-a.tsv`).
- Check (b), reading the cited pages: `data/facet-verdicts.tsv` (41 agree, 1 corrected) and
  `data/relation-verdicts.tsv` (25 rows: 18 agree, 2 promoted, 2 kept provisional, 1 demoted,
  2 locators corrected, 1 added). Corrections: CCS Backtracking on Algorithm H relatedMatch ->
  broadMatch (H14 'Back up', H15 'Undo changes'); Algorithm W 'implements backtracking' observed ->
  provisional (W1-W7 are one greedy linear-time pass; only the paired program's name says
  backtracking); knight's tour enters on p.3, not p.2; SB(m, n) exercises are all on p.63.
- `tools/apply.py` wrote the verdicts and 8 new provisional facets (Algorithm E: 05C45, 05C30, CCS
  graph enumeration, Q9197353, en:Hamiltonian cycle; knight's tour: Q12524, 05C45;
  Hamiltonian cycle problem: Q987652), re-parsing every record and comparing every field.
- Validator: 0 problems, 14 accepted by the baseline. `frontier.py check`: 0 errors, 0 warnings.

## 2026-12-07 23:40 re-check sample

After writing, `tools/probe.py` re-found 15 phrases on their stated pages of the rendered draft
(`data/probe.txt`, 15/15): B "a variant of Algorithm H" (p.32); C2's cycle-cover clauses (p.40);
E+ derivation (p.29) and exercises 207 and 210 (p.61); W's linear-time remark (p.7); "NP-complete
Hamiltonian path problem" (p.8); H14 and H15 (p.15); the knight's tour as a Hamiltonian cycle
(p.3); exercises 223 and 225 (p.63); the de Bruijn correspondence (p.109); SSBIDIHAM and the
transfer-matrix method (p.45).
