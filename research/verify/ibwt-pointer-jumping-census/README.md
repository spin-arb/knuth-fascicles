# reproduce-and-verify--ibwt-pointer-jumping-census

Append-only investigation record. Acquired 2026-12-08 ~01:13Z (session dbc1f519c312), from a
scheduled owner routine: `take one` with a preference for locating and second-reading Knuth's
broadword, list-ranking and pointer-jumping material that bears on inverse-BWT decoding. The
consumer is lmmx/mibz2's derived-BWT campaign (docs/journal/2026-12-05-algebra-of-computational-structures/derived-bwt-campaign-opportunities.md
at mibz2 master, leads 19-20 and the depth-versus-work paragraph that names pointer jumping and
parallel list ranking). That document was readable this time; earlier deltas could not reach it.

Scope note: `reproduce-and-verify--pf1a-broadword-second-reader` (acquired 01:11Z) holds the
second reading of the 24 provisional pf1a broadword concept items and their records
(sideways-addition, zero-byte-test, bytewise-comparison, swar, ...). This investigation
therefore writes no concept record; what bears on those records is left here as findings for
that holder or a later reader.

## Frozen at acquisition

Written after a first location scan of pf1a, pf2a, pf2b, pf4a and pf12a text layers (to see
whether there was anything to find), before the census tool, any execution or any record.

**Questions.** (1) Census: in which of the 23 free drafts pinned in `sources/registry.tsv`
(fasc0a-0c, 1, 1a, 1b, 2a, 2b, 3a, 3b, 4a, 4b, 5a, 5b, 5c, 6a, 7a, 8a, 8b, 9b, 9c, 12a, 14a)
and the 14 vendored errata files (`sources/knuth/errata/*.textxt`) does Knuth treat pointer
jumping, list ranking, doubling along successor chains, broadword rank or select, or following
and inverting a permutation; and where is each relevant treatment? (2) Execution: do pf1a's
(91) and (93), with (62)'s byte-summing multiply, compose into an exact branch-free in-word byte
rank and byte select, the primitive an LF step needs over a byte alphabet?

**Sources and reading aids.** Each draft fetched afresh from Knuth's site into /tmp and
digest-matched to the registry (`data/source-pins.tsv`, all 23 match); glyph repair
(`research/inventory/pf1a-bitwise/tools/repair_glyphs.py`) -> gs pdfwrite -> pdftotext -layout;
page renders (gs png16m, 160 dpi) where operators are lost. Nothing derived from a source is
committed; `data/census.tsv` holds locators and counts only.

**Completeness and accuracy rule.** (1) Every term of `tools/census.py` is counted on every page
of every source; every hit for the rare terms (pointer jumping, list ranking, doubling, Wyllie,
Burrows, Wheeler, suffix array/tree, Lyndon, select, inverse permutation, parallel) is classified
relevant or not by reading its context; for the common terms (jump, rank, successor, linked
list, sideways) the index entries of the drafts that have one are read instead. A term with no
hit is recorded as absent from the text layer of the named sources, which is weaker than absent
from the page (the layer drops glyphs) and says nothing about printed volumes, which are not
free. (2) Each formula restated in our notation and executed against a naive oracle, exhaustive
over all byte pairs in chosen lanes where that is the domain, seeded random elsewhere; any
failure re-run once with a second method before it is reported.

**Budget.** About 2 hours of this session; CPU under a minute per run; no paid services; network
only to Knuth's site.

## Attempt 1 (~01:15-01:40Z): census

`tools/census.py` over the 23 drafts and 14 errata files -> `data/census.tsv` (429 rows).
Zero hits anywhere for pointer jumping, list ranking, Wyllie, Burrows, suffix array/tree. Hits
for the other rare terms, classified by context:

- doubling (pf3b p.62; pf6a pp.77, 80-81, 159-160, 246, 306; pf7a pp.182, 277): all the
  "reluctant doubling" restart schedule of 7.2.2.2 or doubling parts of a partition. None is
  doubling along a successor chain.
- Wheeler (pf1a pp.11, 117): D. J. Wheeler as co-author of the 1951/1957 EDSAC programming text
  that printed the Gillies-Miller sideways-addition routine, the ancestor of (62). Same person as
  the W of BWT; no transform is mentioned.
- Lyndon (pf2a pp.26, 66; pf7a pp.156, 273): prime strings and Algorithm F (lead 18's material,
  not this investigation's).
- select (32 pages): ordinary English ("select bits from right to left", pf1a answer p.85,
  etc.). No select operation on bit vectors.
- inverse permutation (29 pages): pf0a p.20 (P^T is the inverse permutation matrix); pf1a p.50
  (MOR with a permutation matrix p permutes bytes, and MOR u,p,y permutes the bits of each byte by
  the inverse permutation) and answer 62 p.82 (inverse of a Benes-network permutation: run the
  stored crossbar settings right to left); pf2b pp.24-25 (Algorithm V emits inverse
  permutations of topological sorts), exercise 17 p.28 and answer p.41 (maintain the inverse
  during Algorithm P), answer 85 p.52 (rank a permutation in O(n) by first forming its inverse,
  then updating it as each element is swapped out); pf4a p.8 (preorder/postorder numberings are
  mutually inverse); pf5b p.12 (the "inverse list": a permutation stored with its inverse so a
  member of an active prefix can be found and deleted in O(1), the sparse-set technique); the
  rest are index entries or the same items.
- parallel: pf1a p.12 (bit reversal by halving, "apply the 32-bit method in parallel to both
  halves"), p.19 (parallel processing of subwords), p.40 (parallel thinning algorithms); pf2b
  exercise 84 p.34 (generate permutations on p processors); others are series-parallel graphs.
- jump (common term): pf12a p.36's jump(v, u) = DEPTH(v)+1-DEPTH(u) is a depth difference used
  for the period of a strong component, not pointer jumping; pf1b's are variable jumps in
  sifting; fasc1's are MMIX jump instructions.

V1F1 (fasc1.ps.gz, PDF p.56) prints Section 1.3.3 "Applications to Permutations" only as a
stub saying its MIX programs will be converted later; the in-place inversion and cycle-following
algorithms of Volume 1 Section 1.3.3 are therefore not in any free source pinned here.

The nearest pf1a comes to pointer jumping is inside a word: (136)-(137) p.33 compute the
ancestor at height h of a node of the sideways heap in O(1) by bit operations, which Algorithm V
(Schieber-Vishkin, p.34) uses to answer nearest common ancestors after a sequential preorder
pass. Schieber and Vishkin's paper is a parallel algorithm; the draft presents only the
sequential preprocessing and says nothing about its parallel form.

## Attempt 2 (~01:40-01:55Z): executed composition

(91) and (93) were read on renders of pp.20-21 (PDF pp.25-26) because the text layer drops
the complement bars; the "|" between x and the inner term is lost on both the layer and the
render and is supplied from the layer's `j` glyph (the font's OR sign), consistent with the
text's own derivation "(93) reduces to (91) when y = l". `tools/rank_select.py` restates (90),
(91), (93), (62)'s last step, and our composition; `data/rank-select-run.txt`:

- (91) exact over all 65,536 byte pairs in lanes (0,1), (3,4), (6,7) on four backgrounds, and on
  200,000 random words with planted zeros: 0 failures.
- (90) Mycroft: rightmost zero byte (or none) correct on all 200,000 words, as the text says;
  its full flag set differs from the exact one on 1,022 of them, which is the draft's own
  caution (exercise 94) and the reason a count must use (91), not (90).
- (93) exact over all 65,536 (x_j, y_j) pairs in lanes 0, 3, 7 on four backgrounds: 0 failures.
- Byte rank = (91) on x xor c*L, mask, shift, (62) multiply: 0 failures over all 256 c, 64 words
  each and every prefix length. Byte select = the same flags turned into in-word prefix counts
  by one multiply, (93) against k*L, and a second (62) multiply: 0 failures for every k.
- Bridge (ours, not Knuth's): an inverse BWT that computes LF with only that word rank plus
  per-word counts, then ranks the LF list by Wyllie-style pointer jumping (independent updates,
  ceil(lg n) rounds; at most 9 for n <= 401), reproduced all 300 random texts.

Total 0 failures in 2,186,491 checks (plus the 200,000-word (90) flag-set comparison).

## Result

Verdict on (1): within the free drafts and vendored errata, Knuth gives no pointer jumping, list
ranking, doubling along successor chains, or rank/select on bit vectors; status `unknown` for the
printed volumes. What exists and bears on LF decoding is (a) the SWAR byte tests (90), (91) and
(93) with the byte-summing multiply of (62), which compose into exact branch-free in-word byte
rank and select (verdict on (2): agrees, executed), (b) in-word O(1) ancestor jumps in the
sideways heap ((137), Algorithm V), (c) permutation-with-inverse maintenance (pf2b exercise 17
and answer 85; pf5b's inverse list over an active prefix), and (d) inverses of network-routed
permutations (pf1a answer 62) and of byte/bit permutations by MOR (p.50). Volume 1's in-place
inversion is outside the free sources.

Rank/select composition op counts (ours, counted on the restatement, not timed): rank 9 word
operations including one multiply; select 18 including two multiplies; both branch-free. Speed is
not measured here; mibz2's routing gate would need its own benchmark.
