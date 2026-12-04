# concepts-graph-traversal-matching: investigation log (append-only)

Claim: `fascicle-inventory--concepts-graph-traversal-matching` (mechanism concepts:7.4-7.5.1; across
classification-crosswalk), acquired 2026-12-04T11:29Z by claude-code. Draws on
research/inventory/prefascicles-8b-9c-12a-14a and the pf12a/pf14a unit records (at d49fb92).

Purpose (condensation): a reader asking "what is Algorithm 7.4.1.2T, what does it guarantee, what
does it rest on, where is it, and where does it sit in MSC/Wikidata" gets the answer from one
concept record and its typed neighbours, without re-reading the draft. Shared material (what a
strong component is, what depth-first search maintains) lives once, in the object/technique
records; algorithm and theorem records carry only what is specific to them and point to the rest.

## Frozen rule (2026-12-04T11:30Z, before reading the range)

- **Range:** pre-fascicle 12a (Sections 7.4, 7.4.1, 7.4.1.1, 7.4.1.2, text pages) and pre-fascicle
  14a (Sections 7.5, 7.5.1, text pages); exercises and answers consulted only where the text
  points to them for a definition or an attribution.
- **Sources allowed:** fasc12a.ps.gz and fasc14a.ps.gz as pinned in sources/registry.tsv (checked
  by SHA-256 before use), rendered locally into the gitignored cache; Knuth's programs page as
  pinned; for facets only, the authorities' own files or APIs, pinned or dated: MSC2020
  (msc2020.org MSC_2020.csv, pinned in inventory/vocabularies/msc2020/), Wikidata (wbgetentities
  JSON, revision ids recorded), Wikipedia (the sitelink on the Wikidata item), OEIS (entry JSON).
  ACM CCS only if its SKOS file is reachable; otherwise `unknown` with the reason.
- **Completeness rule:** a concept record for every named algorithm, theorem, lemma and corollary
  in the range, and for every object, technique or problem that the text defines and that another
  record needs as a relation target; `defines`/`uses` filled on all six unit records. Every
  assertion carries standing and evidence; draft pages are the drafts' own; nothing that the
  sources do not establish is stated (`unknown`).
- **Facet rule:** every facet names scheme, exact code as the authority publishes it, SKOS match,
  standing and evidence. `observed` only when the code and its label were read in the authority's
  own pinned file or API response in this investigation; the *match strength* is a judgement and
  says so.
- **Accuracy check:** re-read >= 10 record assertions (pages, statements, relations) against
  rendered page images, and re-verify >= 10 facets against the authority, before integration.
- **Budget:** about 3 hours of wall time.
- **Copyright:** locators, names, labels, own-words summaries; no transcription.

## Attempts

### Attempt 0: choosing the range (11:20-11:30Z)
Two earlier choices collided with siblings of the same swarm wave and were dropped before any
record was written: the concept layer for 7.2.1.1-7.2.1.2 (its algorithm and object files were
already reserved by `errata-resolution--err4f2`, which links its errata rows to those concepts)
and for 7.2.1.3-7.2.1.5 (acquired minutes earlier as `fascicle-inventory--concepts-combinations-partitions`).
Reading of pf2a/pf2b done before the first refusal is not used here. Pre-fascicles 12a and 14a
were unclaimed. The lease was re-acquired once (same investigation id) to add
`inventory/concepts/connected-component.toml` and drop two paths whose concepts the drafts do not
define (König's theorem, articulation points).

### Attempt 1: read the range
fasc12a.ps.gz (sha256 95e0d43e...7845) and fasc14a.ps.gz (sha256 02a85abb...a93e) matched their
pins; rendered with Ghostscript to PDF in sources/cache/ and read with `pdftotext -raw` cropped
to the main column (as research/inventory/prefascicles-8b-9c-12a-14a/tools/prefascicle2.py).
pf12a printed page = PDF page - 4 (text pp.1-16); pf14a printed page = PDF page - 5 (p.0 is
the 7.5 opening, text pp.0-7). Whole text read, plus prefaces; exercises only where the text
sends the reader for a definition (14a exercise 10, the independent-set certificate).

Observations that shaped the records:
- 7.4.1.2 defines weak components in a sense that differs from the common one (Knuth: classes
  of the transitive closure of "mutually reachable or mutually unreachable", totally ordered by
  reachability; the common sense, which Knuth calls undirected components, is MathWorld's).
  English Wikipedia's "Weak component" (Wikidata Q110612946) uses Knuth's sense. Recorded as
  exactMatch to Wikidata/Wikipedia and an explicit relatedMatch-with-warning to MathWorld.
- 14a prints a head "Theorem H" (p.5: the L/(L+1) bound for shortest augmenting paths), while
  its placeholder text (p.6) says other sections cite the marriage theorem as "Theorem 7.5.1H".
  The label is used for two different statements in this draft. Recorded on both concepts.
- "Biconnected components" (7.4.1.2 p.15) is a heading with an epigraph and a promise of
  Algorithm 7.4.1.2B (Hopcroft-Tarjan); no definition, so its external mappings stay provisional.
- Algorithm 7.4.1.2T in this draft encodes LOW = PRE in LINK and keeps LOW in REP (Tarjan,
  2021); its LOW follows Eve and Kurki-Suonio (1977), not Tarjan (1972).

### Attempt 2: authorities
- MSC2020: https://msc2020.org/MSC_2020.csv pinned (inventory/vocabularies/msc2020/README.md);
  every code used anywhere in inventory/concepts/ (17 codes, including other investigations'
  records) exists in the file with the label in codes.tsv.
- Wikidata: entity JSON for 20 items saved in data/wikidata-entities.json (revision ids). The
  wbsearchentities API answered 429 under the swarm's load; QIDs were obtained instead from the
  Wikipedia API's pageprops for exact article titles, then each item read from Special:EntityData.
- ACM CCS 2012: dl.acm.org/ccs refused (403); the only CCS code used is Wikidata's P2179 value
  10010917 on Tarjan's algorithm, recorded provisional. No other CCS facets: unknown, not none.
- MathWorld and NIST DADS pages read for their definitions (page description / Definition field).
- OEIS: none of these concepts is an integer sequence and the text cites none; no OEIS facets.
  (14a exercise 11's Tchoukaillon sequence 1, 2, 4, 6, 10, 12, 18, ... is outside the frozen
  range: findings.tsv lead.)

### Accuracy check (frozen rule: >= 10 assertions on page images, >= 10 facets re-verified)
Page images (pypdfium2, scale 1.25): pf12a p.6 (Theorem D's three iff clauses and the
impossible case; "depth-first jungle"; strong components defined; Tarjan on the fly by modest
changes to Algorithm D; Knuth's favourite-algorithm note), pf12a p.11 (6m+14n accesses, exercise
63; reverse topological order; early stop in T6, exercise 62; weak components and "undirected
components"; strong partially / weak totally ordered), pf14a p.5 (Theorem H's L/(L+1) bound;
Corollary K's O((M+N+E) sqrt s); the independent-set certificate; H2-H10 breadth-first, H11-H17
depth-first). 14 of 14 agree.
Facets (tools/reverify_facets.py, run 2026-12-04 after the records were written; output
data/facet-reverify.json): 75 of 75 checkable facets verify (37 MSC2020 codes present in the
pinned file; 16 Wikidata labels unchanged since first retrieval; 12 Wikipedia titles resolve to
the same item as the record's Wikidata facet; 6 MathWorld and 4 NIST DADS pages answer). The one
ACM CCS facet is not checkable here (provisional, from Wikidata P2179).

### Outcome
21 new concept records and union-find updated; defines/uses on 6 unit records; MSC2020 pinned
with an inventory-wide codes extract. Budget used: about 2 hours of wall time (including the two
abandoned choices of range).
