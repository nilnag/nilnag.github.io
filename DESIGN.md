---
name: Nil Nag Studio Web
description: Dual-firing clay visual system for Nil Nag's honest $0.99 open-source app studio website.
colors:
  buff-ground: "#F3EAE0"
  buff-slip-slab: "#E8DDD0"
  buff-kiln-well: "#DDD0C0"
  buff-clay-border: "#CBBBA8"
  charred-earth-ink: "#1B1512"
  roasted-umber-muted: "#544840"
  fired-terracotta: "#8C3B08"
  fired-terracotta-deep: "#6E2D05"
  sunlit-kaolin: "#FFF9F2"
  onyina-jade-deep: "#0D5E43"
  burnished-kiln-ochre: "#754300"
  fired-laterite-red: "#9C1E19"
  blackware-ground: "#171412"
  blackware-slab: "#221D19"
  blackware-kiln-well: "#110E0D"
  blackware-clay-border: "#2E2722"
  warm-kaolin-chalk: "#F4EFE8"
  burnished-ash-muted: "#B5AAA0"
  kiln-terracotta-ochre: "#E89B54"
  kiln-terracotta-bright: "#F2AE6F"
  onyina-jade-bright: "#53CFA0"
  kiln-gold-caution: "#F0BC54"
  ember-coral-danger: "#FF857D"
  hc-paper-white: "#FFFFFF"
  hc-buff-surface: "#F6F1EB"
  hc-charred-ink: "#0A0706"
  hc-umber-border-muted: "#3A302A"
  hc-terracotta: "#6B2800"
  hc-terracotta-deep: "#4D1C00"
  hc-jade-deep: "#064A33"
  hc-ochre-caution: "#593100"
  hc-laterite-danger: "#7A100C"
  hc-obsidian-ground: "#080706"
  hc-obsidian-surface: "#12100E"
  hc-ash-muted: "#D8CFC7"
  hc-terracotta-bright: "#FFB673"
  hc-terracotta-glow: "#FFC996"
  hc-jade-bright: "#6EEBB8"
  hc-gold-caution: "#FFD170"
  hc-coral-danger: "#FFA39E"
typography:
  display:
    fontFamily: "Epilogue, -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif"
    fontSize: "3.4rem"
    fontWeight: 700
    lineHeight: 1.08
    letterSpacing: "-0.028em"
  headline:
    fontFamily: "Epilogue, -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif"
    fontSize: "2rem"
    fontWeight: 700
    lineHeight: 1.18
    letterSpacing: "-0.022em"
  title:
    fontFamily: "Epilogue, -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif"
    fontSize: "1.38rem"
    fontWeight: 700
    lineHeight: 1.24
    letterSpacing: "-0.015em"
  subhead:
    fontFamily: "Epilogue, -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif"
    fontSize: "1.08rem"
    fontWeight: 600
    lineHeight: 1.3
    letterSpacing: "-0.01em"
  lead:
    fontFamily: "Work Sans, -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif"
    fontSize: "1.14rem"
    fontWeight: 400
    lineHeight: 1.58
  body:
    fontFamily: "Work Sans, -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif"
    fontSize: "1rem"
    fontWeight: 400
    lineHeight: 1.62
  label:
    fontFamily: "Work Sans, -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif"
    fontSize: "0.9rem"
    fontWeight: 600
    lineHeight: 1.25
    fontFeature: "tnum"
  code:
    fontFamily: "ui-monospace, SF Mono, Menlo, Consolas, monospace"
    fontSize: "0.88rem"
    fontWeight: 400
    lineHeight: 1.4
rounded:
  code: "5px"
  badge: "6px"
  control: "8px"
  slab: "10px"
  icon: "13px"
spacing:
  xs: "6px"
  sm: "10px"
  md: "16px"
  lg: "24px"
  xl: "48px"
  xxl: "64px"
components:
  button-primary:
    backgroundColor: "{colors.fired-terracotta}"
    textColor: "{colors.sunlit-kaolin}"
    typography: "{typography.label}"
    rounded: "{rounded.control}"
    padding: "10px 20px"
    height: "44px"
  button-primary-hover:
    backgroundColor: "{colors.fired-terracotta-deep}"
    textColor: "{colors.sunlit-kaolin}"
  button-secondary:
    backgroundColor: "{colors.buff-slip-slab}"
    textColor: "{colors.charred-earth-ink}"
    typography: "{typography.label}"
    rounded: "{rounded.control}"
    padding: "10px 20px"
    height: "44px"
  button-secondary-hover:
    backgroundColor: "{colors.buff-kiln-well}"
    textColor: "{colors.charred-earth-ink}"
  clay-slab:
    backgroundColor: "{colors.buff-slip-slab}"
    textColor: "{colors.charred-earth-ink}"
    rounded: "{rounded.slab}"
    padding: "22px 24px"
  kiln-seal:
    backgroundColor: "{colors.buff-kiln-well}"
    textColor: "{colors.charred-earth-ink}"
    typography: "{typography.label}"
    rounded: "{rounded.control}"
    padding: "9px 14px"
  kiln-seal-jade:
    backgroundColor: "{colors.buff-kiln-well}"
    textColor: "{colors.onyina-jade-deep}"
    typography: "{typography.label}"
    rounded: "{rounded.badge}"
    padding: "5px 10px"
  nav-link:
    textColor: "{colors.roasted-umber-muted}"
    typography: "{typography.body}"
    padding: "8px 4px"
    height: "44px"
  ledger-table-wrap:
    backgroundColor: "{colors.buff-slip-slab}"
    textColor: "{colors.charred-earth-ink}"
    rounded: "{rounded.slab}"
    padding: "6px 12px"
---

# Design System: Nil Nag Studio Web

## Overview

**Creative North Star: "Anansi's Shattered Pot — Dual-Firing Clay"**

In the West African story of Anansi and the pot of wisdom, hoarded knowledge scatters into the public commons when the clay vessel shatters. Nil Nag translates that gesture into physical earthenware craft: one iron-bearing river clay body expressed across two honest kiln atmospheres. In daylight oxidation firing, oxygen turns the burnished mineral body into sun-baked buff slip and fired terracotta; in night reduction smudge firing, smothered embers transform the exact same clay body into velvety, dead-matte smoke-fired blackware.

Every surface feels hand-trimmed, pebble-burnished, and stamped directly with permanent maker seals rather than dressed in ephemeral SaaS marketing chrome. We reject cold blue-gray dark themes, glossy skeuomorphic plastic, neon glow halos, floating glassmorphism blurs, gradient headlines, kicker eyebrows above headings, and three-column SaaS feature-card grids. Tactility comes strictly from subtle pre-baked mineral speckle, fixed 135-degree top-left studio light, single-pixel arris catchlights, and shallow blind-embossed pottery arcs reserved exclusively for the homepage Persuade canvas.

On Read surfaces—financial ledgers, operating principles, recommended peers, privacy rules, and support answers—ornament steps completely aside so tabular numbers and plain-language facts command full visual quiet.

**Key Characteristics:**
- Dual-firing earthenware unity connecting Warm Sun-Baked Buff Slip (Light Mode) and Smoke-Fired Blackware (Dark Mode) as one physical object.
- Three strict non-nested elevation planes under fixed 135-degree top-left light: Ground (Plane 0), Raised Clay Slab (Plane +1), and Debossed Kiln Seal (Plane -1).
- Self-hosted variable Epilogue headings paired with Work Sans body copy and tabular-numeral data tables, served with zero JavaScript and zero external network requests.
- Embossed Radial Four-Shard Seal studio mark forming a chamfered octagon silhouette around an open diamond kiln core, paired with a dedicated tileless 32px adaptive header mark.
- Full WCAG AA contrast (>= 5.05:1 on planes, >= 4.58:1 across hero relief-arc strokes) in standard modes, flattening cleanly to WCAG AAA (>= 9.19:1) with 1.5px borders under Increase Contrast.

## Colors

The palette pairs warm iron-oxide earthenware neutrals—maintaining a strict Red > Green > Blue mineral warmth curve so light surfaces never turn chalky gray—with kiln-fired terracotta action accents, botanical Onyina Jade verification tones, and dedicated WCAG AAA Increase Contrast overrides.

### Primary
- **Fired Terracotta** (`#8C3B08` in Light, stepping to `#6E2D05` on hover; `#E89B54` in Dark, stepping to `#F2AE6F` on hover): Primary interactive accent for primary CTA buttons, inline text links, active navigation underlines, and 2.5px keyboard focus outlines.
- **High-Contrast Terracotta** (`#6B2800` in Increase Contrast Light, stepping to `#4D1C00` on hover with `#FFFFFF` label ink; `#FFB673` in Increase Contrast Dark, stepping to `#FFC996` on hover with `#080706` label ink): WCAG AAA interactive accent under `prefers-contrast: more`.
- **Sunlit Kaolin** (`#FFF9F2`): High-contrast warm label ink over Fired Terracotta primary buttons in standard Light Mode (paired with `#171412` blackware ink over `#E89B54` buttons in standard Dark Mode).

### Secondary
- **Deep Onyina Jade** (`#0D5E43` in Light; `#53CFA0` in Dark; `#064A33` in Increase Contrast Light; `#6EEBB8` in Increase Contrast Dark): Verification and ecosystem pigment reserved for honest pre-launch QA seals, balanced double-entry ledger badges, and Glovebook's sibling identity.

### Tertiary
- **Burnished Kiln Ochre / Kiln Gold** (`#754300` in Light; `#F0BC54` in Dark; `#593100` in Increase Contrast Light; `#FFD170` in Increase Contrast Dark): Caution and manual-gate status badges in the principles traceability matrix and watchtower tables.
- **Fired Laterite Red / Ember Coral** (`#9C1E19` in Light; `#FF857D` in Dark; `#7A100C` in Increase Contrast Light; `#FFA39E` in Increase Contrast Dark): Destructive or error state reserve token across studio diagnostics.

### Neutral
- **Sun-Baked Buff Ground & Smoke-Fired Blackware Ground** (`#F3EAE0` Light; `#171412` Dark): Plane 0 studio canvas carrying subtle 128px repeating matte mineral grain.
- **Hand-Trimmed Slip Slab & Charcoal Blackware Slab** (`#E8DDD0` Light; `#221D19` Dark): Plane +1 raised surface for app showcase slabs, proof cards, KPI tiles, and financial table wrappers.
- **Debossed Kiln-Seal Well** (`#DDD0C0` Light; `#110E0D` Dark): Plane -1 recessed surface strictly darker than Ground in both modes, reserved for pressed proof stamps, table headers, inline code pills, and advisory callouts.
- **Trimmed Clay Hairline** (`#CBBBA8` Light; `#2E2722` Dark): 1px structural edge defining slabs, wells, pledge dividers, and ledger rows.
- **Charred-Earth Ink & Warm Kaolin Chalk** (`#1B1512` Light; `#F4EFE8` Dark): Primary display and body foreground ink achieving >= 11.92:1 contrast across every plane.
- **Roasted Umber & Burnished Ash** (`#544840` Light; `#B5AAA0` Dark): Secondary supporting prose, table captions, and inactive navigation links achieving >= 5.83:1 contrast across every plane.
- **Increase Contrast Light Neutrals** (`#FFFFFF` Paper White ground and primary button ink, `#F6F1EB` Buff surface and well, `#0A0706` Charred ink, `#3A302A` Umber muted ink and 1.5px structural border): Flattened grain-free WCAG AAA daylight surfaces.
- **Increase Contrast Dark Neutrals** (`#080706` Obsidian ground and primary button ink, `#12100E` Obsidian surface and well, `#FFFFFF` pure white primary ink, `#D8CFC7` Ash muted ink, `#B5AAA0` 1.5px structural border): Flattened grain-free WCAG AAA dark surfaces.

### Named Rules

**The Dual-Firing Mineral Curve Rule.** Every Warm Light neutral plane must preserve a warm iron-bearing channel ordering (Red > Green > Blue) that deepens in terracotta saturation as surfaces step downward from Ground (`#F3EAE0`) to Raised Slab (`#E8DDD0`) to Debossed Well (`#DDD0C0`), preventing cold gray-beige drift.

**The Kiln-Atmosphere Contrast Floor Rule.** Every foreground ink and semantic accent must pass >= 5.0:1 contrast against all three elevation planes (`Ground`, `Slab`, and `Well`) and >= 4.5:1 across hero relief-arc strokes in standard Light and Dark modes, and flatten to >= 9.0:1 WCAG AAA contrast on solid surfaces (`#FFFFFF` / `#F6F1EB` Light; `#080706` / `#12100E` Dark) when `prefers-contrast: more` is active.

## Typography

**Display Font:** `Epilogue` (self-hosted variable `.woff2`, weights 600–700, SIL Open Font License 1.1) brings crisp architectural geometry and slightly incised terminals to headlines and studio wordmarks without serif nostalgia.
**Body & Data Font:** `Work Sans` (self-hosted variable `.woff2`, weights 400–600, SIL Open Font License 1.1) delivers calm plain-language legibility at 60–68ch measure and clean monospaced-width numerals via `font-variant-numeric: tabular-nums`.
**Code & Identifier Font:** System monospace (`ui-monospace, SF Mono, Menlo, Consolas, monospace`) is used strictly for literal file paths, CLI commands, and accounting or manifest identifiers (`PrivacyInfo.xcprivacy`, `CA92.1`)—never as a decorative UI costume.

### Hierarchy
- **Display (`h1`)** (700 weight, `clamp(2.35rem, 4.9vw, 3.4rem)`, line-height `1.08`, tracking `-0.028em`, max-width `17ch`): Top-level page commitment (`Honest apps. $0.99. Open source.`), balanced with `text-wrap: balance`.
- **Headline (`h2`)** (700 weight, `clamp(1.68rem, 2.9vw, 2rem)`, line-height `1.18`, tracking `-0.022em`): Major section divisions with generous top separation (`56px` above vs. `14px` below).
- **Title (`h3`)** (700 weight, `1.38rem`, line-height `1.24`, tracking `-0.015em`): App card titles (`Shrinkroll`, `Glovebook`) and User Letter primary headings (`>= 1.25x` step above subheads and body copy).
- **Subhead (`h4`)** (600 weight, `1.08rem`, line-height `1.3`, tracking `-0.01em`): Nested User Letter sub-sections.
- **Lead (`.lead`)** (400 weight, `1.14rem`, line-height `1.58`, max-width `60ch`): Opening plain-language summary directly beneath `h1`.
- **Body (`p`, `li`)** (400 weight, `1rem`, line-height `1.62`, max-width `68ch`): Long-form pledges, FAQs, privacy disclosures, and peer notes.
- **Label & Stamp (`.button`, `.kiln-seal`, `.tag`)** (500–600 weight, `0.78rem–0.96rem`, `tabular-nums`): Buttons, debossed proof seals, status pills, and ledger figures.

### Named Rules

**The Tabular Ledger Rule.** Financial data, ledger and comparison tables, KPI values, status badges, app metadata strips, and debossed kiln-seal stamps render with `font-variant-numeric: tabular-nums` so digits align cleanly across rows and counts, while display headings (`h1`–`h4`) and running body prose keep natural proportional numerals.

## Layout

Pages sit inside a centered `900px` maximum-width studio container (`.wrap`) with `24px` horizontal padding on desktop (`18px` below `720px`) and `76px` bottom breathing room.

- **Two-column Bento pairs (`.app-grid`, `.proof-grid`):** Equal `repeat(2, minmax(0, 1fr))` grids with `18px` gutters showcase the two pre-launch apps (aligned across rows via CSS `subgrid`) and the Open Books / 12 Peers proof split, collapsing cleanly to a single `1fr` column at `@media (max-width: 720px)`.
- **Hairline editorial lists (`.pledge-list`, `.faq-item`):** Long-form commitments use horizontal `1px` clay hairlines and a two-column title/body split (`minmax(180px, 225px) 1fr`) rather than repetitive card boxes.
- **Responsive ledger tables (`.table-wrap`):** Wide financial and peer-directory tables scroll horizontally inside an accessible rounded slab wrapper (`role="region"`, `tabindex="0"`, `aria-labelledby`, `overflow-x: auto`, `min-width: 600px` on inner `<table>`) so mobile viewports (`375px–390px`) never suffer horizontal page overflow.
- **Touch ergonomics:** Primary interactive link groups—navigation items, primary and secondary CTA buttons, card action links, `<summary>` disclosures, and footer links—enforce `>= 44×44px` minimum hit targets, while dense reference tables and inline CSV download rows provide generous row and link padding (`td a` vertical padding and `36px`-tall `.csv-links` anchors) for clean touch separation.

## Elevation & Depth

Depth models one physical clay slab lit from a fixed **135-degree top-left kiln window**. Instead of stacking multiple floating SaaS card layers, the system permits at most one raised step (`+1`) and one pressed step (`-1`) relative to the page ground (`0`).

- **Shadow Vocabulary:**
  - **Raised Clay Slab (`.clay-slab`, `.kpi-card`):** `inset 0 1px 0 var(--slab-catchlight), 0 2px 5px rgba(27, 21, 18, 0.08), 0 8px 18px -6px var(--slab-crease)` — pairs a crisp top inner catchlight with a soft downward umber/charcoal contact crease.
  - **Primary Terracotta Button (`.button`):** `inset 0 1px 0 rgba(255, 255, 255, 0.18), 0 2px 6px -1px var(--slab-crease)` — subtle top arris highlight with grounded contact shadow.
  - **Debossed Kiln Seal (`.kiln-seal`, `.callout`):** `inset 1px 1px 2px var(--well-top-crease), 0 1px 0 var(--well-bottom-lip)` — inverted 135-degree lighting with an inner top-left shadow crease and a 1px bottom rim catchlight so stamps appear pressed physically into damp clay.

### Named Rules

**The Non-Interactive Debossed Seal Rule.** Plane `-1` debossed wells (`.kiln-seal`) exist exclusively for immutable factual proof stamps (`$0.99 paid upfront`, `AGPL-3.0 source`, `Data Not Collected`, `Ready for TestFlight QA`) and never wrap clickable links or buttons; interactive surfaces always rise to Plane `+1`.

**The Zero-Relief Read Surface Rule.** Blind-embossed 7-ring radiating pottery arcs (`relief-buff-arcs.svg` and `relief-blackware-arcs.svg`) layer directly onto full-bleed `body.home-page` anchored `right top` (`620x620px`) exclusively on `index.html` at desktop widths (`min-width: 860px`), vanish below `860px` and under `prefers-contrast: more`, and never render on `Read`-mode pages (`finances.html`, `principles.html`, `recommended.html`, `mission.html`, `privacy.html`, `support.html`).

## Shapes

- **Trimmed ceramic slabs (`10px` radius):** Used on `.clay-slab` app cards, proof cards, `.kpi-card` tiles, `.callout` blocks, and `.table-wrap` ledger containers—soft enough to feel hand-trimmed with a wooden rib, crisp enough for financial tables.
- **Controls and pressed seals (`8px` radius; `6px` compact status seals):** Used on `.button` CTAs and `.kiln-seal` proof stamps so smaller elements maintain concentric visual harmony without turning into stadium pills.
- **App icon squircles (`13px` radius at `56x56px`):** Matches Apple's continuous-curve icon silhouette for `Shrinkroll` and `Glovebook` thumbnails.
- **Four-Shard chamfered octagon geometry:** The Nil Nag studio mark arranges four bevel-edged ceramic shards forming a chamfered octagon outer silhouette (broad flat N/S/E/W cardinal edges + 45-degree outer diagonals) separated by wide orthogonal fracture channels around an open 45-degree diamond core, adapting to a tileless `32x32px` two-plane mark (`mark-header.svg`) in the header and collapsing to a flat high-contrast chamfered-octagon silhouette at `16x16px` (`favicon.svg`).
- **Full perimeter borders (`1px solid`, `1.5px` in High Contrast):** Every container uses a complete four-sided clay hairline border—never one-sided left accent stripes.

## Components

### Primary Terracotta Button (`.button`)
Solid kiln-fired action control for primary page commitments (`Explore our apps`).
- **Shape & sizing:** `8px` corner radius, `10px 20px` padding, `44px` minimum height.
- **Color roles:** Fired Terracotta fill (`#8C3B08` Light / `#E89B54` Dark) with high-contrast label ink (`#FFF9F2` Light / `#171412` Dark).
- **States:** Transitions background, border, and shadow over `180ms cubic-bezier(0.22, 1, 0.36, 1)` (`transition: none` under `prefers-reduced-motion: reduce`); darkens to `#6E2D05` (Light) or brightens to `#F2AE6F` (Dark) on `:hover`; displays a `2.5px solid` terracotta `:focus-visible` outline at `3px` offset.

### Secondary Clay Outline Button (`.button.button-secondary`)
Calm companion action routing visitors to ethical peer alternatives (`Browse 12 fair peers`).
- **Shape & sizing:** `8px` corner radius, `10px 20px` padding, `44px` minimum height, `1px solid var(--clay-border)`.
- **Color roles:** Raised slab fill (`--bg-surface`) with primary ink (`--fg-ink`).
- **States:** Steps into `--bg-well` with a `--accent-primary` border on `:hover`; shares the `2.5px` `:focus-visible` ring.

### Raised Clay Slab Card (`.clay-slab`)
Primary Plane `+1` container for pre-launch app showcases (`Shrinkroll`, `Glovebook`) and homepage proof summaries (`Open Books`, `12 free, open & fair peers`).
- **Shape & anatomy:** `10px` radius, `22px 24px` padding (`20px` on mobile), `1px solid var(--clay-border)`, repeating `128px` matte mineral grain, top inner catchlight, and soft bottom contact shadow. Internal rows separate with flat `1px` hairlines rather than nested boxes.

### Debossed Kiln-Seal Stamp (`.kiln-seal`, `.kiln-seal-jade`, `.kiln-seal-ochre`, `.star-seal`)
Signature Plane `-1` factual maker's impression (`$0.99 paid upfront`, `AGPL-3.0 source`, `Data Not Collected`, `Ready for TestFlight QA`, `Coming soon`, and build-time GitHub star counts).
- **Shape & anatomy:** `8px` radius (`9px 14px` padding) with a `16x16px` monotone `1.4px`-stroke inline SVG icon for hero guarantees, or `6px` radius (`5px 10px` padding) in Onyina Jade (`--semantic-safe`) for pre-launch app QA stamps, Burnished Kiln Ochre (`--semantic-caution`) for `Coming soon` concept status stamps, and ink + terracotta star icon (`14x14px`) for `.star-seal` build-time star counts. Static and non-interactive by contract.

### Coming Soon Concept Card (`.concept-card`, `.star-vote-link`)
Dashed-border Plane `+1` variant of `.clay-slab` (`border-style: dashed; border-color: var(--concept-border)`) used in `#coming-soon` on `index.html` to visually distinguish unbuilt working concepts from pre-launch QA apps (`Shrinkroll`, `Glovebook`). `--concept-border` steps slightly higher-contrast than `--clay-border` (`#A8947D` Light / `#4A4038` Dark; reverts to `1.5px` `--clay-border` under `prefers-contrast: more`) so the dashed outline stays legible.
- **Shape & anatomy:** `48x48px` local SVG concept icon, working title + subtitle, concise summary, hairline-separated status row (`.kiln-seal-ochre`, `.star-seal` using visually hidden `.sr-only` context text, category), and action row pairing the Plane `+1` `.star-vote-link` (`44px` tall, `border: 1px solid var(--clay-border)`, hovers to Fired Terracotta) with `Concept page`.

### Studio Header & Navigation (`.site-header`, `.brand`, `.nav-links`)
Shared top bar across all seven pages.
- **Anatomy:** Left-aligned `.brand` link pairing the tileless `32x32px` adaptive Four-Shard Seal (`assets/mark-header.svg`) with `Epilogue` 700 `"Nil Nag"`, opposite six `44px`-tall `.nav-links` anchors (`Home`, `Mission`, `Recommended`, `Finances`, `Privacy`, `Support`).
- **States:** Current page (`aria-current="page"`) and `:hover` states display primary ink with a `2px` terracotta underline offset by `6px`.

### Ledger & Traceability Table (`.table-wrap`, `table`)
Clean Plane `+1` analytical surface for double-entry books, operating principles, watchtowers, and the 12-peer directory.
- **Anatomy:** Accessible `10px` radius outer `.table-wrap` (`role="region" tabindex="0" aria-labelledby="..."`, `background-image: none` so grain never obscures numerals), `--bg-well` `<th scope="col">` header cells, `12px 14px` cell padding, comfortable `td a` vertical link padding, `1px` horizontal row hairlines, and `tabular-nums` throughout.

## Do's and Don'ts

### Do:
- **Do** keep every surface grounded in the three-plane 135-degree clay hierarchy: Ground (`0`), Raised Slab (`+1`), and non-interactive Debossed Kiln Seal (`-1`).
- **Do** apply `font-variant-numeric: tabular-nums` to financial data, tables, KPI values, badges, and kiln-seal stamps while leaving display headings and running body prose in proportional numerals.
- **Do** strip all clay grain, `body.home-page` background arc reliefs, and box shadows while widening borders to `1.5px` inside `@media (prefers-contrast: more)`.
- **Do** keep `Read` pages (`finances.html`, `principles.html`, `recommended.html`, `mission.html`, `privacy.html`, `support.html`) completely free of `body.home-page` background pottery reliefs.
- **Do** serve all fonts (`Epilogue`, `Work Sans`) and vector/raster textures strictly from local `./assets/` paths verified with exact letter case on disk, zero JavaScript, and zero external network calls.

### Don't:
- **Don't** nest a `.clay-slab` or bordered rounded card inside another `.clay-slab`; separate internal groups with spacing and `1px` `--clay-border` hairlines instead.
- **Don't** place kicker or eyebrow labels above `h1`, `h2`, or `h3` headings anywhere on the site.
- **Don't** apply `.kiln-seal` debossed styling to links or buttons, or use one-sided left accent bars on rounded containers.
- **Don't** use Unicode emojis as UI icons, gradient text fills, glossy highlights, or hard neobrutalist offset shadows.
- **Don't** include `$0.99` pricing or competitor trademarks inside App Store metadata assets (pricing copy belongs on `nilnag.github.io` and GitHub, never in App Store titles, subtitles, keywords, or screenshots).
