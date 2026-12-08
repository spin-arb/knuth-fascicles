# classification-crosswalk--printed-facets-second-reader: second reading of the facets on printed-work concepts

**Question.** Do the `provisional` MSC2020, ACM CCS 2012, OEIS, Wikidata and Wikipedia facets on the
concept records defined in a printed volume or fascicle (any `defined_in` locator whose work id starts
with `v`: v2, v4a, v4b, v4f2, v4f3, v4f5, v4f6 ...) hold when a different participant checks them
against the authorities' own files, so that their standing can be raised to `observed` or corrected?

**Frozen rule and budget (2026-12-08T00:30Z, before any lookup or judgement).**

- *Population:* every facet with `standing = "provisional"` on the 87 concept files listed in
  `data/population.txt`, at master `66f125d9c`. These are the 95 printed-work concept files carrying a
  provisional facet, less 8 files under a live hold of another investigation
  (`classification-crosswalk--wikidata-oeis-7-2-2-backtracking`), which are not read here. A census,
  not a sample. Facets already `observed` are not re-judged.
- *Pinned authorities (gitignored `sources/cache/`, digests checked before use):* MSC2020
  `https://msc2020.org/MSC_2020.csv` (797211 B, sha256 f7c889354c20...d3c78c); ACM CCS 2012 SKOS
  `https://dl.acm.org/pb-assets/dl_ccs/acm_ccs2012-1626988337597.xml` (613931 B, sha256
  49f791172553...dc045). Both are the pins the first readers cite; a mismatch stops the checks.
  OEIS: one JSON request per distinct A-number (`https://oeis.org/search?q=id:A......&fmt=json`),
  spaced, at most 20. Wikidata: `wbgetentities` (labels, descriptions, enwiki sitelinks, redirects
  resolved) in batches of at most 50 ids, at most 4 requests. Wikipedia: at most 4 `action=query`
  requests (titles batched, redirects reported). Digests of every fetched response are committed in
  `data/pins.sha256`; the responses themselves are kept in `data/` only where small and factual (ids,
  labels, sitelinks).
- *Mechanical checks per facet:* (M1) the code exists in the pinned file or response (MSC `code`; CCS
  `rdf:about` of a `skos:Concept`; OEIS entry number; Wikidata item not missing; Wikipedia page not
  missing). (M2) the label the record relies on equals the authority's: the label quoted in the
  evidence, or the label in the table the evidence cites (`authorities.tsv`, `codes.tsv`, pins
  tables); MSC compared after normalising TeX `$` and `\`; CCS: the quoted path is a chain of
  `skos:prefLabel`s along `skos:broader`; OEIS: quoted name equals (or is a marked prefix of) the
  entry `name`; Wikidata: the item's enwiki sitelink equals the record's Wikipedia facet title (when
  both are present) and the item is not a redirect; Wikipedia: the title is not a redirect and is the
  enwiki sitelink of the record's Wikidata facet where one exists. Where the evidence quotes no label
  and cites no table carrying one, M2 is `no-quote` and the pinned label is recorded for the judgement.
- *Judgement checks per facet, from the concept record's own label, summary and content and the
  authority's label/description, never by guessing at the book:* (J1) the subject covers or overlaps
  the concept as recorded; (J2) SKOS direction (`broadMatch`: authority broader; `narrowMatch`:
  narrower; `closeMatch`/`exactMatch`: same concept, any difference stated; `relatedMatch`:
  associated); (J3) strength defensible. Outcome: `agree`, `agree-with-note` (defensible; reason
  given) or `disagree`.
- *Disposition:* a facet passing M1 and M2 (M2 `no-quote` allowed when the pinned label is recorded
  in `data/mechanical.tsv` and the evidence is extended to quote it) and judged `agree` or
  `agree-with-note` is raised to `observed`; its evidence keeps its first-reader text and the words
  "match strength is a classification judgement", and appends this second reading. A `disagree`
  facet is corrected in the same PR only where the correction is mechanical and unambiguous (a
  mistyped code, a reversed direction, a redirected title replaced by its target); a corrected facet
  stays `provisional`. Other disagreements are reported in `findings.tsv`, not edited. A mechanical
  failure is never raised.
- *Re-verification before integration:* the mechanical script is re-run on the final files and must
  report no observed facet in the population failing M1-M2.
- *Budget:* one session, about two hours; the HTTP limits above.
