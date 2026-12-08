# contested-placements: log

Append-only. Times UTC.

## 2026-12-08 05:07 claim, rule and budget

Acquired `contested-placements` (consolidation hold, session 97e07832ed21) at master `7de54b406a`.
Range: exactly the ten facets of the claim's question (synthesis finding R4, from
research/synthesis/inventory-relations-723c43/data/disagreements.tsv). Stop test as frozen in the
claim: each ends kept (with the reason the objection fails), corrected (replacement read in the
pinned authority) or withdrawn under a recorded rule; the rule written into inventory/README.md and
accepted by the validator. Budget: this session, custody deadline 07:03Z.

Rule decided before editing (an ontology-design choice delegated by the claim): withdrawal removes
the facet, with the verbatim line kept in this investigation's data/withdrawals.tsv. A `rejected`
standing was considered and refused: every consumer of the export would have to learn to ignore it,
the validator and the standing vocabulary would change, and `provisional` already means "candidate"
to a reader of the export. Removal plus an append-only copy keeps the history with the evidence.
Threshold: two readers in separate readings. Four facets meet it (2-adic integers twice, family
algebra; the 11A63 objection has one reader but a replacement, so it is a correction).

## Sources read (all digests checked)

- `MSC_2020.csv` from msc2020.org, sha256 f7c889354c202551fe01f89bad2ae95ccadec4c57ac1f6f9de38bbd658d3c78c,
  equal to the pin in inventory/vocabularies/msc2020/README.md; read (latin-1) for 05A18, 06E30, 11A63,
  11D88, 11E95, 11S80, 11S85, 11Y16, 12J25, 62N05, 62Nxx, 65Y04, 65Yxx, 68W30, 90B25 with their
  descriptions and see-also notes. Not committed (CC BY-NC-SA).
- `fasc1a.ps.gz` (9c86bfde…), `fasc1b.ps.gz` (f48aa27b…), `fasc5b.ps.gz` (0e8695be…) from their
  registry URLs, digests equal to sources/registry.tsv; rendered with ghostscript and pdftotext as a
  reading aid, not committed. Read: pf1a p.2 (negative integers as infinite-precision numbers, a
  special case of 2-adic integers on which &, |, xor make sense), p.9 (2-adic fractions), p.21
  (2-adic methods); pf1b pp.9-10 (reliability polynomial: probability that the random subgraph is
  connected; multilinear F; Boole's law of development; computed from the BDD), exercise 203 p.70
  (family algebra on finite families of finite subsets); pf5b p.3 (n queens on an n x n board).
- `sources/knuth/errata/err2.textxt` lines 446-491 (vendored): the 2.271 replacements (eq. (2), Theorem
  A's proof, Theorem B with eq. (3)) and 2.272 (takeaways, step D3), dated 26.05.14.
- Wikidata Special:EntityData Q623317, lastrevid 2559598561 (data/q623317.json, sha256
  c702d3c94bd9…): label 'Eight queens puzzle'; aliases include 'N queens puzzle', 'N queens problem'.
- Wikipedia API query (data/wp-query.json): N-queens problem redirects to 'Eight queens puzzle',
  rev 1364646763, wikibase_item Q623317; raw wikitext of that revision, sha256 7976bab3bb45…
  (same digest as the prefascicle-corrections reading), headings only kept (data/eight-queens-headings.tsv).

## 05:15 judgements

Recorded per facet in README.md's table and in each facet's appended evidence. The 11A63
correction adopts the printed-facets second reader's recommendation (relatedMatch to 11A63 and
broadMatch to 65Y04) after reading the 65Y04 description and err2.textxt; that is two readers, so
both are `observed`. 62N05 is kept: one reader's containment objection against a relatedMatch,
already answered by a second reader; this reading agrees with the answer. n queens: closeMatch kept
and raised to observed (third reading on the article body and item aliases).

## 05:20 apply and check

`tools/settle.py .` edited 8 concept records (facet lines only) and wrote data/changes.tsv and
data/withdrawals.tsv. All concept TOML parses. `msc_codes.py` (research/inventory/pf1a-bitwise/tools)
regenerated inventory/vocabularies/msc2020/codes.tsv: 165 codes, all in the pinned file. The extract
was stale on master by several recent first placements (history of mathematics codes, 05A17, 05A18,
68R05 and others); the regeneration includes those rows, which are derived, not judgements.
`software/validate/validate.py`: 0 problems, 10 accepted by the baseline, 0 stale.

## 05:35 admission and ordinary claim

`frontier.py verify` refused the consolidation hold for implementation (an idea claim needs
admission and an ordinary claim). Admitted in #157 (merged at head 8f1a7dfd, squash 90ef992d55),
released the consolidation hold, and acquired an ordinary claim (session ec1e5333dd25). No
inventory path changed on master between 7de54b406a and 90ef992d55, so the edits above, made at
7de54b406a, apply unchanged; check and validator re-run on the new base.
