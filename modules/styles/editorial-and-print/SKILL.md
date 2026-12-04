---
name: editorial-and-print
description: >
  Execute warm-paper editorial, print-craft, hospitality, local-place, essay,
  and publication websites: serif/grotesk contrast, asymmetric grids, hairline
  rules, budgeted print textures, real photography pacing, and anti-cliché
  controls. Load for editorial, publishing, hospitality, or craft brands.
---

# Editorial & Print

## When to Invoke
- Publications, essays, books, architecture/design studios, hospitality, cafes/bakeries/shops (`place` archetype), heritage goods, portfolios, and story-led brand sites.

## When Not to Invoke
- Dense operational dashboards, multi-pane admin tools, or nocturnal developer consoles.

## Visual Grammar

### Colour & Paper
- Build on warm or cool **paper grounds** (`OKLCH L 92–97%`, subtle chroma `0.006–0.018`), never sterile `#ffffff` or pure `#000000` ink.
- Hold **1 primary accent** (deep vermilion, ultramarine, forest green, burgundy, ochre, or crimson) used sparingly on 1–2 focal elements per viewport (`restrained` `< 5%` or `committed` `30–60%` colour field).
- **Anti-reflex check**: Never default blindly to the saturated AI editorial cliché (**cream paper `L >= 90, H 55–105` + high-contrast italic serif + terracotta/clay accent `H 15–55`**). Shift paper temperature, ink hue, or display class deliberately unless the client's real brand dictates it.

### Typography
- Pair one distinctive display face with a readable body face and keep monospace strictly for colophons, catalog codes, or technical metadata:
  - *Print / Broadside*: `Bricolage Grotesque` + `Source Serif 4`, or `Six Caps` / `Oswald` + `Archivo Narrow`
  - *Classical / Atelier*: `Instrument Serif` + `Instrument Sans`, `Libre Caslon Display` + `Hanken Grotesk`, `Bodoni Moda` + `Geist`, `Vollkorn` + `Hanken Grotesk`
  - *Riso / Independent Press*: `Cabinet Grotesk` + `Literata`, `Zilla Slab` + `Spectral`
  - *Blackletter / Archival*: `Grenze Gotisch` + `Hanken Grotesk` (parchment + ultramarine)
- Keep display scale dramatic (`--text-display: clamp(2.75rem, 5vw + 1rem, 5.25rem)`), headings `text-wrap: balance`, prose capped at `52–65ch`, and zero single italic words dropped inside roman headings.
- Editorial devices permitted in moderation: hairline `1px` or double rules, drop caps (`::first-letter` / `initial-letter`), numbered catalog indices (`<ol>` with CSS `counter()`), and quiet running colophons. Never add decorative pill eyebrows or middle-dot meta strings.

### Space, Surfaces & Photography
- **Sharp or near-sharp geometry**: `0px` to `4px` radius; flat-at-rest surfaces separated by negative space, paper shifts (`--paper` vs `--paper-2`), and hairline rules rather than heavy drop shadows.
- **Photography pacing**: Real, high-resolution, colour-coherent photography only (never generic stock hotlinks or empty washes). Keep photography to roughly `<= 1/3` of below-hero height (`<= 45%` on dedicated photographic/portfolio grids) and never stack two photo-led sections back-to-back without typographic or tabular breathing room.
- **Local Place Archetype** (cafes, bookshops, bakeries, hotels, studios with a physical door):
  - Tighter editorial wrap (`~1200px`), square `0px` photo corners, clean full-bleed hero photograph with **zero text over the image**.
  - Screen 2 carries a plain **Visit panel** (street + district, live open/closed hours aware of venue timezone, open readable text menu or services list — never hidden inside accordions), plus a quiet mobile bottom action bar.
- **Budgeted Static Print Textures** (optional, max 1 family per page):
  - `grain`, `halftone`, `misregistration`, or `deckle` edge.
  - Hard opacity caps: `<= 0.08` page-wide, `<= 0.15` on an isolated visual plate, `<= 0.05` behind body text. **Never animate texture layers.**

### Motion Restraint
- Default to **still** (instant or `120–180ms` colour/underline state feedback only) or **one** quiet entrance/reveal per page (`0.4–0.6s`, `cubic-bezier(0.16, 1, 0.3, 1)`).
- Never add scroll-hijacking, bouncing cards, image hover zoom-rotations, glassmorphic overlays, or glowing buttons.

## Curated Material Recipes
- **Atelier / Loom**: Ecru warm paper (`L 94.5–95%`), deep indigo or cool slate ink, roman serif display (`Libre Caslon Display` / `Sentient`), `0px` corners, quiet desaturated photography.
- **Newsprint / Specimen**: Warm newsprint (`L 94%`) or archival white (`L 96.5%`), slab or Didone display (`Zilla Slab` / `Bodoni Moda`), double hairline rules, monochrome or ink-duotone photos.
- **Riso**: Light cream paper (`L 97%`), zero pure black — deep blue ink + riso pink accent with subtle static grain (`<= 0.06`), `Cabinet Grotesk` + `Literata`, `2px` radius.
- **Biennale / Signal**: High-contrast editorial poster (`#E9E5DB` paper + `#1B2566` indigo ink + `#F1EE2E` sun / `#E26B4A` ember, or navy `#1C2644` + cream `#F0ECE3` + antique gold `#C8A870` hairlines, `0px` radius, zero shadows).
