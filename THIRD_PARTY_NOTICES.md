<!--
SPDX-License-Identifier: MIT
SPDX-FileCopyrightText: 2026 OpenTea Developers
-->

# Third-party notices

This file lists what the repository carries that the project did not write, apart from the libraries a build downloads
(those are in [DEPENDENCIES.md](./DEPENDENCIES.md), which `scripts/check-dependencies-doc.py` keeps in step with the
manifests), and what it deliberately does not carry. Every group says what it is, where it comes from, its licence, and why
carrying it is allowed. Where the repository does not record where something came from, this file says so instead of guessing.

There is **no vendored third-party source code** in the tree: no `vendor/` directory, no copied library, no minified script.
Libraries are always fetched at build time from their registry. Lock files exist for npm (`apps/web/package-lock.json`, the only npm manifest with dependencies), Dart (`apps/hub-mobile/pubspec.lock`) and Go (`go.sum`). Python (`requirements*.txt`) pins direct dependencies with `==` only, without hashes or transitive pins; NuGet (`*.csproj`) and Gradle (`apps/staff-mobile/gradle/libs.versions.toml`) pin versions in the manifest and have no lock file.

## 1. Fonts

| Files | Source | Licence | Why it may be carried |
|-------|--------|---------|-----------------------|
| `apps/hub-mobile/assets/fonts` (TTF), `apps/web/src/app/fonts`, `docker/keycloak/themes/agrimarket/login/resources/fonts`, `miniapps/dragon-fruit/static/fonts` (the Regular, SemiBold and Bold files only, byte-identical to the `apps/web/src/app/fonts` ones), `site/assets/fonts` (woff2) | Be Vietnam Pro 1.002, Google Fonts `ofl/bevietnampro`; the site copy comes from the npm package `@fontsource/be-vietnam-pro` 5.3.0. The woff2 files were converted from the TTF files | OFL-1.1 | The SIL Open Font License allows redistribution and embedding with the licence text; each folder holds its `OFL.txt` (`OFL-1.1.txt` in `site`), and `LICENSES/OFL-1.1.txt` is the REUSE copy |

SHA-256 of the tracked font files, measured on 2026-12-07 with `shasum -a 256` (21 files, 14 distinct contents). The values let a reader
check that a copy was not changed after it entered the repository.

Comparison with the upstream files, made on 2026-12-07 (downloads kept outside the repository):

- The four TTF files of `apps/hub-mobile/assets/fonts` have the same SHA-256 as `BeVietnamPro-{Regular,Medium,SemiBold,Bold}.ttf`
  in `ofl/bevietnampro` of the `google/fonts` repository (branch `main` on that day).
- The six woff2 files of `site/assets/fonts` have the same SHA-256 as the files of the same name in the npm package
  `@fontsource/be-vietnam-pro` 5.3.0 (tarball SHA-1 `8f87de648ffc40576972aacfd698bbe9e6b189ea`, the value the npm registry publishes).
- The four distinct woff2 files of the web (11 tracked copies: web, Keycloak theme, `dragon-fruit`) were converted from those TTF files, so
  their bytes differ from the TTF by construction. Read with fontTools 4.69.1 and compared with the upstream TTF of the same weight: the
  same 527 glyphs in the same order, no glyph with a different outline or advance width, the same character map, the same version string
  (`Version 1.002; ttfautohint (v1.8.3)`); 14 tables are byte-identical, `head` differs (checksum and modification fields rewritten by the
  conversion) and the `DSIG` signature table is absent, as woff2 conversion drops it. No glyph was changed.

| File | SHA-256 |
|------|---------|
| `apps/hub-mobile/assets/fonts/BeVietnamPro-Regular.ttf` | `cd1ef6e9d7db28ad5cdb88a65ccbe693870e60d340b791f349d248342b4fe4c3` |
| `apps/hub-mobile/assets/fonts/BeVietnamPro-Medium.ttf` | `b60832bfa0fcd015158112c64d7e3fdad3b0c6287d1823f85a3103636e845268` |
| `apps/hub-mobile/assets/fonts/BeVietnamPro-SemiBold.ttf` | `bd8e27eb02720b9d91e59e4f10a90878643219f25ce6a8d9a4f06a8a88d3bb71` |
| `apps/hub-mobile/assets/fonts/BeVietnamPro-Bold.ttf` | `7f738fe5c43c8872807b20e2d30d42163618de8a4daf7f48a939adac32c16847` |
| `BeVietnamPro-Regular.woff2` (web, Keycloak theme, `dragon-fruit`: three identical copies) | `15e6c7036320b38bfce9509a658f93d32133384ae519a2a214843700437f25da` |
| `BeVietnamPro-Medium.woff2` (web, Keycloak theme: two identical copies) | `c4f44ec87d2a367a6a6b8e3147514c3a4ccd6e8015acdad6b19017f45245bdd4` |
| `BeVietnamPro-SemiBold.woff2` (web, Keycloak theme, `dragon-fruit`: three identical copies) | `832fd8193a771f80f0d230a56443d6bb944de5f6921bd647ab9568d9e5a9738b` |
| `BeVietnamPro-Bold.woff2` (web, Keycloak theme, `dragon-fruit`: three identical copies) | `67b58bb283a81620377c5535bb98764dbd2fcb597e022aa31e48580379dadc00` |
| `site/assets/fonts/be-vietnam-pro-latin-400-normal.woff2` | `03d1b589cff172e1a670b3573e731d3380bc326f80cf83b0d3504e3188e2e074` |
| `site/assets/fonts/be-vietnam-pro-latin-600-normal.woff2` | `9503dec2a7c532c8331e9600bcafea287a4fd208573b8668d85ab8d8de1863c7` |
| `site/assets/fonts/be-vietnam-pro-latin-700-normal.woff2` | `a193dd87699bd2e18ddf72dc271493ea82a23dad9f5c334d9f2a257b1e05fc30` |
| `site/assets/fonts/be-vietnam-pro-vietnamese-400-normal.woff2` | `dc085e2fba3414e5c5bf1e6172f921a9f81c5859946a4ed3d63c1e470d96a9e2` |
| `site/assets/fonts/be-vietnam-pro-vietnamese-600-normal.woff2` | `97658c6f9a384f29a3005c3d96e2a0d1c810192cf68979071c290f5a377a9f99` |
| `site/assets/fonts/be-vietnam-pro-vietnamese-700-normal.woff2` | `4f58af2d1c3e28a9ba14c51c82db2751d78344b75bdcb34de24a1031ebe59da6` |

## 2. Gradle wrapper (`apps/staff-mobile/gradle/wrapper`)

No Gradle binary is tracked. Up to release 2.1.0 the repository carried `gradle-wrapper.jar` (the unmodified wrapper of Gradle 8.14,
SHA-256 `7d3a4ac4de1c32b59bc6a4eb8ecb8e612ccd0cf1ae1e99f66902da64df296172`, equal to the value Gradle publishes), `gradlew` and
`gradlew.bat`, while the properties file asked for the 9.9.0 distribution. The three files were removed: a person who builds the app
installs Gradle and runs `gradle wrapper`, which writes them again (`apps/staff-mobile/README.md`, "Build from source"); they are
listed in `apps/staff-mobile/.gitignore`. CI (job "Validate Scripts & Structure") fails if a wrapper jar is tracked again.

| File | Source | Licence | Why it may be carried |
|------|--------|---------|-----------------------|
| `gradle-wrapper.properties` | Written by Gradle's `wrapper` task; names the Gradle version to use (9.9.0) | Apache-2.0 (Gradle Inc. and the Gradle authors), stated in the file | A seven-line configuration file, no program code |

`apps/hub-mobile/android/gradle/wrapper/` holds only its properties file too (Gradle 8.14, `-all` distribution).

## 3. Flutter and Android template files (`apps/hub-mobile`)

| Files | Source | Licence | Why it may be carried |
|-------|--------|---------|-----------------------|
| `android/**` (Gradle Kotlin scripts, `MainActivity.kt`, manifests, resources), `.metadata`, `analysis_options.yaml` | Generated by `flutter create` (Flutter 3.41.7) and then edited by the project | BSD-3-Clause (The Flutter Authors), stated inside each file that can hold a comment; `REUSE.toml` for `android/.gitignore` and `.metadata` | The template is meant to be copied into apps; the licence allows it with the notice |

The `ios/` folder of the template (Xcode project, storyboards, the Flutter-logo icons and launch images) is no longer tracked: the iOS
target was never built, and building it needs Xcode. `apps/hub-mobile/README.md` ("Bản iOS") says how to create it again; its last state
is at tag `v2.1.0`. The five Android launcher icons (`android/app/src/main/res/mipmap-*/ic_launcher.png`) were the template's
Flutter logo, a Google trademark; they are now the project's own mark, resized from `apps/web/public/icon-512x512.png`.

## 4. Images, videos, screenshots, drawings and documents

Every tracked file whose name ends in an image, video, audio, font, archive, office, PDF, jar, model or database extension
(`png jpg jpeg gif webp ico icns svg woff woff2 ttf otf eot jar zip gz tgz tar 7z mp4 webm mov mp3 wav ogg onnx keras h5 bin pdf xls xlsx doc docx ppt pptx so dll exe pfx apk ipa bmp tif tiff avif heic db sqlite parquet`)
falls under exactly one group below. At the time of writing there are **206** such files. To re-count a group, list them with
`git ls-files | grep -iE '\.(<extensions above joined by |>)$'` and filter by the paths in the group's row.

| Group | Files | Count | What they are | Origin and licence |
|-------|-------|-------|---------------|--------------------|
| Fonts | section 1 | 21 | Be Vietnam Pro | OFL-1.1 |
| Generated demo products and clips | `apps/hub-mobile/assets/images/products/prod-01..05.jpg` (5), `apps/hub-mobile/assets/videos/short-1..12.mp4` and `short-1..12.jpg` (24) | 29 | Product pictures with invented packaging (brand "Trà Việt"), made with an image generator for this demo (`products/README.md`); the 12 slow-zoom clips and 12 first-frame posters in `apps/hub-mobile/assets/videos/` are deterministically generated from source by `python3 scripts/generate-project-media.py --videos` using `ffmpeg` (`videos/README.md`) | No third-party work is named as copied. The 24 clips and posters are derived via `ffmpeg` from the project-owned `products/prod-01..05.jpg` and procedural `hero.jpg`, `hero2.jpg`, and `dest.jpg` (`2026 OpenTea Developers`, MIT) |
| Marks and icons | `apps/web/public/icon-192x192.png`, `icon-512x512.png`, `opencoop-mark.svg`; `apps/web/public/workspace/*.svg` (4); `apps/staff-desktop/src/TeaStaff.Desktop/Assets` (`app.ico`, `logo.png`); `apps/tea-iot/src/TeaIot.App/Assets` (`app.ico`, `logo.png`); `apps/hub-mobile/android/app/src/main/res/mipmap-*/ic_launcher.png` (5, resized copies of `icon-512x512.png`) | 16 | Application icons and logos | Created for the project (commit history: "application icon", "logo"); no third-party origin recorded |
| Captures of the project's own screens | `apps/staff-desktop/docs/screenshots` (11), `apps/staff-mobile/docs/screenshots` (8), `apps/tea-iot/docs/screenshots` (1), `docs/screenshots/web` (6), `docs/masterplan/uiux-v1.0/previews` (31), `miniapps/*/store` (15), `site/og-image.png` (1) | 73 | Screenshots of the project's software with demo data (the six in `docs/screenshots/web` are captures of the project's own web interface, per pull request 335), and the 1280x640 social-sharing card of the site (project name, tagline and a drawn layer diagram; it has the same bytes as `docs/assets/social-preview.png`, blob `93373bdc`, and is counted here once more as a separate tracked file) | Produced by the project from its own software. Where a screen shows one of the illustrations listed under "Procedural illustrations", the illustration in it is deterministically generated from source by `scripts/generate-project-media.py` under MIT |
| Drawn diagrams | `docs/diagrams/platform-layers.svg`, `system-architecture.svg` (2); `docs/images/diagrams/*.gif` (7) | 9 | Architecture drawings: the two SVG files are text with no embedded raster image; the seven animated GIFs replaced earlier mermaid diagrams in the README (pull request 335) | Drawn for the project. The repository does not record which tool produced the GIFs |
| README banners and social preview | `docs/assets/readme-banner.png`, `readme-banner.svg`, `social-preview.png`, `social-preview.svg`; `docs/images/banner.png`, `banner-en.png` | 6 | Banner and social-preview images of the README | The log entry `docs/timelines/2026-12-06.md` "[17:07]" says the four `docs/assets` files come from a README kit supplied by the product owner; pull request 335 says `docs/images/banner*.png` combine the project's identity with a capture of its interface. The same pull request calls them the standard hero banner of the `HaUI-ImplSolution/DX-OS` project (1920x960); the repository does not record what that means for the origin of the picture. The tool that produced them is not recorded |
| Test and sample documents | `apps/web/src/__tests__/fixtures/pdf/text.pdf`, `scanned.pdf`; `apps/web/public/sample-certificate.pdf`; `miniapps/shrimp-farm/testdata/qr_vector.svg` | 4 | See section 5 | See section 5 |
| Planning spreadsheet | `docs/masterplan/v0.9/10-Delivery-Register.xlsx` | 1 | The delivery register of the Master Plan v0.9, added with the plan package (commit `f183a7cb0`) | Written by the project as part of the plan; no third-party source is named. Binary format: the same content is not kept as text |
| Procedural illustrations (`scripts/generate-project-media.py`) | `apps/hub-mobile/assets/images/hero.jpg`, `hero2.jpg`, `dest.jpg` (3); `apps/web/public/images/tea-hills-mist.jpg`, `tea-hills-rain.jpg`, `tea-hills-sunrise.jpg` (3); `apps/web/public/images/handbook/*.jpg` (4); `apps/web/public/images/officer/tour-*.jpg` (3); `apps/web/src/**/*.webp` (33) and `apps/web/src/components/features/bulletin/tea-shoot.jpg` (1), for example `app/manager/dashboard/tea-picker.webp`, `tea-panorama.webp`, `processing/workshop-roaster.webp`, `members/members-team.webp`, `components/features/schedule/harvest-landscape.webp` (three earlier unreferenced placeholders — `apps/web/public/images/auth-hills.jpg`, `apps/web/src/app/manager/dashboard/tea-terraces.webp`, `docker/keycloak/themes/agrimarket/login/resources/img/keycloak-bg.png` — were deleted) | 47 | Deterministic tea-hill landscapes, pest-sign diagrams and page header/card illustrations rendered from source by `python3 scripts/generate-project-media.py` (`Pillow 13.0.0`, zero external image input) | Generated deterministically from repository source by `scripts/generate-project-media.py`; copyright `2026 OpenTea Developers`, licensed under MIT (`REUSE.toml`) |

Counts: 21 + 29 + 16 + 73 + 9 + 4 + 1 + 47 + 6 = 206.

`REUSE.toml:7-11` labels every file that has no other annotation as MIT, `2026 OpenTea Developers`. For the generated product pictures that label is the repository default, not a statement of origin.

Not matched by the extension list but generated and tracked: `docs/masterplan/uiux-v1.0/prototype/index.html` is built from
`index.template.html`, `style.css` and `app.js` by `prototype/build.py` (one command, no third-party code); edit the sources,
not the built file.

## 5. Test fixtures and sample documents

`apps/web/src/__tests__/fixtures/pdf/text.pdf` and `scanned.pdf`, `apps/web/public/sample-certificate.pdf` and
`miniapps/shrimp-farm/testdata/qr_vector.svg` are small files made for the tests and the demo (the SVG is a QR code produced
by the plugin's own code). The tool that wrote the PDF files is not recorded. Nothing in the repository names a third-party source for their text.

## 6. Dependency manifests and lock files

`apps/web/package-lock.json`, `apps/hub-mobile/pubspec.lock`, `miniapps/*/go.sum`, `platform/outbox/go.sum`,
`apps/staff-mobile/gradle/libs.versions.toml` and the `*.csproj` files are written by npm, Flutter, Go and the project. They
list names, versions and hashes of third-party packages, not the packages themselves; the licences of those packages are in
`DEPENDENCIES.md` and in the lock files' own `license` fields. The `go.sum` files of `org-hrm` and `org-erp` have a
`go.sum.license` file because they cannot hold an SPDX header.

## 7. AI models and voices: not bundled

The model weights and the voice are not stored in Git or in a container image. `download-model.sh` and `download-model.ps1` fetch
them from the release `models-2026.11` and check every file against `models.sha256`; `ollama-init` pulls the pinned
`qwen2.5:0.5b`; `stt-init` downloads the Whisper ggml models from the `ggerganov/whisper.cpp` repository at one fixed commit and
checks their SHA-256. Small third-party text and configuration files that go with them **are** tracked; they are listed in the
second table.

| Not tracked (downloaded) | Licence | Attribution |
|--------------------------|---------|-------------|
| `leaf_disease_model.keras` (from ICTU-OpenAgri) | MIT | `ai-models/ATTRIBUTION.md`, `REUSE.toml` |
| `tea_leaf_model.keras` (trained by the project; derived from CC-BY-4.0 datasets and the Apache-2.0 MobileNetV2 ImageNet weights, which keep their attribution) | MIT (weights file) | `ai-models/ATTRIBUTION.md` |
| Piper voice `vi_VN-vais1000-medium.onnx` (rhasspy/piper-voices, VAIS-1000 corpus) | CC-BY-4.0 | `ai-models/ATTRIBUTION.md`, `REUSE.toml` |
| `qwen2.5:0.5b` | Apache-2.0 | `DEPENDENCIES.md` |
| Whisper ggml models | MIT | `DEPENDENCIES.md` |

| Tracked third-party file | Holder | Licence |
|--------------------------|--------|---------|
| `ai-models/class_names.txt` (list of the 46 disease classes, from `backend/ml_models/class_names.txt`) | CuongKenn and ICTU-OpenAgri Contributors (`ai-models/ATTRIBUTION.md`) | MIT |
| `piper-voices/vi_VN-vais1000-medium.onnx.json` (voice configuration) | Rhasspy contributors (piper-voices) and the VAIS-1000 corpus authors (`REUSE.toml`) | CC-BY-4.0 |

## 8. Other things deliberately not bundled

- **n8n** (`n8nio/n8n`) is licensed under the Sustainable Use License, which is source-available and not approved by the OSI.
  It runs only as a separate, optional, replaceable container that the stack talks to over HTTP. No n8n code is copied, linked or
  shipped in an image of this project, and the exported workflows in `workflows/` are the project's own JSON. See
  [ADR 0001](./docs/adr/0001-n8n-workflow-engine.md).
- **Container images pulled from their publishers** (Keycloak, APISIX, Hasura, SeaweedFS, ClamAV, Mosquitto, Ollama,
  Mattermost, whisper.cpp, Piper) are pulled at the pinned tag listed in `DEPENDENCIES.md`; the repository holds none of their
  files. The project's own ten images (`ghcr.io/maiychrus25/opencoop-dx-os-<service>`) are built from this repository and
  redistribute third-party GPL and LGPL components (PostGIS and its libraries in `postgres`, `psycopg-binary` in `scanner` and
  `dataops`, the Debian or Alpine base system in every image except `outbox`); see `docs/olp-2026/license-compliance.md`
  section 6. From 2.0.1 each image carries a notice of these components and the GPL and LGPL licence texts in
  `/usr/share/doc/opencoop-dx-os/` (source: `docker/image-notices/`).
- **External model APIs** (Anthropic Messages API, OpenAI Chat Completions API, Groq) are optional, paid and off by default. The
  agent calls Anthropic and OpenAI with the Python standard library. The web chatbot uses the npm package `openai` (Apache-2.0,
  a direct dependency of `apps/web`, `ChatbotUseCase.ts`) as the client for the Groq endpoint and also for the local model behind
  the core gateway. That client is pointed at Groq only when `GROQ_API_KEY` is set **and** `DXOS_EXTERNAL_LLM` is exactly `true`;
  otherwise it talks to the local model. No key is stored in the repository.
- **`@anthropic-ai/claude-code`** (proprietary) is installed into the optional `dxos-builder` image at build time only, when the
  operator asks for it; it is never committed.
- **Map and data web services** (Esri ArcGIS Online tiles and geocoding, OpenStreetMap Nominatim, Open-Meteo, the unpkg CDN, and,
  in the optional n8n workflows, exchangerate-api.com and the UN Comtrade API) are called at run time, by the user's browser or by the web server. No file of theirs is in the repository or in an
  image. The Esri services are proprietary and are used under Esri's terms with the attribution "Tiles © Esri". The table
  "External services" in `DEPENDENCIES.md` lists each one, where it is called and its terms.
- **Weather data** under `platform/demo/reference/*/weather.csv` is from Open-Meteo (CC-BY-4.0, attribution in each folder's `SOURCES.md`).

## 9. Software bill of materials

`scripts/sbom.sh` writes an SPDX JSON bill of materials of the tracked source tree (and of any image named on its command
line) with a pinned Syft. The release workflow attaches `source.spdx.json` to GitHub Releases from 2.0.0 on; no release before 2.0.1 carries an image SBOM (51 releases listed on GitHub on 2026-12-07 at 02:28). From 2.0.1 it also attaches one SBOM per published image (`<service>.spdx.json`).
