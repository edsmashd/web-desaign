---
name: website-design
description: >
  Design, build, audit, and refine production websites, landing pages, web apps,
  and design systems that look intentionally crafted rather than AI-generated.
  Use when designing a website, building a landing page or dashboard, restyling
  or auditing UI, fixing AI-looking layouts, extracting a design system, cloning
  a site from a URL, creating scroll-scrubbed 3D landings, HTML slide decks, or
  editorial architecture diagrams.
---

# Website Design

Build websites that read as authored for one specific subject, never assembled from a default template. Hold a hard engineering and accessibility floor, commit to one clear art direction, and verify rendered output in a real browser before shipping.

## Scope Calibration

Match process weight to the work. Never impose greenfield ceremony on a targeted component fix.

| Scope | Examples | Required Path |
|---|---|---|
| **Full Site / Greenfield Page** | New marketing site, landing page, product redesign | Pre-flight -> Brief & Job -> Art Direction & Tokens -> Hero-First Build & Verify -> Full Build -> Multi-Viewport Browser Audit |
| **Targeted Edit / Component** | Fix spacing, add a form, polish a view, build one component | Read existing tokens/stack -> Preserve project identity -> Apply craft floor -> Verify rendered states |
| **Specialist Workflow** | Clone a URL, scroll-world landing, HTML slides, editorial diagrams, full audit | Route directly to the owning module in `modules/workflows/` |

## Default Workflow

Execute in order on greenfield and major redesign work.

1. **Pre-flight the ground truth.** Inspect the repository first: lock onto any existing `DESIGN.md`, `MASTER.md`, CSS tokens, Tailwind config, component library, icon set, and framework. If designing for a real company or product, extract its live palette, fonts, and marks from the real site or files; never guess brand hex values from memory. Never fire uninvited on an existing design system unless asked to redesign or audit it.
2. **Define the job and register.** State the primary visitor job (`subscribe`, `book`, `visit`, `attend`, `buy`, `try`, `sign up`, `hire`, `join`, or `listen`) and surface register:
   - **Brand / Marketing**: design carries identity; earn attention through composition, type contrast, and real imagery.
   - **Product / App UI**: design serves the task; prioritize scannability, predictable landmarks, dense state clarity, and speed.
   - **Dense Operational Tool**: sidebar + filterable table + detail panel; ban decorative blur, glassmorphism, and ornamental motion.
3. **Write copy from real facts before layout.** Assemble verified facts first. Commit to a concrete voice register rather than default AI marketing prose. Never invent metrics, testimonials, customer counts, logo walls, or fake form confirmations.
4. **Lock art direction and tokens.** Choose one visual language (load the matching `modules/styles/` module), one colour posture (`restrained`, `committed`, `full-palette`, or `drenched`), one typography pairing, and one signature detail visible on the first screen. Write all colours, typography, spacing, and radii into semantic CSS custom properties (`:root` or Tailwind v4 `@theme`) before styling components. On ambiguous greenfield briefs, show 3 live real-content directions (one restrained, one bold, one wildcard) with zero internal labels on the canvas.
5. **Structure sections to break template convergence.** Vary section compositions (`Split`, `Showcase`, `Bento`, `Rows`, `Table`, `Figures`, `Steps`, `Statement`, `Index`, `Schedule`, `Offer`) and section gaps intentionally. Place the primary action where the visitor job demands it. Never repeat the stock `hero -> 3 icon cards -> testimonial strip -> CTA -> footer` skeleton.
6. **Build hero-first, then complete the page.** Build navigation and hero first. Verify above-the-fold framing at `1280×800` and `390×844` (headline, one-line lede, primary action, and visual focal point visible without scrolling) before writing below-fold sections. Use real photography (licensed Wikimedia Commons / client assets with footer credits), real product captures, or bespoke SVG — never placeholder washes or generic stock hotlinks.
7. **Audit in a real browser and fix before handoff.** Code compilation is not visual proof. Open the rendered build in Chromium across desktop and mobile widths (`320px` or `375px`, `390px`, `768px`, `1024px`, `1440px`, `1920px`). Inspect screenshots, exercise keyboard Tab navigation, test interactive/empty/error/loading states, check console errors, and run the checklist in `references/quality-bar.md`. Fix every Floor failure before presenting work.

## Non-Negotiable Floor Rules

These rules apply on every website build and cannot be casually traded away.

### Tokens, Colour & Contrast
- Route every colour and font through `:root` / `@theme` semantic tokens. Never scatter raw hex codes or inline font families in component markup.
- Build palettes in perceptual `oklch()` space. Keep 80–95% of UI neutral; tint neutrals subtly toward the brand hue (`C 0.005–0.02`) unless pure achromatic minimalism is declared. Avoid raw `#000000` and `#ffffff` on editorial surfaces.
- Keep every status hue (`danger`, `warning`, `success`, `info`) at least `15°` OKLCH away from the brand accent, and never use semantic colour against its meaning.
- Verify rendered contrast mathematically against the actual painted background (compositing any alpha or blur): **>= 4.5:1** WCAG AA (`>= APCA Lc 60–75`) for body text, **>= 3:1** (`>= Lc 45`) for large text, icons, inputs, and focus rings. Never carry state or meaning by colour alone.
- Ban unmotivated AI purple-to-blue, purple-to-pink, and cyan-on-dark gradients, neon glow shadows, and gradient text (`background-clip: text` over multi-hue gradients).

### Typography
- On **greenfield brand/marketing sites**, ban convergence display faces (`Inter`, `Roboto`, `Open Sans`, `Lato`, `Poppins`, `Montserrat`) and system-default display looks. Pair at most 2–3 families (display + body + optional technical mono).
- On **existing codebases**, preserve the existing typeface unless asked to replace it. On dense product UI, prefer clean neutral sans (`Geist`, `Instrument Sans`, `IBM Plex Sans`, or `system-ui`) over decorative serifs.
- Use `rem` for font sizes and unitless `line-height` (`1.05–1.2` display, `1.2–1.3` headings, `1.5–1.65` body; `>= 1.4` for any block wrapping 3+ lines). Never drop below `16px` for body text or mobile inputs (prevents iOS auto-zoom), and never use weights `< 400` below `18px`.
- Cap prose measure at `45–75ch` (target `60–65ch`). Apply `text-wrap: balance` on headings, `text-wrap: pretty` on body copy, and `font-variant-numeric: tabular-nums` on counters, prices, and numeric columns.
- Never italicize a single word inside an otherwise roman heading. Never use monospace as a decorative costume on non-technical labels.
- For CJK copy: floor font size at `12px`, use body line-height `1.75–1.85` and `letter-spacing: 0`, avoid uppercase/faux-italic transforms, and place Latin fonts first in fallback stacks.

### Layout, Surfaces & Responsiveness
- Use fluid responsive document flow surviving `320px` width and `200%` zoom with zero horizontal overflow (WCAG 1.4.4, 1.4.10). Set `overflow-x: clip` (never `overflow-x: hidden` on root), never `width: 100vw`, and use `100dvh`/`100svh` instead of `100vh`.
- Put `minmax(0, 1fr)` on image- or text-bearing grid tracks and `min-width: 0` on flex children. Cap desktop containers (`1280–1440px` centered) so `1920px` displays expand gutters rather than stretching lines or adding columns.
- Group by negative space first (between-group gap `>= 2×` within-group gap), surface tint second, hairline dividers last. Never nest a card inside a card. Never ship a generic 3-equal-column row of icon-above-heading cards or decorative side-stripe borders (`border-left > 1px`).
- Compute nested radii concentrically: `outerRadius = innerRadius + padding + borderWidth` (up to `24px` padding, beyond which treat layers as independent surfaces).
- Prefer flat-at-rest surfaces with hairline borders or subtle 3-layer transparent `box-shadow` paired with `border: 1px solid transparent` (forced-colors safe). Never combine a hairline border with a wide soft diffused shadow. Outline non-transparent photographs with `1px solid oklch(0 0 0 / 0.1)` (light) or `oklch(1 0 0 / 0.1)` (dark) at `outline-offset: -1px`.
- Use CSS logical properties (`margin-inline`, `padding-block`, `text-align: start`) for RTL readiness. Keep visual order identical to DOM order.
- Never write `-clamp(...)`, `-min(...)`, or `-max(...)` in CSS (browsers silently ignore them); write `calc(-1 * clamp(...))`.

### Interaction, Accessibility & Motion
- Use native `<button>` for actions and `<a href>` for navigation. Every interactive control needs an accessible name, a `:focus-visible` indicator (`>= 3:1` contrast, `2px` solid, `2px` offset, instant appearance with zero fade-in), and `scroll-padding-block-start` for sticky headers so focus is never obscured.
- Meet hit-area floors: `>= 24×24px` WCAG 2.2 AA minimum on desktop pointers, `>= 44×44px` with `>= 8px` spacing on mobile touch targets. Gate hover-only rules behind `@media (hover: hover)`.
- Validate forms on blur/submit, never pre-disable submit buttons (use `aria-disabled="true"` during in-flight requests to keep focus), preserve entered values on error, and never block paste. Honest un-wired forms must state clearly that nothing was sent.
- Keep motion restrained and interruptible. Never write `transition: all` or animate layout properties (`width`, `height`, `top`, `left`, `margin`, `padding`); animate `transform`, `opacity`, `filter`, and `clip-path` only.
- Default timing: `<= 150ms` for frequent controls (skip open animation on high-frequency context/command menus), `150–250ms` for dropdowns/popovers, `350–450ms` for modals/drawers; exits `60–75%` of enter duration. Use `ease-out` (`cubic-bezier(0.16, 1, 0.3, 1)` or `cubic-bezier(0.2, 0, 0, 1)`) and zero-bounce springs (`bounce: 0`) by default.
- Gate motion on `prefers-reduced-motion` (opt-in `no-preference` or targeted `reduce` overrides preserving opacity fades and static completion). Content must render visible with JS disabled. Every animated state change must leave a static cue behind.

### Icons, Imagery & Copy
- Use one consistent vector SVG icon library per surface (never emojis as icons, never hand-drawn look-alikes for real brand marks). Match icon stroke width to adjacent text weight (`1.5px` at 400, `2px` at 500–600, `2.5px` at 700) using `non-scaling-stroke`.
- Never fabricate statistics, testimonials, user names (`John Doe`, `Sarah Chen`, `Acme`, `Nexus`), or hand-drawn browser window chrome (traffic-light dots).
- Cut AI copy clichés (`delve`, `elevate`, `seamless`, `effortless`, `unlock`, `unleash`, `robust`, `next-gen`, `cutting-edge`, `revolutionize`), decorative section eyebrows, middle-dot meta chains (`A · B · C`), arrows glued to labels, and em-dash crutches.

## Routing to Specialist Modules

Load only the modules needed for the active task. Full triggers and boundaries live in `references/routing.md`.

### Tools & Stacks (`modules/tools/`)
- **`tailwind-css`** — Styling with Tailwind CSS v4 (`@theme`, `@layer base`, v3->v4 migration, utility hygiene).
- **`shadcn-ui`** — Building with shadcn/ui (Radix / Base UI / React Aria primitives, `cn()`, 7 visual styles, token mapping).
- **`react-and-nextjs`** — React 19, Next.js 16 App Router, React+Vite dashboards, TanStack Query/Table, `motion/react`.
- **`google-stitch`** — Generating, extracting, looping, or syncing screens through Google Stitch MCP (`DESIGN.md`, `SITE.md`).
- **`web-frameworks`** — Applying this craft in Vue 3 / Nuxt 4, Svelte 5, Astro 7, Angular 19–22, Laravel 13, or Three.js.
- **`svg-and-data-viz`** — Inline SVG figures, 25-chart selection matrix, accessible data visualization, and web maps.

### Visual Languages (`modules/styles/`)
- **`editorial-and-print`** — Warm paper, serif/grotesk contrast, hairlines, riso/halftone/newsprint/atelier print craft.
- **`modern-minimal-saas`** — Neutral-first software/B2B/product UI, OKLCH token ramps, dense app shells, subtle elevation.
- **`atmospheric-and-dark`** — True OKLCH dark-mode re-derivation, nocturnal surfaces, scoped blooms, WebGL shader budgets.
- **`playful-and-expressive`** — Saturated/drenched palettes, tactile depth, inline image typography, governed spring character.
- **`swiss-and-brutalist`** — Zero-radius structural grids, stark ink/paper contrast, mono consoles, blueprint drafting.

### Specialist Workflows (`modules/workflows/`)
- **`design-system-and-brand`** — Live brand extraction, OKLCH token ramps, `DESIGN.md` / DTCG tokens, 3-preview direction exploration.
- **`interface-audit-and-redesign`** — 7-domain interface review, git change review, 3-depth redesigns, `break` stress-testing, state-machine & Figma fidelity checks.
- **`clone-website`** — 1:1 URL reverse-engineering (including Framer/Lenis/animated sites) into working local code.
- **`scroll-world`** — Pre-rendered AI-video scroll-scrubbed 3D/architectural landing pages with frame-locked seams.
- **`html-slides`** — Zero-dependency fixed-`1920×1080` HTML slide decks and PPTX conversions.
- **`diagrams-and-explainers`** — Editorial HTML+SVG diagrams (54 types, zero shadows) and code-backed architecture explainers / PR walkthroughs.
- **`copy-and-microcopy`** — 12 non-AI copy registers, AI-tell budgets, UX error/empty/destructive copy, and `Intl.*` i18n.

## Compact Quality Bar

Never ship until all five gates pass. Full criteria, fail thresholds, and recovery actions live in `references/quality-bar.md`.

1. **Zero Escalation Triggers**: Accessible names, visible instant `:focus-visible`, keyboard parity, `prefers-reduced-motion` compliance, verified contrast (`>= 4.5:1` / `>= 3:1`), no colour-only meaning, no clipped/unreachable controls at `320px` or `200%` zoom, clear error recovery and destructive protection.
2. **Hero & Above-the-Fold Proof**: At `1280×800` and `390×844`, the headline, lede, primary action, and primary visual land cleanly without scrolling, crowding, or dead bands.
3. **Anti-Slop Integrity**: Zero banned AI gradients/glows, zero card-in-card nesting, zero 3-column icon-card clichés, zero emojis as icons, zero fabricated metrics or fake form confirmations, zero banned buzzwords.
4. **Multi-Viewport Browser Verification**: Inspected real screenshots and console output across mobile (`320–390px`), tablet (`768–1024px`), and desktop (`1440–1920px`) with zero horizontal overflow, zero broken images/requests, and verified interactive states.
5. **Fresh Critique**: Name the single weakest axis (`Hierarchy`, `Specificity`, `Execution`, `Restraint`, `Accessibility`, or `Responsiveness`) and repair it before sign-off.

## Reference Ledgers

- Routing details and module contracts: `references/routing.md`
- Complete quality bar, fail criteria, and recovery loops: `references/quality-bar.md`
- Design rule disagreements and explicit resolutions: `references/conflict-log.md`
- Source ledger for every rule, default, and exception: `references/provenance.md`
- Upstream authors and licences: `LICENSE-NOTICE.md`
