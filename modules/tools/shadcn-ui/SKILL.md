---
name: shadcn-ui
description: >
  Build, theme, and customize accessible React interfaces with shadcn/ui
  (Radix UI, Base UI, or React Aria primitives), Tailwind CSS, CVA, and cn().
  Load when the project uses shadcn/ui or components.json.
---

# shadcn/ui

## When to Invoke
- The repository has `components.json`, `components/ui/`, or `lib/utils` (`cn()`), or the user asks to build/theme with shadcn/ui (including via `shadcn` MCP).

## When Not to Invoke
- Non-React stacks (Vue, Svelte, Astro, Angular, static HTML) or bespoke React projects that do not use shadcn/ui.

## Primitive & Setup Discipline

- **Detect the base primitive layer first**: shadcn CLI 4 supports **Radix UI**, **Base UI**, and **React Aria** (`components.json` / `package.json`). Match the repository's existing primitive layer; never mix Radix and Base UI popovers/dialogs on one surface.
- **Keep `components/ui/` pure**: Do not bake business logic, API calls, or one-off marketing styles into `components/ui/*`. Compose domain wrappers in `components/` that import from `@/components/ui/*`.
- **Use `cn()` everywhere**: Merge `className` overrides through `cn(...)` (`clsx` + `tailwind-merge`) and define component variants with `class-variance-authority` (CVA).
- **Verify setup hygiene**: Confirm `@/*` path alias in `tsconfig.json` / `vite.config.ts`, CSS variables in global CSS (`:root` + `.dark`), and `lib/utils.ts` exporting `cn`.
- **Use `shadcn` MCP when available**: Query `list_components`, `get_component`, `get_component_demo`, `list_blocks`, and `search_items_in_registries` instead of guessing component APIs or outdated v1 prop names.

## Visual Styles & Token Mapping

Choose a deliberate preset or re-theme every token rather than shipping uncustomized default shadcn cards:

| Visual Style | Density & Geometry | Best Fit |
|---|---|---|
| `default` / `Vega` | Balanced padding, soft radius | General product UI |
| `new-york` | Slightly tighter controls, crisp hairlines | Refined B2B dashboards |
| `Nova` / `Mira` | Compact padding, higher data density | Operational tools, admin tables |
| `Maia` | Generous spacing, softer corners | Consumer apps, calm workspaces |
| `Lyra` | Boxy, sharp corners, mono-friendly | Developer tools, Swiss/brutalist UI |

### Token Collision Warning
- shadcn reserves `--background`, `--foreground`, `--card`, `--popover`, `--primary`, `--secondary`, `--muted`, `--accent`, `--destructive`, `--border`, `--input`, and `--ring`.
- In shadcn, `--accent` is the **hover/subtle highlight fill**, NOT the primary brand CTA colour (`--primary` is the brand action fill). Map brand tokens explicitly so `--color-accent` from an external design system does not accidentally paint every dropdown hover state neon.
- Reject uncalibrated default focus rings or `outline-none` overrides; ensure `--ring` meets `>= 3:1` contrast against both `--background` and `--card` in light and dark modes.

## Motion & Trigger-Origin Rules for Primitives

- **Anchor transform origin to the trigger**:
  - Base UI: `transform-origin: var(--transform-origin)` + `[data-ending-style]` for exit animations.
  - Radix UI: `transform-origin: var(--radix-popover-content-transform-origin)` (or matching `--radix-*-content-transform-origin`).
- **High-frequency menus**: Context menus and `cmdk` command palettes open **instantly** (no entrance delay) and animate **close only** (`150ms ease-out`, `scale: 0.99`, `opacity: 0`).
- **Dialogs, Sheets & Drawers**: Use `overscroll-behavior: contain` on scrollable content, trap focus, close on `Escape`, and restore focus to the trigger. Avoid `hover:scale-105` on cards.
- **RTL support**: Run `npx shadcn@latest migrate rtl` or author logical spacing (`ms-*`, `ps-*`, `text-start`) directly.

## Pattern Standards
- **Forms**: Pair `react-hook-form` + `zod` + `@hookform/resolvers` with semantic `<FormLabel>`, `<FormDescription>`, and `<FormMessage>` (`aria-invalid` + `aria-describedby`). Never pre-disable submit buttons before submit validation; keep label visible beside a spinner with `aria-disabled="true"` in flight.
- **Tables**: Build filterable/sortable tables with `@tanstack/react-table` over semantic `<table>` elements (never div-only faux tables) with `tabular-nums` and right-aligned numeric columns.
- **Toasts**: Use `sonner` for concise status feedback; persist error/action toasts until dismissed, and include `Undo` for reversible destructive actions rather than forcing a confirmation modal.
