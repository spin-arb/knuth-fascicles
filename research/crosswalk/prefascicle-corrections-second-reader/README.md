# Further reading: pre-fascicle facets that rested on one reader

**Question.** Every pre-fascicle facet now has a second reading, but 36 of them stayed
`provisional` because that reading corrected the match or code, added the facet, disputed it
without a replacement, or agreed without checking a Wikipedia section anchor. Do they hold when
another participant re-checks each code in its authority and reads the draft pages? Frozen rule,
sources and budget: [LOG.md](LOG.md).

**Result.** 26 of the 36 are now `observed`. Every code in range was checked in the pinned MSC2020
or ACM CCS file, a fresh Special:EntityData answer, or the article's raw wikitext, anchors included.
The confirmations include the earlier corrections of the S-box, prime-implicant, word-rectangle,
Theorem 7.2.2E, dynamic-ordering, delta-tree, polycube, Algorithm 7.2.2.1P, 7.2.2.4H, 7.2.2.8P and
7.4.1.2T, SAT, CDCL, SAT-threshold and Boolean lower-bound placements; the Langford, lexicographic
permutation and balanced Gray code articles, now with their anchors checked; and the pf8a reader's
added facets: the knight's-tour Wikidata item, and Algorithm E's MSC 05C45 and Wikidata Hamiltonian-cycle placements.

**Corrected, kept provisional** (one reader for each correction).
- *n queens problem*, Wikidata Q623317 and en:Eight_queens_puzzle, `narrowMatch` -> `closeMatch`:
  the item's aliases include "N queens problem" and "N queens puzzle", en:N-queens_problem
  redirects to the article, and the article has sections on existence of solutions and counting
  for other n. The previous reader had not read the article body and anticipated this.
- *Monotonic Gray path*, `en:Gray_code#Monotonic_Gray_code` -> `en:Gray_code#Monotonic_Gray_codes`:
  the heading is plural and no singular anchor exists; Wikipedia's own redirect
  en:Monotonic_Gray_code is tagged "Broken anchor". `exactMatch` kept.
- *Algorithm 7.2.2.4E*, `en:Hamiltonian cycle` -> `en:Hamiltonian_path`: the old title is a
  redirect page, although Wikidata Q9197353 gives it as the enwiki sitelink. `relatedMatch` kept.
- *Algorithm 7.2.2.4E*, MSC 05C30 and CCS "Graph enumeration", `relatedMatch` -> `broadMatch`:
  Algorithm E outputs CYC[m], the number of Hamiltonian cycles of each induced subgraph (pf8a
  p.26), which is graph enumeration, on the same footing as its 05C45 `broadMatch`.
- *Knight's tour*, MSC 05C45, `relatedMatch` -> `broadMatch`: pf8a p.3 defines closed and open
  tours as Hamiltonian cycles and paths, as the Gray-code records' observed 05C45 `broadMatch`
  treat Hamiltonian cycles of the n-cube.

**Not confirmed, left provisional.** Family algebra MSC 05A18 (partitions of sets): exercise 203's
join, meet and delta are not about partitions. 2-adic integers MSC 11E95 and 11D88 (p-adic theory
of forms; p-adic fields in Diophantine equations): pf1a p.2 uses the 2-adic integers as infinite
bit strings. Both concur with an earlier dispute; relatedMatch is already the weakest match, so
there is nothing to correct to. These want a removal or replacement decision by a reader who can
propose a better code; `12J25` "Non-Archimedean valued fields" is a candidate for the 2-adic record.
Reliability polynomial MSC 62N05, also disputed earlier, was confirmed as `relatedMatch`, which
asserts only association; 62N05 cross-refers to 90B25.

**Candidates for a further reader (not added).** `en:Integer_partition#Conjugate_partitions`
(target of en:Conjugate_partition) for conjugate-partition; `en:Word_square#Word_rectangles` for
word-rectangle; `en:Implicant#Prime_implicant` for prime-implicant; CCS "Backtracking" for
dynamic-variable-ordering. `algorithm-7-2-2-4b` and `algorithm-7-2-2-4h` carry an observed
`en:Hamiltonian cycle` facet, which is the same redirect page; their records are outside this
reading's range for edits that change an observed facet.

**Files.** `data/facet-verdicts.tsv`, `data/check-a.tsv`, `data/wikidata-items.json`,
`data/wikipedia-structure.tsv`, `data/wikipedia-redirects.tsv`, `data/probe.txt` (31/31);
`tools/apply.py`, `tools/probe.py`.
