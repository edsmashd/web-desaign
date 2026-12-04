---
name: swiss-and-brutalist
description: >
  Design grid-first Swiss modernist, raw brutalist, architectural blueprint,
  and mono-forward technical instrument websites: zero border radius, zero soft
  shadows, visible structural rules, high-contrast ink/paper or drenched fields,
  and snap-state discipline. Load for Swiss, brutalist, or drafting briefs.
---

# Swiss, Brutalist & Blueprint

## When to Invoke
- Architectural studios, industrial hardware, engineering documentation portals, manifestos, type specimens, developer CLI/terminal tools, exhibitions, and stark Swiss/brutalist brand sites.

## When Not to Invoke
- Warm soft consumer apps, plush lifestyle hospitality, or gentle wellness products.

## Visual Grammar

### Geometry & Elevation (Zero-Softness Contract)
- **Zero border radius (`0px`)** across containers, cards, inputs, tables, and buttons (maximum `2px` on technical blueprint controls if strictly uniform).
- **Zero soft drop shadows**: Never use blurred `box-shadow` elevation. Establish structure strictly through:
  1. **Visible `1px` or `2px` structural grid rules** (hairline divisions, column borders, outer frame inset), OR
  2. **Flat chromatic colour fields** abutting edge-to-edge with zero stroke, OR
  3. **Hard zero-blur ink offset shadows** (`4px 4px 0 var(--ink)`) in raw brutalist mode only.
- **Grid as visible architecture**: Build on an explicit 12-column or modular Swiss grid (`24–40px` outer inset, `12–24px` gutters) where rules, indices, and alignments are exposed cleanly rather than hidden inside floating cards.

### Colour Systems
Choose one disciplined polarity:
1. **Swiss Stark**: Crisp off-white/putty ground (`#F5F4EF` / `#FAFADF`), near-black ink (`#0A0A0A` / `#1A1A16`), and **one** high-voltage signal accent (`#FF3300` vermilion, `#1E2BFA` cobalt, `#E6FF3D` neon volt — always paired with dark ink on volt/yellow fills).
2. **Concrete / Formwork**: Mid-tone architectural grey (`OKLCH L 74%`) + dark concrete ink + single warm safety-orange accent + subtle static concrete grain (`<= 0.06`) + monochrome high-contrast photography.
3. **Blueprint / Cyanotype**: Drenched Prussian blue (`OKLCH L 35%, H 256`) or deep drafting navy (`#06131F`) with crisp white/cyan hairline rules, drafting ticks, and duotone technical photography.
4. **Brutalist Monochrome / Manifesto**: Pure stark contrast (light `#F7F7F4` + `#0A0A0A` + yellow/red band, or dark `#111111` + `#F0ECE5` + single fighting-red accent word on the hero headline).

### Typography
- Typography IS the primary graphic surface. Use structural contrast in scale, weight, and alignment:
  - *Swiss / International*: `Archivo`, `Radio Canada Big`, `Albert Sans`, `Libre Franklin 900`, `Jost` + `Karla`.
  - *Condensed Manifesto / Sport*: `Anton`, `Oswald`, `Saira Condensed`, `Barlow Condensed` + `Public Sans` / `Archivo` (ensure wrappable uppercase heads keep `line-height >= 1.0`, single-line lockups `>= 1.02`).
  - *Technical Instrument / Blueprint*: `Chakra Petch` + `IBM Plex Sans` + `IBM Plex Mono`, or mono-forward `Chivo Mono` / `Martian Mono` / `JetBrains Mono` (only when the entire instrument is genuinely mono-forward — never sprinkle mono as fake costume on unrelated prose).
- Enforce `font-variant-numeric: tabular-nums` on every index, split time, coordinate, spec table, and dimension.
- Keep prose aligned to a strict vertical datum (`text-align: start`), `<= 65ch` measure, and preserve WCAG contrast (`>= 4.5:1` text, `>= 3:1` borders/focus rings).

### Motion Discipline (Snap, Never Glide)
- Prefer **zero decorative motion**: instant colour/inversion state changes (`1-frame snap invert` or `steps(1)` departure-board / terminal ticks) or crisp `<= 120ms` opacity/colour switches.
- If a single architectural reveal is used on a hero, keep it structural (one crisp upward `clip-path` wipe or one drafted hairline rule draw once in view), never bouncy springs, float loops, or blurred fades.
- Keep focus rings unmistakably visible (`2px solid`, `2px` offset, instant appearance) — brutalist minimalism never excuses removing `:focus-visible`.

## Curated Recipes
- **Grid / Neo-Grid**: Off-white paper `#F5F4EF`, putty `#ECECE8`, ink `#0A0A0A`, volt `#E6FF3D` focal cells, `0px` radius, `0` shadows, visible modular grid, `Radio Canada Big` or `Archivo`.
- **Blueprint**: Drenched Prussian blue (`L 35%`) or light cyan drafting paper (`#EDF7FA`), `1px` technical rules, `Chakra Petch` + `IBM Plex Mono`, duotone images, zero glow.
- **Manifesto / Broadside**: Dark `#111111` ground, oversized `Anton` / `Barlow` condensed type, `Public Sans` body, single vermilion/orange focal accent, crisp duotone photography.
- **Wayfind / Console**: Airport signage / departure-board clarity (`Chivo Mono`, tabular grids, high-contrast status bands, `steps(1)` updates).
