# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

- **Primary — Everyday iPhone and iPad buyers:** People tired of `$7.99/week` utility subscriptions, intrusive ads, and background tracking who arrive from an App Store link, Reddit, or word of mouth. They need to decide within about 10 seconds whether Nil Nag is honest, safe, and worth `$0.99`.
- **Secondary — Open-source and privacy skeptics:** Developers, privacy advocates, and Hacker News readers checking public `AGPL-3.0` repositories, unaudited double-entry studio books (`finances.html`), traceable principles and watchtowers (`principles.html`), and the 12-app peer directory (`recommended.html`).

## Product Purpose

Introduce **Nil Nag** as an honest `$0.99` open-source indie app studio, showcase its native apps (`Shrinkroll` and `Glovebook`, expanding to everyday utilities, health logs, soundscapes, and calm games), back every promise with verifiable public artifacts, and route visitors straight to Nil Nag's apps or to 12 live-verified free, open, and fair peer alternatives.

## Positioning

A studio whose everyday promises can be inspected rather than taken on faith: flat `$0.99` upfront pricing (or a Pay-Once Update Pass for complex apps), public `GNU AGPL-3.0` app source code, Apple's `Data Not Collected` privacy label, `$0.00` ad spend and `$0.00` marginal server cost, unaudited double-entry financial snapshots (`finances.html`), a 90-day sunset/fork founder pledge, and a public directory of 12 free, open, or fair one-time peer apps recommended instead of cloning them for profit.

## Operating Context

- Static GitHub Pages website at `https://nilnag.github.io/` visited on iPhone Safari and desktop browsers.
- Paired with the GitHub organization profile (`nilnag/.github`) and per-app Project Pages (`https://nilnag.github.io/<app-slug>/`).
- **Surface modes:** `index.html` is a **Persuade** surface; `mission.html`, `principles.html`, `finances.html`, `recommended.html`, `privacy.html`, and `support.html` are **Read** surfaces.
- `finances.html` and `principles.html` are generated automatically from CSV ledgers and `docs/WATCHTOWERS.md` by `scripts/generate_finances.py` via `scripts/finances_lib/site_render.py`.
- The `#coming-soon` section on `index.html` is populated from `data/coming-soon.json` (generated from umbrella `catalog/coming-soon.json`) by `.github/scripts/refresh_coming_soon.py` during GitHub Actions Pages builds (`.github/workflows/pages.yml`), baking live GitHub star counts and vote-sorted order into static HTML with zero JavaScript.

## Capabilities and Constraints

- **Hosting and runtime:** Static HTML and CSS served directly by GitHub Pages (`.nojekyll`). Zero cookies, zero tracking, zero third-party network requests, and zero JavaScript (`<script>`, inline `on*` handlers, inline `style` attributes, `<meta http-equiv="refresh">`, and external assets are all blocked by `tests/test_site_and_metadata.py`).
- **Local media and fonts:** Self-hosted local `.woff2` fonts and local `.svg` or `.png` assets under `./assets/` are permitted when they resolve strictly inside `site/` and exist on disk; external, protocol-relative, `data:`, `..`, backslash, query/fragment, `@import`, and `image-set(` CSS rules remain blocked by `tests/test_site_and_metadata.py`.
- **App Store metadata separation:** Never include prices (such as `$0.99`) or third-party trademarks in App Store titles, subtitles, keywords, or screenshots (Guideline 2.3.7). Pricing `$0.99` is allowed on the studio website.
- **Licensing:** App source code uses `GNU AGPL-3.0`. Site HTML, CSS, copy, and brand artwork use `CC BY-NC-ND 4.0`, with trademark rights in Nil Nag names and marks separately reserved. Third-party self-hosted web font files in `assets/fonts/` remain under `SIL Open Font License 1.1` (`assets/fonts/LICENSE.txt`).
- **Personal privacy boundary:** Personal AI totals, personal hours, and share ratios remain strictly in gitignored `finances/private/` worksheets and never appear on the public website.

## Brand Commitments

- **Brand name:** **Nil Nag** (`nilnag`) is locked (from Swift's `nil` + *nag*: zero nags, zero ads, zero subscriptions, zero tracking).
- **Studio tagline:** **`Honest apps. $0.99. Open source.`** is locked for the studio website and GitHub profile, paired with **`Honest apps. Private by default. Open source.`** where App Store rules bar pricing copy.
- **Studio mark:** The **Embossed Radial Four-Shard Seal** is the locked Nil Nag studio mark across website headers, favicons, social cards, and organization banners.
- **Voice:** Plain language (ISO 24495-1:2023), calm, factual, zero hype, zero fake urgency, and zero guilt.
- **Brand architecture:** Endorsed studio brand governed by [../docs/DESIGN-CHARTER.md](../docs/DESIGN-CHARTER.md) and documented for the web in [DESIGN.md](DESIGN.md) — Nil Nag owns the shared ethics/accessibility craft floor, voice, trust anatomy, and web grammar; each app owns its task flows, signature identity, icon metaphor, and domain components.

## Evidence on Hand

- **Apps in pre-launch QA:**
  - `nilnag/shrinkroll` (`Shrinkroll`) — Photo & Video Compressor + Cleaner; iOS 17+ / iPadOS 17+; `$0.99` paid upfront; ready for TestFlight QA. Site: `https://nilnag.github.io/shrinkroll/`.
  - `nilnag/glovebook` (`Glovebook`) — Car Maintenance & Fuel/MPG Log; iOS 17+ / iPadOS 17+ ready for TestFlight QA; macOS 14+ local QA; `$0.99` paid upfront. Site: `https://nilnag.github.io/glovebook/`.
- **Public trust artifacts:**
  - `site/recommended.html` — 12 live-verified free, open-source, and fair one-time peer apps (audited 2026-12-29).
  - `site/finances.html` & `site/data/*.csv` — Double-entry studio ledger snapshots plus the `2026-Q4` User Letter.
  - `site/principles.html` — 12 traceable operating principles (`P-01`–`P-12`), 6 public strategic watchtowers (`WT-01`–`WT-06`), and studio asset register.
  - `site/support.html` & `site/privacy.html` — Public support email (`nilnag@stevenhay.com`), GitHub Issues, and Private Vulnerability Reporting.
- **Absences not to fabricate:** No App Store download counts, star ratings, user reviews, testimonials, press quotes, customer logos, or live App Store download links exist yet. Both apps are pre-submission / TestFlight QA stage.

## Product Principles

1. **Flat, fair pricing:** Simple apps cost `$0.99` once. Complex apps use a Pay-Once Update Pass covering at least 1 year or 12 substantive updates (whichever is longer), and purchased features keep working forever (`P-01`).
2. **Verifiable zero-tracking privacy:** Local-first by default with zero third-party analytics, attribution, ad, or crash SDKs, zero developer servers, and Apple's `Data Not Collected` label (`P-02`, `P-03`, `P-04`).
3. **Radical transparency and open ecosystem:** Publish `AGPL-3.0` app code, unaudited double-entry finances, honest verification statuses, a 90-day sunset/fork pledge, and 12 good peer apps recommended instead of cloning them (`P-06`, `P-08`, `P-09`, `P-10`, `P-11`).
4. **Native, accessible craft with zero nags:** Fast native Swift 6 apps that support VoiceOver, Dynamic Type, Light/Dark/Increase Contrast, Reduce Motion, and allow at most one non-repeating review prompt after a real win (`P-07`).
5. **Non-destructive safety and data portability:** Make user data hard to lose and easy to export in open local formats, using measured or sourced facts in all public claims (`P-05`, `P-12`).

## Accessibility & Inclusion

- Meet WCAG AA (`>= 4.5:1`) contrast for body text, controls, and interactive elements across Light, Dark, and Increase Contrast modes.
- Maintain visible `:focus-visible` keyboard outlines, a working skip-to-content link, and full keyboard navigation.
- Respect `prefers-reduced-motion` and keep animations free of distracting motion.
- Keep prose to a readable line measure and use `tabular-nums` for prices, balances, counts, and financial or comparison tables.
