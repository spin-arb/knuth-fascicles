# LOG: pf6a MSC2020 / ACM CCS 2012 second reading

Claim `classification-crosswalk--pf6a-msc-ccs-second-reading`, mechanism `facets:msc2020-ccs:pf6a`,
session c87720edf4a8, acquired 2026-12-07 23:15Z from origin/master 03c305fad. Swarm run 94546b
peer; launch preference: provisional fascicle records toward confirmed classifications, a
fascicle no live hold covers, local sources over rate-limited OEIS and Wikidata queries.

## Frozen before reading (23:25Z)

**Range.** The 30 concept records whose first `defined_in` is `pf6a:7.2.2.2` (list in
`data/concepts.txt`), and on them every facet with scheme `msc2020` (51) or `acm-ccs-2012` (34): 85
facets, all `provisional` at 03c305fad. The three Wikipedia facets and the one OEIS facet (already
`observed`) are out of range and untouched.

**Sources.** MSC_2020.csv and the ACM CCS 2012 SKOS file, fetched fresh, digests equal to the
pins (f7c88935…d3c78c, 49f79117…dc045); `fasc6a.ps.gz` fetched fresh, digest equal to
`sources/registry.tsv` (a2004921…634cbf), rendered locally with Ghostscript pdfwrite and read with
`pdftotext -layout`; draft page = PDF page index − 7 (index 8 carries the running head "1").
Nothing is vendored or transcribed.

**Check A (mechanical, every facet).** `tools/check_a.py`: MSC code is a row of the file and the
quoted label equals its text; CCS dotted id is a chain of `skos:narrower` concepts whose prefLabels
equal the quoted path; no `exactMatch` to MSC or CCS (the rule in
`inventory/vocabularies/msc2020/README.md`: a concept is narrower than its MSC subject class).

**Check B (judgement, every facet).** The concept is found as the record describes on at least
one of its located pf6a pages (the `at` of its content rows), and the class's scope (MSC text and
description with its "See also" pointers; CCS path and narrower children) fits the recorded match
strength: `broadMatch` when the concept is an instance or special case of the class's subject,
`relatedMatch` when the class is a secondary or neighbouring home, `closeMatch` only when the
class and the concept are nearly coextensive.

**Verdicts and what they do.**
- `agree`: both checks pass. Raise the facet to `standing = "observed"` (the route the MSC
  vocabulary note and inventory/README.md give a second reader who checked the primary sources),
  and append to its evidence "; second reading (crosswalk pf6a-msc-ccs-second-reading): code and
  scope re-read in the pinned file, concept read on pf6a pNN, match agreed".
- `agree-note`: passes, with a remark recorded in `data/verdicts.tsv`; raised as for `agree`.
- `disagree`: the match strength or the class is wrong. Correct it in the record with the reason
  in its evidence; a corrected facet is a new judgement and stays `provisional`.
- `unsettled`: the page reading cannot decide it; leave the facet unchanged.

**Budget.** At most 2 hours of reading and one PR; no network queries beyond the three file
fetches.

## Run notes
- 23:20Z authority files and fasc6a.ps.gz fetched; three digests equal the pins. Ghostscript
  installed from the distribution to render the PostScript (pdfwrite), then `pdftotext -layout`.
- Check A before the edit: 85/85 ok apart from the one exactMatch (satisfiability-problem, 68R07).
- Check B: concepts located by keyword on their cited pages; two cited pages corrected in the
  reading (Algorithm C's display is on p.68, the k-SAT threshold first on p.50). Verdicts 59
  agree, 23 agree-note, 3 disagree, 0 unsettled.
- `tools/apply.py` edited one line per facet; `software/validate/validate.py` 0 problems; check A
  after the edit 85/85 ok (all 85 facets re-verified, above the stop test's 10).
- Spend: about 45 minutes; no OEIS or Wikidata query.
