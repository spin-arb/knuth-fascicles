# concepts-combinations-partitions: investigation log (append-only)

Claim: `fascicle-inventory--concepts-combinations-partitions` (mechanism `concepts:7.2.1.3-7.2.1.5`,
also entering classification-crosswalk), acquired 2026-12-04T11:28Z by claude-code, session
d981fa85c15f. Draws on fascicle-inventory--prefascicles-3a-3b (the located unit records) and
fascicle-inventory--concept-seed (the existing concept-record conventions).

## Frozen rule (2026-12-04T11:30Z, before reading the range for concepts)

- **Range:** the concept layer of Sections 7.2.1.3 (pf3a), 7.2.1.4 and 7.2.1.5 (pf3b), i.e. what
  their text pages (not the exercises) define, as read in Knuth's free 2005 drafts.
- **Sources allowed:** fasc3a.ps.gz, fasc3b.ps.gz as pinned in sources/registry.tsv (digests
  re-checked 2026-12-04: d590ed46..., 27406c17...), rendered with Ghostscript into the gitignored
  cache and read with research/inventory/v1f1-mmix-draft/tools/pagetext.py (unchanged); for
  facets only the authorities' own pages, fetched now and pinned in this directory's
  `data/authority-pins.tsv` (URL, date, SHA-256): oeis.org entries, msc2020.org / zbMATH's
  MSC2020 listing, Wikidata entity JSON, en.wikipedia.org. Nothing else; no unofficial copies.
- **Completeness rule:** every lettered algorithm and theorem printed in the three sections' text
  gets a concept record (16 + 5 + 2 algorithms/theorems); every object or technique the text
  *defines* (introduces with a definition or a named construction it then uses) gets one, or is
  explicitly listed below as not recorded with a reason. Each record: `defined_in` with a
  page-level locator in the draft (never presented as the printed fascicle's page), typed
  relations each with standing and a page locator, attributions only where Knuth's text names
  the person. `defines`/`uses` filled in the three unit records.
- **Facet rule (classification-crosswalk stop_test):** each facet names scheme, exact code as
  the authority publishes it, SKOS match and evidence; `observed` only when the code was read on
  the authority's own pinned page *and* that page's content matches the concept (for OEIS: the
  data agree with the text's definition); anything else `provisional` or `unknown`. No bare tags.
- **Accuracy check:** before integration, re-read >= 10 record assertions (page locators,
  attributions) against rendered page images and re-verify >= 10 facets against the authority;
  record agreement here.
- **Budget:** about 3 hours of wall time; stop earlier on obstruction (e.g. authority rate limits),
  recording what remains `unknown`.
- **Copyright:** names, locators, our own one- or two-sentence summaries; no transcription.
- **Condensation principle (lmmx/mibz2 journal, 2026-12-02, read as principle only):** a fact
  shared by several units lives once, in the concept record (definition, classification,
  relations); unit records hold only addresses (`defines`/`uses`). A concept record should
  answer "what is it, where is it defined, what does it rely on and generalise, what counts it,
  where does it sit in MSC/OEIS/Wikidata" without opening the source.

## Attempts

### Attempt 1: read the text (2026-12-04T11:35-12:20Z)
fasc3a/fasc3b digests matched their pins; rendered with Ghostscript 10 (installed from the Ubuntu
archive in this container) and read with pagetext.py. Read the text pages of 7.2.1.3 (pf3a
pp.1-25), 7.2.1.4 (pf3b pp.0-17) and 7.2.1.5 (pf3b pp.25-41) for definitions, named
constructions, attributions and equation numbers. Glyph losses in the text layer (Greek letters,
binomials, brackets) were resolved by re-reading the passage in context or on a rendered page
image; where neither settled a formula, the summary does not state it.

### Attempt 2: authorities (2026-12-04T12:20-12:50Z)
- MSC2020: msc2020.org's own CSV (pinned in data/authority-pins.tsv); every code in a facet exists
  there with the label quoted in the facet's evidence. MSC facets are `observed` only where the
  class label names the concept (05A17/11P81 integer partitions, 11P82 p(n), 05A18 set
  partitions, 11B73 Bell and Stirling numbers): 6 of 60. The rest are `provisional` judgements.
- OEIS: JSON by id, plus a reverse index of OEIS entries citing "Section 7.2.1.3/4/5"
  (data/oeis-reverse-index.tsv: 69 rows, 35/16/18 per section, from 5 pages of 10 per search;
  OEIS repeated results after the third page, so the index may be incomplete). OEIS facets are
  `observed` only when the entry's data agree with numbers printed in the text (for example
  A095988's 52, 652, 298896, 2291100484 against pf3b p.15; A123572 against Table 3's kappa_3 row,
  pf3a p.21; A000110's 115975 against Kramp's error, pf3b p.29).
- Wikidata: the search API returned HTTP 429 through the shared proxy and later hung; the SPARQL
  endpoint worked (exact English labels, then enwiki sitelinks and P829/P3285/P2179 for the chosen
  items: data/wikidata-*.rq). Wikipedia's own APIs also returned 429, so Wikipedia facets cite the
  Wikidata sitelink. **None of the 19 items carries an MSC (P3285) or ACM CCS (P2179) value**; three
  carry OEIS (P829): Bell number A000110, Stirling 2nd kind A008277, partition function A000041,
  each agreeing with our OEIS facet.
- ACM CCS 2012: not attempted (dl.acm.org/ccs returned 403); no facet written, so unknown.

### Attempt 3: records (2026-12-04T12:50-13:05Z)
tools/build_concepts.py writes 42 concept records (9 algorithms, 12 theorems, 13 objects,
4 sequences, 3 notations, 1 data structure) with 54 relations (52 observed, 2 provisional) and 100
facets (46 observed, 54 provisional); tools/check_concepts.py checks them against the README
vocabularies: 0 problems. Unit records pf3a 7.2.1.3, pf3b 7.2.1.4, pf3b 7.2.1.5 now list 19, 14
and 9 defined concepts and the concepts they use. Two relation targets are not yet records:
`multiset-permutation` and `gray-binary-code` (7.2.1.2/7.2.1.1, the err4f2 investigation's range).

**Vocabulary obstruction (for ontology-design):** the relation table has no way to say what this
chapter is mostly about, "Algorithm A visits every instance of family F in order O", nor "R is a
bijective representation of F" (bit strings, index lists, compositions, lattice paths for
combinations; part counts, Ferrers diagrams, rims for partitions; restricted growth strings for
set partitions). These facts are in the records' summaries, and the relations use `requires`
instead, which loses them for queries. Proposed additive relations: `generates` (algorithm ->
object, with the order in the evidence) and `encodes` (representation -> object). Not adopted
here: inventory/README.md is held by fascicle-inventory--concepts-backtracking.

**Not recorded (defined in the text, outside the declared paths), for a follow-up:** genlex order
(pf3a p.9, folded into near-perfect-combination-scheme's aliases), alternating combinatorial
number system (p.9), endo-order (p.14), Corollary 7.2.1.3C = the Clements-Lindstrom theorem
(p.25), Lemma 7.2.1.3S (p.23), cross order / standard sets / spread / core on the discrete torus
(pp.20-22), Takagi function (p.20), composition and bounded composition (pp.2, 16); the
Twelvefold Way (pf3b p.0), part-count and rim representations (pp.3-5), Durfee square (p.3, a
facet on ferrers-diagram), the Hardy-Ramanujan-Rademacher formula (p.8), Poisson summation
(p.7), Peirce's triangle (p.28, facets on bell-number), Dobinski's formula (p.29), the saddle
point method (p.30), radix sort and multipartitions (p.40).

### Accuracy checks (frozen rule)
Record assertions on rendered page images (pf3a pp.6, 11, 19; pf3b pp.2, 15, 26, 28), 21
assertions: Theorem L and (19)-(20) on p.6, Pascal 1887, T_n eq. (21) and level counts, L/T as
level traversals; Kruskal 1963, Katona 1968, Schutzenberger 1959, Macaulay, kappa_t defined p.19;
Algorithm P on p.2, Hindenburg 1779 and colex order; Theorem N with Jenkyns-McCarthy 1995 and
Chase 1976 on p.11; condition (4), Hutchinson 1963 and Section 2.3.3 on p.26; Bell after E. T.
Bell and notation after Comtet, recurrence (14) on p.28; 52/652/298,896/2,291,100,484 and Savage
1989 on p.15. **20 agree; 1 corrected:** Peirce's triangle is eq. (12), not (13) (bell-number
summary and two facet evidences fixed before integration).
Facets re-fetched from the authorities at 13:10Z: 12 OEIS entries (name and data unchanged) and 8
Wikidata items (label, enwiki sitelink, P829 unchanged); a ninth (Q3527102) was refused by rate
limiting and rests on the 12:40Z SPARQL result. 20 of 20 re-checked agree.

### Outcome
Budget used: about 1 h 45 min of the 3 h. Next: ontology-design adoption of `generates`/
`encodes`; second reading of these records by another participant; the not-recorded list above.
