---
name: modern-minimal-saas
description: >
  Design crisp, high-trust SaaS marketing sites, developer/API products, B2B
  dashboards, and operational app shells: neutral-first OKLCH ramps, clean
  grotesk typography, subtle layered elevation, concentric radii, B2B section
  variety, and zero glass/blur clutter. Load for software and product UI.
---

# Modern Minimal & SaaS

## When to Invoke
- SaaS landing pages, developer tools, APIs, fintech/productivity apps, B2B web software, dashboards, settings, forms, and operational app shells.

## When Not to Invoke
- Warm artisanal hospitality, expressive festival/gaming campaigns, or dark nocturnal media brands.

## Visual Grammar

### Colour & Token Discipline
- **80–95% neutral interface**, tinted subtly toward the brand hue (`OKLCH C 0.005–0.015`, or achromatic `#fff`/`#fafafa` when crisp Swiss minimalism is declared).
- **One functional accent** (`<= 5–10%` of viewport area) dedicated to primary actions, active selections, and focus rings.
- **Role-mapped ramp (Radix `1–12` or Tailwind `50–950`)**:
  - Page ground `1`/`50`, subtle tint `2`/`50`, control fill `3`/`100`, hover `4`/`200`, active `5`/`200`, hairline separator `6`/`200`, input border `7`/`300`, hovered border `8`/`400`, solid CTA fill `9`/`600` (**not `500`**, which fails `4.5:1` with white text on most hues), solid hover `10`/`700`, muted text `11`/`700`, primary ink `12`/`900`.
- **Status hues** (`danger`, `warning`, `success`, `info`) stay `>= 15°` OKLCH away from the brand accent and ship with 4 roles (`subtle`, `border`, `solid`, `text`).

### Typography
- Pair clean, crisp neo-grotesk or geometric sans faces — never generic `Inter`/`Poppins` on greenfield marketing heroes, and never editorial serifs inside dense data tables:
  - *Marketing + Product*: `Geist` + `Geist Mono`, `Instrument Sans` + `JetBrains Mono`, `Host Grotesk` + `Atkinson Hyperlegible Mono`, `General Sans` + `Geist Mono`, `Schibsted Grotesk` + `DM Mono`, `Red Hat Display` + `Red Hat Text`, `Switzer` + `Geist Mono`.
  - *Existing / Dense Utility Apps*: Preserve existing fonts, or pair `system-ui` with `font-variant-numeric: tabular-nums`.
- **Scale & hierarchy**: Marketing uses fluid display steps (`clamp(2.25rem, 4vw + 0.5rem, 3.75rem)` down to `1rem` body). Product/app UI uses a tight fixed `1.2` scale (`0.75rem` caption to `2.074rem` page title) with weight contrast (`400` body, `500` labels, `600` headings) over oversized display jumps.
- Apply `tabular-nums` to every metric, price, timestamp, latency readout, and table column; right-align numeric table columns (`text-align: end`).

### Surfaces, Elevation & Geometry
- **Concentric radius law**: `outerRadius = innerRadius + padding + borderWidth` (up to `24px` padding). Typical scale: sharp `4/6/8px` or soft `8/12/16px`.
- **Flat-at-rest + subtle layered elevation**:
  - Dividers, inputs (`>= 3:1` non-text contrast), and selected states use crisp `1px` borders.
  - Elevated interactive cards/popovers use the 3-layer transparent `box-shadow` (`0 0 0 1px oklch(0 0 0 / 0.06), 0 1px 2px -1px oklch(0 0 0 / 0.06), 0 2px 4px 0 oklch(0 0 0 / 0.04)`) paired with `border: 1px solid transparent` (forced-colors safe).
  - Never combine a hairline border with a wide soft diffused shadow (`>= 24px` blur), never nest cards inside cards, and never add decorative side-stripe accent bars.
- **Dense App-Shell Coherence**: When building admin consoles, operations workbenches, dispatch tables, or `density >= 7` interfaces, use **Sidebar + Filterable Data Table + Detail Panel** and **ban all blur/glassmorphism/backdrop-filter effects**.

### Layout & Anti-Template Section Variety
- **Break the B2B SaaS cliché**: Never ship `centred hero -> 3 equal icon cards -> fake logo wall -> quote strip -> purple CTA -> footer`.
- Draw from the **B2B Section Deck** and deliberately vary composition and order on every build:
  - *Core sections*: Live product stage (2-pane app frame or real product capture at `>= 60–80%` width), Spec sheet / structured parameter table, Worked example / interactive diff or code walkthrough, Changelog, Comparison anatomy, Pricing table (flat, scannable, max 1 highlighted tier), Open FAQ (no hidden accordions when concise), Honest CTA strip, Clean footer.
  - *Material-gated only*: Logo row and Testimonials ONLY when supplied verbatim by the client.
- **One primary action per view** (`<= 3` secondary actions; overflow extras into a menu).

### Motion & States
- **Fast, quiet, interruptible**: Hover/focus/active `120–150ms ease-out`, press scale `0.96` (`not-disabled:active`), dropdowns `200–250ms` (exits `150ms`), context/command menus open **instantly** and animate close only, drawers/modals `350–400ms`, zero-bounce springs (`bounce: 0`).
- **Complete state coverage**: Every interactive view ships default, hover (`@media (hover: hover)`), instant `:focus-visible`, active, disabled (`opacity: 0.55` + `cursor: not-allowed` + native `disabled`/`aria-disabled`), skeleton loading (`aria-busy`), inline error recovery, and action-oriented empty states.
