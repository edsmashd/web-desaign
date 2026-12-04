---
name: html-slides
description: >
  Create zero-dependency single-file HTML slide decks from scratch or convert
  PowerPoint (.pptx) decks: fixed 1920×1080 scaled stage, speaker-led vs
  reading-first density, 3-preview style discovery, inline editing, CJK slide
  typography, and print/PDF export. Load only for slide decks.
---

# HTML Slide Presentations

## When to Invoke
- Creating an interactive HTML presentation deck from scratch.
- Converting a `.pptx` deck into a single self-contained HTML presentation.
- Enhancing or restyling an existing HTML slide deck.

## When Not to Invoke
- Scrollable responsive websites, landing pages, or web apps (the fixed `1920×1080` stage rule below violates website WCAG reflow rules and applies **strictly** to slide decks).

## Core Architecture & Fixed-Stage Law

1. **Zero dependencies**: Deliver one self-contained HTML file with inline CSS/JS (plus relative `assets/` for user images) — no npm, no build pipeline, no framework runtime.
2. **Non-negotiable fixed `1920×1080` stage**:
   - Author every slide inside a fixed `1920px × 1080px` `.deck-stage` canvas (`overflow: hidden` on `html, body`; `.deck-viewport { position: fixed; inset: 0; }`).
   - Scale uniformly with `transform: translate(x, y) scale(Math.min(innerWidth / 1920, innerHeight / 1080))` and `transform-origin: 0 0`.
   - Letterbox or pillarbox on every viewport (including phones). **Never reflow slide content across responsive breakpoints** or use `vw`/`vh`/`clamp()` for internal slide layout (reserve `clamp()` strictly for external chrome UI).
   - Never write `-clamp(...)`, `-min(...)`, or `-max(...)` in CSS; always write `calc(-1 * clamp(...))`.
3. **Slide visibility rule**: Toggle active slides with `.active` / `.visible` via `visibility`, `opacity`, and `pointer-events` — **never `display: none` / `display: block`** (later layout rules like `.slide-content { display: flex; }` override `display: none` and stack every slide simultaneously).
4. **Accessibility override**: Never strip `:focus-visible` outlines on slide navigation controls (`outline: none` without a `>= 3:1` visible ring is forbidden). Keep keyboard navigation (`ArrowLeft`/`ArrowRight`/`Space`/`PageUp`/`PageDown`/`Home`/`End`), touch swipe, hash sync (`#N`), and `prefers-reduced-motion` support (instant opacity swaps, zero slides/blurs/particles).

## End-to-End Deck Workflow

### 1. Content & Density Discovery (One Batch)
Clarify: (1) Purpose (Pitch / Teaching / Conference / Internal), (2) Length (`5–10`, `10–20`, or `20+` slides), (3) Content readiness (Ready / Notes / Topic / `.pptx`), and (4) **Density Mode**:
- **Speaker-led (Low density)**: 1 idea per slide, oversized display type, generous breathing room, `1–3` short bullets max, more slides.
- **Reading-first (High density)**: Self-contained grids, comparison tables, and annotated callouts (`4–8` bullets or `4–6` cards when cleanly spaced), zero overflow or scrolling.
- For persuasive pitch decks, structure the narrative arc along **Duarte's Sparkline** (alternating *"What Is"* with *"What Could Be"*, inserting visual pattern breaks at roughly `1/3` and `2/3` of the deck).
- For `.pptx` conversion: extract slide text, order, speaker notes (preserved as HTML comments or `<script type="application/json" id="speaker-notes">`), and embedded images into `assets/slide{N}_img{M}.{ext}` first, then confirm extracted content before styling.

### 2. Visual Style Discovery (3 Live Single-Slide Previews)
Never ask the user to describe deck aesthetics in adjectives. Generate **3 live single-slide HTML previews** using real Slide 1 content and auto-open them:
- **1 restrained / editorial preset** (e.g., *Swiss Modern*, *Paper & Ink*, *Vintage Editorial*, *Notebook Tabs*, *Signal*)
- **1 bold high-conviction preset** (e.g., *Bold Signal*, *Electric Studio*, *Creative Voltage*, *Neo-Grid Bold*, *Biennale Yellow*, *Editorial Forest*, *Broadside*)
- **1 wildcard** (second bold aesthetic or custom anti-slop direction)

**Preview Authenticity Rules (Non-Negotiable):**
- Render zero internal workflow labels on the slide — no `"Preview"`, `"Option A/B/C"`, `"Template"`, `"Preset"`, `"Wildcard"`, `"Safe"`, file slugs, or user prompt notes.
- Ban `Inter`, `Roboto`, `Arial`, generic `#6366f1` indigo, purple-on-white gradients, realistic fake illustrations, and gratuitous glassmorphism. Load expressive Google Fonts or Fontshare pairings.

### 3. Build, Inline Editing & Media Hygiene
- **Inline editing (include by default unless user requests export-only)**: Add an `80×80px` top-left `.edit-hotzone` + `.edit-toggle` button toggled via JS `.show`/`.active` classes with a **400ms `setTimeout` hover grace period** (never rely on CSS `~` sibling hover, which breaks across `pointer-events: none`), plus `E` hotkey (ignored while editing `contenteditable`), `localStorage` auto-save, and single-file HTML export (`Ctrl+S`).
- **Images**: Resize photos `> 1 MB` to `<= 1200px` max dimension, save processed copies with `_processed` suffix (never overwrite originals), reference via relative `assets/` paths in the final deck (base64 inline only during previews), and never repeat the same image across slides (except a brand logo on title + closing).
- **Enhancement mode limits**: Cap bullet lists at `4–6` items; never cram new images onto an already-full slide — proactively split overflowing slides.

### 4. CJK Slide Typography
When authoring Chinese, Japanese, or Korean slides:
- Body line-height `1.75–1.85`; display line-height `1.15–1.25`.
- `letter-spacing: 0` on CJK runs (drop Latin negative display tracking and uppercase mono tracking).
- Never apply `text-transform: uppercase`, forced monospace, or faux CSS `font-style: italic` to CJK characters.
- Use full-width punctuation, no trailing period on display headlines, Pangu spacing between CJK and Latin (`使用 Claude`), and Latin-first font stacks falling back to `Noto Sans SC` / `Noto Serif SC` / `Noto Sans JP`.

### 5. Verification, Print & PDF Export
- Visually inspect rendered screenshots in Chromium at **`1280×720`** AND one **phone viewport** (`390×844`) checking for BOTH text overflow AND panel overlap (`scrollHeight` alone misses overlapping grid panes).
- Include `@media print` unwinding `.slide` to `position: relative; width: 1920px; height: 1080px; break-after: page;` and hiding deck chrome.
- For PDF export via Playwright over local HTTP, force `.reveal` elements visible before capture; offer a `--compact` (`1280×720`) pass if the `1920×1080` PDF exceeds `10 MB`.
- Clean up temporary preview directories before final delivery.
