---
name: tailwind-css
description: >
  Apply website-design craft in Tailwind CSS v4 (and legacy v3 codebases):
  CSS-first @theme token binding, dark-mode semantic switching, hover gating,
  logical utilities, utility hygiene, and v3-to-v4 migration checks. Load when
  the project uses Tailwind CSS.
---

# Tailwind CSS

## When to Invoke
- The repository uses Tailwind CSS v4 (`@import "tailwindcss"`, `@theme`) or v3 (`tailwind.config.{js,ts,mjs,cjs}`).
- Migrating a Tailwind v3 configuration to Tailwind v4 CSS-first tokens.

## When Not to Invoke
- Plain CSS, CSS Modules, or CSS-in-JS repositories with no Tailwind dependency.

## Version Detection & Token Architecture

Detect the installed major version in `package.json` and global CSS first. Never mix v3 and v4 syntax in the same codebase.

### Tailwind v4 (Default for Greenfield)
- Start the entry stylesheet with `@import "tailwindcss";`.
- Define semantic tokens inside `@theme` (never `@theme inline` when tokens must switch dynamically in `.dark` or media queries).
- Repoint semantic tokens inside `.dark { ... }` **outside** `@theme`:
  ```css
  @import "tailwindcss";

  @theme {
    --color-canvas: var(--paper);
    --color-ink: var(--text-primary);
    --color-accent: var(--brand-accent);
    --font-display: "Instrument Serif", Georgia, serif;
    --font-sans: "Geist", system-ui, sans-serif;
  }

  :root {
    --paper: oklch(0.97 0.008 85);
    --text-primary: oklch(0.2 0.01 85);
    --brand-accent: oklch(0.55 0.16 32);
  }

  .dark {
    --paper: oklch(0.15 0.01 260);
    --text-primary: oklch(0.94 0.008 260);
    --brand-accent: oklch(0.68 0.14 32);
  }
  ```
- Place base resets and typography defaults inside `@layer base { ... }` so utilities always win cleanly without `!important`.

### Tailwind v3 (Existing Codebases Only)
- Bind semantic tokens through `tailwind.config.*` pointing at CSS custom properties (`hsl(var(--primary))` or `oklch(var(--primary) / <alpha-value>)`).
- Never overwrite an existing `tailwind.config.*` without explicit user approval.

## Utility Hygiene & Anti-Slop Rules

- **Zero arbitrary literal colours or fonts in markup**: Ban `bg-[#...]`, `text-[#...]`, `border-[#...]`, and `font-['Inter']`. Bind every colour and font family through theme tokens (`bg-canvas`, `text-ink`, `font-display`).
- **Zero stock framework cliché washes**: Avoid raw default `bg-indigo-500`, `from-purple-500 to-pink-500`, or `bg-slate-900` unless the pre-flight audit found them as the project's established palette.
- **No `transition-all`**: Name exact composited properties (`transition-opacity`, `transition-transform`, `transition-[transform,opacity]`, `transition-colors`).
- **Press scale without scaling disabled links/buttons**: Use `not-disabled:active:scale-[0.96]` in Tailwind v4 (never `enabled:active:`, because `:enabled` does not match `<a>`).
- **Hover gating**: Tailwind v4 automatically wraps `hover:` in `@media (hover: hover)`. In Tailwind v3, enable `future: { hoverOnlyWhenSupported: true }` or guard pointer-only hover animations manually.
- **Concentric radii**: Match container padding + inner radius directly (e.g., `rounded-2xl p-2` `[16px, 8px]` wrapping `rounded-lg` `[8px]`).
- **Image framing**: Apply `outline outline-1 -outline-offset-1 outline-black/10 dark:outline-white/10` to non-transparent photographs (never `outline-slate-*` or `outline-zinc-*`).
- **Safe viewport & overflow**: Use `min-h-dvh` instead of `min-h-screen` / `h-screen`. Use `overflow-x-clip` instead of `overflow-x-hidden` on root shells. Put `min-w-0` on flex children and `grid-cols-[minmax(0,1fr)_...]` on constrained grids.
- **Logical utilities for RTL**: Prefer `ms-*`, `me-*`, `ps-*`, `pe-*`, `start-*`, `end-*`, `text-start`, `text-end`, and `rounded-s-*` over physical `ml-*`/`pl-*`/`text-left`.
- **iOS 16px input zoom prevention**: Use `text-base sm:text-sm` on mobile inputs, or scale a `16px` input inside an unscaled clipping wrapper.
- **Overflowing chips/tags & prose**: Use `flex-wrap` or an operable `+N` disclosure on chip bars; use `max-w-md` (`448px`) to `max-w-lg` (`512px`) or `max-w-[60ch]` for `60–75` character prose (`max-w-prose` runs `80+` characters in wide faces).

## Verification Checklist
- Confirm `components.json` (if present) aligns with v4 CSS-first `@import "tailwindcss"` or v3 `tailwind.config.*` without commented-out dead imports.
- Audit JSX/HTML/Vue/Svelte files for stray `-[#` hex strings, `transition-all`, `h-screen`, `w-screen`, and `outline-none` without `focus-visible:ring-*` / `focus-visible:outline-*`.
