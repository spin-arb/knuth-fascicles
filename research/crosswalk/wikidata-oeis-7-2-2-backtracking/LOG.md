# wikidata-oeis-7-2-2-backtracking: investigation log (append-only)

Claim: `classification-crosswalk--wikidata-oeis-7-2-2-backtracking` (mechanisms
facets:wikidata:7.2.2-backtracking and facets:oeis:7.2.2-backtracking; paths this directory and the
76 concept files in data/family.txt), acquired 2026-12-08T00:28Z by claude-code. Draws on
inventory/concepts and research/crosswalk/wikidata-7-2-1-generation at 66f125d9c8 (whose tools are
reused here, re-pinned). Campaign lead 5 (classification depth), the Wikidata and OEIS parts, for the
Section 7.2.2 family: the "what's next" of the 7.2.1 Wikidata take.

## Frozen rule (2026-12-08T00:30Z, before any lookup)

- **Family:** the 76 concept records defined in or occurring in a Section 7.2.2 unit with no
  `wikidata` facet at 66f125d9c8, other than the 15 constraint-satisfaction files held by the
  concurrent pf7a-facets-second-reader investigation (data/family.txt).
- **Schemes:** Wikidata (and the English Wikipedia sitelink of any item placed); OEIS.
- **Wikidata rule:** as in wikidata-7-2-1-generation. A facet is written only for an item fetched from
  the Wikidata Query Service in this investigation (QID, English label, description and enwiki
  sitelink kept in data/); the match strength is a classification judgement, so the facet is
  `provisional`; never a bare tag. Where the record already carries a Wikipedia facet whose article's
  item is fetched, the Wikidata facet takes the same match strength (basis `mirror`). New placements
  use exactMatch or closeMatch only where the item is the record's concept, broadMatch where the item
  is a named superclass the record's own text places it in, relatedMatch only where the record's text
  names the item's subject. A concept with no fitting item is listed as `no item found` with the
  strings searched; no guessed QID.
- **OEIS rule:** a sequence facet is written only where (a) the record's own text (summary, content,
  relations) states a count or sequence whose terms are matched by the OEIS entry fetched in this
  investigation (A-number, name and terms kept in data/), the terms compared mechanically; and
  (b) the match strength is `relatedMatch` (the sequence counts instances of the concept, per the
  README's `counts` relation) unless the concept *is* the sequence. Standing `provisional` for the
  match; a sequence whose terms do not agree with the record's stated values is not written.
- **Accuracy check:** before integration, re-fetch >= 10 written facets (QID label/sitelink; OEIS
  name/terms) and compare.
- **Budget:** about 1.5 hours of wall time; Wikidata at most ~15 requests, OEIS at most ~40.

## Attempts
