---
name: clone-website
description: >
  Reverse-engineer and recreate an existing website from one or more URLs into
  working, editable local code matching real content, assets, responsive rules,
  and interactions (including Framer sites and scroll-animated pages). Load only
  when asked to clone or replicate a live site.
---

# Clone a Website From a URL

## When to Invoke
- The user supplies one or more live URLs and asks to clone, replicate, or reverse-engineer them into working local code.

## When Not to Invoke
- Original website design or "inspired by" builds (use `SKILL.md` + `modules/styles/` instead).
- Extracting only colour/font tokens into `DESIGN.md` without cloning the site (use `modules/workflows/design-system-and-brand`).

## Core Stance
Match the source **1:1 first** before applying any personal aesthetic changes or restyling. Deliver clean, editable, semantic source code — never screenshots, iframes, or pasted minified bundles. Keep accessibility hygiene (valid semantics, keyboard-reachable controls, zero console/asset errors) without altering observed visual appearance.

## Four-Phase Cloning Workflow

### Phase 1 — Map Routes & Ownership
1. Inspect the local repository's framework, conventions, and existing routes first.
2. Create a concise source-URL -> local-route map with distinct directories per origin (e.g., `src/components/sites/<site>/`, `public/sites/<site>/`, `docs/research/<site>/`).
3. Preserve source pathnames for multi-page clones from one origin; treat query/fragment differences as interactive states of the same route.
4. Preserve existing authored routes and styles; escape literal URL segments that clash with framework syntax (`_`, `@`, brackets, parentheses) and verify the exact requested URL.

### Phase 2 — Observe Rules, Not Single Renderings
A DOM dump never replaces visually inspecting the live page.
1. **Sweep viewport widths and heights**: Inspect mobile (`375–390px`), tablet (`768–1024px`), desktop (`1280–1440px`), and **wider than the design** (`1920px+`) to uncover `max-width` caps, breakpoint transitions, navigation swaps, and crop changes. A scaled desktop screenshot is not a mobile reference.
2. **Scroll top to bottom with real user inputs**: Use wheel, touch, pointer, and keyboard — scripted `window.scrollTo` bypasses smooth scrolling and scroll-attached listeners. Wait for hydration, fonts, lazy media, and reveal animations to settle before capturing screenshots labeled by viewport, scroll position, and state.
3. **Distinguish interaction drivers accurately**:

| Driver | Evidence to Record | Typical Implementation |
|---|---|---|
| **Time** | Cycle duration, pause, direction, looping video/keyframes | CSS `@keyframes`, `<video>`, animation loop |
| **Scroll reveal** | Entry boundary, start/end transforms, reverse replay | `IntersectionObserver` + CSS transitions |
| **Continuous scroll** | Progress range, pin duration, layer speeds | Scroll progress -> CSS custom properties / scroll lib |
| **Click / hover** | Alternate content, active tab/accordion/carousel state | Component state + CSS |
| **Pointer / canvas** | Cursor/pointer response, WebGL/Canvas renderer identity | Matched renderer or explicitly disclosed approximation |

4. **Measure declared rules**: Read computed `fontFamily`, `fontWeight`, `fontSize`, `lineHeight`, `letterSpacing`, `color`, `background`, `gap`, `padding`, `borderRadius`, `position`, `transform`, `transition`, `getBoundingClientRect()`, and root globals/classes (e.g., `html.lenis` or `window.lenis` options for Framer smooth scrolling).
5. **Inventory & verify real assets**:
   - Use the source's actual text, fonts, images, SVGs, and videos — substituting a similarly named font or icon library alters wrapping and proportions.
   - Check `currentSrc`, `srcset`, `object-fit`, dimensions, and **actual file bytes**: CDNs (especially Framer CDN) frequently serve **AVIF** from URLs ending in `.png`. Verify MIME/bytes and save with the true format locally.
   - Check actual font weights/styles before declaring `@font-face` (a static Medium file declared as variable makes regular text too heavy).
   - Export inline SVGs with intact XML namespaces and referenced `<defs>` (gradients, masks, symbols, filters) and verify standalone rendering.

### Special Rules for Framer & Animated Pages
- **Duplicate responsive DOMs**: Framer often renders separate desktop and mobile trees and hides one via breakpoint classes. Read **visible** layout/computed styles at each viewport rather than duplicating hidden nodes. Use `data-framer-name` as structural clues, never minified class names as architecture.
- **Animated SVGs**: Check ancestor selectors, shared symbols, fonts, and stylesheet keyframes across a full animation cycle before exporting.
- **Pinned scenes**: Record exact scroll distance and release behaviour, not just `position: sticky`.
- **CMS grids**: Visit supplied sub-routes and exercise every filter/tab so dynamic filtering is reconstructed rather than frozen in initial state.

### Phase 3 — Build Foundation First, Then Sections
1. Establish global fonts, container widths, colour tokens, local assets, routes, page-wide smooth-scroll/nav behaviour, and shared interactive components (with all hover/focus/breakpoint states) before building individual sections.
2. Rewrite links pointing to cloned routes locally; keep out-of-scope external links pointing to the original destination and disclose them.
3. Ensure every visible control performs the behaviour it promises and clean up animation/rAF loops on component unmount.

### Phase 4 — Side-by-Side Comparison & Repair
1. Open the live source and local build at the **identical viewport, scroll position, and interaction state** (including wider than the design and reverse scroll).
2. Fix the **largest visible drift first**: overall geometry -> missing sections/layers -> typography & line wrapping -> image crops -> spacing -> motion timing.
3. Exercise every interactive boundary: cross-route nav, mobile menu, tabs/accordions, carousel edges, media controls, and scroll-linked transitions. Verify zero runtime errors, zero broken assets, and zero mobile horizontal overflow.
4. Run the project's full check (`lint`, `typecheck`, `build`). Report exact run instructions, source-to-local route map, desktop/mobile comparisons, checks executed, and any remaining visual/shader/functional gaps honestly — never call an unchecked clone pixel-perfect.
