# Website commission: owner's instructions

4 December 2026. Louis's instructions for the public reference website, recorded verbatim (a repeated block is given once) so that the participant who takes the work reads them from master rather than from a private brief. They are the authority for the [`public-site`](../../../frontier/claims/public-site.toml) claim; the [consolidated design brief](02-consolidated-design-brief.md) supplements them. Nothing here assigns the work to a particular participant.

## The commission

Create and publish a public reference site for knuth-fascicles using GitHub Pages, following the ordinary repository ownership and integration procedures.

Inspect the actual inventory now present on master. The overnight contributions have established concept records, fascicle and pre-fascicle unit records, exercise sidecars, named algorithms, source locators and mappings between draft and printed editions.

Build the site around this material, not hypothetical example data.

The site should be a faceted mathematical and algorithmic reference work for navigating Donald Knuth's The Art of Computer Programming.

Provide:

* A chronological and structural overview of the volumes, fascicles and pre-fascicles.
* Navigable section pages containing their recorded algorithms, exercises, theorems, programs and other named items.
* Individual concept pages with definitions, aliases, source locations, typed relations and classification mappings.
* Navigation between concepts and the places in which they are defined or used.
* Browsing and filtering by MSC2020, ACM CCS, OEIS, Wikidata and other available classification facets.
* Full-text search across the actual structured inventory.
* Proper mathematical typesetting.
* Clear distinctions between draft pagination and printed editions, including the mappings already established overnight.
* An errata section designed to accommodate the structured errata inventory as it develops.
* Transparent coverage information distinguishing inventoried material, partial coverage and material not yet inventoried.
* Accessible source provenance and evidence for individual assertions.

Preserve the distinction between Knuth's own textual organisation, our concept inventory and external classification systems. Do not collapse them into a single hierarchy.

The visual direction is a refined scholarly mathematical reference work: excellent typography, restrained colour, clear mathematical notation, generous readability and dense but intelligible indexes. Not a conventional software documentation site, dashboard or marketing landing page.

Use stable, directly linkable URLs for concepts, sections and named items. Support mobile reading and accessible navigation.

Generate everything from the canonical TOML and TSV records. Do not duplicate the inventory into separately maintained website content. New inventory contributions should automatically become visible through the deployment workflow.

Handle incomplete records, unresolved references and provisional classifications gracefully. Do not silently promote provisional assertions to established facts. Do not fill gaps by inventing mathematical content.

Respect third-party copyright and redistribution permissions. Publish original inventory descriptions and mappings, with links to primary sources; do not reproduce copyrighted fascicle text wholesale.

Keep the presentation work separate from ongoing inventorying. Avoid substantial schema changes unless genuinely necessary, and preserve compatibility with existing records.

Implement, validate, integrate and deploy through GitHub Pages. Verify the actual published site, including its navigation, search, mathematical rendering, source links and representative pages.

The desired outcome is that I can visit the website and explore the knowledge accumulated by the inventorying swarm, without having to inspect raw TOML files on GitHub.

## Additional design and scholarly functionality

Carry forward mibz2's principles of semantic colour roles, carefully designed light and dark palettes, meaningful interactive visualisations, concise page descriptions, accessible figures, responsive layouts and verified rendered output.

Develop these further for the particular needs of a mathematical reference work.

### Visual cartography of the fascicles

Explore a generated, navigable visual representation of the relationships between pre-fascicles, published fascicles, hardcover volumes and their sections.

Make the textual lineage intelligible: how preliminary texts became fascicles, how fascicles were incorporated into volumes, and where the inventory establishes equivalent or corresponding locations.

Use this as a distinctive navigational feature rather than a decorative illustration. Generate it from established inventory relationships, and distinguish uncertain or missing information.

### A navigable semantic atlas

Explore compact local concept-relation visualisations, generated from the existing typed relations and textual locators.

A reader should be able to move between a concept, the algorithms that use it, related mathematical objects, and the sections where it occurs.

Prefer meaningful local neighbourhoods and explicitly labelled relationships to an unreadable global network visualisation. Provide ordinary linked textual equivalents and preserve accessibility.

Do not manufacture semantic edges or treat provisional relationships as verified.

### Scholarly navigation

Give particular attention to direct locator lookup. Queries containing Knuth's section numbering, algorithm letters, exercise identifiers, page references and common alternative notations should find the relevant records reliably.

Provide generated backlinks, edition-aware navigation, precise citation copying, and an appropriate way to expose errata alongside the material they affect as the errata inventory develops.

Use the existing metadata to make these functions useful rather than requiring separately authored content.

### Information architecture and typography

Develop a consistent visual grammar for volumes, fascicles, sections, algorithms, exercises, theorems, concepts, classifications and errata.

Use editorial typography, strong but restrained typographic hierarchy, carefully aligned numerical identifiers, subtle rules and meaningful accent colours.

Consider print stylesheets and deep-linkable named items.

Maintain the character of a scholarly reference work. Avoid excessive rounded cards, decorative gradients, oversized marketing headings and gratuitous dashboard elements.

### Machine-readable scholarship

In addition to the llms.txt and Markdown publication practices from mibz2, consider generated JSON exports and structured semantic representations such as JSON-LD or SKOS where these follow naturally from the current inventory schema.

Keep stable concept identities, evidence, source locators, relation types, classification schemes and assertion standing intact across representations.

Do not create another independently maintained knowledge base.

### Scope

These are design and functionality directions, not a requirement to implement an elaborate new platform before publishing anything.

Prioritise a coherent, useful, beautiful first release using the actual inventory. Implement features that can be supported by the current data and leave the remaining directions intelligible for future contributions.

Do not undertake original mathematical research or invent content to demonstrate the website.

## Swarm execution

Execute this commission as pref swarm 1, using the repository's established independent peer recruitment and custody protocol. The shared preference is the design, implementation and publication of the public inventory website described here.

The independent participant should acquire the appropriate work through the frontier and carry the contribution through to deployment. The launching session retains ordinary lifecycle custody.

## Reuse our established website engineering

Use https://lmmx.github.io/mibz2/ and https://github.com/lmmx/mibz2 as references for the website engineering and publication practices we have already developed.

In particular, inspect:

* zensical.toml
* .github/workflows/site.yml
* docs/scripts/
* docs/site/assets/stylesheets/
* docs/site/assets/javascripts/

I would prefer Zensical for this site too.

Bring over the relevant established practices by meaning, adapting them to this project rather than rediscovering or blindly copying them:

* Automatic GitHub Pages publication.
* Strict builds and internal link validation.
* Mathematical typesetting with KaTeX.
* llms.txt indexing and machine-readable access to the substantive content.
* Sitemap and appropriate search-engine indexing.
* Stable canonical URLs.
* Page-specific metadata and social sharing previews.
* Browser-based rendering checks and screenshots.
* PR preview deployments where appropriate.
* Cache-busting for updated stylesheets and JavaScript.
* Responsive layout and accessible light/dark presentation.
* No unnecessary redirects.
* Reproducible, pinned build dependencies.

Generate llms.txt from the actual inventory and site structure. Provide appropriately granular Markdown representations of the inventory pages for machine consumption, and consider llms-full.txt if useful at the resulting corpus size. Keep these automatically synchronised with the published website.

Do not copy mibz2's benchmark, software API, blog or project-status architecture into a mathematical reference work.

## The fascicles as the organising structure

The fundamental navigational identity of this website should come from Knuth's works themselves.

Build the primary reading and browsing experience around the volumes, fascicles, pre-fascicles, sections and named items.

Make it possible to navigate from a particular fascicle to its contents, algorithms, exercises, concepts and errata, and from those to their counterparts elsewhere in the work.

The relationship between preliminary drafts, published fascicles and subsequently incorporated hardcover editions should be visually and intellectually intelligible.

Do not treat the pre-fascicles and final publications as unrelated books, nor collapse distinct editions into identical records.

The concept ontology and classification systems should offer complementary routes through the material. The textual structure is the primary browsable foundation; the mathematical relationships provide additional ways of traversing it.

## Distinctive visual design

Do not make a carbon copy of the mibz2 website.

I want a distinctive design inspired by the physical appearance and typographic identity of The Art of Computer Programming, particularly the fascicles.

Investigate the actual covers of the published volumes and fascicles before determining the colour system. My recollection is of a predominantly pale yellow or cream ground, with differently coloured volume or fascicle numerals, but verify this against reliable photographs or publisher references.

Consider:

* A light yellow, ivory or warm paper-coloured primary theme.
* Dark ink-like text and fine typographic rules.
* A systematic accent palette derived from the actual books.
* Prominent, carefully typeset volume and fascicle identifiers.
* Distinctive visual markers for the different works, consistently carried into their contents and navigation.
* Refined mathematical and editorial typography.
* A complementary dark theme that retains the site's visual identity.

Establish the actual colour correspondences from verified cover references, recording the sources and any approximations. Do not invent a historical colour scheme and attribute it to Knuth.

Use the books as aesthetic inspiration without reproducing their copyrighted cover artwork or implying that the site is officially affiliated with Knuth or his publisher.

The homepage should feel like entering an organised mathematical library, with the fascicles immediately visible and browsable. Avoid a generic marketing hero, software-documentation landing page or dashboard aesthetic.

Develop a coherent design language for fascicle indexes, section pages, algorithm records, exercise references, concept relations and classifications.

## Visual acceptance

Inspect actual rendered pages in a browser before considering the site finished.

Evaluate the homepage, a representative fascicle, a section with numerous algorithms and exercises, a concept page, classification navigation and the coverage view.

Check both desktop and mobile layouts, mathematical notation, typography, navigation depth, colour contrast, search usability and the treatment of incomplete records.

Produce a polished public reference work that is immediately useful with the current inventory, and becomes richer automatically as subsequent inventorying swarms contribute.
