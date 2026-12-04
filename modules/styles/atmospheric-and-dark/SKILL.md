---
name: atmospheric-and-dark
description: >
  Design intentional dark-first and atmospheric interfaces (AI tools, cinema,
  music, nocturnal hospitality, OLED consoles) and derive true dark-mode palettes
  in OKLCH without naive inversion, neon slop, or washed-out elevation. Load for
  dark themes or atmospheric surfaces.
---

# Atmospheric & Dark Mode

## When to Invoke
- Dark-first websites (creative tools, music/film/media, developer telemetry, nocturnal hospitality/dining, photography portfolios).
- Adding a dark theme to a light-first design system without washing out contrast or turning the page into neon AI slop.

## When Not to Invoke
- Daylight-first print/editorial sites or pure light SaaS apps that do not need dark mode.

## True OKLCH Dark-Mode Re-Derivation (Never Invert Light Mode)

Inverting hex codes produces harsh `#000` black holes, vibrating saturated text, and unreadable muddy surfaces. Re-derive every role in `oklch()`:

| Role | Light Surface | Dark Re-Derivation Rule |
|---|---|---|
| Base Canvas (`--paper`) | `L 94–98%` | `L 12–18%`, subtle hue chroma `C 0.008–0.015` (never raw `#000000` unless OLED-specific) |
| Raised Surface (`--surface`) | Slightly darker or white lift | **Lighter** than base: `+3–4% L` per elevation step (`L 15–22%`, modal `L 20–26%`) |
| Primary Ink (`--ink`) | `L 15–22%` | `L 92–96%` (off-white, never harsh `#ffffff` on long prose) |
| Muted Text (`--muted`) | `L 42–50%` | `L 68–76%` (verify `>= 4.5:1` / `APCA Lc 60+` over raised surfaces) |
| Hairline Rules (`--rule`) | `oklch(0 0 0 / 0.1)` | `L 26–34%` or `oklch(1 0 0 / 0.08–0.12)` |
| Brand Accent | Full light-mode chroma | Hold hue, **lower chroma** (`-0.02` to `-0.04 C`) and **raise lightness** (`+5–10% L`) so text/borders do not vibrate; remeasure every foreground/background pair |

- **Typography compensation**: Light text on dark grounds blooms optically. Reduce body `font-weight` slightly (e.g., `400 -> 350` on variable fonts) or keep clean `400` with slightly open line-height (`1.55–1.65`) and root `-webkit-font-smoothing: antialiased`.
- **Switching hygiene**: Use ONE switching mechanism (`prefers-color-scheme`, `.dark` class, or `light-dark()` with `color-scheme: light dark`). Suppress cross-theme transition lag during toggles (`disableTransitionOnChange` or double-`rAF` transition freeze).

## Elevation, Lighting & Anti-Slop Caps

- **1-layer dark elevation ring**: Replace muddy dark drop shadows with `box-shadow: 0 0 0 1px oklch(1 0 0 / 0.08);` (hover `oklch(1 0 0 / 0.13)`) paired with `border: 1px solid transparent` and a `+3% L` surface lift.
- **Image outlines**: Frame dark-mode photographs with `outline: 1px solid oklch(1 0 0 / 0.1); outline-offset: -1px;`.
- **Scoped atmospheric light (strictly budgeted)**:
  - Permitted: at most **2 fixed, static radial blooms** covering `20–30%` of the canvas at low opacity (`<= 0.15`), anchored behind the hero or key stage.
  - Permitted (optional): **1 glassmorphic licence** reserved exclusively for a floating top navigation bar (`backdrop-filter: blur(12px)` over high-contrast scrim).
  - **Banned**: Animated aurora/mesh blobs behind every section, purple-to-blue / purple-to-pink / cyan-on-dark gradients, coloured zero-offset neon glow shadows around cards/buttons, glassmorphic card grids, and light-mode white cards sneaking un-themed into a dark build.
- **WebGL & shader grounds**: When using custom GLSL grain, light, caustic, or point-cloud canvases, obey the **hard cap of 4 live WebGL contexts**, pause offscreen, stay within transfer budgets, and provide a crisp static fallback for `prefers-reduced-motion` and non-WebGL browsers.

## Curated Dark Material Recipes
- **Spore / Kiln (Warm Nocturnal)**: Coffee-black or charcoal ground (`L 13–15%, H 40–60`), subtle static film grain (`<= 0.06`), warm oyster/amber accent, serif display (`Young Serif` / `Boska`) + `Instrument Sans` or `Geist`.
- **Darkroom (Photographic Monochrome)**: Deep warm umber (`L 12.5%, H 55`), amber safelight accent (`H 58`), condensed display (`Sofia Sans Extra Condensed`) + `Barlow`, `0px` corners, monochrome high-contrast photography.
- **Midnight / Rim (Precision Nocturnal Tech)**: Cool deep slate (`L 9–14%, H 235–264`), restrained cyan/lime/warm telemetry accent (`<= 5–10%` footprint), `Mona Sans` or `Switzer` + `Geist Mono`, crisp `1px` rings, zero glow.
- **Terminal / Evidence Console**: Deep midnight (`#020617` or `L 12.5%`), raised `#0F172A` surfaces, monospace-forward (`Martian Mono` / `JetBrains Mono`), high-contrast semantic status roles only when earned by real data.

## Motion Character
- Favour **slow, calm opacity settles** (`300–500ms ease-out`, `0.6 -> 1` or `opacity: 0 -> 1` with minimal `<= 12px` travel) over snappy kinetic jumps. Keep UI control feedback instant or `<= 150ms`.
