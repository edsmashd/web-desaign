---
name: web-desaign
description: Design, build, audit, and refine production websites, dashboards, and design systems that avoid AI-slop defaults. Covers tokens, accessibility, motion, URL cloning, scroll landings, HTML slides, and editorial diagrams.
license: SEE LICENSE IN LICENSE
metadata:
  author: edsmashd
  version: "1.2.0"
---

# Web Desaign

Build websites that read as authored for one specific subject, never assembled from a default template. Hold a hard engineering and accessibility floor, enforce mechanical rules with `scripts/audit_site.py`, commit to one clear art direction, and verify rendered output in a real browser before shipping.

## Reference Map

Read each reference only at the step that requires it.

| File | Read when |
|---|---|
| [references/routing.md](references/routing.md) | Choosing tool, style, or workflow modules and checking stacking order |
| [references/quality-bar.md](references/quality-bar.md) | Running the pre-handoff audit, 6-axis critique, or failure recovery |
| [references/conflict-log.md](references/conflict-log.md) | Resolving competing design defaults or medium-specific exceptions |
| [references/provenance.md](references/provenance.md) | Checking rule origins, citations, or omitted material |

## Scope Calibration

Match process weight to blast radius. Never impose greenfield ceremony on a targeted fix.

| Scope | Examples | Required Path | Proof Bar |
|---|---|---|---|
| **Scope A: Full Site / Redesign** | New marketing site, landing page, major product redesign | Pre-flight -> Job & Copy -> Tokens & Style -> Hero-First Verify -> Full Build -> Browser Audit | `audit_site.py --strict` exit 0 + multi-viewport screenshots |
| **Scope B: Surgical Edit** | Component fix, spacing/type polish, single form or view | Read existing tokens/stack -> Preserve identity -> Apply craft floor -> Verify states | `audit_site.py --strict` exit 0 + rendered state check |
| **Scope C: Specialist Workflow** | URL clone, scroll landing, HTML slides, diagrams, PR audit | Route directly to the owning module under `modules/workflows/` | Module's own verification gate |

## Default Workflow (Scope A)

1. **Pre-flight ground truth.** Inspect the repo first: lock onto any existing `DESIGN.md`, `MASTER.md`, CSS tokens, Tailwind config, component library, icon set, brand profile (`profiles/`), and framework. For a real company or product, extract its live palette, fonts, and marks; never guess brand hex values from memory. Never restyle an existing design system uninvited.
2. **Define visitor job and register.** Name the primary job (`subscribe`, `book`, `visit`, `attend`, `buy`, `try`, `sign up`, `hire`, `join`, `listen`) and register: **Brand/Marketing** (composition and imagery carry identity), **Product/App UI** (scannability, states, speed), or **Dense Operational Tool** (sidebar + filterable table + detail panel; zero decorative blur or glass).
3. **Write copy from real facts before layout.** Assemble verified facts first and pick a concrete voice register. Never invent metrics, testimonials, customer counts, logo walls, or fake form confirmations.
4. **Lock art direction and tokens.** Load one visual language from `modules/styles/`, choose one colour posture (`restrained`, `committed`, `full-palette`, `drenched`), one typography pairing, and one first-screen signature. Write all colours, fonts, spacing, and radii into `:root` or Tailwind v4 `@theme` before styling components. On ambiguous greenfield briefs, show 3 live real-content directions (restrained, bold, wildcard) with zero internal labels on the canvas.
5. **Break template convergence.** Vary section compositions (`Split`, `Showcase`, `Bento`, `Rows`, `Table`, `Figures`, `Steps`, `Statement`, `Index`, `Schedule`, `Offer`) and section gaps intentionally. Never repeat the stock `hero -> 3 icon cards -> testimonials -> CTA -> footer` skeleton.
6. **Build hero-first, then complete the page.** Build navigation and hero first. Verify above-the-fold framing at `1280×800` and `390×844` (headline, one-line lede, primary action, and focal visual visible without scrolling) before writing below-fold sections. Use licensed photography (with footer credits), real product captures, or bespoke SVG, never placeholder washes or generic stock hotlinks.
7. **Prove in code and a real browser.** Run both deterministic auditors first:
   ```bash
   python scripts/audit_site.py <target_dir_or_file> --strict
   node scripts/browser_audit.mjs --dir <dist_or_dir> --screenshots .audit-shots --strict
   ```
   Then inspect the captured Chromium screenshots (`390×844`, `768×1024`, `1280×800`, `1440×900`, `1920×1080`), exercise keyboard Tab order and interactive/empty/error/loading states, and verify zero console errors. Claim pass only after holding exit code `0` on both scripts and visual review against [references/quality-bar.md](references/quality-bar.md).

## Non-Negotiable Floor Rules

### Tokens, Colour & Contrast
- Route every colour and font through `:root` / `@theme` semantic tokens; zero raw hex or inline font families in components.
- Build palettes in `oklch()`: 80–95% neutral UI, neutrals subtly tinted (`C 0.005–0.02`) unless pure achromatic minimalism is declared; avoid raw `#000000` and `#ffffff` on editorial grounds.
- Keep status hues (`danger`, `warning`, `success`, `info`) `>= 15°` OKLCH from the accent; never use semantic colour against its meaning or carry state by colour alone.
- Verify rendered contrast against the actual composited background: `>= 4.5:1` WCAG AA (`>= APCA Lc 60–75`) for body text, `>= 3:1` (`>= Lc 45`) for large text, icons, inputs, and focus rings.
- Ban unmotivated AI purple-to-blue, purple-to-pink, and cyan-on-dark gradients, neon glow shadows, and multi-hue gradient text.

### Typography
- On greenfield brand/marketing sites, ban convergence display faces (`Inter`, `Roboto`, `Open Sans`, `Lato`, `Poppins`, `Montserrat`) and system display looks; cap at `<= 3` font families.
- On existing codebases, preserve established fonts unless asked to replace them. On dense product UI, prefer clean neutral sans (`Geist`, `Instrument Sans`, `IBM Plex Sans`, or `system-ui`) over decorative serifs.
- Use `rem` font sizes and unitless `line-height` (`1.05–1.2` display, `1.2–1.3` headings, `1.5–1.65` body, `>= 1.4` for 3+ lines). Floor body and mobile inputs at `16px` (prevents iOS auto-zoom) and weights at `>= 400` below `18px`.
- Cap prose measure at `45–75ch` (`60–65ch` target); apply `text-wrap: balance` on headings, `text-wrap: pretty` on body copy, and `font-variant-numeric: tabular-nums` on changing figures and tables.
- Never italicize a single word inside a roman heading; never use monospace as decorative costume on non-technical labels.
- For CJK copy: `>= 12px` floor, `1.75–1.85` body line-height, `letter-spacing: 0`, no uppercase or faux-italic transforms, Latin-first fallback stacks.

### Layout, Surfaces & Responsiveness
- Survive `320px` width and `200%` zoom with zero horizontal overflow (WCAG 1.4.4, 1.4.10). Set `overflow-x: clip` (never `hidden` on root), never `100vw`, use `100dvh`/`100svh` over `100vh`, put `minmax(0, 1fr)` on grid tracks and `min-width: 0` on flex children, and cap desktop containers at `1280–1440px` centered.
- Group by negative space first (`>= 2×` within-group gap), surface tint second, hairline dividers last. Never nest a card inside a card, never ship 3-equal icon-above-heading card grids, and never add decorative side-stripe borders (`border-left > 1px`).
- Compute nested radii concentrically (`outer = inner + padding + border` up to `24px` padding). Prefer flat-at-rest surfaces with `1px` borders or a 3-layer transparent `box-shadow` + `border: 1px solid transparent` (forced-colors safe); never combine a hairline border with a wide soft shadow. Outline non-transparent photos with `1px solid oklch(0 0 0 / 0.1)` (light) or `oklch(1 0 0 / 0.1)` (dark) at `outline-offset: -1px`.
- Use CSS logical properties (`margin-inline`, `padding-block`, `text-align: start`), match visual order to DOM order, and write `calc(-1 * clamp(...))` instead of invalid `-clamp(...)`.

### Interaction, Accessibility, Motion & Copy
- Use native `<button>` for actions and `<a href>` for navigation. Every control needs an accessible name, instant `:focus-visible` (`>= 3:1`, `2px` solid, `2px` offset), `scroll-padding-block-start` for sticky headers, and `>= 24×24px` web / `>= 44×44px` mobile hit targets (`>= 8px` gap). Gate hover styles in `@media (hover: hover)`.
- Validate forms on blur/submit, never pre-disable submit (use `aria-disabled="true"` in flight), preserve input on error, never block paste, and keep un-wired forms explicitly honest.
- Keep motion restrained and compositor-only (`transform`, `opacity`, `filter`, `clip-path`). Ban `transition: all` and layout-property animation. Default timings: `<= 150ms` frequent controls (skip open animation on high-frequency menus), `150–250ms` dropdowns, `350–450ms` modals/drawers, exits `60–75%` of enter, `bounce: 0` springs. Gate on `prefers-reduced-motion`, render content visible with JS off, and leave a static cue behind every animated state change.
- Use one vector SVG icon library per surface (zero emojis as icons; stroke matched to adjacent text weight `1.5/2/2.5px` with `non-scaling-stroke`). Cut AI buzzwords, fake metrics/names, decorative eyebrows, middle-dot meta chains, glued arrows, and em-dash crutches.

## Routing to Specialist Modules

Load only the modules needed for the active task (see [references/routing.md](references/routing.md) for boundaries and stacking).

- **Tools (`modules/tools/`)**: [tailwind-css](modules/tools/tailwind-css/SKILL.md) | [shadcn-ui](modules/tools/shadcn-ui/SKILL.md) | [react-and-nextjs](modules/tools/react-and-nextjs/SKILL.md) | [google-stitch](modules/tools/google-stitch/SKILL.md) | [web-frameworks](modules/tools/web-frameworks/SKILL.md) | [svg-and-data-viz](modules/tools/svg-and-data-viz/SKILL.md)
- **Styles (`modules/styles/`)**: [editorial-and-print](modules/styles/editorial-and-print/SKILL.md) | [modern-minimal-saas](modules/styles/modern-minimal-saas/SKILL.md) | [atmospheric-and-dark](modules/styles/atmospheric-and-dark/SKILL.md) | [playful-and-expressive](modules/styles/playful-and-expressive/SKILL.md) | [swiss-and-brutalist](modules/styles/swiss-and-brutalist/SKILL.md)
- **Workflows (`modules/workflows/`)**: [design-system-and-brand](modules/workflows/design-system-and-brand/SKILL.md) | [interface-audit-and-redesign](modules/workflows/interface-audit-and-redesign/SKILL.md) | [clone-website](modules/workflows/clone-website/SKILL.md) | [scroll-world](modules/workflows/scroll-world/SKILL.md) | [html-slides](modules/workflows/html-slides/SKILL.md) | [diagrams-and-explainers](modules/workflows/diagrams-and-explainers/SKILL.md) | [copy-and-microcopy](modules/workflows/copy-and-microcopy/SKILL.md)

## Compact Quality Bar

Never ship until all five gates pass (full fail thresholds and recovery ladder in [references/quality-bar.md](references/quality-bar.md)):

1. **Deterministic Floor Pass**: `python scripts/audit_site.py <target> --strict` exits `0`.
2. **Zero Escalation Triggers**: Accessible names, instant `>= 3:1` `:focus-visible`, keyboard parity, `prefers-reduced-motion`, verified contrast, no colour-only meaning, clean `320px` reflow & `200%` zoom, clear error/destructive protection.
3. **Hero & Anti-Slop Proof**: Above-the-fold proof at `1280×800` and `390×844`; zero banned gradients, card-in-card, emoji icons, fake metrics, or AI buzzwords.
4. **Multi-Viewport Browser Verification**: Inspected real screenshots and console output across mobile, tablet, and desktop with zero overflow or broken assets.
5. **Fresh Critique**: Name the single weakest axis (`Hierarchy`, `Specificity`, `Execution`, `Restraint`, `Accessibility`, or `Responsiveness`) and fix it before handoff.
