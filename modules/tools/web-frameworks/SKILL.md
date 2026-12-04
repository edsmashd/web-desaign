---
name: web-frameworks
description: >
  Apply website-design craft in Vue 3 / Nuxt 4 / Nuxt UI, Svelte 5, Astro 7,
  Angular 19–22, Laravel 13 (Blade/Livewire/Inertia), and Three.js WebGL scenes.
  Load when the repository uses one of these frameworks instead of React.
---

# Web Frameworks & Three.js

## When to Invoke
- The project uses Vue 3, Nuxt 4 / Nuxt UI, Svelte 5, Astro 7, Angular 19–22, Laravel 13, or Three.js.

## When Not to Invoke
- React, Next.js, or plain static HTML projects (use `react-and-nextjs` or `SKILL.md` directly).

## General Rule
Detect the installed framework and exact major version from `package.json`, `composer.json`, or `angular.json` first. Match the repository's generation; never mix legacy syntax into a modern codebase (e.g., Svelte 4 `export let` inside Svelte 5 runes, or Vue Options API inside `<script setup>`).

## Vue 3.5 / Nuxt 4 / Nuxt UI 4
- Author components with `<script setup lang="ts">`, `defineProps<...>()`, and `defineModel()`.
- Keep semantic tokens in global CSS (`assets/css/main.css` / `nuxt.config.ts`) and respect Nuxt UI's semantic slot/variant system rather than overriding internal classes with `!important`.
- Keep `<style scoped>` clean of literal hex values; reference `:root` / `@theme` custom properties.
- Use Nuxt `<NuxtLink>`, `<NuxtImg>` (explicit dimensions to keep CLS `< 0.1`), and server-rendered data (`useAsyncData` / `useFetch`) to prevent hydration shifts.

## Svelte 5 / SvelteKit
- Use **Svelte 5 runes** (`$state`, `$derived`, `$props`, `$effect`) exclusively in Svelte 5 codebases. Do not mix legacy `export let` / `$:` reactive statements unless the repository explicitly runs Svelte 4.
- Keep effects minimal; compute derived UI state with `$derived` instead of mutating state inside `$effect`.
- Bind design tokens in `src/app.css` and share layout chrome in `+layout.svelte`. Preserve Svelte's scoped CSS encapsulation without breaking theme variable inheritance.

## Astro 7
- Default to **zero client JavaScript**. Ship static HTML/CSS for marketing sections, prose, navigation, and SVG figures.
- Hydrate interactive islands selectively (`client:visible` for below-fold widgets, `client:idle` for non-critical controls, `client:load` only for above-the-fold interactive primitives).
- Model structured copy, case studies, and documentation with Astro Content Collections (typed schemas) rather than hardcoded arrays.
- Use `<Image>` / `<Picture>` with explicit dimensions and `loading="eager"` on the LCP hero image (`loading="lazy"` below the fold only).

## Angular 19–22
- Use standalone components (`standalone: true` default), built-in control flow (`@if`, `@for` with `track`, `@switch`), and Signal APIs (`signal()`, `computed()`, `input()`, `output()`).
- Read `angular.json` and global styles to align with Angular Material M3 (`--mat-*` system tokens), PrimeNG (`providePrimeNG` / `@plugin 'tailwindcss-primeui'`), or Tailwind v4 `@theme`.
- Keep semantic HTML inside `.component.html` templates; bind `[attr.aria-invalid]`, `[attr.aria-describedby]`, and focus management cleanly without direct DOM hacks.

## Laravel 13 (Blade / Livewire / Inertia)
- Organize reusable UI into anonymous or class-based Blade components (`resources/views/components/`) accepting merged `$attributes->class(...)` so tokens and spacing stay consistent.
- In Livewire, keep loading indicators (`wire:loading`) layout-stable (no button width jumps), preserve form inputs on validation failure, and avoid polling intervals that steal focus or violate WCAG 2.2.2.
- In Inertia, apply React or Vue craft rules to page components while keeping route transitions accessible (update `<title>` and move focus to main heading on navigation).

## Three.js (WebGL Scenes)
- **Hard context cap**: Never mount more than **4 live WebGL contexts** simultaneously on a page; dispose geometries, materials, textures, and renderers on unmount (`dispose()`).
- **Visibility & lifecycle**: Pause `requestAnimationFrame` loops when the canvas leaves the viewport (`IntersectionObserver`) or `document.hidden` is true.
- **Accessibility & fallback**: Render a high-resolution static poster or crisp fallback when `prefers-reduced-motion: reduce` is active or WebGL fails to initialize. Never put critical copy solely inside a `<canvas>` without semantic HTML fallback.
- **Performance**: Cap `renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2))`, prefer instanced meshes for repeated geometry, keep shader fragments lean, and stay inside the page transfer budget (`references/quality-bar.md`).
