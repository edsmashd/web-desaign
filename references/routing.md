# Module Routing & Progressive Disclosure

`SKILL.md` is the only file loaded by default. Load specialist modules on demand based on the active task, stack, and visual direction. Never bulk-load unrelated modules.

## Load Order

1. **Always active**: `SKILL.md` (floor rules, scope calibration, default workflow).
2. **If specialist artefact or procedure**: load **one** workflow module from `modules/workflows/` first. Specialist workflows (`clone-website`, `scroll-world`, `html-slides`, `diagrams-and-explainers`) own their structural exceptions.
3. **If greenfield or visual restyle**: load **one** visual language module from `modules/styles/`. Skip on targeted edits or 1:1 clones where the visual system is already fixed.
4. **If implementing in a specific stack**: load the matching `modules/tools/` module(s) for the project's actual stack (typically 1–2, e.g., `react-and-nextjs` + `tailwind-css`, or `tailwind-css` + `shadcn-ui`). Never invent or impose a new stack when the repository already declares one.
5. **Before sign-off**: check `references/quality-bar.md`. Consult `references/conflict-log.md` if two requirements appear to collide.

## Complete Module Matrix

### Tools & Stacks (`modules/tools/`)

| Module | Path | Invoke When | Do Not Invoke When |
|---|---|---|---|
| `tailwind-css` | `modules/tools/tailwind-css/SKILL.md` | Project uses Tailwind CSS v4 (`@import "tailwindcss"`, `@theme`) or v3 (`tailwind.config.*`), or migrating v3->v4. | Plain CSS, CSS Modules, or CSS-in-JS projects with no Tailwind dependency. |
| `shadcn-ui` | `modules/tools/shadcn-ui/SKILL.md` | Project uses shadcn/ui (Radix UI, Base UI, or React Aria primitives), `components.json`, `cn()`, or shadcn MCP. | Non-React stacks or bespoke zero-dependency HTML pages. |
| `react-and-nextjs` | `modules/tools/react-and-nextjs/SKILL.md` | Building React 19, Next.js 16 App Router, React+Vite dashboards, TanStack Query/Table, or `motion/react` animations. | Static HTML, Vue, Svelte, Astro, Angular, or Laravel projects. |
| `google-stitch` | `modules/tools/google-stitch/SKILL.md` | Working with Google Stitch MCP (`generate_screen_from_text`, `edit_screens`, `stitch-loop`, `code-to-design`, `DESIGN.md` / `SITE.md`). | Designing or coding locally without Stitch MCP. |
| `web-frameworks` | `modules/tools/web-frameworks/SKILL.md` | Project uses Vue 3 / Nuxt 4 / Nuxt UI, Svelte 5, Astro 7, Angular 19–22, Laravel 13, or Three.js WebGL scenes. | React/Next.js or static HTML projects. |
| `svg-and-data-viz` | `modules/tools/svg-and-data-viz/SKILL.md` | Authoring inline SVG illustrations/charts, selecting chart types, building dashboards with data viz, or embedding web maps. | Text/photo pages with no charts, maps, or data graphics (for architecture/flow diagrams, use `diagrams-and-explainers`). |

### Visual Languages (`modules/styles/`)

| Module | Path | Invoke When | Do Not Invoke When |
|---|---|---|---|
| `editorial-and-print` | `modules/styles/editorial-and-print/SKILL.md` | Publishing, hospitality, local places, portfolios, essays, heritage brands, print-inspired craft (warm paper, serif/grotesk contrast, hairlines, riso/halftone/vellum). | Dense operational dashboards or dark-first developer telemetry tools. |
| `modern-minimal-saas` | `modules/styles/modern-minimal-saas/SKILL.md` | SaaS marketing sites, B2B/API products, dashboards, product UI, app shells, design-engineered utility interfaces. | Expressive campaign microsites, festival/arcade briefs, or nocturnal cinema brands. |
| `atmospheric-and-dark` | `modules/styles/atmospheric-and-dark/SKILL.md` | Dark-first products, AI-creative tools, music/video/cinema, developer consoles, or dual-mode dark theme derivation. | Light-first editorial, daylight hospitality, or print-paper brands. |
| `playful-and-expressive` | `modules/styles/playful-and-expressive/SKILL.md` | Games, youth/community products, consumer launches, bold campaigns, tactile/neubrutalist/sticker/overprint directions, inline image headlines. | High-trust finance, healthcare compliance, or dense B2B tables. |
| `swiss-and-brutalist` | `modules/styles/swiss-and-brutalist/SKILL.md` | Architectural/industrial sites, type-first manifestos, zero-radius strict grids, blueprint drafting aesthetics, or mono-forward technical instruments. | Warm lifestyle hospitality or soft rounded consumer apps. |

### Specialist Workflows (`modules/workflows/`)

| Module | Path | Invoke When | Do Not Invoke When |
|---|---|---|---|
| `design-system-and-brand` | `modules/workflows/design-system-and-brand/SKILL.md` | Extracting a real brand from URL/code, building OKLCH token ramps, writing `DESIGN.md` / `MASTER.md` / DTCG `tokens.json`, or running 3-preview / single-axis variant exploration. | Quick single-component bug fixes inside an already-tokenized project. |
| `interface-audit-and-redesign` | `modules/workflows/interface-audit-and-redesign/SKILL.md` | Auditing an existing UI (7-domain review), reviewing a git diff/PR for UI regressions, executing `full`/`restyle`/`polish` redesigns, stress-testing components (`break`), verifying all code-reachable states (`state-machine`), implementing Figma frames (`build-design`), or reverse-explaining a live interface (`explain-interface`). | Greenfield page design from scratch. |
| `clone-website` | `modules/workflows/clone-website/SKILL.md` | User gives a URL (including Framer or scroll-animated pages) and wants a faithful local code recreation before any redesign. | Original design work or "inspired by" builds where brand originality is required. |
| `scroll-world` | `modules/workflows/scroll-world/SKILL.md` | Building a pre-rendered AI-video scroll-scrubbed 3D diorama or architectural fly-through landing page. | Standard content websites, SaaS marketing sites with forms/pricing/docs, or zero-budget/fast-turnaround builds. |
| `html-slides` | `modules/workflows/html-slides/SKILL.md` | Building a zero-dependency HTML slide deck or converting a `.pptx` file into an HTML presentation. | Scrollable responsive websites (fixed `1920×1080` scaling violates website reflow rules). |
| `diagrams-and-explainers` | `modules/workflows/diagrams-and-explainers/SKILL.md` | Authoring editorial HTML+SVG diagrams (54 types), redrawing Mermaid/draw.io/Excalidraw/PlantUML, or building code-backed interactive architecture explainers and PR walkthroughs. | Quantitative charts (`svg-and-data-viz`) or general marketing pages. |
| `copy-and-microcopy` | `modules/workflows/copy-and-microcopy/SKILL.md` | Drafting website copy from scratch, de-AI-ing marketing headlines, writing UX errors/empty states/destructive dialogs, or localizing strings with `Intl.*` / ICU. | Pure visual/CSS refactors where copy is locked and untouched. |

## Stacking Examples

- **New SaaS landing page in Next.js + Tailwind v4 + shadcn/ui**: `SKILL.md` -> `modules/styles/modern-minimal-saas` -> `modules/workflows/copy-and-microcopy` -> `modules/tools/react-and-nextjs` + `modules/tools/tailwind-css` + `modules/tools/shadcn-ui`.
- **Redesigning an existing restaurant website from its current URL**: `SKILL.md` -> `modules/workflows/design-system-and-brand` (brand truth) -> `modules/workflows/interface-audit-and-redesign` (`full` or `restyle`) -> `modules/styles/editorial-and-print`.
- **Cloning a Framer marketing page into Next.js**: `SKILL.md` -> `modules/workflows/clone-website` -> `modules/tools/react-and-nextjs` + `modules/tools/tailwind-css`.
- **Auditing a PR that touched button and modal components**: `SKILL.md` -> `modules/workflows/interface-audit-and-redesign` (change review + `state-machine` / `break`).
- **Adding an architecture diagram and interactive explainer to a docs site**: `SKILL.md` -> `modules/workflows/diagrams-and-explainers` -> `modules/tools/svg-and-data-viz` (if paired with metrics charts).
