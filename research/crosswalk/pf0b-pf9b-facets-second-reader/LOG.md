# classification-crosswalk--pf0b-pf9b-facets-second-reader: log

Append-only. Times UTC.

## 2026-12-08 01:00 frozen before reading

**Range.** The concept records located in pre-fascicles 0b (Section 7.1.1) and 9b (Section 7.2.2.8)
that carry provisional facets, that no earlier second reading touched, and that no live hold owns at
master `0bcbb1726c`: from pf0b, algorithm-7-1-1e, corollary-7-1-1f, corollary-7-1-1q, lemma-7-1-1m,
multilinear-representation, prime-implicant, subcube, theorem-7-1-1g, theorem-7-1-1q (16 facets);
from pf9b, algorithm-7-2-2-8p, delta-tree, fullswap, rookwise-connectivity, union-find (21 facets).
All 37 provisional facets (MSC2020, ACM CCS 2012, Wikidata, Wikipedia), plus the 3 provisional
relations of these records. Already observed facets (two OEIS, union-find's Wikidata and Wikipedia)
are left as they are. The other 22 pf0b records are owned by
reproduce-and-verify--pf0b-content-second-reader (PR 117) and 9 pf9b/pf9c records by
classification-crosswalk--wikidata-oeis-7-2-2-backtracking (PR 116); they are outside this claim.
Content statements, unit records and exercise tables are outside it too.

**Sources.** `fasc0b.ps.gz`, `fasc9b.ps.gz` and `fasc12a.ps.gz` (union-find's other location) from
their registry URLs; digests must equal the registry pins (f704c4ba…, d8ebee21…, 95e0d43e…).
Rendered with ghostscript and pdftotext as a reading aid, not committed; in all three, printed page
n is form-feed page n+3 of the rendered text. MSC2020 `MSC_2020.csv` (pin f7c88935…) and ACM CCS 2012
SKOS (`acm_ccs2012-1626988337597.xml`, pin 49f79117…), freshly fetched and digest-checked. Wikidata
and Wikipedia only through the answers saved by the first readers
(research/inventory/pf1b-bdd/data/wikidata-enwiki-titles-2026-12-04.json and
research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json); no fresh
call.

**Rule.** Same as research/crosswalk/pf0c-facets-second-reader (and pf7a, pf8a before it):
- A facet goes from `provisional` to `observed` only if (a) its code, label or sitelink is found by
  this reader in the pinned authority file or saved authority answer, (b) a page of the draft that
  this reader cites says what the placement assumes about the concept, and (c) this reader agrees
  with the match strength after reading the page. The evidence then names the checked file and page
  and keeps the match strength a classification judgement.
- A disagreement corrects the match (or the code, only to one read in the pinned file) and leaves
  the facet `provisional`, with the reason appended.
- A provisional relation becomes `observed` only if this reader reads it on a cited page.
- No new facets; nothing guessed; what cannot be checked stays as it is and is listed.

**Budget.** This session, at most about two hours of reading; no fresh Wikidata call.

## 2026-12-08 01:35 reading and verdicts

- Fetched the three drafts, `MSC_2020.csv` and the CCS SKOS file; all five digests equal their
  pins. ghostscript was installed in the container to render the drafts.
- Check (a), `tools/check.py`: 37/37 provisional facet codes found with the labels and sitelinks
  quoted (`data/check-a.tsv`). The tool also lists the 4 already-observed facets it does not check
  (OEIS, and union-find's Wikidata entity read from a different saved file).
- Check (b), reading pf0b pp.6, 8-9, 19-20, 28, 37, 55-56, pf9b pp.1, 5, 7, 11-13, 21 and pf12a p.1:
  every placement's basis is on the page cited in `data/facet-verdicts.tsv`. Check (c): this reader
  agrees with 33 and disagrees with 4:
  - prime-implicant, Wikidata Q1291626 and en:Implicant `closeMatch` -> `broadMatch`: the record is
    the prime implicant (an implicant none of whose literals can be removed, pf0b p.8), and the
    item and article are about implicants in general.
  - algorithm-7-2-2-8p, ACM CCS Backtracking `relatedMatch` -> `broadMatch`: p.12 introduces the
    method as a backtrack algorithm and p.13 states it as Algorithm P, so it is an instance of the
    CCS concept, not merely related to it.
  - delta-tree, MSC 68P05 `relatedMatch` -> 05C05 `broadMatch`: the delta tree (Fig. 296, p.5) is a
    rooted tree whose root-to-level paths are exactly the valid rotor-offset sequences; it is a
    combinatorial characterisation enumerated by brute force, not a storage or retrieval structure.
    05C05 'Trees' read in the pinned MSC file.
  The four corrected facets stay `provisional` (one reader for the correction).
- Relations: algorithm-7-2-2-8p implements backtracking (pf9b pp.12-13), fullswap specialises
  involution (pf9b p.1: a fullswap is a derangement and an involution) and union-find applied-to
  enigma-machine (pf9b p.7: Algorithm 2.3.3E, "also known as a union-find algorithm", deduces the
  plugboard equivalences) were read on their pages; all three are now `observed`.
- Noted, not changed: algorithm-7-2-2-8p's first-reading evidence cites pf9b pp.11-12; the
  algorithm itself is stated on p.13 (pp.11-12 set up the problem and the method).
- `tools/apply.py` raised 33 facets and 3 relations to `observed`, corrected 4 facets, and re-parsed
  every record comparing all other fields.
- Validator: 0 problems, 12 accepted by the baseline; its tests OK; site build and 30/30 locator
  queries pass. `frontier.py check`: 0 errors, 0 warnings.

## 2026-12-08 01:45 re-check sample

After writing, `tools/probe.py` re-found 24 phrases on their stated pages of the rendered drafts
(`data/probe.txt`, 24/24), covering every page cited by a verdict except pf0b p.55 (the start of
answer 30, read but not probed). Two first-draft phrases (pf0b pp.6, 20) failed only because the
rendering drops the "fi" ligature and interleaves subscripts; they were replaced by phrases from the
same sentences.
