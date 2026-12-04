---
name: svg-and-data-viz
description: >
  Author accessible inline SVG figures, choose honest chart types, apply
  perceptual data palettes, embed responsive/print-safe SVGs, and build
  accessible web maps. Load whenever a site includes charts, dashboards with
  data visualization, custom SVG graphics, or interactive maps.
---

# Inline SVG, Data Visualization & Web Maps

## When to Invoke
- Adding quantitative charts, KPI sparklines, dashboards, custom editorial SVG graphics, or interactive web maps to a website.

## When Not to Invoke
- System architecture, flowcharts, ERDs, or code-backed technical explainers (load `modules/workflows/diagrams-and-explainers/SKILL.md` instead).
- Standard UI icons (use a single vector icon library per `SKILL.md`).

## Accessible Inline SVG Contract

- **Meaningful SVG**: Declare `<svg role="img" aria-labelledby="<slug>-title <slug>-desc">` with `<title id="<slug>-title">` (`<= 60` chars) and `<desc id="<slug>-desc">` (one plain-language sentence describing the insight, never narrating coordinates or shapes) as the **first children before `<defs>`**.
- **Unique IDs**: Prefix every `<title>`, `<desc>`, `<clipPath>`, `<mask>`, `<marker>`, and `<linearGradient>` ID with a unique `<slug>-` so multiple inline SVGs on one page never collide.
- **Decorative SVG**: Set `aria-hidden="true" focusable="false"` and omit `<title>`/`<desc>`.
- **Responsive narrow-screen & print embedding**: Prevent phones from shrinking fine SVG labels below readable size:
  ```css
  .figure-wrap {
    width: 100%;
    max-width: 100%;
    min-width: 0;
    overflow-x: auto;
  }
  .figure-wrap svg {
    display: block;
    width: 100%;
    min-width: 640px; /* match intrinsic viewBox width */
    height: auto;
  }
  @media print {
    .figure-wrap { overflow-x: visible; }
    .figure-wrap svg { min-width: 0; }
  }
  ```
- **No crude inline illustrations**: Do not hand-code complex multi-curve pictorial objects (`>= 120px` with many paths/fills and no data) as fake illustrations; use real photography, real product captures, or structured geometric data graphics.

## Chart Selection & Honesty Rules

Match chart geometry to data shape before styling:

| Data Shape | Primary Chart | Avoid When |
|---|---|---|
| Trend over time | Line / multi-line / slopegraph / bump chart | Irregular unordered categories |
| Category comparison | Horizontal or vertical bar / dumbbell | > 15 bars without sorting or grouping |
| Part-to-whole | Stacked bar, unit grid (`10×10`), treemap, waffle | Pie/donut with **> 5 categories** or close values |
| Correlation / distribution | Scatter, bubble, beeswarm, box plot, ridgeline | > 1,000 raw points without aggregation/sampling |
| Flow / conversion | Sankey, funnel, waterfall | Cyclical loops without clear stage order |
| Matrix / density | Heatmap | Rainbow scales or unlabelled cells |
| Target vs. actual | Bullet chart / minimal gauge | Heavy skeuomorphic speedometers |
| Financial / OHLC | Candlestick + volume bar | Non-time-series comparisons |

### Non-Negotiable Data Honesty & Clarity
- **Zero baselines on bar charts**: Bar/column/area charts must start at `0`. Truncated Y-axes are allowed only on line/scatter charts with an explicit visual break and clear axis annotation.
- **Direct labels over floating legends**: Label series directly near lines or bars whenever space permits; eliminate eye ping-pong to detached legends.
- **Aggregate dense series**: Sample, bin, or aggregate past `1,000+` plotted points so neither rendering nor readability degrades.
- **Tabular figures**: Apply `font-variant-numeric: tabular-nums` to all axis ticks, tooltips, and summary numbers.
- **Accessible fallback**: Every complex chart must provide either a plain-language takeaway summary plus an accessible data table (visible or toggleable) or keyboard-focusable data points with text readouts.

## Data Colour Restraint
- **Single-series / focal data**: Use **one accent hue** for the highlighted series and neutral `muted` / `rule` tones for context and baselines.
- **Multi-series overlap (max 5 series)**: Use perceptually balanced, desaturated hues that remain distinct under colour-vision deficiency and clear `>= 3:1` non-text contrast against the chart ground (for example: sage, dusty blue, muted ochre, rust, slate), paired with secondary encodings (line dash pattern, marker shape, or direct label) so colour is never the sole channel.
- **Never use rainbow / jet scales** on heatmaps or choropleths; use sequential single-hue or perceptually uniform diverging ramps.

## Web Maps (10 Craft & Safety Rules)
1. Keep map tile/provider attribution visibly displayed on initial load.
2. Provide a plain-language region summary and a filter-synced table or list alongside the map.
3. Support keyboard pan/zoom controls and non-drag alternatives (WCAG 2.5.7).
4. Never encode map status by colour alone; add icons, patterns, or labels.
5. Normalize choropleths by rate or density (never raw population totals).
6. Use perceptually uniform sequential or diverging ramps (no rainbow).
7. Render popup text with safe text/DOM APIs (`setText`, `setDOMContent`) — never raw HTML string interpolation (XSS risk).
8. Cluster dense point markers or use vector tiles so interaction stays smooth.
9. Skip fly-to camera flights and continuous animations under `prefers-reduced-motion: reduce`.
10. Keep map controls `>= 44×44px` on touch devices and ensure focus rings clear `>= 3:1` against map tiles.
