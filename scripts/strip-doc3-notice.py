#!/usr/bin/env python3
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
PAT = re.compile(
    r"<p>This page is document <strong>#3</strong> \(open-source notices only\)\."
    r" Terms: <a href=\"terms\.html\">terms\.html</a>\."
    r" Privacy: <a href=\"privacy\.html\">privacy\.html</a>\.</p>\s*",
    re.IGNORECASE,
)

changed = []
for path in ROOT.rglob("*.html"):
    if ".git" in path.parts:
        continue
    text = path.read_text(encoding="utf-8")
    new, n = PAT.subn("", text)
    if n:
        path.write_text(new, encoding="utf-8", newline="\n")
        changed.append(str(path.relative_to(ROOT)))

print(f"removed from {len(changed)} files")
for c in changed:
    print(c)
