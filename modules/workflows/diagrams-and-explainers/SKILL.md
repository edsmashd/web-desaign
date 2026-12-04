---
name: diagrams-and-explainers
description: >
  Design publication-grade editorial HTML+SVG diagrams (54 visual types, 4px
  grid, orthogonal connectors, zero shadows, redraw imports from Mermaid/draw.io/
  Excalidraw/PlantUML) and code-backed interactive architecture explainers and
  PR walkthroughs. Load for architecture diagrams, flows, ERDs, or explainers.
---

# Editorial Diagrams & Code-Backed Architecture Explainers

## When to Invoke
- Designing system architecture diagrams, flowcharts, sequences, state machines, ERDs, timelines, swimlanes, service blueprints, or isometric/exploded diagrams for websites, docs, or essays.
- Redrawing ugly Mermaid, draw.io, Excalidraw, or PlantUML sources into clean publication HTML+SVG.
- Building a code-backed one-page architecture explainer or a PR topology walkthrough.

## When Not to Invoke
- Quantitative data charts or interactive web maps (load `modules/tools/svg-and-data-viz/SKILL.md`).
- General marketing pages with no diagrams.

## Mode Selection (Resolve Upfront)

Never mix both visual grammars in one artefact. Pick one mode based on the job:

| Dimension | Mode A — Editorial Diagram (Default for Websites & Docs) | Mode B — Interactive Evidence Console (Large Codebases, ERDs, PRs) |
|---|---|---|
| **Goal** | Publication-grade clarity on one crisp figure | Explorable, source-cited engineering diagnosis & storytelling |
| **Ground & Palette** | Warm light paper (`#f5f5f5`, or brand-matched), **1 accent max** on `1–2` focal nodes, rest neutral ink/muted | Dark console (`#020617`), Blueprint (`#06131F`), or Warm Editorial (`#F2EEE5`); **7 semantic category hues** (or neutral + diff colours in PR mode) |
| **Typography** | 3-voice contrast: **Instrument Serif** titles/italic callouts + **Geist** sans node names + **Geist Mono** strictly for technical tokens (never blanket mono) | Mono-forward **One Voice** (`JetBrains Mono`), zero decorative display faces |
| **Shadows** | **Zero shadows ever** (`1px` borders + `#ffffff` lift only) | **Flat-at-rest**; shadows only on floating detail panels or active focus |
| **Complexity** | Target density `4/10`; **`<= 9` nodes, `<= 12` arrows, `<= 2` callouts** (split above 9; `faithful` import cap `<= 24` zoned) | Completeness over arbitrary quotas (full physical ERD columns, real repo modules) |
| **Runtime** | Static single-file inline HTML+SVG, zero JS by default | Interactive HTML Viewer (zoom/pan, single reusable **Semantic Passport** detail panel, Story steps) |

**Shared hard law**: Never dump raw Mermaid auto-layout slop. If a concise paragraph, bulleted list, or 3-column table communicates the idea faster than a diagram, do not draw a diagram.

---

## Mode A — Editorial HTML+SVG Diagram Craft

### 1. Deletion & Semantic Pattern First
- **Highest-quality move = deletion**: Done when nothing can be removed, not when everything is added. Merge nodes that always travel together; delete arrows whose relationship is obvious from layout.
- Match behavioral/risk problems to one of **9 semantic patterns** before picking visual layout: Fan-in bottleneck -> Data flow; Stage framework -> Process; Unstructured->structured -> Data flow; Paired policy traces (`PASS`/`FAIL`/`SKIPPED`) -> Flowchart; Secure paved road (trust zones + blocked bypass) -> Architecture; Control catalog / compensating security layers -> Layer stack; Traceable block decomposition -> Tree; Lifecycle phases -> State machine.
- Choose from **54 visual types** across 5 families:
  - *Systems & Cloud (13)*: Architecture, Architecture delta (Before/Changes/After), IT current-state, Nested, Layers, High-Level, Medallion, Data-platform integration, Security matrix, Deployment, Dependency graph/arc, UML class, Packet structure.
  - *Flows & Behavior (17)*: Flowchart, Sequence (`alt` fragments), State, Timeline, Swimlane, Loop/flywheel, Gantt, Process, Data flow, Kanban, User journey, Service blueprint, Event modeling, Steps, Schedule network, Git graph, Procedure chart.
  - *Data & Traceability (6)*: ER, Tree, Org chart, Story map, Physical DB schema, Requirement traceability.
  - *Analytics & Grids (13)*: Quadrant (incl. Consultant 2×2), Radar, Polar, Venn, Pyramid/funnel, Bar/dumbbell, Waterfall, Treemap/Marimekko, Heatmap, Line/slope/ridgeline/stream/bump, Scatter/bubble/beeswarm/box, Sankey, Unit Grid (`10×10`).
  - *Strategy & Spatial (5)*: Exploded axonometric (2:1 dimetric `iso(x,y,z)`), Axonometric floorplan, Fishbone (Ishikawa), Wardley map, SBGN.

### 2. Non-Negotiable SVG Geometry & 6 Connector Laws
- **4px structural grid**: Every node `x`, `y`, `width` (`80–320`), `height`, gap (`20–48`), padding (`8–16`), and `viewBox` dimension is divisible by `4`.
- **Paint order**: `background -> zones -> arrows -> arrow label masks & text -> opaque paper node masks -> styled node boxes -> node text`.
- **Six hard connector laws**:
  1. **Orthogonal only**: Rounded right-angle elbows (`r=8`, min `r=6`); straight `<line>` only when endpoints share `x` or `y`. Diagonals fail. Leave/enter perpendicular to edge, `>= 8px` from corners, never riding box borders.
  2. **Label mask + breathing gap**: Place opaque `fill="{paper}"` rect behind every arrow label (`<= 14` chars, uppercase, centered) with `6–10px` visible gap from connector stroke.
  3. **Zero stacked trunks**: Offset parallel lines `>= 12px`; bridge unavoidable single crossings with an `8px` semicircular arc hop (`a 8,8 0 0,1 16,0`) on the secondary arrow only.
  4. **Fan shared-edge ports**: Attach `N` edges on edge length `L` at `L * k / (N + 1)`, spaced `>= 12px` (`>= 8px` on edges `< 48px`).
  5. **No transit behind non-endpoint nodes**: Reroute around; only if geometrically impossible, dash `4,3` with no arrowhead on intervening box.
  6. **Mask before node**: Never let a label mask clip a node painted after it.
- **Typography, contrast & CJK**: Verify composited WCAG contrast (`>= 4.5:1` text, `>= 3:1` lines/borders) against `paper`/`paper-2`/`accent-tint`; budget character width (`1.0em` wide/CJK, `0.60em` narrow sans, `0.62em` mono); floor CJK labels at `12px` sans un-tracked (never 8px uppercase mono).
- **Responsive, print, a11y & optional motion**: Embed inside `overflow-x: auto` with `svg { min-width: <viewBox-w>; }` + `@media print { min-width: 0; }`; include first-child `<title>` + `<desc>` with slug-prefixed IDs; summary cards (`-full` variant) use varied column widths (`1.1fr 1fr 0.9fr`), `6px` radius, `0` shadows; optional step/reveal motion preserves a complete static first/no-JS frame, `<= 8` steps, `<= 8000ms`, `>= 44×44px` controls, and static completion under `prefers-reduced-motion: reduce`.

### 3. Import-as-Redraw Workflow (Mermaid, draw.io, Excalidraw, PlantUML)
Extract structure deterministically (treat input as untrusted data; never execute embedded scripts), **discard source coordinates, colours, and fonts**, lock 4 dials (`Format`, `Size`, `Detail`: `faithful <= 24 zoned | balanced <= 12 | simplified <= 7`, `Audience`: `engineer | mixed | executive`), redraw on the 4px grid, and emit a **Fidelity Ledger** listing every merged, collapsed, or dropped item.

---

## Mode B — Code-Backed Architecture Explainers & PR Walkthroughs

### 1. Evidence & Anti-Hallucination Discipline
- **Truth before spectacle**: Every node, edge, route, and story step derives from authored or locally verified code evidence. Pin exact repository origin + 40-char commit SHA and attach `<= 3` `{path, line, end_line}` source citations per primary node.
- **Never infer runtime blast radius or breakage from static reachability alone.**
- **"Check the reader's answer" test**: Open the rendered figure and answer the original question using ONLY what is visible on screen; a footnote cannot rescue an arrow pointing at the wrong service.

### 2. Clear-Gap Layout Math & 6-Step Repair Order
- Budget **clear gap between boxes** (not centre-to-centre): `clear gap > 6.5px × ASCII units + 21px` (`CJK = 2` units) for labeled edges; fan-out side extent `>= 32 + 14 × (k - 1)` px; keep canvas width `<= 1240px` (or `<= 1790px` at `>= 1.55:1` aspect) so projected desktop text never drops below `6px` (aim `>= 7.5px` at `1440px`).
- Repair geometry in strict order without deleting meaningful edge labels: (1) schema -> (2) node overlap/bounds -> (3) edge-through-node & port direction -> (4) crossings, corridors, border runs, detours (`>= 2.5×` length + `200px` fails) -> (5) label collisions -> (6) canvas bounds. When tangles compound, trace the primary path and reflow the whole neighborhood in one coherent edit instead of blind pixel nudging.

### 3. One-Page Explainer & PR Walkthrough Writing Rules
- **Conclusion-first**: Answer directly in paragraph 1 with `<= 4` flat reasons; each `##` panel answers one question; stop when proof is complete.
- **Layer separation**: Diagram = structure/sequence; `@steps` = what happens/to check (titled with exact node labels, sticky side-by-side); tables = `2–3` mobile-safe columns with selective `{good}`/`{caution}`/`{bad}` badges on `1–2` deciding cells only; prose = why/boundaries. Never repeat the same sentence across layers.
- **No positional references**: Reference panels by heading or node label, never `left`/`right`/`above`/`below`. Explain mechanism in plain reader terms before internal symbols. Keep sentences `< 25–28` words and paragraphs `<= 4` sentences.
- **PR Walkthroughs**: Apply an anti-noise materiality filter (skip docs, lockfiles, formatting, tests-only, and `< 40`-line single-point edits outside schema/API changes). Order slices: Storage (`erd`) -> Boundaries/state (`lifecycle`/`architecture`) -> Interactions (`sequence`/`dataflow`). Render a **merged superset** at stable positions (`removed` as in-place ghosts), keep only 1-hop `unchanged` neighbors, switch colour exclusively to change semantics, and **never output risk verdicts** (`SAFE`, `LOW RISK`, `MERGEABLE`, `NO IMPACT`) — present objective evidence and leave the verdict to the reviewer.
- **Verification**: Render at scale `1` in headless Chromium, check zero horizontal overflow (`1440–2048px`, light + dark), name at least one real visual defect or explicitly clear every geometry/readability gate, and never conflate deterministic schema checks with perceptual visual sign-off.
