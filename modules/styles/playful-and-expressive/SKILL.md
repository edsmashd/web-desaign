---
name: playful-and-expressive
description: >
  Design bold, tactile, expressive, community, gaming, and campaign websites
  with saturated/drenched colour postures, expressive typography, inline image
  headlines, neubrutalist or soft tactile depth, and governed spring motion
  without sacrificing readability or accessibility. Load for playful or bold
  consumer briefs.
---

# Playful & Expressive

## When to Invoke
- Consumer product launches, games, creative communities, events, festivals, youth/education brands, tactile tools, and bold expressive marketing campaigns.

## When Not to Invoke
- High-trust finance, healthcare/legal compliance, dense B2B tables, or restrained editorial essays.

## Visual Grammar

### Colour Postures (`full-palette` & `drenched`)
- Break out of safe grey-plus-one-blue defaults by committing deliberately:
  - **`committed` / `drenched`**: Let a saturated colour carry the primary ground or 30–60% of the viewport (e.g., forest green `#2E4A2A` + peach/cream controls, butter yellow `#EFE56A` + ink blue `#1F3A8A`, coral `#E85D5D` + warm paper).
  - **`full-palette`**: Coordinate 3–4 named, high-conviction roles (e.g., overprint teal + orange + cream, or Bauhaus primaries on warm putty) with clear visual hierarchy so every hue has a job.
- **Contrast stays non-negotiable**: Bright pastel fills (`yellow`, `peach`, `mint`, `pink`) pair with **deep dark ink (`>= 4.5:1` / `APCA Lc 75`)**, NEVER white text on light pastel chips.

### Expressive Typography & Inline Image Headlines
- Choose display faces with physical weight and silhouette — never comic clichés (`Comic Sans`):
  - *Tactile / Rounded*: `Chillax`, `Gabarito`, `Bricolage Grotesque`, `Fredoka` + `Manrope` / `Figtree`
  - *Poster / Heavy*: `Big Shoulders Display`, `Bowlby One SC`, `Ultra`, `Anybody`, `Archivo Black`, `Syne` + `Archivo` / `Chivo` / `Golos Text`
  - *Arcade / Retro*: `Silkscreen` / `Bungee` / `Tektur` + `Chivo` / `Space Mono`
- **Inline Image Typography** (signature expressive hero move): Embed small rounded contextual photographs or product thumbnails inline at cap-height between headline words on desktop; stack images cleanly below or beside the headline on narrow mobile viewports (`< 768px`) so line wrapping never breaks.
- Keep body prose strictly readable (`>= 16px`, `1.5–1.65` line-height, clean sans body face, `<= 65ch` measure) — spend expressiveness on display headlines and framing, never on unreadable body text.

### Tactile Surfaces & Geometry
Choose **one** coherent tactile system per site (never mix all three):
1. **Soft Tactile / Cushion**: Generous radii (`12–24px` cards, concentric inner buttons, full pills for controls), soft tinted surface contrast, clean die-cut borders (`2px` white sticker edge over tinted ground).
2. **Neubrutalist / Block-Frame**: Crisp `2px` dark ink borders (`#0A0A0A` / `#1A1A1A`), hard zero-blur offset shadows (`4px 4px 0 var(--ink)`), punchy pastel/neon fills, `0–4px` sharp corners.
3. **Print Overprint / Pasteup**: Multiply-style colour layering (e.g., teal + orange = moss), static halftone dot screens (`<= 0.12` on plates only), kraft/cream board ground, `0–2px` corners.
- **Refuse slop**: Zero decorative sticker spam covering text, zero random emoji bullets, zero glossy 2010s bevels, zero multi-hue purple/pink AI gradients, and zero overlapping unreadable text over busy photos.

### Governed Spring Motion (The Playful Exception)
- Standard website rules enforce `bounce: 0` springs. **Playful & Expressive grants a narrow, controlled exception**:
  - Subtle spring overshoot (`bounce: 0.2–0.3` or snappy spring press/release) is allowed **only** on the **primary CTA** and **at most 1 signature interactive character moment** on the page.
  - Keep routine navigation, forms, menus, and dialogs crisp (`ease-out`, `bounce: 0`, `<= 250ms`) so personality never slows task completion.
  - On tactile offset-shadow buttons, translate the button into its shadow on `:active` (`translate(2px, 2px)` while shrinking shadow by `2px`) for authentic physical press feedback.
  - Honor `prefers-reduced-motion` strictly (collapse bounce/tilt/parallax to clean opacity or colour feedback).

### Gaming & Interactive Product Notes
- Lead with full-bleed real key art or gameplay/environment visuals, clear title + genre framing, real store/platform brand SVGs (Steam, PlayStation, Xbox, Nintendo, Epic — never drawn approximations), and explicit media slots for trailers/screenshots. Never clutter a game site with fake SaaS dashboard widgets.

## Curated Expressive Material Recipes
- **Overprint / Carnival**: Warm cream (`L 91.5–92%`), bold heavy display (`Anybody` / `Big Shoulders Display`), high-contrast teal+orange or yellow+vermilion pairings, `0–2px` corners, crisp offset press physics.
- **Hum / Squeeze**: Soft rounded `24px` containers (`Chillax` / `Gabarito`), warm paper or drenched forest-green ground (`L 41%`) with peach controls, subtle CTA spring.
- **Block-Frame / Creative Voltage**: Cream `#FFFDF5` or dark indigo `#1A1A2E` ground, `2px` hard ink borders, vivid focal block (`#FF5722` / `#D4FF00` / `#FE90E8`), high contrast, zero blur.
- **Sticker / Sakura Chroma**: Tinted paper ground, crisp white die-cut frames around real photography or badges, structured diagonal ribbon accents (never obscuring copy).
