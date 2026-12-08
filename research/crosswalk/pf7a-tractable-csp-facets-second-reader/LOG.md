# classification-crosswalk--pf7a-tractable-csp-facets-second-reader: log

Append-only. Times UTC.

## 2026-12-08 02:55 frozen before reading

**Range.** The 21 concept records added for pre-fascicle 7a pp.79-106 (Section 7.2.2.3, tractable
CSPs and their universal algebra) by fascicle-inventory--pf7a-tractable-csp (#139, master
`0c2eb45ebe`): algorithm-7-2-2-3n, algorithm-7-2-2-3v, clone-of-operations,
connected-row-convex-constraint, csp-indicator-problem, csp-polymorphism, galois-connection,
implicational-constraint, lemma-7-2-2-3m, lemma-7-2-2-3n, lemma-7-2-2-3r, maltsev-operation,
max-closed-constraint, near-unanimity-operation, path-consistency, potent-relation-set,
theorem-7-2-2-3d, theorem-7-2-2-3f, theorem-7-2-2-3i, theorem-7-2-2-3p, theorem-7-2-2-3r.
All 40 facets on them (30 MSC2020, 10 ACM CCS 2012), every one `provisional` and placed by one
reader. These are the only pre-fascicle facets that no second participant has read; the other
ten provisional pre-fascicle facets (pf8a, pf5b, pf1a, pf1b, pf2a) have already had a second or
further reading and await a different reader for a correction or dispute, so they are outside
this claim. Relations, content statements, unit records and Wikidata/Wikipedia placements are
outside this claim.

**Sources.** `fasc7a.ps.gz` from its registry URL (digest must equal the registry pin
24ab2d89…), rendered with ghostscript and pdftotext as a reading aid, not committed; printed page
n is form-feed page n+13 of the rendered text. MSC2020 `MSC_2020.csv` (pin f7c88935…) and ACM CCS
2012 SKOS (`acm_ccs2012-1626988337597.xml`, pin 49f79117…), freshly fetched and digest-checked.
No Wikidata or Wikipedia call.

**Rule.** (Same rule as research/crosswalk/pf7a-facets-second-reader.)
- A facet goes from `provisional` to `observed` only if (a) its code and label or path are found
  by this reader in the pinned authority file, (b) a page of the draft that this reader cites
  says what the placement assumes about the concept, and (c) this reader agrees with the match
  strength after reading the page. The evidence string then names the checked file and page and
  keeps the words "match strength is a classification judgement".
- A disagreement corrects the match or code and leaves the facet `provisional`.
- New facets are written only from a code verified in the pinned file and are `provisional`.
- Nothing is guessed; what cannot be checked stays as it is and is listed.
- Before integration, all written facets are re-checked by script against the authority files.

**Budget.** This session, at most about two hours of reading; no web calls beyond the three
pinned files.

## 2026-12-08 03:25 reading and verdicts

- Fetched `fasc7a.ps.gz`, `MSC_2020.csv` and the CCS SKOS file; all three digests equal their
  pins (24ab2d89…, f7c88935…, 49f79117…). The draft is dated 5 December 2024 on every page.
- Check (a), `tools/check.py`: 40/40 facet codes found in the pinned files with the labels and
  paths the records quote (`data/check-a.tsv`). The ten CCS facets had said "not re-read here";
  the concept 'Theory of computation → Logic → Constraint and logic programming' is now read in
  the pinned SKOS file itself.
- Checks (b) and (c), reading pp.79-106: every placement's basis is on the pages cited in
  `data/facet-verdicts.tsv`, and this reader agrees with all 40 match strengths (no corrections).
  Judgement note: csp-polymorphism's 08A40 relatedMatch is conservative; broadMatch would also be
  defensible (Pol(Gamma) is a clone, p.95, and clone-of-operations carries 08A40 broadMatch), so
  it is agreed as written. Theorem 7.2.2.3D's CCS relatedMatch is agreed because the theorem is a
  complexity classification rather than constraint programming as such.
- `tools/apply.py` wrote the 40 verdicts (each re-parsed and compared field by field); the first
  reader's evidence is kept in front, with its trailing "no second reader yet" removed.
- After writing: `tools/check.py` re-run on the written records gives the same 40/40
  (`data/recheck-after-write.tsv`, byte-identical to `data/check-a.tsv`); 29/29 scripted page
  probes found (`data/probe.txt`); validate.py 0 problems; frontier.py check 0 errors.
