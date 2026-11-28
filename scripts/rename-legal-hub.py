#!/usr/bin/env python3
"""Rename visible 'Legal Hub' labels to plain 'Legal' and drop nav-btn styling."""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def transform(text: str) -> str:
    # Legal Hub as a highlighted nav button → plain link label
    text = re.sub(
        r'<a([^>]*?)\sclass="([^"]*)\bnav-btn\b([^"]*)"([^>]*)>\s*Legal Hub\s*</a>',
        lambda m: _rebuild_anchor(m.group(1), m.group(2) + m.group(3), m.group(4), "Legal"),
        text,
    )
    text = text.replace('class="nav-btn" href="legal.html">Legal Hub</a>', 'href="legal.html">Legal</a>')
    text = text.replace(">Legal Hub</a>", ">Legal</a>")
    text = text.replace(">Legal Hub</th>", ">Legal</th>")
    text = text.replace(">Legal Hub</td>", ">Legal</td>")
    text = text.replace("— Legal Hub</h1>", "— Legal</h1>")
    text = text.replace("— Legal Hub |", "— Legal |")
    text = text.replace("Legal Hub —", "Legal —")
    text = text.replace("| Legal Hub |", "| Legal |")
    # Catch remaining user-facing / generator strings
    text = text.replace("Legal Hub", "Legal")
    return text


def _rebuild_anchor(before: str, classes: str, after: str, label: str) -> str:
    classes = " ".join(classes.split())
    class_attr = f' class="{classes}"' if classes else ""
    return f"<a{before}{class_attr}{after}>{label}</a>"


def main() -> None:
    changed: list[str] = []
    for path in sorted(ROOT.rglob("*")):
        if ".git" in path.parts or "node_modules" in path.parts:
            continue
        if path.suffix.lower() not in {".html", ".md", ".py"}:
            continue
        if path.name == "rename-legal-hub.py":
            continue
        orig = path.read_text(encoding="utf-8")
        if "Legal Hub" not in orig and "nav-btn" not in orig:
            continue
        new = transform(orig)
        # Only write if Legal Hub changed or legal nav-btn was demoted
        if new != orig:
            path.write_text(new, encoding="utf-8", newline="\n")
            changed.append(str(path.relative_to(ROOT)))
    print(f"updated {len(changed)} files")
    for c in changed:
        print(c)


if __name__ == "__main__":
    main()
