# classification-crosswalk--facetless-first-placements: log

Append-only. Times UTC.

## 2026-12-07 21:20 frozen before lookup

**Range.** The 22 concept records in `inventory/concepts/` whose `facets` array was empty at
master `f900b2a85` (campaign lead 5, docs/campaigns/2026-12-07.md): algorithm-7-2-2-2s,
algorithm-7-2-2-4b, -4c, -4e-plus, -4f, -4h, -4w, algorithm-7-2-2-8p, bytewise-comparison,
cycle-cover, dancing-cells, delta-tree, floating-point-rounding, fullswap,
greatest-common-divisor, lagged-generator-stream-separation, online-mean-and-variance,
ran-array-generator, rookwise-connectivity, shift-and-save-or-bump-digraph, simpath,
subtractive-lagged-fibonacci-generator.

**Schemes.** MSC2020, ACM CCS 2012, Wikidata, Wikipedia (en), OEIS. Nothing else.

**Authorities (fetched and digest-checked into gitignored `sources/cache/`).**
MSC2020 `https://msc2020.org/MSC_2020.csv` (sha256 f7c88935…d3c78c, the pin in
inventory/vocabularies/msc2020/README.md); ACM CCS 2012 SKOS
`https://dl.acm.org/pb-assets/dl_ccs/acm_ccs2012-1626988337597.xml` (613931 B, sha256
49f7911725537408517d00a3a7fef2ab5600777a9e1c1b79d9a0925b868dc045, the pin used by earlier
investigations); Wikidata Query Service (queries and JSON answers kept in `data/`); OEIS entry
JSON (kept in `data/oeis/`). The Wikipedia API answered HTTP 429 to this client, so a Wikipedia
facet is recorded only through an enwiki sitelink returned by the Wikidata query.

**Rule.** Every concept in the range gets at least one MSC2020 placement; a Wikidata and
Wikipedia placement where an item exists whose subject is the concept or a stated broader or
related subject; ACM CCS where a CCS concept's scope covers it; OEIS only where a pinned TAOCP
source located in this investigation prints numbers that the OEIS entry lists. Every facet names
scheme, exact code as published, SKOS match strength, standing and evidence. A code is written
only after `tools/apply.py` finds it in the authority file or saved answer (MSC code and label,
CCS id and path, Wikidata QID and enwiki title, OEIS A-number and name); otherwise nothing is
written. All placements are classification judgements and so `standing = "provisional"`; the
evidence says what was read. No `exactMatch` to an MSC or CCS class. No guessed QIDs.

**Budget.** One session, about three hours; at most two queries per authority per batch. A
concept with no defensible placement in a scheme gets none, and the delta lists it.

## 2026-12-07 21:45 lookups and placements

- Wikidata Query Service: enwiki-title query for 31 candidate articles (`data/wikidata-enwiki-titles.rq`,
  28 found), entity search for 12 labels (`data/wikidata-entitysearch.rq`; no item for
  Warnsdorf's rule or for survey propagation as a method; "Cycle cover" Q5198154 is a
  disambiguation page, "vertex cycle cover" Q17090992 the object), one more title query
  (`data/wikidata-enwiki-titles-2.rq`, De Bruijn sequence). Wikipedia API: HTTP 429, not used.
- OEIS: A023052 and A001147 JSON saved; A005188 (narcissistic numbers, order = digit count) read
  and not used, because pf9b p.11 defines the invariant for a fixed order m independent of length.
- pf9b and pf8a fetched from their registry URLs, digests match the registry
  (d8ebee21…, edf5e819…), rendered with gs + pdftotext as a reading aid (not committed).
  Located: fullswap definition and count 7,905,853,580,625 on pf9b p.1; PDI definition and
  values 153, 370, 371, 407, 8208 on p.11, "backtrack algorithm" on p.12; rookwise versus
  kingwise connectivity on p.21; cycle cover and the name CEGAR on pf8a p.37, Algorithm C on the
  following text; answer 223 relating SB(m,n) Hamiltonian cycles to de Bruijn cycles on p.109.
- `data/proposals.tsv`: 115 facets for the 22 concepts (MSC2020 46, ACM CCS 21, Wikidata 26,
  Wikipedia 20, OEIS 2). `tools/apply.py` verified every code against the pinned files and saved
  answers (115/115) and wrote them; no concept is left facet-less.

## 2026-12-07 21:55 re-verification

Live re-query of 12 Wikidata QIDs used (`data/recheck.rq`, answer
`data/recheck-2026-12-07.json`): 12/12 labels and enwiki sitelinks agree with the facets. OEIS
terms re-checked by `apply.py` (A001147 a(13) = 7905853580625; A023052 contains 153, 370, 371,
407, 8208). MSC2020 and CCS codes re-read by `apply.py --check` against the digest-checked files:
all present with the labels quoted. Author check only; standing stays provisional.
