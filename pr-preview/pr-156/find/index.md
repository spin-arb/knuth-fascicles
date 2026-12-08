# Find

> Look up any locator in the inventory: section numbers, algorithm letters, exercise identifiers, theorem labels, page references in a given work, concepts and their aliases.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-156/find/

Locator search runs in the browser over the generated index at /data/locators.json.

## What you can type

| Query | Finds |
|---|---|
| `7.2.2.1` | Section 7.2.2.1 in every work that records it (draft, fascicle, volume) |
| `7.2.2.1X`, `Algorithm 7.2.2.1X`, `alg 7.2.2.1 X` | Algorithm X of Section 7.2.2.1, in each edition |
| `Algorithm X` | every Algorithm X, by section |
| `Theorem 7.2.2.2A`, `Lemma 2.3.1P` | theorems, lemmas and corollaries the same way |
| `exercise 7.2.2.1-12`, `ex 7.2.2.1.12`, `7.2.2.1-12` | an exercise, by section and number |
| `pf5c 7.2.2.1X`, `pf5c:7.2.2.1:alg-X` | a work-qualified locator, or a record id |
| `pf5c p.36`, `v1 p. 329` | named items printed on that page of that work |
| `4f2.28` | Knuth's errata notation: page 28 of Volume 4 Fascicle 2, with any draft locations |
| `1.3.1'`, `1.3.1´` | primed MMIX sections (any prime mark) |
| `DLX`, `dancing links` | concepts by label or alias, and words in titles and labels |
