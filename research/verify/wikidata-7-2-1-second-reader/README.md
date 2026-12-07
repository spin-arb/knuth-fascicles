# reproduce-and-verify--wikidata-7-2-1-second-reader: second reading of the #89 Wikidata facets

**Question.** Do the 44 Wikidata facets on 40 Section 7.2.1 concepts written by
classification-crosswalk--wikidata-7-2-1-generation (PR #89, squash `9d51a3bde`) name live items whose
label, description and enwiki sitelink are as the evidence quotes, carry a SKOS match strength whose
direction and strength are defensible from the concept record's own text, and stay within that
investigation's own frozen rule, when read by a different participant?

**Frozen rule and budget (2026-12-07T22:15Z, before any lookup or judgement).**

- *Population:* every row of `research/crosswalk/wikidata-7-2-1-generation/data/placements.tsv`
  (44 placements; a census, not a sample, because each check is cheap). The first reader's own
  accuracy check re-fetched 12 of them mechanically (seed 20261207); this reading repeats the
  mechanical part for all 44 and adds the judgement part, which that check did not test.
- *Mechanical checks (per placement):* (M1) the concept file on master at `9d51a3bde` carries a
  `wikidata` facet with that QID and match; (M2) a fresh fetch of the item from Wikidata's
  `Special:EntityData` (not the query service the first reader used) is not a redirect, and its
  English label, English description and enwiki sitelink equal those quoted in the facet's
  evidence; (M3) where the basis is `mirror`, the record has a Wikipedia facet whose article is that
  item's enwiki sitelink and whose match equals the Wikidata facet's.
- *Judgement checks (per placement), made by reading the concept record (label, aliases, summary)
  and the item's label/description, never by guessing at the book:* (J1) the text the `note`
  quotes or paraphrases is supported by the record; (J2) SKOS direction is right (`broadMatch` = item
  broader than the concept, `narrowMatch` = item narrower, `closeMatch` = same concept with a
  stated difference); (J3) the strength is the strongest defensible under the first reader's own
  rule (relatedMatch only where the record's text names the item's subject). Outcome per placement:
  `agree`, `agree-with-note` (defensible but I would place it differently, with the reason) or
  `disagree` (direction wrong, item wrong, or the quoted basis is not in the record).
- *Disposition:* `disagree` rows are reported here and in findings, not silently edited; where the
  fix is mechanical and unambiguous (e.g. a reversed direction), the concept file is corrected in
  the same PR with a pointer to this record. Judgement differences (`agree-with-note`) are left
  as recorded.
- *Secondary, bounded:* for the 34 concepts recorded as `no item found`, one `wbsearchentities`
  English search per concept on its label; a hit is recorded as a lead only (no facet written).
- *Budget:* one session, about 1 hour; at most ~60 HTTP requests to Wikidata.
