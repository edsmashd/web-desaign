# Website Design Meta (`website-design-meta`)

A single, cohesive **meta-skill** for AI coding agents (**Antigravity**, **Claude Code**, **Cursor**, **Codex**, **Gemini CLI**, **OpenCode**) that distills, deduplicates, and reconciles ten leading open-source website-design skill repositories into one progressive-disclosure system.

Instead of loading ten conflicting skills and hoping the agent picks the best advice, **`SKILL.md`** sets one concise, testable, anti-slop website-design floor and routes specialist work on demand across **18 small, named modules** (`6` tools/stacks, `5` visual languages, `7` specialist workflows), backed by an explicit **Conflict Log** (`18` resolved contradictions), an observable **Quality Bar**, and a full **Provenance Ledger** tracing every rule back to its upstream author and file.

---

## Architecture

```mermaid
flowchart TD
    Root["SKILL.md<br/>Default Website Craft, Floor Rules & Scope Calibration"]
    Ref["references/<br/>routing · quality-bar · conflict-log · provenance"]
    Tools["modules/tools/ (6)<br/>tailwind-css · shadcn-ui · react-and-nextjs<br/>google-stitch · web-frameworks · svg-and-data-viz"]
    Styles["modules/styles/ (5)<br/>editorial-and-print · modern-minimal-saas<br/>atmospheric-and-dark · playful-and-expressive<br/>swiss-and-brutalist"]
    Workflows["modules/workflows/ (7)<br/>design-system-and-brand · interface-audit-and-redesign<br/>clone-website · scroll-world · html-slides<br/>diagrams-and-explainers · copy-and-microcopy"]

    Root --> Ref
    Root -->|Stack active| Tools
    Root -->|Visual direction| Styles
    Root -->|Specialist task| Workflows
```

### Repository Layout

```text
website-design-meta/
├── SKILL.md                      # Main skill (<= 130 lines, <= 250 char router description)
├── LICENSE                       # MIT License
├── LICENSE-NOTICE.md             # Full upstream authors, commits, licences & notices
├── BUILD-NOTES.md                # Architectural rationale, hardest conflicts & omissions
├── plugin.json                   # Antigravity plugin manifest (v1.2.0)
├── .claude-plugin/               # Claude Code plugin & local marketplace metadata
├── hooks/hooks.json              # Portable PostToolUse floor-audit hook
├── profiles/_template/brand.yaml # Isolated starter brand profile template
├── rules/AGENTS.md               # Always-on concise invariants (for plugin mode)
├── scripts/
│   ├── audit_site.py             # Zero-dependency static floor & anti-slop linter
│   └── browser_audit.mjs         # Zero-dependency headless Chromium CDP viewport auditor
├── tests/                        # Unit tests + known-bad and known-good site fixtures
├── references/
│   ├── routing.md                # Load order & complete module routing matrix
│   ├── quality-bar.md            # 13 BLOCK triggers, observable fail criteria & browser QA
│   ├── conflict-log.md           # 18 cross-skill contradictions explicitly resolved
│   └── provenance.md             # File-level ledger citing every kept rule & omission
└── modules/
    ├── tools/                    # 6 stack & tooling sub-skills
    ├── styles/                   # 5 visual language sub-skills
    └── workflows/                # 7 specialist workflow sub-skills
```

### Deterministic Floor Auditor (`scripts/audit_site.py`)

Run mechanically verifiable website floor checks locally or in CI with zero external dependencies (Python 3 stdlib only):

```bash
# Audit a marketing site or frontend project (exits 1 on any ERROR)
python scripts/audit_site.py ./src --mode marketing --strict

# Audit an existing repo without flagging established display fonts
python scripts/audit_site.py ./src --mode existing-repo --strict

# Audit rendered viewports (390, 768, 1280, 1440, 1920) in headless Chrome/Edge via native CDP
node scripts/browser_audit.mjs --dir ./dist --screenshots .audit-shots --strict

# Run the self-test suite (proves known-bad fixtures fail and known-good passes)
python -m unittest discover -s tests -v
```

---

## Module Catalog (18 Specialist Sub-Skills)

### Tools & Stacks (`modules/tools/`)
| Module | Scope |
|---|---|
| [`tailwind-css`](modules/tools/tailwind-css/SKILL.md) | Tailwind CSS v4 (`@theme`, `@layer base`, dark switching, logical utilities, v3->v4 migration) |
| [`shadcn-ui`](modules/tools/shadcn-ui/SKILL.md) | Radix UI / Base UI / React Aria primitives, `cn()` + CVA, 7 visual styles, token collision mapping |
| [`react-and-nextjs`](modules/tools/react-and-nextjs/SKILL.md) | React 19, Next.js 16 App Router, React+Vite dashboards, TanStack Query/Table, `motion/react` physics |
| [`google-stitch`](modules/tools/google-stitch/SKILL.md) | Google Stitch MCP, authenticated `download_file`, M3 YAML `DESIGN.md`, 64-font enum, `stitch-loop`, `code-to-design` |
| [`web-frameworks`](modules/tools/web-frameworks/SKILL.md) | Vue 3 / Nuxt 4, Svelte 5 runes, Astro 7 islands, Angular 19–22, Laravel 13, Three.js WebGL budgets |
| [`svg-and-data-viz`](modules/tools/svg-and-data-viz/SKILL.md) | Accessible inline SVG contract, 25-chart selection matrix, data colour restraint, 10 web map rules |

### Visual Languages (`modules/styles/`)
| Module | Scope |
|---|---|
| [`editorial-and-print`](modules/styles/editorial-and-print/SKILL.md) | Warm paper grounds, serif/grotesk contrast, hairlines, local `place` archetype, budgeted static print textures |
| [`modern-minimal-saas`](modules/styles/modern-minimal-saas/SKILL.md) | Neutral-first UI, OKLCH 1–12 / 50–950 ramps, concentric radii, B2B section deck, dense app shells |
| [`atmospheric-and-dark`](modules/styles/atmospheric-and-dark/SKILL.md) | True OKLCH dark re-derivation (never inversion), 1-layer dark rings, scoped blooms, WebGL cap |
| [`playful-and-expressive`](modules/styles/playful-and-expressive/SKILL.md) | Saturated/drenched colour postures, inline image headlines, tactile/neubrutalist depth, governed CTA spring |
| [`swiss-and-brutalist`](modules/styles/swiss-and-brutalist/SKILL.md) | Zero radius, zero soft shadows, exposed modular grids, blueprint/cyanotype & mono technical instruments |

### Specialist Workflows (`modules/workflows/`)
| Module | Scope |
|---|---|
| [`design-system-and-brand`](modules/workflows/design-system-and-brand/SKILL.md) | Live SSRF-safe brand extraction, OKLCH ramp math, portable `DESIGN.md` + DTCG tokens, 3-preview & `variant` discovery |
| [`interface-audit-and-redesign`](modules/workflows/interface-audit-and-redesign/SKILL.md) | 7-domain audit, git/PR regression review, 3-depth wiring-safe redesigns, `break`, `state-machine`, Figma fidelity |
| [`clone-website`](modules/workflows/clone-website/SKILL.md) | 1:1 URL reverse-engineering (incl. Framer/Lenis/animated sites) with real-input observation & side-by-side repair |
| [`scroll-world`](modules/workflows/scroll-world/SKILL.md) | Pre-rendered AI-video scroll-scrubbed 3D landings, frame-identical seams, native 9:16 mobile, Blob seekability |
| [`html-slides`](modules/workflows/html-slides/SKILL.md) | Zero-dependency fixed-`1920×1080` HTML slide decks, `.pptx` conversion, inline editing, CJK slides, PDF export |
| [`diagrams-and-explainers`](modules/workflows/diagrams-and-explainers/SKILL.md) | Dual-mode: Editorial HTML+SVG diagrams (54 types, zero shadows) + code-backed Evidence Console explainers & PRs |
| [`copy-and-microcopy`](modules/workflows/copy-and-microcopy/SKILL.md) | 12 non-AI voice registers, first/second-gen AI tell budgets, UX error/empty/destructive copy, ICU/`Intl.*` i18n |

---

## Installation

### Standard Agent Skills (`npx skills` / Codex / Cursor / Gemini CLI / OpenCode)

```bash
npx skills add edsmashd/website-design-meta
```

Or clone directly into your agent's global skills folder:

```bash
# Universal / OpenAgents
git clone https://github.com/edsmashd/website-design-meta.git ~/.agents/skills/website-design-meta

# Claude Code
git clone https://github.com/edsmashd/website-design-meta.git ~/.claude/skills/website-design-meta

# Antigravity (skill folder)
git clone https://github.com/edsmashd/website-design-meta.git ~/.gemini/config/skills/website-design-meta
```

### Dual-Platform Plugin Mode (Claude Code / Antigravity)
This repository ships `plugin.json`, `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`, and `rules/AGENTS.md` alongside the root `SKILL.md` so it can also be registered as a local plugin bundle.

---

## Upstream Attribution & Credits

This meta-skill synthesizes ideas, craft principles, workflows, and engineering standards from **ten upstream open-source design skill repositories** (originally curated by Nona, [@Nona_xai](https://x.com/Nona_xai/status/2128508139502972993)). Full copyright notices, pinned commits, and preserved upstream notices (including Apache-2.0 `NOTICE` attributions) are listed in [`LICENSE-NOTICE.md`](LICENSE-NOTICE.md), and every individual rule is traced to its exact source file in [`references/provenance.md`](references/provenance.md).

| # | Upstream Skill | Author(s) | Repository | Upstream Licence |
|---:|---|---|---|---|
| 01 | **Hallmark** | Nutlope & Hallmark contributors | [Nutlope/hallmark](https://github.com/Nutlope/hallmark) | MIT |
| 02 | **UI/UX Pro Max** | Next Level Builder & `claudekit` | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | MIT *(incl. Apache-2.0 / OFL sub-assets)* |
| 03 | **Taste Skill** | Leonxlnx | [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | MIT |
| 04 | **Scroll World** | oso95 (`cyw`) | [oso95/scroll-world](https://github.com/oso95/scroll-world) | MIT |
| 05 | **Jakub's Skills** (`interfaces`) | Jakub Krehel | [jakubkrehel/skills](https://github.com/jakubkrehel/skills) | MIT |
| 06 | **Frontend Slides** | Zara Zhang (`@zarazhangrui`) | [zarazhangrui/frontend-slides](https://github.com/zarazhangrui/frontend-slides) | MIT |
| 07 | **Diagram Design** | Cathryn Lavery (LittleMight) | [cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design) | MIT |
| 08 | **Archify** | tt-a1i & Cocoon AI | [tt-a1i/archify](https://github.com/tt-a1i/archify) | Apache-2.0 *(historical MIT grant)* |
| 09 | **AI Website Cloner** | JCodesMore | [JCodesMore/ai-website-cloner-template](https://github.com/JCodesMore/ai-website-cloner-template) | MIT |
| 10 | **Google Stitch Skills** | Google LLC (`google-labs-code`) | [google-labs-code/stitch-skills](https://github.com/google-labs-code/stitch-skills) | Apache-2.0 |

*Go star the original authors' repositories above; especially if you want their standalone scripts, asset libraries, CLI runtimes, or starter templates.*

---

## Licence

This repository's original synthesis, documentation, and modular skill structure are released under the **MIT License**: see [`LICENSE`](LICENSE). All upstream repositories retain their respective licences and attributions as documented in [`LICENSE-NOTICE.md`](LICENSE-NOTICE.md).
