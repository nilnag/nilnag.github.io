# Nil Nag — Company Website (`nilnag.github.io`)

Static website, mission statement, live-verified ethical alternatives directory, privacy standard, and support FAQ for **Nil Nag**, designed for GitHub Pages at `https://nilnag.github.io/`.

- Zero cookies, zero analytics, zero external font requests (typefaces self-hosted locally in `assets/fonts/`), zero JavaScript required.
- Includes `.nojekyll` so GitHub Pages serves static files directly without Jekyll processing.
- Regenerate `icon.png`, `og-image.png`, and deterministic static brand assets (`assets/*`):
  - From the headquarters umbrella repo: `python3 org-profile/scripts/generate_art.py`
  - From a standalone `nilnag/.github` clone next to `nilnag.github.io`: `python3 scripts/generate_art.py --site-dir ../nilnag.github.io`

## License

Website copy, HTML/CSS, and brand artwork are licensed under **CC BY-NC-ND 4.0** — see [`LICENSE`](LICENSE). Self-hosted third-party web font binaries in `assets/fonts/` (`Epilogue` and `Work Sans`) are distributed under **SIL Open Font License 1.1** — see [`assets/fonts/LICENSE.txt`](assets/fonts/LICENSE.txt). All trademark and trade-name rights in **Nil Nag** and its logos are separately reserved.
