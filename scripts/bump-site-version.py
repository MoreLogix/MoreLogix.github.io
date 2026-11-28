#!/usr/bin/env python3
"""Bump MoreLogix site version/build and stamp HTML footers.

Format: VERSION.BUILD  →  e.g. 1.0002
  - --build (default): increment build only
  - --version: increment version and reset build to 1
  - paths...: HTML files to stamp (defaults to all *.html under repo)

Also updates:
  - site-version.json
  - js/site-nav.js  (VERSION constant)
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VERSION_FILE = ROOT / "site-version.json"
SITE_NAV_JS = ROOT / "js" / "site-nav.js"

VERSION_SPAN_RE = re.compile(
    r'<span class="mlx-site-version"[^>]*>.*?</span>',
    re.DOTALL | re.IGNORECASE,
)
FOOTER_DOC_RE = re.compile(
    r'(<footer class="mlx-doc-footer"[^>]*>)(.*?)(</footer>)',
    re.DOTALL | re.IGNORECASE,
)
FOOTER_BOTTOM_RE = re.compile(
    r'(<(?:div|footer)[^>]*class="[^"]*footer-bottom[^"]*"[^>]*>)',
    re.IGNORECASE,
)
FOOTER_INNER_RE = re.compile(
    r'(<(?:div)[^>]*class="[^"]*footer-inner[^"]*"[^>]*>)',
    re.IGNORECASE,
)
JS_VERSION_RE = re.compile(
    r'(var\s+VERSION\s*=\s*")([^"]+)(")',
)


def display_of(version: int, build: int) -> str:
    return f"{version}.{build:04d}"


def load_state() -> dict:
    if VERSION_FILE.exists():
        return json.loads(VERSION_FILE.read_text(encoding="utf-8"))
    return {"version": 1, "build": 0}


def save_state(version: int, build: int) -> dict:
    state = {
        "version": version,
        "build": build,
        "display": display_of(version, build),
        "updated": date.today().isoformat(),
    }
    VERSION_FILE.write_text(
        json.dumps(state, indent=2) + "\n", encoding="utf-8", newline="\n"
    )
    return state


def version_span(display: str) -> str:
    return (
        f'<span class="mlx-site-version" data-mlx-version="{display}">'
        f"Version {display}</span>"
    )


def stamp_html(path: Path, display: str) -> bool:
    text = path.read_text(encoding="utf-8")
    original = text
    span = version_span(display)

    if VERSION_SPAN_RE.search(text):
        text = VERSION_SPAN_RE.sub(span, text)
    else:
        def inject_doc(m: re.Match) -> str:
            inner = VERSION_SPAN_RE.sub("", m.group(2)).rstrip()
            return m.group(1) + inner + "\n      " + span + "\n    " + m.group(3)

        text2, n = FOOTER_DOC_RE.subn(inject_doc, text, count=1)
        if n:
            text = text2
        else:
            placed = False
            for pattern in (FOOTER_BOTTOM_RE, FOOTER_INNER_RE):
                m = pattern.search(text)
                if m:
                    text = text[: m.end()] + "\n      " + span + text[m.end() :]
                    placed = True
                    break
            if not placed:
                m = re.search(r"<footer\b[^>]*>", text, re.IGNORECASE)
                if m:
                    text = text[: m.end()] + "\n    " + span + text[m.end() :]
                else:
                    m = re.search(r"</body>", text, re.IGNORECASE)
                    if not m:
                        return False
                    text = (
                        text[: m.start()]
                        + f'\n  <div class="mlx-site-version-wrap">{span}</div>\n'
                        + text[m.start() :]
                    )

    if text != original:
        path.write_text(text, encoding="utf-8", newline="\n")
        return True
    return False


def update_site_nav_js(display: str) -> bool:
    if not SITE_NAV_JS.exists():
        return False
    text = SITE_NAV_JS.read_text(encoding="utf-8")
    new_text, n = JS_VERSION_RE.subn(rf"\g<1>{display}\g<3>", text, count=1)
    if n and new_text != text:
        SITE_NAV_JS.write_text(new_text, encoding="utf-8", newline="\n")
        return True
    return False


def resolve_targets(paths: list[str], all_html: bool) -> list[Path]:
    if all_html or not paths:
        return sorted(
            p
            for p in ROOT.rglob("*.html")
            if ".git" not in p.parts and "node_modules" not in p.parts
        )
    out: list[Path] = []
    for raw in paths:
        p = Path(raw)
        if not p.is_absolute():
            p = (ROOT / p).resolve()
        if p.exists() and p.suffix.lower() == ".html":
            out.append(p)
    return out


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument(
        "--build",
        action="store_true",
        help="Increment build only (default)",
    )
    mode.add_argument(
        "--version",
        action="store_true",
        help="Increment version and reset build to 1 (only when user asks)",
    )
    parser.add_argument(
        "--all-html",
        action="store_true",
        help="Stamp every HTML page (default if no paths given)",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Print new display without writing",
    )
    parser.add_argument(
        "paths",
        nargs="*",
        help="HTML files changed in this task (preferred over --all-html)",
    )
    args = parser.parse_args(argv)

    state = load_state()
    version = int(state.get("version", 1))
    build = int(state.get("build", 0))

    if args.version:
        version += 1
        build = 1
    else:
        # default / --build
        build += 1

    display = display_of(version, build)
    targets = resolve_targets(args.paths, args.all_html)

    if args.dry_run:
        print(display)
        print(f"would stamp {len(targets)} html file(s)")
        return 0

    save_state(version, build)
    update_site_nav_js(display)

    stamped = 0
    for path in targets:
        if stamp_html(path, display):
            stamped += 1
            print(f"stamp {path.relative_to(ROOT)}")

    print(f"site version/build -> {display}  (stamped {stamped}/{len(targets)})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
