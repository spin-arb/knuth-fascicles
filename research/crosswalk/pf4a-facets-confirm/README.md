# classification-crosswalk--pf4a-facets-confirm: second reading of the pf4a (7.2.1.6) facets

**Question.** Do the classification facets on the 40 concept records written by
fascicle-inventory--pf4a-trees (Pre-Fascicle 4a, Section 7.2.1.6, generating all trees) hold when a
different participant checks them against the authorities' own pinned files, so that their
`provisional` standing can be raised to `observed` or corrected?

**Frozen rule and budget (2026-12-07T23:20Z, before any lookup or judgement).**

- *Population:* every `msc2020` and `acm-ccs-2012` facet on the 40 concept files whose first
  `defined_in` is `pf4a:7.2.1.6`, at master `03c305fad` (a census, not a sample). Every `oeis` facet on
  the same files is checked mechanically too (one JSON request per distinct A-number, spaced, at most
  20 requests). `wikidata` and `wikipedia` facets are **not** tested here (the launch preference is to
  prefer local sources over rate-limited Wikidata queries); they stay as recorded.
- *Pinned authorities (fetched into the gitignored `sources/cache/`, digest checked):* MSC2020
  `https://msc2020.org/MSC_2020.csv` (797211 B, sha256 f7c889354c20...8c); ACM CCS 2012 SKOS
  `https://dl.acm.org/pb-assets/dl_ccs/acm_ccs2012-1626988337597.xml` (613931 B, sha256
  49f791172553...45). Both pins are the ones the first reader cites; a digest mismatch stops the
  mechanical checks.
- *Mechanical checks per facet:* (M1) the code is present in the pinned file (MSC `code` column; CCS
  `rdf:about` of a `skos:Concept`); (M2) the label the evidence quotes equals the pinned label (MSC
  `text`, TeX markup `$...$` and `\` macros normalised the same way on both sides; CCS: the quoted
  path equals the chain of `skos:prefLabel`s along `skos:broader` from the root to the code, joined by
  ` → `); (M3, OEIS) the A-number's entry exists and its `name` equals the quoted name.
- *Judgement checks per facet, made from the concept record's own label, summary and content and the
  authority's label (MSC `description` where present), never by guessing at the book:* (J1) the code's
  subject covers or overlaps the concept as recorded; (J2) SKOS direction (`broadMatch`: the code is
  broader than the concept; `narrowMatch`: narrower; `closeMatch`/`exactMatch`: same concept, with any
  difference stated; `relatedMatch`: associated, neither containing the other); (J3) strength is
  defensible. Outcome per facet: `agree`, `agree-with-note` (defensible; I would weigh it
  differently, reason given) or `disagree` (code wrong, direction wrong, or subject does not cover the
  concept).
- *Disposition:* a facet that passes M1-M2 (M3 for OEIS) and is judged `agree` or `agree-with-note` is
  raised to `standing = "observed"`, its evidence naming the pinned file and this second reading and
  keeping "match strength is a classification judgement". A `disagree` facet is corrected in the same
  PR only where the correction is mechanical and unambiguous (a mistyped code, a reversed direction);
  a corrected facet stays `provisional` (one reader only). Other disagreements are reported, not
  edited. A mechanical failure is never raised.
- *Re-verification before integration:* the mechanical check script is re-run on the final concept
  files (all facets, not just 10) and must report no observed facet failing M1-M3.
- *Budget:* one session, about 90 minutes; at most 20 HTTP requests to OEIS; no Wikidata requests.

## Result (2026-12-07T23:45Z)

**Pins.** Both authority files fetched afresh into `sources/cache/` match the frozen digests
(MSC2020 f7c889354c20...8c, CCS 49f791172553...45). OEIS: 12 distinct entries fetched by id
(`https://oeis.org/search?q=id:A......&fmt=json`); 3 were refused at first ("temporarily blocked",
shared address) and succeeded on one spaced retry; 15 requests in all. Digests of the fetched JSON
are in `data/oeis-pins.sha256` (the JSON itself is not committed).

**Mechanical (`tools/mechanical.py`, `data/mechanical.tsv`): 122/122 pass.** 78 MSC2020 codes exist
with the quoted label; 31 CCS concept ids exist and the quoted path is a prefLabel chain along
`skos:broader`; 13 OEIS entries exist and their names equal the quoted name (2 quoted as a truncated
prefix, which the evidence marks). The first reader's README counted 80 MSC and 32 CCS facets; the
files at `03c305fad` carry 78 and 31 (the difference predates this reading and is not investigated
here).

**Judgement (`data/judgements.tsv`): 114 agree, 8 agree-with-note, 0 disagree.** The notes:
Algorithm N's relatedMatch to 94B25 (an error-correcting-codes class for a Gray code: weak, but
relatedMatch is the only defensible strength and is what is recorded); 05C05 broadMatch on
Algorithm O against relatedMatch on B, L, R, S, T (an inconsistency, both readings defensible);
three OEIS exactMatches that the oeis-named-sequences convention would call closeMatch
(`ballot-number`/A009766, whose 64 data terms equal C_pq with the indices transposed, checked
term by term; `oriented-forest`/A000081, offset shift of 1; `decorated-binary-tree`/A001813, a
count for an object class); `schroder-tree`/A001003 (exact for the numbers, the record also covers
the trees); `spanning-tree` broadMatch to 05C30 (an object under an enumeration class); and
`christmas-tree-pattern` relatedMatch to the CCS combinatorial-algorithms class.

**Disposition.** 121 facets raised from `provisional` to `observed` on 39 concept files (the 122nd,
`tamari-lattice` A027686, was already observed); evidence keeps "match strength is a classification
judgement" and appends this reading. No facet was corrected. The 29 Wikidata and 29 Wikipedia
facets were not tested and stay provisional. Re-verification on the final files
(`data/mechanical-final.tsv`): all 122 facets pass M1-M3 and all are `observed`.
