#!/usr/bin/env python3
"""Remove Legal Links from mlx-topbar-nav on all HTML pages."""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

NAV_RE = re.compile(
    r'(<nav class="mlx-topbar-nav"[^>]*>)(.*?)(</nav>)',
    re.DOTALL | re.IGNORECASE,
)
LINK_RE = re.compile(
    r'\s*<a[^>]*href="[^"]*legal-links\.html"[^>]*>\s*Legal Links\s*</a>\s*',
    re.IGNORECASE,
)

NAV_ITEMS = [
    ("Home", "index.html"),
    ("SimPanel", "simpanel/index.html"),
    ("Timeliner", "timeliner/index.html"),
    ("Logix Notes", "notes/index.html"),
    ("Logix Editor", "text-editor/index.html"),
    ("visiDrive", "visidrive/index.html"),
    ("visiTune", "visitune/index.html"),
]


def depth_prefix(rel: Path) -> str:
    depth = len(rel.parts) - 1
    return "../" * depth if depth > 0 else ""


def active_key(rel: Path) -> str:
    parts = rel.as_posix()
    if parts.startswith("simpanel/"):
        return "SimPanel"
    if parts.startswith("timeliner/"):
        return "Timeliner"
    if parts.startswith("notes/"):
        return "Logix Notes"
    if parts.startswith("text-editor/"):
        return "Logix Editor"
    if parts.startswith("visidrive/"):
        return "visiDrive"
    if parts.startswith("visitune/"):
        return "visiTune"
    if parts in {"index.html", "privacy.html", "about.html", "contact.html", "products.html", "legal-links.html"}:
        return "Home" if parts != "legal-links.html" else "Home"
    return "Home" if parts.endswith("index.html") and "/" not in parts else ""


def build_nav(rel: Path) -> str:
    prefix = depth_prefix(rel)
    active = active_key(rel)
    lines = []
    for label, href in NAV_ITEMS:
        cls = ' class="mlx-active"' if label == active else ""
        lines.append(f'        <a href="{prefix}{href}"{cls}>{label}</a>')
    return "\n" + "\n".join(lines) + "\n      "


def main() -> None:
    changed = []
    for path in sorted(ROOT.rglob("*.html")):
        if ".git" in path.parts:
            continue
        text = path.read_text(encoding="utf-8")
        if "mlx-topbar-nav" not in text:
            continue
        rel = path.relative_to(ROOT)

        def repl(m: re.Match) -> str:
            return m.group(1) + build_nav(rel) + m.group(3)

        new, n = NAV_RE.subn(repl, text, count=1)
        if n and new != text:
            path.write_text(new, encoding="utf-8", newline="\n")
            changed.append(str(rel))
    print(f"updated {len(changed)} files")
    for c in changed:
        print(c)


if __name__ == "__main__":
    main()
