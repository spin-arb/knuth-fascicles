# wikidata-7-2-1-generation: investigation log (append-only)

Claim: `classification-crosswalk--wikidata-7-2-1-generation` (mechanism
facets:wikidata:7.2.1-generation; paths research/crosswalk/wikidata-7-2-1-generation/ and the 74
concept files listed in the lease), acquired 2026-12-07T21:18Z by claude-code. Draws on
inventory/concepts and research/inventory/pf4a-trees/data at f900b2a. Campaign lead 5
(classification depth, Wikidata part; docs/campaigns/2026-12-07.md).

## Frozen rule (2026-12-07T21:19Z, before any lookup)

- **Family:** the 74 concept records defined in or occurring in Section 7.2.1 (pf2a, pf2b, pf3a,
  pf3b, pf4a, pf4b) with no `wikidata` facet at f900b2a, other than files held by the concurrent
  facetless-first-placements and oeis-named-sequences investigations.
- **Schemes:** Wikidata, and the English Wikipedia sitelink of any item placed.
- **Rule:** a facet is written only for an item fetched from the Wikidata Query Service in this
  investigation (QID, English label, description and enwiki sitelink kept in data/); standing
  `observed` for the item's existence, label and sitelink, `provisional` for the SKOS match strength
  (a classification judgement), never a bare tag. Where a record already carries a Wikipedia facet
  whose article's item is fetched, the Wikidata facet takes the same match strength, since the item
  and article are one concept. New placements use exactMatch or closeMatch only where the item is
  the record's concept, broadMatch where the item is a named superclass the record's text itself
  places it in, relatedMatch only where the record's text names the item's subject. A concept with no
  fitting item is recorded here as `no item found` with the strings searched; no guessed QID.
- **Accuracy check:** before integration, re-fetch >= 10 written facets (QID, label, sitelink) from
  the query service and compare.
- **Budget:** about 1.5 hours of wall time; Wikidata queries in batches, at most ~20 requests.

## Attempts

### Attempt 1: candidate items by title and by label (tools/lookup.py, 2026-12-07T21:19Z)
One SPARQL request for 59 candidate enwiki titles (the family's subjects, the articles its existing
Wikipedia facets name, and named theorems/algorithms in the records' labels and aliases) and one for
42 exact English labels/aliases (data/titles.txt, data/labels.txt; results data/wikidata-lookup.json).
38 titles resolved; unresolved include Universal cycle, Raney's lemma, Cycle lemma, Restricted growth
string, Multiset partition, Rémy's algorithm, Chase's sequence, Stanley lattice, Ehrlich's algorithm,
Fredricksen–Maiorana algorithm, Revolving door algorithm, Symmetric chain decomposition, Macaulay's
theorem, Dyck word and Monotone Boolean function (the last two exist under other titles; the
nested-parentheses and monotone-Boolean-function records outside this family carry them). By label
the one new item is Q2985052 'repeated combination' (alias multicombination; frwiki 'Combinaison avec
répétition', no enwiki), checked by a direct property query (P31 mathematical concept).

### Attempt 2: placements (data/placements.tsv, tools/items.py, tools/write_facets.py)
44 placements on 40 concepts under the frozen rule: 10 mirror an existing Wikipedia facet (same
item, same match); 34 are new (1 closeMatch, 7 broadMatch, 26 relatedMatch), each with the record
text that justifies it in the note column. The 26 distinct items were fetched by QID in one request
(data/items-20261207.json, 2026-12-07T21:21:15Z). Written: 44 Wikidata facets and 31 enwiki sitelink
facets (75 facets; the two section-anchored records and the no-enwiki item get no new Wikipedia
facet). software/validate: 0 problems.

No item found (34 concepts; no wikidata facet written): algorithm-7-2-1-1s, -2c, -2e, -2h, -2l (its
Wikipedia facet is a section of Permutation, whose item is not the algorithm), -3c, -3l, -3r, -3t,
-5m, -6b, -6h, -6k, -6m, -6o, -6p, -6q, -6r, -6u, -6w, -6x, -6z; chases-sequence,
decorated-binary-tree, multiset-partition, near-perfect-combination-scheme, partition-gray-code,
stanley-lattice, theorem-7-2-1-3n, -3p, -3w, -4e, -4h, -4s. For most, a broad item (permutation,
combination, binary tree, integer partition) would be a bare topic tag that MSC2020 already carries;
the rule's relatedMatch needs the record's own text to name the item's subject, and these were left.

### Accuracy check (frozen rule: re-fetch >= 10; seed 20261207, 2026-12-07T21:21:49Z)
12 placements sampled (tools/accuracy_check.py; data/accuracy-check.tsv): a fresh by-QID query
returns the label the facet's evidence quotes and the enwiki article the record's Wikipedia facet
names, and the match equals the placement's, 12/12.

### Outcome
Wikidata coverage of the 74-concept 7.2.1 family: 0 -> 40 concepts (44 facets), plus 31 Wikipedia
facets. Budget used: about 25 minutes of the 1.5 hours.
