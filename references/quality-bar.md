# Quality Bar & Self-Critique Standard

Code that compiles is not finished UI. Every website, page, or component must clear the observable bar below in a real rendered browser before handoff.

## 1. The 13 Non-Negotiable Escalation Triggers (`BLOCK` on Sight)

Any single failure here blocks delivery unconditionally. Fix before doing aesthetic polish.

1. Interactive control has no accessible name (`<button>`, icon button, link, input).
2. Keyboard-reachable control has no visible `:focus-visible` indicator, or its ring fails `>= 3:1` contrast against adjacent surfaces, or fades in instead of appearing instantly.
3. Pointer-only interaction has no keyboard equivalent (or focus traps with no `Escape` dismissal and no focus restoration to opener).
4. Motion, parallax, or autoplaying media ignores `prefers-reduced-motion` (or auto-rotating content `> 5s` lacks a pause control).
5. Content or control is clipped, overlapped, occluded, or unreachable at `320px` width or `200%` text zoom, or causes horizontal page scroll.
6. Body or control text fails required contrast against its actual composited background (`< 4.5:1` WCAG AA / `< APCA Lc 60` for body; `< 3:1` / `< Lc 45` for large text, icons, inputs, focus rings).
7. State or meaning is communicated by colour alone (no label, icon, pattern, or border change).
8. Destructive action has no undo toast, explicit confirmation naming the lost object, or distinct visual treatment.
9. Truncated text (`ellipsis` / `line-clamp`) has no way for keyboard and pointer users to reach the full value.
10. Scrollable or disclosed content past a viewport/container edge has no visible peek or cue.
11. Form or system error names no concrete recovery path, clears user input on failed submit, or prints a fake success message without an actual backend request.
12. Semantic status colour contradicts its meaning (e.g., danger red on a neutral or primary save button, or status hue within `15°` OKLCH of accent without distinct framing).
13. Animated state change leaves no persistent static cue (colour, icon, or label) once motion completes.

## 2. Observable Quality Bar & Fail Criteria

Run every applicable check before handoff. Each item states a falsifiable **Fail Criterion**.

### A. First Screen, Hierarchy & Composition
- **Above-the-fold proof**: At `1280×800` and `390×844`, the headline, one-line lede, primary action, and visual focal point all render without scrolling. *Fail*: hero pushed below fold, text taller than 2 short blocks before CTA, or dead blank band `> 160px` under hero content at `1440×900`.
- **Single clear focal hierarchy**: One primary action per view (`<= 3` secondary actions); median section `h2` at `1440px` clearly steps down from `h1` and stays `>= 40px` on marketing pages. *Fail*: two filled primary buttons side-by-side, uniform padding everywhere, or thin sections `< 75%` container width lacking visual mass.
- **Anti-template geometry**: Sections vary in composition and gap (`>= 120px` between major marketing sections on the same ground, `>= 64px` on a ground change, never all identical). *Fail*: stock `hero -> 3 equal icon+heading+blurb cards -> testimonial strip -> CTA -> footer`, nested card-inside-card, or decorative `border-left > 1px` side stripes.
- **Ultra-wide discipline**: At `1920×1080`, container stays capped (`1280–1440px` centered) and gutters expand (`>= 120px`). *Fail*: grid gains extra columns, text stretches past `75ch`, or full-bleed `vw` visuals overflow.

### B. Typography & Readability
- **Typeface discipline**: Greenfield marketing sites avoid convergence display faces (`Inter`, `Roboto`, `Open Sans`, `Lato`, `Poppins`, `Montserrat`) and use `<= 3` families (`<= 4` font files). Existing codebases keep their established fonts. *Fail*: unrequested font swap on an existing repo, or generic display fallback on a greenfield brand page.
- **Sizing & rhythm**: Body `>= 16px` (`1rem`), mobile inputs `>= 16px` (or scaled-wrapper iOS zoom fix), captions `>= 12–13px`, weights `>= 400` below `18px`, unitless `line-height` (`1.05–1.2` display, `1.2–1.3` headings, `1.5–1.65` body, `>= 1.4` on 3+ lines). *Fail*: tiny `< 12px` running text, `< 1.3` multi-line leading, or light `200–300` body weights.
- **Measure & wrapping**: Long-form prose capped at `45–75ch` (target `60–65ch`); headings use `text-wrap: balance`; paragraphs use `text-wrap: pretty`; long URLs/IDs carry `overflow-wrap: break-word` / `anywhere`; buttons and primary nav links never wrap awkwardly at `320–1920px`. *Fail*: lines `> 85` chars, text slivers `< 16` chars over 4+ lines, or single italic word inside a roman heading.
- **Numbers & scripts**: Counters, timers, prices, and table figures use `font-variant-numeric: tabular-nums`. CJK copy keeps `>= 12px` size, `1.75–1.85` body line-height, and `letter-spacing: 0`. *Fail*: jumping timers/counters or tracked uppercase CJK text.

### C. Colour, Tokens & Surfaces
- **Token purity**: All colours and font families come from `:root` / `@theme` tokens. *Fail*: literal hex codes or arbitrary font strings scattered in components (outside token definitions).
- **Palette restraint & anti-slop**: 80–95% neutral surfaces on UI/SaaS; neutrals subtly tinted (`C 0.005–0.02`) unless pure monochrome is intentional; zero unmotivated AI purple-to-blue/pink or cyan-on-dark gradients; zero decorative neon glow shadows; zero unmotivated cream + italic serif + terracotta reflex on unthemed builds. *Fail*: rainbow accent scatter (`> 8%` accent area on restrained layouts without declared committed/drenched posture).
- **Surfaces & imagery framing**: Nested corners satisfy `outer = inner + padding + border` (for padding `<= 24px`). Non-transparent photos carry `1px solid oklch(0 0 0 / 0.1)` (light) or `oklch(1 0 0 / 0.1)` (dark) at `outline-offset: -1px`. *Fail*: hairline border paired with a wide `>= 24px` blur shadow, tinted fringe outline on photos, or hand-drawn browser/OS traffic-light chrome.

### D. Interaction, Accessibility & Forms
- **Hit targets & states**: Web controls `>= 24×24px` (mobile touch `>= 44×44px` with `>= 8px` gap). Interactive controls define `:hover` (inside `@media (hover: hover)`), `:focus-visible`, `:active` (press scale `0.96`, `150ms ease-out`, never on disabled controls), `:disabled` / `aria-disabled="true"` (never opacity alone), loading, error, and empty states. *Fail*: missing pressed/disabled states, hover styles sticking on touch, or disabled submit buttons blocking form validation feedback.
- **Sticky & scroll safety**: Sticky headers declare `html { scroll-padding-block-start: var(--header-height); }`; scrollable overlays set `overscroll-behavior: contain`; root sets `overflow-x: clip` (never `100vw` or `100vh` mobile traps). *Fail*: two sticky elements colliding at `top: 0`, or focus ring hidden behind fixed nav.
- **Semantic markup**: Native `<button>`, `<a href>`, `<dialog>`, `<label for>`, `autocomplete`, `inputmode`, `aria-invalid`, `aria-describedby`, `lang`, `<title>`, and skip link to `<main>`. *Fail*: clickable `<div onClick>`, placeholder-only inputs, or missing accessible `<svg>` `<title>`/`<desc>` on meaningful figures.

### E. Motion & Performance
- **Compositor-only & interruptible**: Animate `transform`, `opacity`, `filter`, and `clip-path` only. *Fail*: `transition: all`, animating `width`/`height`/`top`/`left`/`margin`/`padding`, or `height: auto` swaps without measured `ResizeObserver` height.
- **Restraint & physics**: High-frequency UI (`<= 150ms`, context/command menus open instantly and animate closed only); dropdowns `150–250ms`; modals/drawers `350–450ms`; exits `60–75%` of enter; `bounce: 0` springs by default (outside declared Playful CTA exception). *Fail*: scroll-reveal fade-ups on routine cards/rows, perpetual unpausable dashboard loops, or content stuck at `opacity: 0` when JS is off.
- **Media & runtime budgets**: Zero broken network requests or console errors; zero unsized `<img>` causing CLS `> 0.1`; total transfer lean (`<= 1.5 MB` target, `<= 3 MB` ceiling on standard web pages; hero image `<= 400 KB`, body images `<= 250 KB`); max **4** live WebGL contexts simultaneously. *Fail*: broken `<img>`, uncredited Wikimedia photo, paid-stock hotlink, or CLS `> 0.25`.

### F. Copy & Honesty
- **Real data only**: Every metric, quote, partner name, and case study is supplied by the user or explicitly marked as a placeholder slot. *Fail*: invented `"99.98% uptime"`, `"Trusted by 10,000+ teams"`, `John Doe` / `Sarah Chen` / `Acme` / `Nexus`, or un-wired forms printing `"Thanks, we'll be in touch!"`.
- **Anti-slop prose**: Zero banned AI buzzwords (`delve`, `elevate`, `seamless`, `effortless`, `unlock`, `unleash`, `robust`, `cutting-edge`, `next-gen`, `revolutionize`), zero em-dash crutches, zero decorative section eyebrows (`TRUSTED BY`, `01 / FEATURES`), zero middle-dot meta chains (`A · B · C`), zero glued arrows (`Learn more →`). *Fail*: dense walls of `> 80` words per `900px` marketing screen or repeated filler headlines.

## 3. Six-Axis Pre-Emit Critique

Before declaring a build ready, score the rendered result `1–5` on six axes and state the single weakest axis explicitly:

1. **Hierarchy**: Does the eye land on the headline, focal proof, and primary action in under 2 seconds?
2. **Specificity**: Could this page belong only to this subject, or could you swap the logo for any competitor?
3. **Execution**: Are spacing, concentric radii, contrast, focus rings, alignment, and responsive states exact?
4. **Restraint**: Is anything present that could be deleted without losing clarity?
5. **Accessibility**: Do keyboard Tab order, `320px` reflow, `200%` zoom, contrast, and reduced motion all hold?
6. **Responsiveness**: Do `320–390px`, `768–1024px`, `1440px`, and `1920px` each look authored rather than squeezed?

Any score `< 3` requires a structural fix before shipping.

## 4. Browser Verification Protocol

1. Serve the build over local HTTP (`127.0.0.1`, never `file://`).
2. Capture and visually inspect real Chromium screenshots at:
   - Mobile: `390×844` (plus `320px` overflow/reflow check)
   - Tablet: `768×1024` and `1024×768`
   - Desktop: `1280×800` (above-the-fold hero gate), `1440×900`, and `1920×1080`
3. Exercise real interactions: Tab through interactive controls, open/close menus and dialogs (`Escape` + focus return), submit invalid and valid form states, test `prefers-reduced-motion: reduce`, and inspect console/network errors.
4. For complex animations, inspect at `0.1×` slow motion (`document.getAnimations().forEach(a => a.playbackRate = 0.1)`) to catch clipping, wrong `transform-origin`, `1–2px` jumps, or `0`-height snaps.

## 5. Failure Recovery & Remediation Cost Ladder

When fixing defects, apply the cheapest structural fix first:

1. **Delete** — remove the decorative card, redundant badge, excess animation, or noisy copy.
2. **Use the platform** — replace custom JS/CSS hacks with native `<button>`, `<dialog>`, `inert`, `overscroll-behavior`, `:focus-visible`, `text-wrap`, or `Intl.*`.
3. **Reuse what the project has** — map onto existing tokens and components instead of adding bespoke overrides.
4. **Correct the value** — adjust OKLCH lightness (holding hue) for contrast, fix concentric radius, tighten duration/origin, or repair `minmax(0, 1fr)`.
5. **Add** — introduce new markup, wrapper elements, or helper libraries only when steps 1–4 cannot solve the failure.

### When to Reload a Module vs. Start Over

- **Reload a tool/style/workflow module** when the failure is localized:
  - Contrast/token failures -> `modules/workflows/design-system-and-brand`
  - AI-sounding copy or banned clichés -> `modules/workflows/copy-and-microcopy`
  - Dark-mode washing out or glowing -> `modules/styles/atmospheric-and-dark`
  - Tailwind/shadcn/React/Motion plumbing bugs -> matching `modules/tools/` module
  - Regression or broken edge states on existing UI -> `modules/workflows/interface-audit-and-redesign`
- **Start the section or direction over** when:
  - Hero review fails above-the-fold composition or specificity after 2 tweaks.
  - The page still fails the "swap the logo" specificity test (reads as a generic SaaS template).
  - More than 3 distinct Floor failures stem from a flawed grid or container model.
  - Stop patching after **3 targeted passes** on the same defect and rebuild the section structurally.
