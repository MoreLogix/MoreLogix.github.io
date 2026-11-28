#!/usr/bin/env python3
"""Stamp concluded presented build into site-nav.js and all HTML footers."""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DISPLAY = json.loads((ROOT / "site-version.json").read_text(encoding="utf-8"))["display"]

VERSION_RE = re.compile(r'var VERSION = "[^"]+"')
STAMP_RE = re.compile(
    r'(<span class="mlx-site-version" data-mlx-version=")[^"]+(">\s*Version )[^<]*(</span>)',
    re.I,
)


def main() -> None:
    js = ROOT / "js" / "site-nav.js"
    js.write_text(
        VERSION_RE.sub(f'var VERSION = "{DISPLAY}"', js.read_text(encoding="utf-8"), count=1),
        encoding="utf-8",
        newline="\n",
    )

    stamped = 0
    for path in ROOT.rglob("*.html"):
        if any(p in path.parts for p in (".git", "node_modules")):
            continue
        text = path.read_text(encoding="utf-8")
        if "mlx-site-version" not in text:
            continue
        new = STAMP_RE.sub(rf"\g<1>{DISPLAY}\g<2>{DISPLAY}\g<3>", text)
        if new != text:
            path.write_text(new, encoding="utf-8", newline="\n")
            stamped += 1

    print(f"concluded build {DISPLAY}: js synced, stamped {stamped} html files")


if __name__ == "__main__":
    main()
