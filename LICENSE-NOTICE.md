# Upstream Attribution & Licence Notices

This repository (`web-desaign`) is an original, independently written synthesis and modular meta-skill authored under the **MIT + NO CLAUDE License (MITNC-1.0)** (`LICENSE`, Copyright (c) 2026 Edward Ashdown). No upstream source files, scripts, binaries, or verbatim passages are redistributed wholesale here. All distilled design principles, workflows, and technical conventions cite and credit the ten upstream open-source design skill repositories below.

Each upstream project remains governed by its own licence. If you install or copy files directly from any upstream repository, follow that repository's licence and notices.

---

## Upstream Repositories & Authors

| # | Upstream Skill | Author / Copyright Holder | Repository | Pinned Commit | Upstream Licence |
|---:|---|---|---|---|---|
| 01 | **Hallmark** | Nutlope & Hallmark contributors (`Copyright (c) 2026 Hallmark contributors`) | https://github.com/Nutlope/hallmark | `04977e15f3dfd6ee4b74c887dac3eb52665d6c92` (`04977e1`, 2026-11-11) | MIT |
| 02 | **UI/UX Pro Max** | Next Level Builder (`Copyright (c) 2024 Next Level Builder`); sibling sub-skills authored by `claudekit` | https://github.com/nextlevelbuilder/ui-ux-pro-max-skill | `16ee3db4d23d249c57e95f25f0517ab1d80ffd1d` (`16ee3db`, 2026-12-04) | MIT *(note: `.claude/skills/ui-styling/LICENSE.txt` carries Apache-2.0; bundled `canvas-fonts/` carry SIL OFL 1.1)* |
| 03 | **Taste Skill** (`design-taste-frontend` v2.5.1) | Leonxlnx (`Copyright (c) 2026 Leonxlnx`) | https://github.com/Leonxlnx/taste-skill | `952435f63acece7d2fcb4b4d3c1786c1c43603e0` (`952435f`, 2026-11-27) | MIT |
| 04 | **Scroll World** (v0.8.0) | oso95 / cyw (`Copyright (c) 2026 cyw`) | https://github.com/oso95/scroll-world | `71cc36d3bb150248ae36a2c552f9cbf88802a79c` (`71cc36d`, 2026-07-29) | MIT |
| 05 | **Jakub's Skills** (`interfaces` v1.23.0) | Jakub Krehel (`Copyright (c) 2026 Jakub Krehel`) | https://github.com/jakubkrehel/skills | `672ae44ace6aaed65b86cbb1e2fd6fbea0e79578` (`672ae44`, 2026-11-19) | MIT |
| 06 | **Frontend Slides** (incl. Bold Template Pack) | Zara Zhang / `@zarazhangrui` (`Copyright (c) 2025 Zara Zhang`) | https://github.com/zarazhangrui/frontend-slides *(and `zarazhangrui/beautiful-html-templates`)* | `9906a34d640d2111f724544cbc50f7f130569ae1` (`9906a34`, 2026-06-24) | MIT |
| 07 | **Diagram Design** (v2.6.192) | Cathryn Lavery / LittleMight (`Copyright (c) 2025 Cathryn Lavery`) | https://github.com/cathrynlavery/diagram-design | `8a6398c954b61fd98e0a7cfbd4f384ec10e1b7d6` (`8a6398c`, 2026-12-02) | MIT |
| 08 | **Archify** (v3.3.4) | tt-a1i & Cocoon AI (`Copyright (c) 2026 tt-a1i (Archify)`, `Copyright (c) 2025 Cocoon AI`) | https://github.com/tt-a1i/archify *(originated from `Cocoon-AI/architecture-diagram-generator`)* | `3dccf81688933b5a019b2487c806ccf2c54e840b` (`3dccf81`, 2026-12-01) | Apache-2.0 *(historical MIT grant through commit `82c7e0f0` preserved in upstream `LICENSE-MIT`)* |
| 09 | **AI Website Cloner** (v0.6.2) | JCodesMore (`Copyright (c) 2025 JCodesMore`) | https://github.com/JCodesMore/ai-website-cloner-template | `14085f8ba2a15b5e7f509c78dfc4017dbbfced6d` (`14085f8`, 2026-11-26) | MIT |
| 10 | **Google Stitch Skills** (v1.0.0) | Google LLC / `google-labs-code` (`Copyright 2026 Google LLC`) | https://github.com/google-labs-code/stitch-skills | `74b8bcf98757c27ba6038f08e79ce5c901c11f71` (`74b8bcf`, 2026-12-03) | Apache-2.0 |

Curation credit: The initial ten-skill reading list was compiled by Nona (`@Nona_xai`, https://x.com/Nona_xai/status/2128508139502972993).

---

## Preserved Upstream Notices & Trademark Disclaimers

### Archify (`NOTICE` Preservation)
Per Apache License 2.0 §4(d), the attribution notice from `tt-a1i/archify` is preserved below:

> Archify  
> Copyright (c) 2026 tt-a1i (Archify)  
> Copyright (c) 2025 Cocoon AI  
> Archify is distributed under the Apache License, Version 2.0, except where a file, package manifest, or third-party notice specifies otherwise. Historical contributions received under the MIT License through commit `82c7e0f089a02a4d514714adf37dc2061682da5f` remain available under MIT. Archify originated from `https://github.com/Cocoon-AI/architecture-diagram-generator`.

### Google Stitch Skills (Apache-2.0 & Trademark Notice)
- Concepts in `modules/tools/google-stitch/SKILL.md` and related modules cite `google-labs-code/stitch-skills` (Copyright 2026 Google LLC, licensed under Apache License 2.0, http://www.apache.org/licenses/LICENSE-2.0).
- Google and Stitch are trademarks of Google LLC. This repository is an independent open-source project and is not affiliated with, endorsed by, or officially supported by Google LLC.

### Third-Party Asset & Ecosystem Caveats Noted in Upstream Repos
This meta-skill bundles **zero** third-party font binaries, icon packs, or stock photos. If you fetch assets using upstream workflows, observe these licensing constraints documented in the upstream bundles:
- **Photography**: Hallmark and Taste Skill use Wikimedia Commons (CC0, Public Domain, CC BY, CC BY-SA) and require crediting authors and licences in the footer or `credits.html`. Unsplash, Pexels, and Pixabay terms restrict automated AI-driven image selection.
- **Icons**: Lucide (ISC), Phosphor (MIT), Tabler Icons (MIT), and gilbarbara/logos (CC0) are safe defaults for UI icons. Simple Icons is CC0 as a collection, **but individual brand marks carry separate licences and trademark rights** (notably Vue.js `CC-BY-NC-SA-4.0`, Rust `CC-BY-SA-4.0`, Jenkins `CC-BY-SA-3.0`, Angular `CC-BY-4.0` as documented in `08-archify/THIRD_PARTY_NOTICES.md`). Never bundle third-party brand trademarks as general UI assets without verifying terms.
- **Fonts**: Google Fonts and Fontshare families carry their own licences (primarily SIL OFL 1.1 or Apache-2.0). Check individual font licences before self-hosting binaries.
