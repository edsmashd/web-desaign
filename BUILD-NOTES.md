# Build Notes (Reviewer Summary)

These notes document the editorial and architectural decisions behind `website-design-meta`, written for human review.

## 1. Spine of the Main Skill (`SKILL.md`)

Rather than averaging ten skills into vague advice, the main skill fuses two complementary backbones:

1. **Art Direction, Job-Driven Anatomy & Anti-Slop Floor** (primarily `01-hallmark` + `03-taste-skill` + `02-ui-ux-pro-max`):
   - Pre-flight ground truth (lock onto existing repo tokens/stack; live brand extraction instead of memorized hexes).
   - Scope calibration so targeted component edits never trigger greenfield ceremony.
   - Visitor-job anatomy (10 jobs), material-based themes separated from layouts, hero-first verification at `1280×800` / `390×844`, honest un-wired forms, zero fabricated metrics/testimonials, and real-browser multi-viewport QA.
2. **Design-Engineering Precision & Accessibility Floor** (primarily `05-jakub-skills` + `02-ui-ux-pro-max`):
   - Perceptual OKLCH colour ramps (`>= 15°` status separation, composited WCAG 2 AA + APCA contrast), concentric border radii (`outer = inner + pad + border`), forced-colors-safe 3-layer elevation shadows, pure black/white image outlines, logical properties, `minmax(0,1fr)`/`min-width:0`, WCAG 1.4.4/1.4.10 `320px`/`200%` reflow, restrained compositor-only motion (`bounce: 0`, opt-in reduced-motion), and the 13 non-negotiable `BLOCK` escalation triggers plus 5-step remediation cost ladder.

Transferable craft from neighboring-artefact skills (`06-frontend-slides` 3-preview authenticity & CJK rules, `07-diagram-design` deletion discipline & accessible SVG contract, `08-archify` conclusion-first structure & flat-at-rest elevation, `09-ai-website-cloner` real-input observation, `10-stitch-skills` `DESIGN.md` & untrusted-DOM safety) was pulled into the core where it genuinely improves websites; everything artefact-specific was isolated into named workflow modules.

## 2. Hardest Conflicts Resolved (Full Detail in `references/conflict-log.md`)

1. **Viewport Reflow vs. Fixed Stages (`C01`)**: `03-taste-skill` (`100svh` section locks), `06-frontend-slides` (fixed `1920×1080` scaled canvas), and `04-scroll-world` (`position: fixed` full-bleed video) all collide with WCAG 1.4.10 `320px` reflow (`05-jakub-skills`, `01-hallmark`, `02-ui-ux-pro-max`). Resolution: fluid responsive flow is the website default; fixed stages and scroll-video stages live strictly inside `modules/workflows/html-slides` and `modules/workflows/scroll-world`.
2. **Typography & `Inter` / `system-ui` / `JetBrains Mono` (`C02`)**: `05-jakub-skills` preserves existing fonts and allows `system-ui`/`Inter`, `02-ui-ux-pro-max` ranks `Inter`/`Space Grotesk` near the top, `01-hallmark`/`03-taste-skill`/`06-frontend-slides`/`10-stitch-skills/taste-design` ban them, and `07-diagram-design` (bans `JetBrains Mono`) directly contradicts `08-archify` (100% `JetBrains Mono`). Resolution: split cleanly by **existing codebase** (preserve), **greenfield marketing** (ban convergence display faces), **dense product UI** (clean neutral sans + `tabular-nums`), and **diagram/console mode**.
3. **Motion Restraint vs. Mandatory Loops (`C06`)**: `05-jakub-skills` ("often animate nothing", `bounce: 0`, skip open animation on high-frequency menus) clashes with `03-taste-skill` (gate fails without hero entrance + 1–2 moments + card loops) and `10-stitch-skills/taste-design` (perpetual dashboard micro-loops). Resolution: restrained, purposeful motion wins as default; perpetual unpausable dashboard loops are rejected (WCAG 2.2.2); Playful spring overshoot is scoped strictly to `modules/styles/playful-and-expressive` (primary CTA + 1 moment).
4. **Diagram Grammar Collision (`C15`)**: `07-diagram-design` (warm light paper, 1 accent, serif+sans+scoped mono, zero shadows, `<= 9` nodes, static SVG) vs. `08-archify` (dark console, 7 semantic hues, 100% JetBrains Mono, no node ceiling, interactive viewer). Resolution: dual-mode router inside `modules/workflows/diagrams-and-explainers` (Editorial Mode default for websites/docs vs. Evidence Console Mode for large codebases/ERDs/PRs).
5. **Internal Upstream Contradictions Caught & Cleaned**:
   - `02-ui-ux-pro-max`: `icons.csv` abstains on `lucide` while `design_system.py` recommends `Heroicons/Lucide`; `design_system.py` emits `.input:focus { outline: none; box-shadow: ...20 }` failing its own WCAG rule; `ui-styling` ships Apache-2.0 `LICENSE.txt` alongside `license: MIT`.
   - `10-stitch-skills`: three incompatible `DESIGN.md` schemas; `enhance-prompt` requires hex tokens in prompts while `generate-design` forbids them when a Stitch Design System is attached; `taste-design` mandates fonts (`Satoshi`, `Cabinet Grotesk`, `Fraunces`, `Instrument Serif`) missing from Stitch's strict 64-font `DesignTheme.Font` enum.
   - `06-frontend-slides`: `deck-stage.js` strips `:focus-visible` outlines (`outline: none`), which our `html-slides` module explicitly overrides to preserve keyboard accessibility.

## 3. Sources Leaned On Less (and Why)

- **`04-scroll-world`**: Narrow specialist artefact (pre-rendered AI-video scroll microsites costing `$11–$55+` and `~88 MB` of lazy video blobs). Kept intact as `modules/workflows/scroll-world` with a vendor-neutral frame-locked video backend contract, without leaking heavy video or scroll-lock rules into general website design.
- **`08-archify` runtime & code-analysis docs**: Most of the repository's weight is its CLI delivery mutex, quarantine/recovery plumbing, and multi-language AST analyzer. We extracted its high-signal design doctrine (`DESIGN.md`, `PRODUCT.md`, clear-gap label math, 6-step layout repair, conclusion-first explainers, PR materiality & zero-risk-verdict rules) into `modules/workflows/diagrams-and-explainers` and omitted runtime plumbing.
- **`02-ui-ux-pro-max` native desktop/mobile/creative sub-skills**: Native desktop stacks (7 XAML/Qt/JavaFX CSVs), native mobile stacks (`swiftui`, `jetpack-compose`, `flutter`, `react-native`), print/social `banner-design`, and external AI image-gen wrappers (`design/scripts/{logo,cip,icon}/generate.py`) are outside website design and were omitted.
- **`10-stitch-skills` `react-native` & `remotion` skills**: Outside website design; omitted and noted in `references/provenance.md`.
- **`05-jakub-skills` `afk` & `upskill`**: Agent-loop/meta-maintenance utilities rather than interface design craft; omitted.

## 4. Bundle Gaps / Omissions (Not Invented)

Per upstream `SOURCE.txt` manifests, the following upstream components were absent from the bundle and were **not** speculated or invented here:
- `01-hallmark`: marketing site (`site/`), eval suite, and standalone theme photography outside `photos.json`.
- `02-ui-ux-pro-max`: `cli/` wrapper, translated READMEs, gallery screenshots, `stack/.mcp.json`, `stack/.claude/`, and `stack/examples/juniper-audit/`.
- `03-taste-skill`: upstream `examples/`, `tests/`, and legacy `v1`/`v2` dial skills (moved upstream to `taste-skill-classics`).
- `07-diagram-design`: repo-internal CI verification scripts (`scripts/lint-*.py`, `scripts/verify-*.py`) and hero GIFs.
- `08-archify`: compiled diagram renderers, JSON schemas, viewer source, and vendor AST bundles (`typescript.cjs`, `deps.cjs`, `archify.zip`). Users who want the live Archify CLI runtime should clone `tt-a1i/archify`.
- `09-ai-website-cloner`: pre-scaffolded Next.js starter source (`src/`, `package.json`, Docker). Users who want the pre-wired starter repo should clone `JCodesMore/ai-website-cloner-template`.

## 5. v1.1.0 Consolidation Hardening

Audited against `consolidate-skillz` strict rules and upgraded with:
- **Zero-error progressive disclosure**: Tightened all 19 `SKILL.md` frontmatter `description` fields to `<= 280` chars (eliminating 11 always-on router bloat errors), added a top Reference Map with clickable links (eliminating 3 `ORPHAN_FILE` warnings), and removed prose em dashes so the skill obeys its own anti-em-dash rule (`--no-em-dash` clean).
- **Deterministic code extraction (`scripts/audit_site.py`)**: Converted 15 mechanically verifiable floor rules (`transition: all`, layout animation, unguarded `outline: none`, `100vw`/`100vh`/`overflow-x: hidden`, `-clamp()`, hardcoded Tailwind hex utilities, AI slop gradients, decorative side stripes, emoji icons, fake names/AI buzzwords, template punctuation, a11y basics, missing `prefers-reduced-motion`, convergence display fonts, missing `:focus-visible`) into a zero-dependency Python CLI wired into `SKILL.md` Step 7, `hooks/hooks.json`, and GitHub Actions CI.
- **Known-bad failure proof (`tests/`)**: Added `tests/fixtures/known_bad_site/` (tripping all 15 checks), `tests/fixtures/known_good_site/` (0 errors, 0 warnings), and `tests/test_audit_site.py` verifying linter accuracy, `--mode existing-repo`, `--hook-stdin`, and manifest version parity (`1.1.0`).
- **Profile isolation (`profiles/_template/brand.yaml`)**: Separated brand overrides cleanly from core logic for portable reuse.

## 6. v1.2.0 Headless Chromium Multi-Viewport Auditor

- Added zero-dependency `scripts/browser_audit.mjs` (Node 22+ native CDP + built-in `127.0.0.1` HTTP server, auto-detects Chrome/Chromium/Edge across OSes) verifying rendered `390×844`, `768×1024`, `1280×800`, `1440×900`, and `1920×1080` viewports for horizontal overflow, broken images, `< 44×44px` mobile tap targets, hero above-the-fold framing, console/runtime errors, and optional PNG screenshot capture.
- Added live known-bad and known-good headless Chromium assertions to `tests/test_audit_site.py` and `.github/workflows/test.yml`.
