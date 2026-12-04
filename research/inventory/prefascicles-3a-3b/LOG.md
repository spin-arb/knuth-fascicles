# prefascicles-3a-3b: investigation log (append-only)

Claim: `fascicle-inventory--prefascicles-3a-3b` (mechanisms units:pf3a, units:pf3b; paths
inventory/units/pf3a/, inventory/units/pf3b/), acquired 2026-12-04T03:47Z by claude-code. The
lease's checkpoint field names inventory/prefascicles-2a-2b (the branch checked out when
claiming); this investigation's record is pushed to inventory/prefascicles-3a-3b.

## Frozen rule (2026-12-04T03:48Z, before reading the range)

- **Range:** pre-fascicle 3a (title page: a draft of Section 7.2.1.3, Generating all
  combinations) and 3b (a draft of Sections 7.2.1.4-5, Generating all partitions); every section.
- **Sources allowed:** fasc3a.ps.gz and fasc3b.ps.gz as pinned in sources/registry.tsv,
  rendered in the gitignored cache; err4f3.textxt heads (via
  research/inventory/initial-research-surface/data/errata-heads.tsv) for page alignment with
  the printed Fascicle 3 (2005). Nothing else.
- **Completeness rule:** as in research/inventory/prefascicles-2a-2b/LOG.md (a record per
  section; every algorithm, theorem, figure, table and exercise the drafts print; drafts' own
  pages; unknown where not established).
- **Accuracy check:** >= 10 assertions on rendered page images.
- **Budget:** about 1 hour.
- **Copyright:** locators, names, labels and our own short notes only.

## Attempts

### Attempt 1: tools reused from prefascicles-2a-2b and v1f1-mmix-draft
pagetext.py and psfonts.py unchanged. structure_pages.py copied with one fix: pf3b's answer
7.2.1.4-1 has its number alone on a line (formula follows), which the 2a-2b rule rejected.
pdfium splits "Filling" in Algorithm 7.2.1.3F's title (override after the page image check).

### Structure
pf3a (rev. 11, 31 Mar 2005): 7.2.1.3 pp.1-35; Algorithms L, T, F, R, C; Theorems L, N, P, K, M,
W, Lemma S, Corollary C; Tables 1-3; Figs. 26-27; 110 exercises (pp.25-35), all with answer heads
(pp.36-58). pf3b (rev. 15, 31 Mar 2005): 7.2.1.4 pp.0-25 (Algorithms P, H; Theorems D, E, C, H, S;
Tables 1-3; Figs. 28-32; 72 exercises pp.17-25, no answer head for 51, 61, 63) and 7.2.1.5
pp.25-50 (Algorithms H, M; Table 1; Figs. 33-35; 82 exercises pp.41-50, no answer head for 74,
77); answers pp.51-84. Preface research lists equal the exercises rated >= 46 (pf3a 4/4, pf3b 8/8).

### Alignment with the printed Fascicle 3 (err4f3.textxt, tools/align_zones.py)
Zones: printed 1-37 = pf3a +0; 38-86 = pf3b +36; 87-109 = pf3a answers +51; 110-143 = pf3b
answers +59. Of 102 heads naming an exercise, answer or step: 91 exact, 9 off by one (mostly
"last line"/"bottom line" of an item continuing onto the next page), and 2 further: 4f3.35
"exercise 34" (pf3a has exercise 34 on p.29, six pages earlier: unexplained here) and 4f3.124
"answer 73 (formerly 72)" (renumbered after this draft). data/errata-align-4f3.tsv.

### Accuracy check (>= 10 assertions on rendered page images)
pf3b p.2: Algorithm P with steps P1-P6 and Algorithm H (Partitions into m parts) both on p.2 (3).
pf3a p.25: Corollary C and the Exercises head on p.25; ratings of 1-6 and marks on 3 and 5 (10).
pf3b p.41: 7.2.1.5's Table 1 (radix sorting and multipartitions), its Exercises head and
exercise 1 [20] on p.41 (3). 16 of 16 agree.

### Outcome
3 unit records (pf3a 7.2.1.3; pf3b 7.2.1.4, 7.2.1.5), 3 exercise sidecars (264 exercises).
Budget used: about 35 minutes.
