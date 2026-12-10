---
name: morelogix-site-version
description: >-
  Maintains MoreLogix website version/build stamps (format VERSION.BUILD e.g.
  1.0002) at page footers. Use on every edit to this MoreLogix website project:
  bump build after changes; bump version only when the user explicitly asks.
  Also use when the user mentions version, build, site-version, footer stamp,
  or xx.nnnn.
---

# MoreLogix site version / build

Canonical state: [`site-version.json`](../../../site-version.json)  
Display format: `VERSION.BUILD` with build zero-padded to 4 digits → `1.0002`  
Footer markup:

```html
<span class="mlx-site-version" data-mlx-version="1.0002">Version 1.0002</span>
```

CSS lives in `css/site-nav.css` (`.mlx-site-version`). Runtime fallback constant in `js/site-nav.js`.

## Rules (always)

1. **Every change** to this website (HTML/CSS/JS/content) → **increment build** when the task finishes.
2. **Version** increments **only** when the user explicitly asks (e.g. “bump version”, “new version”). On version bump, reset build to `0001`.
3. Put the stamp at the **bottom** of pages touched in the task (footer / `.mlx-doc-footer` / `.footer-bottom`).
4. Keep `site-version.json`, `js/site-nav.js` `VERSION`, and stamped HTML `data-mlx-version` in sync.
5. Do **not** invent a different format. Do **not** bump version casually.

## After finishing website edits

Run from repo root (prefer listing only changed HTML):

```bash
python scripts/bump-site-version.py path/to/changed.html another.html
```

Build-only bump for every HTML page (rare; use when a site-wide pass touched everything):

```bash
python scripts/bump-site-version.py --all-html
```

Version bump (**only if user asked**):

```bash
python scripts/bump-site-version.py --version path/to/changed.html
```

Dry run:

```bash
python scripts/bump-site-version.py --dry-run path/to/page.html
```

## Manual stamp (if script unavailable)

1. Read `site-version.json`.
2. Build bump: `build += 1`. Version bump (user asked): `version += 1`, `build = 1`.
3. Set `display` to `f"{version}.{build:04d}"`.
4. Write `site-version.json`, update `var VERSION = "..."` in `js/site-nav.js`, replace or insert `.mlx-site-version` in each changed page footer.

## Top nav note

Shared top menu must stay identical on every page that uses `.mlx-topbar-nav`:

Home · SimPanel · Timeliner · Logix Notes · Logix Editor · visiDrive · visiTune · Contact · General Privacy

Do **not** put Per-App Legal Links in the top bar. Keep product legal pages reachable from product subnav / footers only. **Contact** (`contact/index.html`) comes before **General Privacy**. **General Privacy** (site-wide `privacy.html`) is the last top-nav item on every page.

Legal link **labels** must not use `1.` `2.` `3.` prefixes — labels only (`Terms of Service`, `Privacy & Safety`, `Open-Source Licenses`).

Product legal index links use the plain label **Legal** (not “Legal Hub”, and not a special `nav-btn` style).
