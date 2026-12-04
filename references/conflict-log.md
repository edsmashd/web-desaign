# Conflict Log

When the ten upstream skills disagree, this meta-skill resolves the disagreement explicitly rather than averaging rules or silently dropping one side. Each entry names the conflicting bundle files, the chosen website-design default, the rationale, and any narrower exception routed to a specialist module.

---

## C01 — Viewport Reflow vs. Fixed-Height Screens & Scaled Stages

- **Conflict**:
  - `05-jakub-skills/skills/better-accessibility/motion-and-zoom.md`, `01-hallmark/skills/hallmark/references/responsive.md`, and `02-ui-ux-pro-max/.claude/skills/ui-ux-pro-max/references/quick-reference.md` require fluid responsive document flow surviving `320px` width and `200%` zoom (WCAG 1.4.4 / 1.4.10) with `min-h-dvh`.
  - `03-taste-skill/skills/taste-skill/references/layout-v4.md` locks every `main > section` to `height: calc(var(--h, 1) * 100svh)` (`--h: 1|2`).
  - `06-frontend-slides/SKILL.md` and `06-frontend-slides/viewport-base.css` mandate a fixed `1920×1080` canvas scaled via `transform: scale()` with zero mobile reflow.
  - `04-scroll-world/skills/scroll-world/references/scrub-engine.js` locks the viewport to a `position: fixed` full-bleed `<video>` canvas driven by an empty scroll track.
- **Resolution**: **Fluid responsive document flow (`320px` reflow + `200%` zoom, `min-h-dvh`/`100svh` hero postures only)** is the default for websites. Taste Skill's `100svh` lock on every body section breaks real-world content expansion, i18n, and accessibility zoom.
- **Exceptions Routed**:
  - Fixed `1920×1080` scaled stage -> `modules/workflows/html-slides/SKILL.md` (presentations only).
  - Full-bleed scroll-scrubbed video stage -> `modules/workflows/scroll-world/SKILL.md` (cinematic microsites with `prefers-reduced-motion` static fallback).

## C02 — Typeface Policy (`Inter`, `system-ui`, `Space Grotesk`, `JetBrains Mono`, Serifs)

- **Conflict**:
  - `05-jakub-skills/skills/better-typography/SKILL.md` & `choosing-fonts.md` forbid proposing a new typeface on an existing project unless asked, endorse `system-ui, sans-serif`, and use `Inter` as a valid OpenType example.
  - `02-ui-ux-pro-max/src/ui-ux-pro-max/data/typography.csv` ranks `Inter`, `Space Grotesk`, `Poppins`, `Roboto`, and `Plus Jakarta Sans` among its top pairings.
  - `01-hallmark/skills/hallmark/references/gates.md` (Gate 1) & `fonts.md`, `03-taste-skill/skills/taste-skill/references/layout-v4.md`, `06-frontend-slides/STYLE_PRESETS.md`, and `10-stitch-skills/plugins/stitch-utilities/skills/taste-design/SKILL.md` ban `Inter`, `Roboto`, `Open Sans`, `Lato`, `Poppins`, and system display looks as AI convergence clichés.
  - `07-diagram-design/skills/diagram-design/references/style-guide.md` explicitly bans `JetBrains Mono` and mandates Instrument Serif + Geist + scoped Geist Mono, whereas `08-archify/DESIGN.md` ("The One Voice Rule") mandates 100% `JetBrains Mono` and forbids decorative serifs.
- **Resolution**: **Split by scope and register.**
  1. **Existing codebases**: preserve existing fonts unless asked to restyle (`05-jakub-skills`, `01-hallmark` pre-flight).
  2. **Greenfield brand/marketing websites**: ban convergence display faces (`Inter`, `Roboto`, `Open Sans`, `Lato`, `Poppins`, `Montserrat`) and system-default display looks (`01-hallmark`, `03-taste-skill`, `06-frontend-slides`, `10-stitch-skills`).
  3. **Greenfield product UI / dense dashboards**: clean neutral sans (`Geist`, `Instrument Sans`, `IBM Plex Sans`, or `system-ui`) + `tabular-nums`; avoid editorial serifs in dense data tables.
  4. **Monospace**: valid for technical data, code, and developer consoles (`JetBrains Mono` permitted in dev tools); banned as decorative costume on non-technical marketing labels (`01-hallmark` Gate 64, `07-diagram-design`).
- **Exceptions Routed**: Editorial serif/sans/mono diagrams -> `modules/workflows/diagrams-and-explainers` (Editorial mode); mono-only technical Evidence Console -> `modules/workflows/diagrams-and-explainers` (Console mode) & `modules/styles/swiss-and-brutalist`.

## C03 — Shadows vs. Flat Hairlines vs. Glow Elevation

- **Conflict**:
  - `05-jakub-skills/skills/better-ui/surfaces.md` replaces depth borders with a 3-layer transparent `box-shadow` (`oklch(0 0 0 / 0.06..0.04)`) paired with `border: 1px solid transparent` in light mode and a 1-layer white ring (`oklch(1 0 0 / 0.08)`) in dark mode.
  - `07-diagram-design/skills/diagram-design/SKILL.md` (§4, §8) bans shadows completely ("Shadows are out. Borders are in.").
  - `08-archify/DESIGN.md` enforces "Flat-at-Rest" (1px borders + tonal fills) while allowing 3 named elevation shadows (Canvas Lift, Floating Panel, active SVG focus glow).
  - `01-hallmark/skills/hallmark/references/gates.md` (F24, Gate 29) bans combining a hairline border with a wide soft shadow (`>= 24px` blur) and bans coloured zero-offset dark glow shadows.
  - `02-ui-ux-pro-max/src/ui-ux-pro-max/data/styles.csv` lists glassmorphism, neumorphism, and neon glow styles as first-class active options.
- **Resolution**: **Flat-at-rest (`1px` border + tonal surface contrast)** for static editorial layouts, grids, and diagrams; **subtle 3-layer transparent `box-shadow` + `border: 1px solid transparent`** for interactive UI cards, popovers, and elevated product surfaces. Ban decorative neon/coloured glow shadows, neumorphic double-shadows, and simultaneous hairline border + wide diffused shadow (`01-hallmark` F24).
- **Exceptions Routed**: Strict zero-shadow diagrams -> `modules/workflows/diagrams-and-explainers`; hard-offset brutalist/playful shadows -> `modules/styles/swiss-and-brutalist` and `modules/styles/playful-and-expressive`.

## C04 — Violet / Purple Ban vs. Genuine Brand & Theme Hue Freedom

- **Conflict**:
  - `03-taste-skill/skills/taste-skill/references/system.md` & `scripts/start.mjs` impose an absolute ban on OKLCH hue `270°–330°` (`C > 0.05`) across all page palettes.
  - `01-hallmark/skills/hallmark/references/gates.md` (Gate 2a) & `references/themes/ultraviolet.md` ban only *purple-to-blue, purple-to-pink, and cyan-on-dark gradients*, allowing deliberate violet/indigo brand or theme palettes.
  - `02-ui-ux-pro-max/src/ui-ux-pro-max/data/ui-reasoning.csv` flags `"AI purple/pink gradients"` as an anti-pattern 14 times, while `02-ui-ux-pro-max/.claude/skills/ui-styling/references/shadcn-theming.md` and `10-stitch-skills/plugins/stitch-build/skills/shadcn-ui/resources/customization-guide.md` include purple button/brand examples.
- **Resolution**: Ban **unmotivated AI purple-to-blue/pink gradients and neon glows**, NOT the violet hue family itself when a real brand or intentional design system specifies it (`01-hallmark` Gate 2a + `brand-truth.md`). A blanket hue ban breaks legitimate brand identities (e.g., Stripe, Twitch, Linear-adjacent violet systems).

## C05 — Rigid Tech-vs-Other Effect Ban vs. Material-Grounded Styling

- **Conflict**:
  - `03-taste-skill/skills/taste-skill/references/effects-usage.md` & `backgrounds.md` hard-ban dark mode, ALL CSS gradients (even scrims), `backdrop-filter`, WebGL, grain, and textures on `place`, `product`, and `service` websites, permitting them only on `software`/`tech`/`gaming`.
  - `01-hallmark/skills/hallmark/references/genres/atmospheric.md`, `texture.md`, and themes (`spore`, `kiln`, `darkroom`, `hedgerow`, `riso`, `vellum`) use dark surfaces and budgeted static textures (`<= 0.08` page-wide) for restaurants, hospitality, craft studios, and editorial publications.
- **Resolution**: Adopt **material-grounded, budgeted rules (`01-hallmark`)** rather than a binary tech/non-tech wall. Let the subject's physical scene and brand truth govern light vs. dark and subtle print texture (`<= 0.08` opacity, static only). Keep Taste Skill's strict **4 live WebGL contexts cap** and ban on gratuitous glass/mesh/grain spam.
- **Exceptions Routed**: Dark nocturnal hospitality/creative surfaces & scoped blooms -> `modules/styles/atmospheric-and-dark`; print textures -> `modules/styles/editorial-and-print`.

## C06 — Motion Restraint vs. Mandatory Entrances, Loops & Bouncy Springs

- **Conflict**:
  - `05-jakub-skills/skills/better-motion/SKILL.md` states the first question is "animate at all? Often no", enforces `bounce: 0` on every spring, skips opening animation on high-frequency menus, and keeps durations `150–450ms`.
  - `03-taste-skill/skills/taste-skill/references/gate.md` & `motion.md` fail the build if a hero entrance (`~1.1s`) or 1–2 page moments are missing, and put continuous `3.2s` loops on software cards.
  - `10-stitch-skills/plugins/stitch-utilities/skills/taste-design/SKILL.md` mandates perpetual micro-loops (pulse, typewriter, float, shimmer) on every active dashboard component.
  - `06-frontend-slides/animation-patterns.md` uses `0.6–1.5s` reveals, 3D tilt, canvas particles, and bouncy springs for playful decks.
  - `01-hallmark/skills/hallmark/references/craft.md` (§5) & `genres/playful.md` cap pages at `<= 3` motion primitives and `<= 1` reveal, ban bounce on UI state, and grant Playful a spring carve-out on primary CTA + 1 moment.
- **Resolution**: **Restrained, purposeful motion (`05-jakub-skills` + `01-hallmark`) is the website default.** Zero animation is valid. High-frequency UI (`<= 150ms`; context/command menus open instantly, animate close only). Default springs use `bounce: 0`. Ban routine scroll-reveal fade-ups on every card/row and ban perpetual unpausable dashboard micro-loops (they fail WCAG 2.2.2 when moving `> 5s` without a pause control). Marketing sites may use at most 1 choreographed entrance or scroll moment.
- **Exceptions Routed**: Playful spring CTA + 1 moment -> `modules/styles/playful-and-expressive`; keynote deck transitions -> `modules/workflows/html-slides`; scroll-scrubbed video -> `modules/workflows/scroll-world`.

## C07 — Reduced Motion: Opt-In Progressive Enhancement vs. Blanket `0.01ms` Kill

- **Conflict**:
  - `05-jakub-skills/skills/better-motion/transitions.md` & `better-accessibility/motion-and-zoom.md` advocate `@media (prefers-reduced-motion: no-preference)` opt-in, preserving opacity cross-fades, loading spinners, and brief `0.96` press feedback while removing movement, scale, blur, and parallax.
  - `06-frontend-slides/viewport-base.css` uses a blanket `@media (prefers-reduced-motion: reduce)` rule forcing `animation-duration: 0.01ms !important` across `*`.
  - `07-diagram-design/skills/diagram-design/references/animation.md` and `01-hallmark/skills/hallmark/references/gates.md` (Gate 27, 62) require `reduce` to display the complete static end-frame immediately with JS off or on.
- **Resolution**: **Use `no-preference` opt-in or targeted `reduce` overrides** that eliminate spatial movement, blur, parallax, and auto-play while preserving subtle opacity fades, essential loading indicators, and complete static first/final frames. Avoid blind `* { animation-duration: 0.01ms !important }` overrides that break spinners or JS animation callbacks.

## C08 — Em Dashes, En Dashes, Eyebrows & Micro-Punctuation

- **Conflict**:
  - `01-hallmark/skills/hallmark/references/gates.md` (Gates 19, 54, 63, 67) hard-bans em dashes (`—`), en dashes (`–`), decorative eyebrows, tracked-caps labels (`<= 15px`), middle-dot chains (`A · B · C`), and glued arrows (`→`).
  - `05-jakub-skills/skills/better-typography/wrapping-and-punctuation.md` permits curly quotes, en dashes for ranges (`2010–2020`), and em dashes in rendered copy (while `05-jakub-skills/AGENTS.md` bans em dashes in skill authoring prose).
  - `03-taste-skill/skills/taste-skill/references/copy-tells.md` allows a budget of `1–2` eyebrows and tracks second-gen AI tells (`X, not Y`, `No X, no Y`, two-fragment headings).
- **Resolution**: Ban **em-dash crutches** in marketing and UI copy (use commas, colons, periods, or parentheses), allow **en dashes strictly for numeric ranges** (`2020–2026`, `16–24px`), ban **decorative section eyebrows, middle-dot meta chains, and glued arrows** (`01-hallmark` Gates 54/63), and enforce `03-taste-skill`'s first- and second-gen AI copy tell budgets (`modules/workflows/copy-and-microcopy`). Keep genuine semantic `<label>`, `<figcaption>`, `<th>`, `<time>`, and live `role="status"` intact.

## C09 — Icon Library Standard (Phosphor vs. Lucide vs. Heroicons vs. Tabler)

- **Conflict**:
  - `02-ui-ux-pro-max/src/ui-ux-pro-max/data/icons.csv` & `scripts/core.py` enforce **Phosphor** (`@phosphor-icons/react`) and actively return 0 results (`unsupported-library`) on `"lucide"` queries — yet `02-ui-ux-pro-max/src/ui-ux-pro-max/scripts/design_system.py` and `.claude/skills/ui-styling/references/shadcn-theming.md` still instruct `"Heroicons/Lucide"`.
  - `05-jakub-skills/skills/better-ui/icons.md`, `09-ai-website-cloner/AGENTS.md`, `10-stitch-skills/plugins/stitch-build/skills/shadcn-ui/SKILL.md`, and `03-taste-skill/skills/taste-skill/references/icons.md` default to **Lucide** (with real full-colour brand SVGs for third-party logos).
  - `07-diagram-design/THIRD_PARTY_LICENSES.md` uses **Tabler Icons** + Simple Icons.
- **Resolution**: **Enforce one vector SVG icon library per surface, never a hardwired brand monoculture** (`05-jakub-skills`, `01-hallmark` Gate 30b). Match the repository's existing icon library; default greenfield web apps to **Lucide** or **Phosphor** (Tabler for inline diagrams; official brand SVGs for third-party logos). Never use emojis as UI icons; always match rendered stroke weight to adjacent text weight (`1.5px` @ 400, `2px` @ 500–600, `2.5px` @ 700) using `non-scaling-stroke` / `absoluteStrokeWidth`.

## C10 — Design System Artifact Format (`DESIGN.md` vs. `MASTER.md` vs. `tokens.json`)

- **Conflict**:
  - `02-ui-ux-pro-max/src/ui-ux-pro-max/scripts/design_system.py` persists `design-system/<slug>/MASTER.md` + `pages/<page>.md` + optional DTCG `tokens.json` / `tokens.css`.
  - `10-stitch-skills` contains **three incompatible `DESIGN.md` formats**: semantic prose with no YAML (`plugins/stitch-utilities/skills/design-md/SKILL.md`), mandatory Material 3 YAML frontmatter (`plugins/stitch-design/skills/extract-design-md/SKILL.md`), and dial-driven anti-slop prose (`plugins/stitch-utilities/skills/taste-design/SKILL.md`).
  - `01-hallmark/skills/hallmark/references/design-md.md` & `export-formats.md` define an opt-in root `design.md` + `:root` CSS vars + DTCG `tokens.json`.
- **Resolution**: Standardize on **one root `DESIGN.md`** (human-readable semantic visual roles + exact token values, with optional YAML frontmatter when machine/Stitch ingestion is needed) backed by **CSS custom properties (`:root` / Tailwind v4 `@theme`)** and optional **W3C DTCG `tokens.json`**. Add per-page override notes only when a route genuinely diverges (`modules/workflows/design-system-and-brand`). Route Stitch's mandatory M3 YAML frontmatter and 64-font enum to `modules/tools/google-stitch`.

## C11 — Design Tokens Inside Generation Prompts (Stitch Internal Conflict)

- **Conflict**:
  - `10-stitch-skills/plugins/stitch-utilities/skills/enhance-prompt/SKILL.md` & `stitch-loop/SKILL.md` require pasting `**DESIGN SYSTEM (REQUIRED):**` with hex codes and font names into every generation prompt.
  - `10-stitch-skills/plugins/stitch-design/skills/generate-design/SKILL.md` explicitly forbids hex codes, font names, and roundness values inside `generate_screen_from_text` prompts because they collide with project-level Stitch Design Systems (permitting hex codes only in `edit_screens`).
- **Resolution**: Owned by `modules/tools/google-stitch/SKILL.md`. When a Stitch project has an attached Design System (`list_design_systems`), omit raw hex/font overrides in `generate_screen_from_text` and describe layout/content/semantics; include explicit hex/font specs only in standalone `stitch-loop` prompts without a bound system, or in targeted `edit_screens` calls.

## C12 — Styling Stack: Immutable Kit vs. Tailwind v3/v4 vs. Stack-Agnostic CSS

- **Conflict**:
  - `03-taste-skill/skills/taste-skill/references/gate.md` requires copying its vanilla CSS/JS kit verbatim and fails `kit-edited` if modified.
  - `02-ui-ux-pro-max` mixes Tailwind v4.3 (`src/ui-ux-pro-max/data/stacks/html-tailwind.csv`) with Tailwind v3 (`tailwind.config.ts`, `@tailwind base` in `.claude/skills/ui-styling/` and `design-system/`).
  - `05-jakub-skills/AGENTS.md`, `01-hallmark/skills/hallmark/references/export-formats.md`, `09-ai-website-cloner/AGENTS.md`, and `10-stitch-skills/plugins/stitch-build/skills/shadcn-ui/SKILL.md` match the repo's stack and default greenfield Tailwind projects to **Tailwind v4 CSS-first (`@import "tailwindcss"` + `@theme`)**.
- **Resolution**: **Stay stack-agnostic in the core skill.** Respect the repository's declared framework and styling system. Default greenfield static pages to clean semantic CSS custom properties, and greenfield app/component stacks to **Tailwind CSS v4** (`modules/tools/tailwind-css`). Discard Taste Skill's immutable `kit-edited` requirement outside Taste Skill's standalone kit.

## C13 — Focus Indicator Hygiene (`outline: none` Defects in Upstream Helpers)

- **Conflict**:
  - `02-ui-ux-pro-max/src/ui-ux-pro-max/scripts/design_system.py` (line 1723) generates `.input:focus { outline: none; box-shadow: 0 0 0 3px <primary>20; }` (12.5% alpha ring failing WCAG 3:1 and forced-colors), and `06-frontend-slides/bold-template-pack/deck-stage.js` (lines 177–178) sets `.btn:focus-visible { outline: none; }`.
  - `05-jakub-skills/skills/better-accessibility/focus-and-keyboard.md` and `01-hallmark/skills/hallmark/references/gates.md` (Gates 15, 26a) treat any removed focus indicator or low-contrast/fading focus ring as a hard `BLOCK` / Floor failure.
- **Resolution**: **WCAG 2.2 / `05-jakub-skills` + `01-hallmark` wins unconditionally.** Never write `outline: none` without a verified `>= 3:1` replacement (prefer native `:focus-visible` or `2px solid` at `outline-offset: 2px`, instant with zero transition, `forced-colors: active` safe). Upstream helper snippets that strip focus outlines are explicitly rejected.

## C14 — Split Layout Alternation & Centered Heroes

- **Conflict**:
  - `03-taste-skill/skills/taste-skill/references/layout-v4.md` mandates all split sections stay text-left / visual-right (never zigzagging) and all headings left-aligned.
  - `10-stitch-skills/plugins/stitch-utilities/skills/taste-design/SKILL.md` bans centered heroes when `Variance > 4` and recommends 2-column Zig-Zag layouts.
  - `01-hallmark/skills/hallmark/references/layout.md` defines 8 hero postures (including `Corridor` centered `<= 44ch` and `Settled` 6/6) and 17 varied section compositions to prevent structural monotony.
- **Resolution**: **Allow deliberate posture and composition variety (`01-hallmark`)** while banning cookie-cutter defaults (centered-everything SaaS templates, 3-equal icon-card grids). Never force every split to text-left if rhythmic alternation serves scan flow, and never center long-form multi-sentence prose.

## C15 — Diagrams & Architecture Explainers: Editorial Paper vs. Dark Evidence Console

- **Conflict**:
  - `07-diagram-design/skills/diagram-design/SKILL.md` & `references/style-guide.md` mandate warm light paper (`#f5f5f5`), **1 accent max**, 3-voice serif/sans/mono typography (banning JetBrains Mono), `<= 9` nodes, strict orthogonal rounded elbows (diagonals = fail), zero shadows, and zero JS.
  - `08-archify/DESIGN.md`, `archify/SKILL.md`, & `archify/references/authoring-contract.md` default to a dark **Evidence Console** (`#020617`), **7 fixed semantic category hues**, 100% `JetBrains Mono`, no fixed node ceiling (completeness-first for ERDs/codebases), optional straight diagonal edges, interactive zoom/pan Viewer, and 3 explicit elevation shadows.
- **Resolution**: **Route both cleanly as two explicit modes inside `modules/workflows/diagrams-and-explainers/SKILL.md`.**
  - **Editorial Diagram Mode (default for websites, essays, docs, marketing)**: `07-diagram-design` rules (warm paper or brand-matched ground, 1 accent, `<= 9` nodes, orthogonal elbows, zero shadows, static inline SVG).
  - **Interactive Evidence Console Mode (for large codebases, physical ERDs, PR walkthroughs)**: `08-archify` rules (pinned commit/line evidence, completeness over arbitrary node caps, semantic category typing or change-mark diff colours, reusable Semantic Passport detail panel).
  - **Shared invariant**: Never ship raw Mermaid auto-layout slop.

## C16 — 1:1 Website Cloning vs. Original Anti-Slop Design

- **Conflict**:
  - `09-ai-website-cloner/.agents/skills/clone-website/SKILL.md` & `AGENTS.md` forbid personal aesthetic changes during emulation and preserve the target's exact fonts, assets, and smooth scroll (`Lenis`).
  - `01-hallmark`, `03-taste-skill`, and `10-stitch-skills/taste-design` ban cloning clichés, ban Lenis smooth scroll, and enforce original art direction.
- **Resolution**: **Explicit workflow switch.** When the user requests cloning or reverse-engineering a URL, `modules/workflows/clone-website/SKILL.md` takes precedence for visual and behavioral fidelity until the user explicitly asks to restyle or redesign the cloned codebase.

## C17 — Heavy Video Microsites & Vendor Lock-In vs. Web Performance Budgets

- **Conflict**:
  - `04-scroll-world/skills/scroll-world/SKILL.md` ships ~88 MB of lazy-loaded H.264 video blobs across 6 scenes, full-bleed text over video with gradient scrims, paid AI video generation ($11–$55+), and relies on Higgsfield CLI as fallback backend alongside Monid Seedance 2.0.
  - `03-taste-skill/skills/taste-skill/references/perf.md` enforces a `3 MB` transfer cap and bans text over full-bleed visuals and scroll-driven full-page stages.
- **Resolution**: Isolate entirely into `modules/workflows/scroll-world/SKILL.md` as an opt-in interactive showcase format. Mandate upfront cost/latency disclosure, native 9:16 mobile chain or explicit opt-out, `prefers-reduced-motion` zero-video still fallback, and a **vendor-neutral frame-locked video backend contract** (`--start-image` + `--end-image`, e.g., Monid Seedance 2.0 or equivalent) without requiring any single third-party vendor.

## C18 — Demo Contact Hygiene vs. Production Client Contact Data

- **Conflict**:
  - `03-taste-skill/skills/taste-skill/SKILL.md` (House Rule 9) & `references/copy.md` strip house numbers, postcodes, coordinates, emails, handles, and phone numbers unless explicitly allowlisted, to prevent fabricated mock PII.
  - Real production client sites require real street addresses, phone numbers, and contact channels supplied in the brief.
- **Resolution**: Keep the **absolute ban on fabricated data** (invented metrics, fake testimonials, fake names, fake form success — `01-hallmark` Gate 46a/70, `10-stitch-skills/taste-design`), and apply `03-taste-skill`'s contact redaction **only to unbriefed placeholders and demo sites** — never delete real contact details supplied by the client.
