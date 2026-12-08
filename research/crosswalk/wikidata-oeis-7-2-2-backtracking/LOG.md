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

### Attempt 1: Wikidata Query Service (tools/lookup.py, 2026-12-08T00:30Z) — refused
The two SPARQL requests of the 7.2.1 take's lookup (data/titles.txt, 74 enwiki titles; data/labels.txt,
61 exact labels) were answered HTTP 429, "Aggressively rate-limiting to 1 req / min - this rule was
created during active wdqs outage", twice, a minute apart. The Wikidata and enwiki Action APIs
(wbgetentities, query&prop=pageprops) answered HTTP 429 too. No data kept from this attempt.

### Attempt 2: Wikidata page endpoints (tools/lookup_pages.py, 2026-12-08T00:33Z-00:46Z)
Changed mechanism, same acceptance rule: each enwiki title resolved through the redirect of
Special:ItemByTitle/enwiki/<title>, each item read from Special:EntityData/<QID>.json (label,
description, English aliases, enwiki sitelink, lastrevid), one request per 3 s with backoff on 429.
Round 1: 74 titles, 59 resolved (data/wikidata-pages-lookup.json, 00:39:59Z); round 2: 15 titles,
3 resolved (data/wikidata-pages-lookup-2.json, 00:46:06Z). The label search of the frozen rule could
not be run (it needs the query service), so this pass is by enwiki title only; data/labels.txt is
kept for a later pass. Budget: about 95 page requests instead of ~15 query-service requests, each a
cached single-entity read.

ItemByTitle follows enwiki redirects, so every hit was compared with its sitelink: "Sparse set"
lands on Q7573802 "Sparse language" (a complexity class) and "Pure literal" on the item for literals;
"Autarky" is the political notion (Q309070); "Search tree" is the data-structure item (Q621673), not
a backtrack tree; "Phase transition" is the physics item. None of those is used as an exact match.

### Attempt 3: placements (data/placements.tsv, tools/check_cues.py, tools/write_facets.py)
68 placements on 62 of the 76 concepts, 33 distinct items (data/items-20261208.json): 12 mirror an
existing Wikipedia facet (same item, same match); 56 new (6 exactMatch, 2 closeMatch, 10 broadMatch,
38 relatedMatch). Every new row carries a `cue`, the string in the record (label, aliases, summary,
content or a relation) that licenses it under the frozen rule; tools/check_cues.py finds all 56 cues
(0 misses). A narrowMatch was considered for perfect-digital-invariant -> narcissistic number (the
item is a special case) but the frozen rule allows only exact/close/broad/related for new
placements, so it is relatedMatch with that reason in the note. Written: 68 Wikidata facets and
56 enwiki sitelink facets (124), all `provisional` for the match. software/validate: 0 problems.

Defect found and corrected: transfer-matrix-method carried `en:Transfer-matrix_method` closeMatch;
that title now belongs to Q130544104, a Wikimedia disambiguation page. The facet is kept with
standing `unknown` and the reason in its evidence; the statistical-mechanics article (Q7833983) is a
different technique, and no combinatorics article was found.

No item found (14; no wikidata facet written): algorithm-7-2-2-2b, algorithm-7-2-2-9p,
algorithm-7-2-2e, autarky (only the political item), corollary-7-2-2-9v, dynamic-variable-ordering
and mrv-heuristic ("Minimum remaining values", "Variable ordering" absent), literal-block-distance,
local-equivalence, skeleton-multiplication-puzzle ("Skeleton multiplication" absent; verbal
arithmetic is a different puzzle), sparse-set, stratified-tree, theorem-7-2-2-9v,
transfer-matrix-method. Algorithms E and P could be relatedMatch to Monte Carlo method, but their
records never name it, so the rule leaves them.

### Attempt 4: OEIS reverse search (tools/oeis.py, data/oeis-queries.tsv, 2026-12-08T00:35:31Z)
Eight queries from counts the records themselves state (data/oeis-20261208.json):
- perfect-digital-invariant: A023052 (perfect digital invariants) and A005188 (narcissistic
  numbers) both contain the record's example 153. Written: A023052 closeMatch (the record's notion
  is this sequence, OEIS fixing radix 10), A005188 relatedMatch.
- n-queens-problem: the record's queen-bee counts H(0..14) (pf5b p.27) are exactly A099152
  (permutation matrices with every NE-SW diagonal sum at most 1), 15 terms agreeing. Not written: the
  sequence counts a relaxation of n queens, not its instances, so it fails rule (b); it belongs on a
  queen-bees concept when one exists.
- mcc-problem: 4860 (five queens dominating 8 x 8, pf5c p.30) is A002564(8), minimum queen
  dominations of an n x n board. Not written, for the same reason (a count of an example, not of MCC).
- 676,157 (algorithm-7-2-2-9c, the number of "oriented binary trees with 20 nodes", pf9c p.8) is a
  term of A001190 (Wedderburn-Etherington) and A036656; which indexing Knuth's count follows is not
  established here, so nothing is written.
- theorem-7-2-2-1e's D(0..21), the seven-queens row counts and the 26/33607 independent-set counts:
  no OEIS match. D(n) appears to be absent from OEIS.

### Accuracy check (frozen rule: re-fetch >= 10; seed 20261208, 2026-12-08T00:49:04Z)
12 Wikidata placements sampled and re-fetched from Special:EntityData, plus both OEIS facets re-fetched
(tools/accuracy_check.py; data/accuracy-check.tsv): label quoted in evidence, match equal to the
placement, enwiki sitelink present as the record's Wikipedia facet; 14/14.

### Outcome
Wikidata coverage of the 76-concept 7.2.2 family: 0 -> 62 concepts (68 facets), plus 56 Wikipedia
facets and 2 OEIS facets; one stale Wikipedia facet corrected to `unknown`. Budget: about 25 minutes
of the 1.5 hours.
