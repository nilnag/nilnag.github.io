#!/usr/bin/env python3
"""Render Nil Nag Coming Soon doorway cards and stage a clean static _site/ directory.

Pure Python 3 standard library. Zero JavaScript, zero cookies, zero client-side tracking.
Runs both locally (imported by scripts/generate_coming_soon.py) and inside GitHub Actions
Pages builds (.github/workflows/pages.yml) to bake live GitHub star counts into static HTML.
"""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
import html
import json
import os
from pathlib import Path
import re
import shutil
import sys
import urllib.error
import urllib.parse
import urllib.request

COUNT_START = "<!-- COMING_SOON_COUNT:START -->"
COUNT_END = "<!-- COMING_SOON_COUNT:END -->"
CARDS_START = "<!-- COMING_SOON_CARDS:START -->"
CARDS_END = "<!-- COMING_SOON_CARDS:END -->"
STATUS_START = "<!-- COMING_SOON_STATUS:START -->"
STATUS_END = "<!-- COMING_SOON_STATUS:END -->"

SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
COUNT_WORDS = {
    1: "One",
    2: "Two",
    3: "Three",
    4: "Four",
    5: "Five",
    6: "Six",
    7: "Seven",
    8: "Eight",
    9: "Nine",
    10: "Ten",
    11: "Eleven",
    12: "Twelve",
}
STAR_SVG = (
    '<svg viewBox="0 0 16 16" width="16" height="16" fill="none" aria-hidden="true">'
    '<path d="M8 1.6L9.9 5.5L14.2 6.1L11.1 9.1L11.8 13.4L8 11.4L4.2 13.4L4.9 9.1L1.8 6.1L6.1 5.5L8 1.6Z" '
    'stroke="currentColor" stroke-width="1.35" stroke-linejoin="round" fill="currentColor" fill-opacity="0.18"/>'
    "</svg>"
)
EXCLUDED_SITE_TOP_NAMES = {
    ".git",
    ".github",
    ".gitignore",
    ".impeccable",
    ".previews",
    ".t3",
    ".DS_Store",
    "__pycache__",
    "_site",
    "DESIGN.md",
    "PRODUCT.md",
    "README.md",
}


def format_star_label(stars: int) -> str:
    safe_stars = max(0, int(stars))
    noun = "star" if safe_stars == 1 else "stars"
    return f"{safe_stars:,} {noun}"


def format_count_word(count: int) -> str:
    return COUNT_WORDS.get(count, str(count))


def validate_slug(slug: str) -> str:
    if not isinstance(slug, str) or not SLUG_RE.fullmatch(slug):
        raise ValueError(f"Invalid concept slug: {slug!r}")
    return slug


def load_manifest(path: Path) -> dict:
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or not isinstance(data.get("concepts"), list):
        raise ValueError(f"Malformed coming-soon manifest: {path}")
    seen: set[str] = set()
    for idx, entry in enumerate(data["concepts"]):
        if not isinstance(entry, dict):
            raise ValueError(f"Manifest concept #{idx} must be an object")
        slug = validate_slug(entry.get("slug", ""))
        if slug in seen:
            raise ValueError(f"Duplicate concept slug in manifest: {slug}")
        seen.add(slug)
        for field in ("name", "subtitle", "summary", "status_label", "category"):
            val = entry.get(field)
            if not isinstance(val, str) or not val.strip():
                raise ValueError(f"Concept '{slug}' missing non-empty field '{field}'")
    return data


def _clamp_stars(value: object) -> int:
    if isinstance(value, bool):
        return 0
    if isinstance(value, int):
        return max(0, value)
    if isinstance(value, str) and value.isdigit():
        return max(0, int(value))
    return 0


def render_coming_soon_cards(
    concepts: list[dict],
    org: str,
    stars_by_slug: dict[str, int] | None = None,
    *,
    stars_unavailable: bool = False,
) -> str:
    stars_map = stars_by_slug or {}
    if stars_unavailable:
        ordered = sorted(
            enumerate(concepts),
            key=lambda pair: (int(pair[1].get("default_order", pair[0])), pair[0]),
        )
    else:
        ordered = sorted(
            enumerate(concepts),
            key=lambda pair: (
                -_clamp_stars(stars_map.get(pair[1]["slug"], pair[1].get("stars", 0))),
                int(pair[1].get("default_order", pair[0])),
                pair[0],
            ),
        )

    lines = ['        <div class="concept-grid">']
    for _, concept in ordered:
        slug = validate_slug(concept["slug"])
        name = html.escape(concept["name"], quote=True)
        subtitle = html.escape(concept["subtitle"], quote=True)
        summary = html.escape(concept["summary"], quote=True)
        status_label = html.escape(concept.get("status_label", "Coming soon"), quote=True)
        category = html.escape(concept.get("category", "Concept"), quote=True)
        if stars_unavailable:
            star_inner = "<span>Stars unavailable</span>"
        else:
            stars = _clamp_stars(stars_map.get(slug, concept.get("stars", 0)))
            star_label = html.escape(format_star_label(stars), quote=True)
            star_inner = f'<span>{star_label}<span class="sr-only"> on GitHub</span></span>'
        repo_url = html.escape(f"https://github.com/{org}/{slug}", quote=True)
        page_url = html.escape(f"https://{org}.github.io/{slug}/", quote=True)
        icon_src = html.escape(f"assets/icon-{slug}.svg", quote=True)

        lines.extend([
            '          <article class="clay-slab concept-card">',
            '            <div class="concept-card-head">',
            f'              <img class="concept-icon" src="{icon_src}" width="48" height="48" alt="">',
            "              <div>",
            f"                <h3>{name}</h3>",
            f'                <p class="app-subtitle">{subtitle}</p>',
            "              </div>",
            "            </div>",
            f'            <p class="concept-desc">{summary}</p>',
            '            <div class="concept-meta">',
            f'              <span class="kiln-seal kiln-seal-ochre">{status_label}</span>',
            f'              <span class="kiln-seal star-seal">{STAR_SVG}{star_inner}</span>',
            f'              <span class="concept-category">{category}</span>',
            "            </div>",
            '            <div class="concept-actions">',
            f'              <a class="star-vote-link" href="{repo_url}" aria-label="Star to vote for {name} on GitHub">{STAR_SVG}<span>Star to vote</span></a>',
            f'              <a class="concept-page-link" href="{page_url}" aria-label="Concept page for {name}">Concept page</a>',
            "            </div>",
            "          </article>",
        ])
    lines.append("        </div>")
    return "\n".join(lines)


def render_coming_soon_status(
    updated_at_iso: str | None,
    *,
    stars_unavailable: bool = False,
) -> str:
    if stars_unavailable:
        return (
            "Live GitHub star counts were temporarily unavailable during this build; "
            "showing default order &middot; Zero JavaScript, zero cookies, zero tracking."
        )
    if updated_at_iso:
        safe_ts = html.escape(updated_at_iso, quote=True)
        return (
            f"Sorted by GitHub stars &middot; Last updated {safe_ts} &middot; "
            "Built into static HTML with zero JavaScript."
        )
    return (
        "Sorted by GitHub stars during each GitHub Pages build &middot; "
        "Zero JavaScript, zero cookies, zero tracking."
    )


def replace_marked_block(doc: str, start_marker: str, end_marker: str, inner_html: str) -> str:
    start_idx = doc.find(start_marker)
    end_idx = doc.find(end_marker)
    if start_idx == -1 or end_idx == -1 or end_idx <= start_idx:
        raise ValueError(f"Missing or invalid markers: {start_marker} .. {end_marker}")
    prefix = doc[: start_idx + len(start_marker)]
    suffix = doc[end_idx:]
    if "\n" in inner_html:
        return f"{prefix}\n{inner_html}\n        {suffix}"
    return f"{prefix}{inner_html}{suffix}"


def apply_to_index_html(
    index_html: str,
    manifest: dict,
    stars_by_slug: dict[str, int] | None = None,
    updated_at_iso: str | None = None,
    *,
    stars_unavailable: bool = False,
) -> str:
    org = validate_slug(manifest.get("org", "nilnag"))
    count_word = format_count_word(len(manifest["concepts"]))
    cards_html = render_coming_soon_cards(
        manifest["concepts"],
        org,
        stars_by_slug=stars_by_slug,
        stars_unavailable=stars_unavailable,
    )
    status_html = render_coming_soon_status(updated_at_iso, stars_unavailable=stars_unavailable)
    updated = replace_marked_block(index_html, COUNT_START, COUNT_END, count_word)
    updated = replace_marked_block(updated, CARDS_START, CARDS_END, cards_html)
    updated = replace_marked_block(updated, STATUS_START, STATUS_END, status_html)
    return updated


def fetch_org_stars(org: str, slugs: set[str], token: str | None = None) -> tuple[dict[str, int], str]:
    validate_slug(org)
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "nilnag-pages-star-refresh/1.0",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"

    stars: dict[str, int] = {}
    found: set[str] = set()
    page = 1
    while page <= 20:
        query = urllib.parse.urlencode({"type": "public", "per_page": "100", "page": str(page)})
        url = f"https://api.github.com/orgs/{org}/repos?{query}"
        req = urllib.request.Request(url, headers=headers, method="GET")
        with urllib.request.urlopen(req, timeout=20) as resp:
            payload = json.loads(resp.read().decode("utf-8"))
        if not isinstance(payload, list):
            raise ValueError("Unexpected GitHub API response shape")
        for repo in payload:
            if not isinstance(repo, dict):
                continue
            name = repo.get("name")
            if name in slugs:
                found.add(name)
                stars[name] = _clamp_stars(repo.get("stargazers_count", 0))
        if len(payload) < 100:
            break
        page += 1

    # Fail closed on missing/renamed/private concept repos to protect live votes.
    # Recovery: update catalog/coming-soon.json and re-run scripts/generate_coming_soon.py first.
    missing = slugs - found
    if missing:
        raise ValueError(
            f"Missing public repository(ies) in org '{org}': {', '.join(sorted(missing))}"
        )

    ts = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    return stars, ts


def _assert_no_symlinks(path: Path) -> None:
    if path.is_symlink():
        raise ValueError(f"Refusing to stage symlink: {path}")
    if path.is_dir():
        for child in path.iterdir():
            _assert_no_symlinks(child)


def stage_clean_site(site_dir: Path, out_dir: Path) -> None:
    if out_dir.exists():
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    for entry in sorted(site_dir.iterdir()):
        if entry.name in EXCLUDED_SITE_TOP_NAMES or entry.name.endswith(".tmp"):
            continue
        _assert_no_symlinks(entry)
        dest = out_dir / entry.name
        if entry.is_dir():
            shutil.copytree(
                entry,
                dest,
                symlinks=False,
                ignore=shutil.ignore_patterns(".DS_Store", "*.tmp", "__pycache__", "*.pyc"),
            )
        elif entry.is_file():
            shutil.copy2(entry, dest)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Refresh Nil Nag Coming Soon star counts and stage _site/.")
    parser.add_argument("--site-dir", type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument("--out-dir", type=Path, required=True)
    parser.add_argument("--stars-json", type=Path, default=None, help="Offline JSON map {slug: count} for tests.")
    parser.add_argument("--updated-at", type=str, default=None, help="Override UTC timestamp string.")
    parser.add_argument("--fetch-live", action="store_true", help="Fetch live star counts from GitHub REST API.")
    parser.add_argument(
        "--allow-fallback",
        action="store_true",
        help="Show 'Stars unavailable' (never fake 0s) if live GitHub API lookup fails.",
    )
    args = parser.parse_args(argv)

    site_dir = args.site_dir.resolve()
    out_dir = args.out_dir.resolve()
    if (
        out_dir.name != "_site"
        or out_dir == site_dir
        or out_dir in site_dir.parents
        or out_dir == Path(out_dir.anchor)
    ):
        print("ERROR: Refusing unsafe --out-dir path (must be named '_site').", file=sys.stderr)
        return 2

    manifest_path = site_dir / "data" / "coming-soon.json"
    manifest = load_manifest(manifest_path)
    org = validate_slug(manifest.get("org", "nilnag"))
    slugs = {entry["slug"] for entry in manifest["concepts"]}

    stars_by_slug: dict[str, int] | None = None
    stars_unavailable = False
    updated_at: str | None = args.updated_at

    if args.stars_json is not None:
        raw_map = json.loads(args.stars_json.read_text(encoding="utf-8"))
        if not isinstance(raw_map, dict):
            raise ValueError("--stars-json must contain a JSON object")
        stars_by_slug = {slug: _clamp_stars(raw_map.get(slug, 0)) for slug in slugs}
        if updated_at is None:
            updated_at = "2026-12-30 00:00 UTC"
    elif args.fetch_live:
        token = os.environ.get("GITHUB_TOKEN") or None
        try:
            stars_by_slug, fetched_ts = fetch_org_stars(org, slugs, token=token)
            if updated_at is None:
                updated_at = fetched_ts
        except (urllib.error.URLError, TimeoutError, ValueError, OSError) as exc:
            if not args.allow_fallback:
                print(f"ERROR: Failed to fetch GitHub star counts: {exc}", file=sys.stderr)
                return 1
            stars_unavailable = True
            updated_at = None
            print(f"WARN: Live GitHub star fetch unavailable ({exc}); rendering 'Stars unavailable'.", file=sys.stderr)

    stage_clean_site(site_dir, out_dir)
    index_path = out_dir / "index.html"
    index_html = index_path.read_text(encoding="utf-8")
    updated_html = apply_to_index_html(
        index_html,
        manifest,
        stars_by_slug=stars_by_slug,
        updated_at_iso=updated_at,
        stars_unavailable=stars_unavailable,
    )
    index_path.write_text(updated_html, encoding="utf-8")

    # Update staged data/coming-soon.json snapshot only with successfully fetched star counts.
    if stars_by_slug is not None and not stars_unavailable:
        staged_manifest_path = out_dir / "data" / "coming-soon.json"
        staged_manifest = json.loads(staged_manifest_path.read_text(encoding="utf-8"))
        for entry in staged_manifest["concepts"]:
            entry["stars"] = _clamp_stars(stars_by_slug.get(entry["slug"], 0))
        staged_manifest["updated_at"] = updated_at
        staged_manifest_path.write_text(json.dumps(staged_manifest, indent=2) + "\n", encoding="utf-8")

    print(f"OK: Staged clean static site into {out_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
