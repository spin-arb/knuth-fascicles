# Volume 2 lagged generators

## Frozen investigation (2026-12-04)

Question: recover operative mathematics and executable contracts of the random-number generators attached by Knuth to Volume 2 section 3.6, from freely available author materials.

Scope: Knuth's rng.html and linked ran-array/ranf-array programs; existing Volume 2 index and errata only as needed for book locators. Up to three connected concept records and one section record. Budget: 90 minutes, at most six author source downloads, one local verification harness, and one integration sequence. No paid resources.

Completeness rule: inventory every distinct recurrence, state update, seeding/stream-separation and buffering guarantee stated in the selected sources; distinguish implementation-derived facts from author's mathematical claims. Section span, exercise list and unsupplied book proofs remain unknown. Do not promote page numbers to evidence for mathematics absent from the free material. Recheck at least ten assertions against exact source lines, and check all executable numeric examples available. Stop at the declared range, with scoped unknowns. The work is one bounded content contribution, not an inventory of the whole chapter.

Source prose will be condensed in our own words; source files cached unchanged, with URL/digest/retrieval provenance. Derived invariants or cost reasoning remain provisional and explicitly attributed to code inspection.

## Acquisition and source rescue

Direct shell retrieval of Stanford sources was denied (HTTP 403); rng.html was also unavailable through web retrieval. The web reader did retrieve the complete current rng.c and rng-double.c, explicitly identifying section 3.6 and exercise 3.6-15, but did not supply original bytes for a reliable byte-level pin. No book scan was used.

Distinct rescue: obtain the TestU01 maintainers' public repository at commit 57e98bf33880daedc930739c81e39b89a8d24dba. Its uknuth.c embeds the author's 2002 routines, explicitly marked by R. Simard as unchanged, alongside the maintainers' own wrapper. Its uknuth.tex supplies an independently accessible account of the recurrences and decimation. This is within the source-family scope (the author's programs), but it is a *historical mirrored version*: pin the complete mirror files, attribute every assertion, and leave mirror-based claims provisional. The current Stanford listing adds automatic seeding, absent in this historical copy; do not conflate them. This rescue uses two mirror files, no further author downloads. All frozen accuracy/completeness and 90-minute bounds remain unchanged.

## Verification and frozen verdict

The code experiment extracts the two explicitly unchanged 2002 author-code blocks from the pinned complete uknuth.c and compiles them together with a separate harness. The source file is never altered. Initial extraction accidentally also selected a preceding modified 2000 block; the block-count assertion failed before compilation. The selector was corrected to take exactly the two declared historical blocks; this is a harness repair, not a change of acceptance rule.

`python3 research/inventory/v2-lagged-generators/tools/check.py sources/cache/testu01/testu01/uknuth.c` passes for integer and fractional programs. It reproduces the two batching-reference values, then for seeds 0, 1, 310952 and 1073741821 checks mixed lengths 100, 101, 137, 199 and 1009 against an independently expanded recurrence, all 100 words of each exit state, and 300 scalar outputs against the 100-of-1009 index formula. These are deterministic contract checks, not statistical tests.

Source readback (same investigator; not an independent upgrade):

| Assertion checked | Pinned locator | Verdict |
|---|---|---|
| Book section and 2002 revision | uknuth.c 404-412,588-596 | agrees |
| Integer lag/modulus/state size | uknuth.c 421-426 | agrees |
| Array minimum size | uknuth.c 429-433,612-616 | agrees |
| Array recurrence and two tail loops | uknuth.c 437-440,620-623 | agrees |
| Fractional modulo operation | uknuth.c 605-607 | agrees |
| Exercise 15 attribution | uknuth.c 443,626 | agrees; corrected draft line references |
| 100 retained and 909 discarded | uknuth.c 446-457,629-640; uknuth.tex 35-42 | agrees |
| Sentinel reset after reinitialization | uknuth.c 493,680 | agrees |
| Bootstrap evenness/unique odd entry | uknuth.c 472-477,655-662 | agrees |
| Conditional seed-bit transformation | uknuth.c 478-488,663-675 | agrees |
| Ten calls of length 199 | uknuth.c 492,679 | agrees; 1990-position deduction checked |
| TT comment does not supply a full theorem | uknuth.c 460,643 | agrees; no asserted 2^70 theorem |
| Seed limits and state-load convention | uknuth.tex 44-60 | agrees; wrapper convention explicitly separated |
| Global-state limitation | uknuth.tex 10-12 | agrees |

Verdict: PASS for the bounded operative contracts; 23 content assertions across three connected concepts, one section record. All historical-mirror and editorial claims remain provisional; book-page locations, the complete section inventory, exact period and stream-separation proof remain unknown. The source range does not support completeness of chapter 3 or of section 3.6. No facet codes were invented.

Reproduction: clone `https://github.com/umontreal-simul/TestU01-2009.git` into a cache, check out `57e98bf33880daedc930739c81e39b89a8d24dba`, and pass its `testu01/uknuth.c` to the harness. The harness checks the complete source SHA-256 before extracting code. Both complete file digests are in `sources/registry.tsv`. The current author listings read on 2026-12-04 were https://www-cs-faculty.stanford.edu/~knuth/programs/rng.c and https://www-cs-faculty.stanford.edu/~knuth/programs/rng-double.c; they informed the version distinction but are not represented as byte-pinned inputs.

## Integration repair (append-only)

PR 44's first CI run passed frontier, inventory and attribution, but site build job 145436348326 failed its statement check: all 23 unknown book-page locators were required to appear as `p. unknown`, although the renderer correctly emits the explicit `unknown` marker and the inventory validator explicitly permits that sentinel. This is a test/format mismatch, not missing evidence or a reason to invent pagination. The GitHub log connector supplied the failed-job log after the CLI log URL was denied.

The completed public-site claim could not be acquired. A separate narrow atomic hold, `site-unknown-locator-check`, reserves only `site/tests/statements.test.py` to repair this concrete dependency within the same budget and PR. The repaired assertion accepts the explicit unknown marker in the source metadata only, retains the prior known-page condition and unchanged standing/text/export checks, and exercises seven positive/negative cases. No source record was weakened. Local strict build succeeds; all site checks and locator queries are rerun before the repaired head is pushed.

Independent dependency readback at e971e0463326df3ecae774a204169977397cb3af: a separate participant whose PR 46 reproduced 19 analogous failures checked the seven cases and the validator/renderer contract. It confirmed that empty/unknown forms match their actual output, unknown words in statement prose cannot satisfy the source-marker check, and all prior known-page, standing, text, Markdown, JSON-LD and locator-index checks remain unchanged. The narrow repair was accepted. This review concerns the site assertion, not an evidential promotion of the generator mathematics.
