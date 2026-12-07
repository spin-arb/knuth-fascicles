# reproduce-and-verify--facetless-placements-second-reader: log

Append-only. Times UTC. Claim acquired 2026-12-07T22:09Z by claude-code (session f00dbf163b74),
base master `77ad5ddd3`. Draws on `77ad5ddd3:research/crosswalk/facetless-first-placements`
(merged in #88). Pre-launch preference: second readings of the records merged on 7 December.

## 2026-12-07 22:12 frozen before reading any facet against an authority

**Population.** Every facet on the 22 concept records that classification-crosswalk--facetless-
first-placements placed (the list frozen in its LOG.md 21:20 entry), read from the
`inventory/concepts/*.toml` files at `77ad5ddd3`, not from its `proposals.tsv`. The proposals
file is compared with the written facets separately (same concept, scheme, code, match).

**Authorities, fetched afresh by this reader.** MSC2020 `https://msc2020.org/MSC_2020.csv` and
ACM CCS 2012 SKOS `https://dl.acm.org/pb-assets/dl_ccs/acm_ccs2012-1626988337597.xml`, both
re-downloaded 2026-12-07T22:09Z; sha256 must equal the pins (f7c88935…d3c78c, 49f79117…c868dc045)
or the check stops. Wikidata: every QID re-fetched through `Special:EntityData/Q….json`
(a different endpoint from the author's Query Service), at most 30 requests. OEIS: live entry
fetch attempted once per A-number; if refused (HTTP 429 seen at 22:09Z), the saved author JSON is
read and the numeric claim it supports is recomputed independently.

**Check A (mechanical, every facet).**
1. MSC2020: code present; the label the evidence quotes equals the CSV label (after TeX-markup
   stripping).
2. ACM CCS: every dotted id is a `skos:Concept`; each id is a `skos:narrower` child of the
   previous one; the arrow path the evidence quotes equals the prefLabel chain.
3. Wikidata: item exists, is not a redirect or disambiguation page (P31 Q4167410), and its English
   label equals the label the evidence quotes; its enwiki sitelink equals the record's Wikipedia
   facet title where the evidence ties the two.
4. Wikipedia: title equals the enwiki sitelink of a Wikidata item cited in its evidence.
5. OEIS: A-number and name as quoted; the cited terms present; the arithmetic restated in the
   evidence recomputed.
6. Every facet has `standing = "provisional"`, no `exactMatch` to MSC or CCS (the author's rule).

**Check B (judgement, every facet).** From the record's own `summary`, `defined_in` and relations
only, is the SKOS strength defensible? exactMatch/closeMatch only when the target is the concept
itself; broadMatch when the target's subject properly contains the concept; narrowMatch the
reverse; relatedMatch when the target is associated but neither contains the other. A facet whose
direction is reversed, whose target is a different thing (a homonym), or whose strength
contradicts the author's own basis is a **disagreement**; a defensible but arguable choice is
**agree (note)**. A concept the record's text plainly places somewhere no facet reflects is a
lead, not a disagreement.

**Outputs and authority.** Verdict per facet in `data/verdicts.tsv`; tools in `tools/`. This
claim owns only `research/verify/facetless-placements-second-reader/`: disagreements are
recorded with the recommended correction, not written into `inventory/` here.

**Budget.** About 1.5 hours of wall time; at most 30 Wikidata and 6 OEIS requests.
**Success.** Every facet carries a verdict, or the delta lists those that could not be read and why.

## 2026-12-07 22:12-22:40 reading

- Authorities: MSC_2020.csv and the CCS 2012 SKOS file re-downloaded 22:09Z; both digests equal
  the pins. 23 distinct QIDs re-fetched through Special:EntityData at about 22:16Z
  (`tools/fetch_wikidata.py`, `data/wikidata-entitydata-2026-12-07.json`; the first urllib attempt
  drew HTTP 429, the curl-based retry with 1 s spacing got 23/23). OEIS answered HTTP 429, so the
  author's saved JSON was read and the arithmetic recomputed, as frozen. The Wikipedia API
  answered 429; one plain page fetch of `en:Vertex cycle cover` (revision 1336677582, wikibase item
  Q17090992) was read for the cycle-cover judgement.
- pf8a and pf9b fetched from their registry URLs (digests equal the registry pins), rendered with
  Ghostscript and pdftotext as a reading aid, not committed. Printed page = PDF page − 6 (pf8a)
  and − 4 (pf9b). Located: fullswap count on pf9b p.1; perfect digital invariants of order m with
  153, 370, 371, 407, 8208 on p.11; "backtrack algorithm" on p.12; rookwise on p.21; delta tree on
  p.5; Warnsdorf on pf8a pp.6-7; flipping on p.9 and Algorithm F on p.10; Algorithm B on p.34;
  cycle cover, CEGAR on p.37; answer 223 with de Bruijn cycles on p.109.
- Population: 115 facets on the 22 records, identical (concept, scheme, code, match) to the
  author's `proposals.tsv`. Per scheme: MSC2020 45, ACM CCS 20, Wikidata 27, Wikipedia 21, OEIS 2.
  The author's README, LOG and delta give 46, 21, 26 and 20 for the first four; the total is right.
- Check A (`tools/check.py`, `data/check-a.tsv`): 115/115 pass. One first-run failure was this
  reader's own regex splitting "Knight's tour" at the apostrophe; fixed in the tool, not a facet
  problem.
- Check B (`tools/verdicts.py`, `data/verdicts.tsv`): 106 agree, 7 agree with a note, 2 disagree.

## Verdict (frozen)

Two disagreements, both on cycle-cover: the Wikidata Q17090992 and Wikipedia 'Vertex cycle cover'
facets claim exactMatch, but those define a cover whose cycles may share vertices, and pf8a p.37's
cycle cover is the vertex-disjoint case. Recommended correction: broadMatch for both. Applied under
the separate claim classification-crosswalk--cycle-cover-match-correction.
