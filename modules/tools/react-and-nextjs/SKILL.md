---
name: react-and-nextjs
description: >
  Implement production React 19, Next.js 16 App Router, React+Vite dashboards,
  and motion/react animations with strict TypeScript props, zero hardcoded
  tokens, React performance hygiene, and physics-sound motion. Load for React
  or Next.js projects.
---

# React, Next.js & Motion

## When to Invoke
- Building or refining React 18/19, Next.js (App Router), React + Vite dashboards, TanStack Query/Table interfaces, or `motion/react` (`framer-motion`) interactions.

## When Not to Invoke
- Static HTML, Vue, Svelte, Astro, Angular, or Laravel projects.

## Component & TypeScript Architecture

- **Strict `Props` contract**: Every component and page declares an explicit `Readonly` `[Name]Props` interface or type alias (no `any`).
- **Separation of concerns**: Keep UI components in `src/components/`, stateful logic/handlers in `src/hooks/`, and structured data/fixtures in `src/data/` rather than stuffing static arrays inline inside JSX.
- **Zero hardcoded hex in `className`**: Route every colour through CSS variables or Tailwind theme tokens — even inside ternaries, template literals, and `cn(...)` calls.
- **Navigation completeness**: Wire every internal link through Next.js `<Link>` or React Router `<Link>` (never leave dead `href="#"`). Always make the top-bar brand mark/title link to `/` so desktop users are never stranded when mobile bottom nav is hidden (`md:hidden`). Derive active states from `usePathname()` / `useLocation()`.
- **Dark mode switching**: Always pair colour tokens with dark variants, and when using `next-themes`, pass `disableTransitionOnChange` (or inject temporary `transition: none !important` flushed across double `requestAnimationFrame`) to eliminate cross-theme colour lag.

## Next.js App Router & React Performance

- **Server-first boundaries**: Keep layouts, pages, and static data fetching in Server Components; push `"use client"` down to the smallest interactive leaf (forms, dialogs, motion wrappers, tabs).
- **Eliminate async waterfalls**: Fetch independent data in parallel (`Promise.all`) and stream slow panels with `<Suspense>` + `aria-busy` skeleton states matching final geometry to keep CLS `< 0.1`.
- **Keep client bundles lean**: Dynamically import heavy charts, editors, or WebGL canvases (`next/dynamic` or `React.lazy`); never import entire icon packs or barrel files when direct imports are available.
- **Prevent needless rerenders**: Derive computed values during render instead of syncing state in `useEffect`. Never store high-frequency drag/scroll offsets in React state (use `MotionValue` or cross-threshold discrete state `0 | 1 | 2`).
- **Virtualize large lists**: Virtualize tables or feeds past `50+` rendered rows.
- **Dashboards & Web3 data**: Isolate data/wallet providers (`TanStack Query`, `ethers v6` / `viem`/`wagmi`), batch reads, format units deterministically (`formatUnits` + `Intl.NumberFormat` + `tabular-nums`), surface plain-language errors, and expose only public `VITE_*` / `NEXT_PUBLIC_*` RPC variables.

## `motion/react` Craft Rules

- **Bundle hygiene**: Wrap apps in `<LazyMotion features={domAnimation}>` (or `domMax` **only** when using `layoutId` or `drag` — both silently fail under `domAnimation`) and import `m` from `motion/react-m`. Never mix `LazyMotion` with direct `motion` imports.
- **Zero-bounce springs**: Default physical springs to `{ type: "spring", duration: 0.3 | 0.4 | 0.45, bounce: 0 }` (share via `<MotionConfig>`). Never use springs for opacity or colour changes.
- **First-render suppression**: Pass `<AnimatePresence initial={false}>` around state swaps, toggles, tabs, and icons so they do not animate on mount. Omit `initial={false}` only for deliberate page-load entrances.
- **Contextual icon cross-fade**: Render inside an `inline-flex` wrapper with `<AnimatePresence initial={false} mode="popLayout">`, animating `scale: 0.25 -> 1`, `opacity: 0 -> 1`, `filter: blur(4px) -> blur(0px)` over `{ type: "spring", duration: 0.3, bounce: 0 }`. Drop scale and blur when `useReducedMotion()` is true. (If no other Motion exists in the project, do not install Motion just for icon swaps — stack both icons in `[grid-area:1/1]` with CSS transitions.)
- **Shared `layoutId` discipline**: Keep `layoutId` unique per pair (scoped by item ID or tab-group ID); omit `initial`/`exit` on `layoutId` elements; place differing interpolated properties (`borderRadius`) inside `animate`, not CSS classes.
- **Measured dynamic height**: Never animate `height: "auto"` on swapping children. Attach a `ResizeObserver` ref to an **inner wrapper** (using `offsetHeight` rather than `getBoundingClientRect`, which skews under ancestor scale), animate the outer container to the measured height, and provide an initial height so frame 1 does not snap from `0`.
- **Snapping drag**: Clip outer track with `overflow: clip`, set `drag="x"`, `dragConstraints`, `dragElastic={0.05}`, `dragMomentum={false}`, commit threshold at half snap distance, and mark hidden revealed actions `inert`.
- **Reduced motion completeness**: `<MotionConfig reducedMotion="user">` disables transforms and layout animations, **not** `filter: blur()`. Always branch blur animations explicitly on `useReducedMotion()`.

## Verification
- Run `npm run typecheck`, `npm run lint`, and `npm run build` (`tsc --noEmit`).
- Inspect rendered routes in Chromium at desktop and mobile widths, verify zero hydration mismatches, zero console errors, and test interactive/slow-motion transitions (`duration * 10` for JS Motion checks).
