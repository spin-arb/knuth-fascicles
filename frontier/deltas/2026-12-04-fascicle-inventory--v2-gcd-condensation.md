claim: fascicle-inventory--v2-gcd-condensation
by: codex
outcome: done
evidence: research/inventory/v2-gcd-condensation/; inventory/concepts/{greatest-common-divisor,binary-gcd-algorithm}.toml; sources/registry.tsv:apache-arithmetic-utils-509c72c

Added two linked Volume 2 gcd concepts with 19 mathematical content assertions: defining identities and their proofs, complete odd-subtraction method, signed-word contract, loop invariant, termination, a cost-model-qualified bound, negative representation, exact overflow characterization and lcm application. Apache's explicit TAOCP 4.5.2 Algorithm B citation supplies the secondary correspondence; the existing primary-index page 338 remains separately evidenced.

Source is the official Apache repository at 509c72c405c911039b77b5050636ad7784eb039d, with file byte count and SHA-256 pinned. Source and implementation details remain distinguished from unavailable Knuth text; every new content assertion is provisional and its book-page locator unknown. Derived proofs are labeled independent, never attributed to Knuth. No book-wide or exercise completeness claim.

The initial handbook approach was narrowed because source-byte retrieval was refused. Author-hosted HAC candidates were read through search but contribute no canonical assertions or invented digest. The original frozen rule and changed-method record remain in README/LOG.

Accuracy: all 19 assertions rechecked by the same reader; 15 discriminating source checks recorded. Mathematical model passed 65928 signed-input cases plus 16384 two-adic identity checks, including invariants and edge ranges. Inventory: 0 problems, 14 baseline accepted. Frontier: 0 errors/warnings. Independent reading still pending; standing was not promoted.

Utility: 2 | a previously bare Volume 2 algorithm entry now leads to independently usable mathematics with explicit implementation/source boundaries.

Integration dependency: the site's assertion rejected schema-valid unknown page locators. Independently reviewed the narrow PR44 repair at e971e0463326df3ecae774a204169977397cb3af; all 1202 statements on this rebuilt branch pass its candidate check without inventing pages. Source/log retrieval refusal recorded at swarm/incidents/2026-12-04T233200Z-8777ec.md.
