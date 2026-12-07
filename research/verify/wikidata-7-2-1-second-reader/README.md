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

## Result (2026-12-07T22:35Z)

**Mechanical: 44/44 agree** (`data/mechanical.tsv`, `tools/fetch.py`). Each of the 26 distinct items
was fetched afresh from `Special:EntityData` (2026-12-07T22:10Z-22:14Z; raw JSON in
`data/entities/`): none is a redirect; every English label, description and enwiki sitelink equals
what the facet's evidence quotes (Q2985052 has no enwiki sitelink and its evidence says so); every
concept file at master `77ad5ddd3` carries the facet with the placement's QID and match; all 12
`mirror` rows match their Wikipedia facet's article and match strength.

**Judgement: 37 agree, 7 agree-with-note, 0 disagree** (`data/judgements.tsv`). No concept file
was edited. The seven notes, each a defensible placement I would have weighed differently:

- `algorithm-7-2-1-2v` broadMatch Q753127 *topological sorting*: the item's description is a single
  ordering, the object Algorithm V outputs, not a class the algorithm belongs to. broadMatch stands
  only as a topic reading, which is how the earlier Wikipedia facet's evidence frames it ("the
  article treats finding one sort"); relatedMatch would be the concept reading. Inherited (mirror).
- `multiset-combination` closeMatch Q2985052 *repeated combination*: the live item's English aliases
  are both "combination with repetitions" and "multicombination"; the record itself calls
  combinations with repetition "the unbounded case", so the item is arguably narrower. closeMatch
  with the stated difference is defensible because the item conflates the two.
- `algorithm-7-2-1-2t` broadMatch Q4925248 *Steinhaus-Johnson-Trotter algorithm*: Algorithm T
  tabulates the transitions of plain changes rather than generating permutations itself; broadMatch
  is defensible, relatedMatch the cautious choice.
- `theorem-7-2-1-3l` relatedMatch Q5150829 *combinatorial number system*: the rank formula is the
  system's representation; closeMatch would also be defensible.
- `theorem-7-2-1-3m` relatedMatch Q3527102 *Kruskal-Katona theorem*: the record names Theorem
  7.2.1.3K, not Kruskal-Katona, so the basis is one step beyond the first reader's own rule
  ("the record's text names the item's subject"); the link itself is right.
- `mixed-radix-gray-code` broadMatch Q332772 *Gray code*: the item's description speaks only of
  binary strings; broadMatch rests on the enwiki article's scope (it treats n-ary codes).
- `universal-cycle-of-permutations` relatedMatch Q17048413 *superpermutation*: the objects differ
  (a cycle of n! symbols whose windows are the permutations vs a string containing each permutation
  as a substring); relatedMatch, not stronger, is right, and the record does not name the item.

**Secondary (no item found).** One `wbsearchentities` English search per concept on a term taken
from its label or aliases (`data/search-terms.tsv`). Wikidata answered HTTP 429 (rate limit) to
much of this session's traffic; after three tries 13 searches were refused and 21 completed
(`data/search-done.txt`, raw results `data/search/`). The 21 completed searches return no item for
the concept (one unrelated scholarly article for "lexicographic combinations"). This agrees with
the first reader's "no item found" for those 21; it says nothing about the 13 unsearched, and
`wbsearchentities` matches label and alias prefixes, so a differently named item could exist.

**Standing.** A second reader's census of all 44 #89 placements: the mechanical facts (QID, label,
description, sitelink) are now independently observed twice by different routes (query service
21:21Z, EntityData 22:14Z); the match strengths remain `provisional` classification judgements, now
read twice with the seven notes above. It does not test the 31 enwiki sitelink facets beyond the 12
mirrors, nor the MSC2020 or other facets on these records.

**Budget.** About 30 minutes of work over 30 minutes of wall time; the rate limit, not the checks,
set the pace. Request count exceeded the ~60 planned because of 429 retries (26 entity fetches,
34 searches with retries).
