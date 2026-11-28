#!/usr/bin/env python3
"""Sync mlx-topbar nav, strip legal 1/2/3 link prefixes, stamp version 1.0002."""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VERSION = "1.0002"
VERSION_HTML = (
    f'<span class="mlx-site-version" data-mlx-version="{VERSION}">'
    f"Version {VERSION}</span>"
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

NAV_RE = re.compile(
    r'(<nav class="mlx-topbar-nav"[^>]*>)(.*?)(</nav>)',
    re.DOTALL | re.IGNORECASE,
)
VERSION_RE = re.compile(
    r'<span class="mlx-site-version"[^>]*>.*?</span>\s*',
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

# Link / table-cell labels only — do not touch document body headings.
LEGAL_LABEL_SUBS = [
    (re.compile(r"(>)(\s*)1\.\s*Terms of Service\s*\+\s*Disclaimer(\s*<)"), r"\1\2Terms of Service + Disclaimer\3"),
    (re.compile(r"(>)(\s*)1\.\s*Terms of Service(\s*<)"), r"\1\2Terms of Service\3"),
    (re.compile(r"(>)(\s*)1\.\s*Terms(\s*<)"), r"\1\2Terms\3"),
    (re.compile(r"(>)(\s*)2\.\s*Privacy\s*&amp;\s*Safety(\s*<)"), r"\1\2Privacy &amp; Safety\3"),
    (re.compile(r"(>)(\s*)2\.\s*Privacy\s*&\s*Safety(\s*<)"), r"\1\2Privacy &amp; Safety\3"),
    (re.compile(r"(>)(\s*)2\.\s*Privacy(\s*<)"), r"\1\2Privacy\3"),
    (re.compile(r"(>)(\s*)3\.\s*Open-Source Licenses(\s*<)"), r"\1\2Open-Source Licenses\3"),
    (re.compile(r"(>)(\s*)3\.\s*Licenses(\s*<)"), r"\1\2Licenses\3"),
    # Table headers / cells that are not wrapped solely as >text<
    (re.compile(r"(<th[^>]*>)\s*1\.\s*Terms of Service\s*\+\s*Disclaimer\s*(</th>)"), r"\1Terms of Service + Disclaimer\2"),
    (re.compile(r"(<td[^>]*>)\s*1\.\s*Terms of Service\s*\+\s*Disclaimer\s*(</td>)"), r"\1Terms of Service + Disclaimer\2"),
    (re.compile(r"(<th[^>]*>)\s*2\.\s*Privacy\s*&amp;\s*Safety\s*(</th>)"), r"\1Privacy &amp; Safety\2"),
    (re.compile(r"(<td[^>]*>)\s*2\.\s*Privacy\s*&amp;\s*Safety\s*(</td>)"), r"\1Privacy &amp; Safety\2"),
    (re.compile(r"(<th[^>]*>)\s*3\.\s*Open-Source Licenses\s*(</th>)"), r"\1Open-Source Licenses\2"),
    (re.compile(r"(<td[^>]*>)\s*3\.\s*Open-Source Licenses\s*(</td>)"), r"\1Open-Source Licenses\2"),
    # Bold / strong list labels used in overviews
    (re.compile(r"(<strong>)\s*1\.\s*Terms of Service\s*\+\s*Disclaimer\s*(</strong>)"), r"\1Terms of Service + Disclaimer\2"),
    (re.compile(r"(<strong>)\s*1\.\s*Terms of Service\s*(</strong>)"), r"\1Terms of Service\2"),
    (re.compile(r"(<strong>)\s*2\.\s*Privacy\s*&amp;\s*Safety\s*(</strong>)"), r"\1Privacy &amp; Safety\2"),
    (re.compile(r"(<strong>)\s*3\.\s*Open-Source Licensing Declaration\s*(</strong>)"), r"\1Open-Source Licensing Declaration\2"),
    (re.compile(r"(<strong>)\s*3\.\s*Open-Source Licenses\s*(</strong>)"), r"\1Open-Source Licenses\2"),
]


def depth_prefix(rel: Path) -> str:
    depth = len(rel.parts) - 1
    return "../" * depth if depth > 0 else ""


def active_key(rel: Path) -> str:
    parts = rel.as_posix()
    if parts in {"index.html", "privacy.html", "about.html", "contact.html", "products.html"}:
        return "Home"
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
    return ""


def build_nav(rel: Path) -> str:
    prefix = depth_prefix(rel)
    active = active_key(rel)
    lines = []
    for label, href in NAV_ITEMS:
        cls = ' class="mlx-active"' if label == active else ""
        lines.append(f'        <a href="{prefix}{href}"{cls}>{label}</a>')
    return "\n" + "\n".join(lines) + "\n      "


def strip_legal_numbers(html: str) -> tuple[str, int]:
    count = 0
    for pattern, repl in LEGAL_LABEL_SUBS:
        html, n = pattern.subn(repl, html)
        count += n
    return html, count


def inject_version_into_footer_block(block: str) -> str:
    block = VERSION_RE.sub("", block)
    return block.rstrip() + "\n      " + VERSION_HTML + "\n    "


def ensure_version(html: str) -> str:
    html = VERSION_RE.sub("", html)

    def repl_doc(m: re.Match) -> str:
        return m.group(1) + inject_version_into_footer_block(m.group(2)) + m.group(3)

    new_html, n = FOOTER_DOC_RE.subn(repl_doc, html, count=1)
    if n:
        return new_html

    for pattern in (FOOTER_BOTTOM_RE, FOOTER_INNER_RE):
        m = pattern.search(html)
        if m:
            return html[: m.end()] + "\n      " + VERSION_HTML + html[m.end() :]

    m = re.search(r"<footer\b[^>]*>", html, re.IGNORECASE)
    if m:
        return html[: m.end()] + "\n    " + VERSION_HTML + html[m.end() :]

    m = re.search(r"</body>", html, re.IGNORECASE)
    if m:
        return (
            html[: m.start()]
            + f'\n  <div class="mlx-site-version-wrap">{VERSION_HTML}</div>\n'
            + html[m.start() :]
        )
    return html


def process(path: Path) -> list[str]:
    rel = path.relative_to(ROOT)
    text = path.read_text(encoding="utf-8")
    original = text
    changes: list[str] = []

    if "mlx-topbar-nav" in text:
        new_inner = build_nav(rel)

        def repl_nav(m: re.Match) -> str:
            return m.group(1) + new_inner + m.group(3)

        new_text, n = NAV_RE.subn(repl_nav, text, count=1)
        if n and new_text != text:
            changes.append("nav")
            text = new_text

    text2, n_labels = strip_legal_numbers(text)
    if n_labels:
        changes.append(f"labels:{n_labels}")
        text = text2

    if "<footer" in text.lower() or "footer-bottom" in text or "footer-inner" in text:
        new_text = ensure_version(text)
        if new_text != text:
            changes.append("version")
            text = new_text

    if text != original:
        path.write_text(text, encoding="utf-8", newline="\n")
    return changes


def main() -> None:
    html_files = sorted(
        p
        for p in ROOT.rglob("*.html")
        if ".git" not in p.parts and "node_modules" not in p.parts
    )
    nav_n = ver_n = label_n = 0
    for path in html_files:
        ch = process(path)
        if not ch:
            continue
        print(f"{path.relative_to(ROOT)}: {', '.join(ch)}")
        if "nav" in ch:
            nav_n += 1
        if "version" in ch:
            ver_n += 1
        if any(x.startswith("labels:") for x in ch):
            label_n += 1
    print(f"\nDone. nav={nav_n} version={ver_n} label_pages={label_n} total_html={len(html_files)}")


if __name__ == "__main__":
    main()
