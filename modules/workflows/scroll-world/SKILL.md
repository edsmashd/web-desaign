---
name: scroll-world
description: >
  Build a pre-rendered AI-video scroll-scrubbed 3D diorama or architectural
  fly-through landing page with frame-identical video seams, native 9:16 mobile
  chains, Blob-URL seekability, cubic dwell pacing, and reduced-motion static
  fallbacks. Load only for cinematic scroll-scrubbed video landings.
---

# Scroll-World Cinematic Landing Pages

## When to Invoke
- The user specifically wants a continuous scroll-scrubbed 3D diorama or architectural "fly-through" landing page driven by pre-rendered AI video clips (`video.currentTime` mapped to scroll position) rather than real-time Three.js/WebGL.

## When Not to Invoke
- Standard company websites, SaaS marketing sites with forms/pricing/FAQs/docs, low-bandwidth/strict-budget sites (`<= 3 MB`), or projects without budget/time for multi-clip AI video generation.

## Scope Exception & Upfront Disclosure
This format intentionally overrides `SKILL.md`'s standard document-flow and `3 MB` transfer budgets: it mounts a fixed full-bleed `<video>` canvas driven by a scroll spacer (`~8 MB/clip`, lazy-loaded via Blob URLs within `±1.6vh`). **Before generating any media, disclose expected clip count, generation latency (15–60+ min), and real API spend** (`N` stills + `N` or `2N-1` videos, `×2` if native mobile is enabled, plus `~15%` re-roll headroom) and obtain explicit user approval.

## Mandatory Discovery Interview

Lock 7 parameters before generating a single frame:
1. **Subject**: Open prose description of the brand, product, or space.
2. **Brand kit**: 4–6 named hex colours, display name, and tone.
3. **Art direction (Shared Verbatim Style Preamble)**: Choose one style and reuse its exact wording verbatim in every still prompt (`"No text, no letters, no numbers, no logos"`):
   - *Clay Diorama* (isometric floating rounded matte-clay island on solid bg + soft contact shadow, tilt-shift miniature)
   - *Flat Papercraft* (layered matte cardstock, die-cut edges)
   - *Glossy Toy* (smooth vinyl figurine, soft rim light)
   - *Claymation* (handmade plasticine, softbox light)
   - *Neon Night* (nocturnal miniature, warm interior glow, reflective ground)
   - *Photoreal Architectural* (full-bleed golden-hour wide-angle interior/exterior photography; no floating island, no knockout, dark bg, never pass `--image` reference or rooms clone)
4. **Camera architecture**:
   - **Architecture A — Continuous Walkthrough** (default for photoreal/grounded scenes): `N` forward legs, zero connectors. Leg `0` starts from scene-0 still; leg `i` starts from leg `i-1`'s **actual extracted last frame** with **NO `--end-image`**. Include the **Motion-Handoff Contract** in every leg prompt: begin *"Continue the same slow, steady forward glide"* and end *"In the final second, settle back into a slow, steady forward glide toward [next destination]"*. Mid-leg expressive moves (half-orbit, crane-up, low lateral track, push-in + ease back, rise-and-swoop) stay smooth inside a single render. Eyeball every leg's last frame before chaining the next.
   - **Locked Isometric Glide** (calmest, cheapest re-rolls): Arch A + *"keeps exactly the same high isometric angle throughout — no rotation, no orbit, no tilt"*.
   - **Architecture B — Fly Through the World** (default for floating dioramas): `N` dive-in clips (`8–10s`) + `N-1` aerial pull-out connectors (`5s`) = `2N-1` clips.
5. **Journey (`5–7` ordered scenes)**: Value-chain progression ending on hero product + CTA. Per-section copy caps: `eyebrow` 2–4 words, `title` 3–6 words, `body` 1 plain-spoken sentence, `tags` 0–3 proof chips.
6. **Native mobile version (`~2×` cost)**: Ask explicitly. **"Yes" = full native 9:16 portrait chain** (1080×1920 portrait canvases -> 9:16 dives + 9:16 connectors frame-locked to 9:16 frames -> `scale=720:-2 -g 4 -crf 23` `-m.mp4` + `stillMobile` WebP posters). Never silently ship centre-cropped 16:9 as a mobile build without user sign-off.
7. **Backend & budget confirmation**: State exact estimated cost before running.

## The Frame-Identical Seam Law & Vendor-Neutral Backend Contract

- **Hard backend requirement**: Every video model in the chain MUST support explicit **start-frame locking (`--start-image` / `first_frame`)**, and Architecture B connectors MUST also support **end-frame locking (`--end-image` / `last_frame`)**. Reference-only video models are disqualified.
- **One video model & one still generator for the entire chain**: Never mix still generators (causes warmth/style drift) or video models mid-chain (causes grain/color pops).
- **Qualification probe for any new/updated video endpoint**: Run 2 cheap low-res probes first: (1) `prompt + first_frame` must match frame 0 at `>= ~30 dB` PSNR and match advertised cost; (2) `first_frame + last_frame` must land cleanly on the target composition.
- **Actual rendered frames only for seams (never original stills)**:
  - `connector_i.start = last frame of dive_i.mp4`: `ffmpeg -sseof -0.15 -i dive_i.mp4 -frames:v 1 -q:v 2`
  - `connector_i.end = first frame of dive_{i+1}.mp4`: `ffmpeg -ss 0 -i dive_{i+1}.mp4 -frames:v 1 -q:v 2`
- **Backend hygiene**: When using pay-per-clip CLIs (such as Monid Seedance 2.0 or equivalent Fal/API backends), pass image URLs (not rejected base64), disable generated audio (`generate_audio: false`), pass explicit `16:9` or `9:16` ratio, download outputs immediately before signed URLs expire, and inspect actual per-clip cost.
- **Content-filter false positives**: On empty interiors/pools/bars, re-roll 2–3×, add *"empty, unoccupied, no people, no figures, architectural, tasteful"*, or allow a direct crossfade (`connector: null`) if a single connector remains blocked.

## Scrubbing Encode & Engine Invariants

- **Never rely on HTTP byte-range seeking**: Static hosts often report `seekable=[0,0]` and freeze at frame 0. Fetch each clip as a **`Blob`** -> `URL.createObjectURL(blob)` inside a `±1.6vh` lazy window so every frame is 100% locally seekable.
- **Desktop encode** (native res, no upscaling/downscaling):
  `ffmpeg -i in.mp4 -an -vf "unsharp=5:5:0.8:5:5:0.0" -c:v libx264 -preset slow -crf 20 -pix_fmt yuv420p -g 8 -keyint_min 8 -sc_threshold 0 -movflags +faststart out.mp4`
- **Mobile encode** (`-g 4` halves phone decoder seek work; tighten to `-g 2`/`-g 1` if choppy):
  `ffmpeg -i in-9x16.mp4 -an -vf "scale=720:-2" -c:v libx264 -preset slow -crf 23 -pix_fmt yuv420p -g 4 -keyint_min 4 -sc_threshold 0 -movflags +faststart out-m.mp4`
- **Pacing & UI Chrome**:
  - Use cubic dwell remapping (`lingerEase`, `linger <= 0.6`) preserving `f(0)=0` and `f(1)=1` so seams stay exact while motion lingers mid-scene as copy peaks.
  - Pair short crossfades (`0.08–0.12 vh`) across seams to mask minor end-frame prop shimmer.
  - Override default chrome tokens (`--sw-bg`, `--sw-ink`, `--sw-accent`, brand display/body fonts — never ship uncustomized system fonts or lavender defaults); add high-contrast scrim behind left/bottom copy (`>= 4.5:1`), disable decorative particles on mobile, ignore height-only URL-bar `resize` events on `pointer: coarse`, and prime iOS Safari via muted `play()->pause()` on first touch while keeping the WebP poster visible until `seeked`.
- **Mandatory `prefers-reduced-motion` fallback**: Load **zero video** and **zero particles**; cross-dissolve high-resolution WebP scene stills cleanly.

## Headless Browser Seam QA
1. Capture frames immediately before and after every seam — **judge by visual composition, not raw PSNR** (clean 1080p seams can read `18–25 dB` from fine grain shimmer).
2. Assert `video.seekable.end(0) > 0`, `currentTime` tracks scroll smoothly, and zero console errors.
3. On mobile builds, test fast-flick scrolling under `4–6×` CPU throttling, verify portrait dimensions (`videoWidth < videoHeight`) + matching `stillMobile`, verify URL-bar collapse causes zero scroll jump, and verify `prefers-reduced-motion` skips all video requests.
