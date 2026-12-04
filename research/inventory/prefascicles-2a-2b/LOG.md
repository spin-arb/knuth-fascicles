# prefascicles-2a-2b: investigation log (append-only)

Claim: `fascicle-inventory--prefascicles-2a-2b` (mechanisms units:pf2a, units:pf2b; paths
inventory/units/pf2a/, inventory/units/pf2b/), acquired 2026-12-04T03:43Z by claude-code.
Draws on research/inventory/v1f1-mmix-draft and fascicle-inventory--prefascicles-8b-9c-12a-14a.

## Frozen rule (2026-12-04T03:44Z, before reading the range)

- **Range:** pre-fascicle 2a (title page: a draft of Section 7.2.1.1, Generating all n-tuples)
  and 2b (a draft of Section 7.2.1.2, Generating all permutations); every section each contains.
- **Sources allowed:** fasc2a.ps.gz and fasc2b.ps.gz as pinned in sources/registry.tsv
  (2026-12-04), rendered in the gitignored cache; the vendored err4f2.textxt heads (via
  research/inventory/initial-research-surface/data/errata-heads.tsv) for a page-alignment test
  against the printed Fascicle 2 (2005); Knuth's programs page as pinned. Nothing else.
- **Completeness rule:** a unit record per section; every algorithm (steps), program, theorem,
  lemma, corollary, figure, table and exercise (number, rating, recommended mark, page, answer
  page) the drafts print; pages are the drafts' own (zeroth printings, 10 Dec 2004) and never
  presented as the printed fascicle's; unknown where not established.
- **Accuracy check:** >= 10 assertions re-read on rendered page images, recorded here.
- **Budget:** about 1.5 hours of wall time.
- **Copyright:** locators, names, labels and our own short notes only.

## Attempts

### Attempt 1: text (research/inventory/v1f1-mmix-draft/tools/pagetext.py, unchanged)
These 2004 drafts use the same dvips bitmap fonts as the MMIX draft; the c/fl repair reads them.
One residual artifact: pdfium splits "All" as "Al l" in Algorithm 7.2.1.2V's title (fixed by an
explicit override after checking the page image).

### Attempt 2: structure (tools/structure_pages.py) and heads (v1f1-mmix-draft/tools/psfonts.py)
Same rules as prefascicles-8b-9c-12a-14a/tools/prefascicle2.py, on the repaired page text. pf2a:
sections 7.2, 7.2.1, 7.2.1.1 (p.1); 112 exercises 1-112 without gaps (pp.28-39), answers pp.40-64
(no answer head for 47, 55, 62, all rated >= 46); 10 algorithms; Figs. 10-17; Table 1 (p.23).
pf2b: 7.2.1.2 (p.1); 112 exercises 1-112 (pp.26-37), every one with an answer head (pp.38-57);
9 algorithms; Figs. 18-25. Knuth's preface lists of research problems equal the exercises rated
46 or higher in both drafts (pf2a 43, 46, 47, 53, 55, 62; pf2b 71, 109).

### Attempt 3: alignment with the printed Fascicle 2 (tools/errata_align.py)
102 err4f2.textxt heads name an exercise, answer or step. Assigning each printed page to a draft
zone with one constant offset per zone (printed 1-38 = pf2a +0; 39-75 = pf2b +38; 76-100 = pf2a
answers +36; 101-121 = pf2b answers +63): 93 exact, 7 off by one or two (5 name the last line of
an item that continues onto the next page or "page 39 or 40"; G2.1 is matched to G2's page),
2 name steps W1-W2 of an algorithm on printed p.11 that has no head in pf2a.
(data/errata-align-4f2.tsv). So the drafts' pages map onto the printed fascicle almost exactly.

### Accuracy check (frozen rule: >= 10 assertions on rendered page images)
pf2a p.28: Exercises begin on p.28; ratings of 1-7; recommended marks on 3, 4, 5 (11). pf2b p.25:
Algorithm V (All topological sorts) on p.25 with steps V1-V5 (2). pf2b p.26: the run-in head
"Think twice before you permute" on p.26 (1). 14 of 14 agree.

### Outcome
4 unit records (pf2a 7.2, 7.2.1, 7.2.1.1; pf2b 7.2.1.2), 2 exercise sidecars (224 exercises).
Budget used: about 45 minutes.
