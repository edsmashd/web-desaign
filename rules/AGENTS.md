# Website Design Meta — Core Routing & Floor Invariants

When designing, building, auditing, restyling, or cloning any website or web interface, load `SKILL.md` first and pull only the matching specialist modules from `modules/` per `references/routing.md`.

## Non-Negotiable Floor Invariants
- **Ground truth first**: Respect existing repo tokens, frameworks, and fonts unless asked to restyle. Extract real brand palettes/fonts live (`memory hex = fail`). Never fabricate metrics, testimonials, logo walls, or fake form success states.
- **Tokens & contrast**: Route all colours and fonts through `:root` / `@theme` tokens (OKLCH ramps, `>= 15°` status separation). Verify composited WCAG AA (`>= 4.5:1` body, `>= 3:1` large/UI/focus rings) and APCA contrast. Ban unmotivated AI purple/blue/pink gradients, neon glows, card-in-card nesting, emoji icons, and 3-equal icon-card clichés.
- **Responsive & accessible**: Fluid `320px` reflow & `200%` zoom (`overflow-x: clip`, `minmax(0,1fr)`, `min-width: 0`, `100dvh`), native `<button>`/`<a href>`/`<dialog>`, instant `:focus-visible` (`>= 3:1`), `24×24px` web / `44×44px` mobile hit targets, `>= 16px` mobile inputs.
- **Motion & browser proof**: Compositor-only (`transform`, `opacity`, `filter`, `clip-path`), zero `transition: all`, `bounce: 0` springs by default, `prefers-reduced-motion` safe. Code compilation is not proof — verify rendered screenshots, keyboard Tab order, and console output in a real browser across mobile, tablet, and desktop before sign-off (`references/quality-bar.md`).

## Module Palette (Load On Demand)
- **Tools (`modules/tools/`)**: `tailwind-css`, `shadcn-ui`, `react-and-nextjs`, `google-stitch`, `web-frameworks`, `svg-and-data-viz`
- **Styles (`modules/styles/`)**: `editorial-and-print`, `modern-minimal-saas`, `atmospheric-and-dark`, `playful-and-expressive`, `swiss-and-brutalist`
- **Workflows (`modules/workflows/`)**: `design-system-and-brand`, `interface-audit-and-redesign`, `clone-website`, `scroll-world`, `html-slides`, `diagrams-and-explainers`, `copy-and-microcopy`
