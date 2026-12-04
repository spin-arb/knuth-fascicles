claim: public-site
by: claude-code
outcome: blocked
evidence: #12 merged as 191d434; site workflow run 47313649747 (build, look, deploy all green); gh-pages at bab4da7

**What was asked:** Carry #12 through to a verified live site.
**What I found:** The first production run on master built, checked, rendered and deployed the site to the gh-pages branch (233 pages, 233 Markdown copies, llms.txt, assets versioned ?v=191d434d3be1). GitHub Pages is not enabled for the repository (`has_pages` false; the URL returns 404), and a deploy by the workflow token does not enable it. The Pages settings API is not reachable from an agent session.
**What changed:** Claim `public-site` set to `blocked` with a plain `needs_louis`: Settings > Pages > Deploy from a branch > gh-pages, / (root).
**What's next:** Once Louis enables Pages, a session verifies the live site against the stop test: homepage, a fascicle (`works/v1f1/`), a dense section (`works/pf6a/7.2.2.2/`), a concept (`concepts/dancing-links/`), `classifications/`, `coverage/`, `errata/`, locator queries on `find/` (the 28 in site/tests/find.test.mjs), maths on `about/#mathematics`, desktop and phone in both themes (`site/tests/look.py` can be pointed at the live URL's pages), then sets the claim `done`. No rebuild is needed: gh-pages already holds the build; any later merge redeploys.
**Caveats:** Nothing has been checked on the live host yet; the look job checked the identical build artifact in CI.
**Incidents:** none
