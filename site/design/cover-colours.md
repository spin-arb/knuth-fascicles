# Cover colours: the evidence behind the site's palette

Recorded 4 December 2026 for the `public-site` claim. The site's palette is *inspired by* the
physical books; it is not an official colour specification and the site is not affiliated with
Knuth or his publisher. Every hex value below is an **approximation sampled from a product image
or photograph** (Python/PIL: median of a plain patch for grounds; median of the most saturated
20% of pixels for coloured text and numerals; a 24 px patch for spine labels). Product images are
about 160 px wide and colour-managed by the vendor; Knuth's photograph was taken under room light.

Sources: publisher cover images at `https://www.informit.com/ShowCover.aspx?isbn=<ISBN>&type=f`
(ISBNs below), Knuth's own photograph of the books at
<https://www-cs-faculty.stanford.edu/~knuth/taocp.jpg>, and the Open Library cover
`https://covers.openlibrary.org/b/isbn/9780137935109-L.jpg` (boxed set 1–4B).

| book | ISBN of sampled image | ground | coloured element | approx. hex |
|---|---|---|---|---|
| Volume 1, 3rd ed. | 9780201896831; taocp.jpg | cream | slate-grey spine label and rules (front text near-black) | ground #F9FAEA; spine #6C6E68 / #615F54 |
| Volume 2, 3rd ed. | 9780201896848; taocp.jpg | cream | maroon series line, title and spine label | text #70384C; spine #563A3C |
| Volume 3, 2nd ed. | 9780201896855; taocp.jpg | cream | terracotta text, rules and spine label | text #C79469; spine #8E5938 |
| Volume 4A (2011) | 9780201038040; taocp.jpg | cream | teal-green text, rules and spine label | text #396850; spine #395658 |
| Volume 4B (2022) | 9780137926848 | white in this render | teal text and rules, as 4A | text #518E86 |
| Volume 1 Fascicle 1 (2005) | 9780201853926; taocp.jpg | pale yellow (yellower than the jackets in the photograph) | large numeral and spine label in navy | numeral #003768 |
| Volume 4 Fascicles 0–4 | 9780321534965, 9780321580504, 9780201853933, 9780201853940, 9780321335708 | pale cream/yellow | large numeral in dark green, the same for each | #00644E, #00624D, #04624B, #05614B, #03624C |
| Volume 4 Fascicle 5 (2019) | 9780134671796 | darker cream in this image | numeral in the same green | #00634C (ground #E7E4C2) |
| Volume 4 Fascicle 6 (2015) | 9780134397603 | pale cream | numeral in the same green | #00644D |
| Volume 4 Fascicle 7 (2025) | 9780135328347 | darker cream in this image | numeral in the same green | #00634E (ground #E6E5C6) |
| Boxed set, Volumes 1–4B | Open Library 9780137935109 | navy box | gold lettering | box #1F2230 (#171D34 lit); gold #8C7D55 |

## What is established, and what the site does with it

- **Grounds are cream or pale yellow** throughout. The site's light theme uses a warm paper
  ground near the sampled jacket cream, with the fascicles' slightly yellower ground for
  fascicle identifiers.
- **Colour follows the volume, not the fascicle.** Volumes have no large front numeral; their
  colour is in the title text, rules and a small spine label. Fascicles carry a large numeral in
  their *parent volume's* colour: every Volume 4 fascicle is the same green, Volume 1 Fascicle 1
  is navy. The site therefore gives each volume one accent (Volume 1 slate, 2 maroon, 3
  terracotta, 4 green), carries it into that volume's fascicles, sections and items, and gives
  Volume 1 Fascicle 1 its own navy numeral.
- **Pre-fascicles have no printed covers.** They are PostScript drafts on Knuth's site. The site
  shows them in their volume's colour but in outline (an unprinted numeral) so that a draft is
  never mistaken for a published book.
- **The dark theme** takes the boxed sets' navy and gold as its ground and highlight; accents are
  lightened for contrast on that ground.
- Accent values used on the site are adjusted from the samples for WCAG contrast against the
  site's own grounds; they are design approximations, not reproductions.

## Uncertain

Exact printed colours; whether Fascicles 5 and 7 really have a darker ground or the images
differ; differences between printings (not compared systematically); Volume 1's front-text
colour (too little saturation to sample). Wikimedia Commons was not checked.
