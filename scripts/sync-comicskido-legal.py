#!/usr/bin/env python3
"""Mirror ComicsKido AIStudio - Gemini/legal article bodies into comicskido/legal/.

Website filenames stay terms.html / privacy.html / legal.html (site convention).
App sources may use terms-of-use.html / privacy-policy.html / index.html.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "comicskido" / "legal"
APP_LEGAL_CANDIDATES = (
    Path(r"D:\Google Drive\My Drive\Projects\ComicsKido AIStudio - Gemini\legal"),
    Path(r"D:\Google Drive\My Drive\Projects\ComicsKido-AIStudio\legal"),
    OUT,  # staged app-named files already copied into the site folder
)
APP_LEGAL = next((p for p in APP_LEGAL_CANDIDATES if p.is_dir()), OUT)

# Website output name → (preferred source names in order, page meta)
PAGE_META = {
    "terms.html": {
        "sources": ("terms-of-use.html", "terms.html"),
        "title": "Terms of Service — ComicsKido | MoreLogix",
        "description": "Terms of Service and mandatory safety disclaimer for ComicsKido.",
        "active": "terms",
    },
    "privacy.html": {
        "sources": ("privacy-policy.html", "privacy.html"),
        "title": "Privacy & Safety Policy — ComicsKido | MoreLogix",
        "description": "Privacy and Safety Policy for ComicsKido.",
        "active": "privacy",
    },
    "licenses.html": {
        "sources": ("licenses.html",),
        "title": "Open-Source Licenses — ComicsKido | MoreLogix",
        "description": "Open-source licensing declaration for ComicsKido.",
        "active": "licenses",
    },
    "licensing.html": {
        "sources": ("licensing.html",),
        "title": "Licensing — ComicsKido | MoreLogix",
        "description": "Software licensing for ComicsKido.",
        "active": "licensing",
        "optional": True,
    },
    "legal-notices.html": {
        "sources": ("legal-notices.html",),
        "title": "Legal Notices — ComicsKido | MoreLogix",
        "description": "Legal Notices for ComicsKido.",
        "active": "notices",
        "optional": True,
    },
}


def extract_article(html: str) -> str:
    m = re.search(r"<article\b[^>]*>(.*?)</article>", html, flags=re.I | re.S)
    if not m:
        raise SystemExit("No <article> found")
    body = m.group(1).strip()
    # App-local CSS classes → simple site-compatible markup
    body = body.replace(
        'class="mlx-meta-row"',
        'style="display:flex;flex-wrap:wrap;gap:8px 18px;margin:8px 0 18px;font-size:0.95rem;"',
    )
    body = re.sub(
        r'<div class="mlx-disclaimer-box">(.*?)</div>',
        r'<div style="border:2px solid #b91c1c;background:#fef2f2;padding:16px 18px;border-radius:10px;margin:16px 0;">\1</div>',
        body,
        flags=re.S,
    )
    body = body.replace(
        'class="mlx-disclaimer-title"',
        'style="margin:0 0 12px;font-weight:800;letter-spacing:0.04em;text-transform:uppercase;color:#7f1d1d;"',
    )
    body = re.sub(
        r'<div class="mlx-notice-box[^"]*">(.*?)</div>',
        r'<div style="border:1px solid #cbd5e1;background:#f8fafc;padding:12px 14px;border-radius:8px;margin:12px 0;">\1</div>',
        body,
        flags=re.S,
    )
    # Prefer public product name on the website (longer forms first)
    body = body.replace("ComicsKido AIStudio", "ComicsKido")
    body = body.replace("ComicsKido AI Studio", "ComicsKido")
    body = body.replace("COMICSKIDO AISTUDIO", "COMICSKIDO")
    body = re.sub(r"ComicsKido\s*/\s*ComicsKido", "ComicsKido", body)
    body = re.sub(r"ComicsKido\s*\(ComicsKido\)", "ComicsKido", body)
    body = re.sub(
        r"<strong>ComicsKido</strong>\s*/\s*<strong>ComicsKido</strong>",
        "<strong>ComicsKido</strong>",
        body,
    )
    # App filenames → website legal/ filenames
    body = body.replace("terms-of-use.html", "terms.html")
    body = body.replace("privacy-policy.html", "privacy.html")
    body = re.sub(r'href="index\.html"', 'href="legal.html"', body)
    body = body.replace(">index.html</a>", ">legal.html</a>")
    # App hub notes about redirects do not apply on the website filenames
    body = re.sub(r"\s*\(<code>terms\.html</code> redirects here\)", "", body)
    body = re.sub(r"\s*\(<code>privacy\.html</code> redirects here\)", "", body)
    return body


def resolve_source(sources: tuple[str, ...]) -> Path | None:
    for name in sources:
        path = APP_LEGAL / name
        if path.exists():
            text = path.read_text(encoding="utf-8")
            # Skip stub redirects (no article body)
            if re.search(r"<article\b", text, flags=re.I):
                return path
    return None


def subnav(active: str) -> str:
    items = [
        ("../index.html", "ComicsKido Overview", None),
        ("terms.html", "Terms of Service", "terms"),
        ("privacy.html", "Privacy &amp; Safety", "privacy"),
        ("licenses.html", "Open-Source Licenses", "licenses"),
        ("licensing.html", "Licensing", "licensing"),
        ("legal-notices.html", "Legal Notices", "notices"),
        ("legal.html", "Legal", "legal"),
    ]
    lines = []
    for href, label, key in items:
        cls = ' class="active"' if key == active else ""
        lines.append(f'      <a href="{href}"{cls}>{label}</a>')
    return "\n".join(lines)


def wrap(title: str, description: str, active: str, article_inner: str, version: str) -> str:
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title}</title>
  <meta name="description" content="{description}">
  <link rel="icon" href="../../assets/morelogix-logo.svg" type="image/svg+xml">
  <link rel="stylesheet" href="../../css/site-nav.css">
</head>
<body class="mlx-doc-body">
  <div class="mlx-topbar">
    <div class="mlx-topbar-inner">
      <a class="mlx-topbar-brand" href="../../index.html">
        <img src="../../assets/morelogix-logo.svg" alt="MoreLogix logo">
        <span>MORELOGIX</span>
      </a>
      <button type="button" class="mlx-topbar-toggle" aria-expanded="false" aria-label="Toggle navigation">☰ Menu</button>
      <nav class="mlx-topbar-nav" aria-label="MoreLogix Sites">
        <a href="../../index.html">Home</a>
        <a href="../../simpanel/index.html">SimPanel</a>
        <a href="../../timeliner/index.html">Timeliner</a>
        <a href="../../notes/index.html">Logix Notes</a>
        <a href="../../text-editor/index.html">Logix Editor</a>
        <a href="../../visidrive/index.html">visiDrive</a>
        <a href="../../visitune/index.html">visiTune</a>
        <a href="../../comicskido/index.html" class="mlx-active">ComicsKido</a>
        <a href="../../sourdough-master/index.html">Sourdough Master</a>
        <a href="../../privacy.html">General Privacy</a>
      </nav>
    </div>
  </div>

  <main class="mlx-doc-wrap">
    <div class="mlx-doc-subnav">
{subnav(active)}
    </div>
    <article class="mlx-doc-card">
{article_inner}
    </article>

    <footer class="mlx-doc-footer">
      <span>© 2026 MoreLogix</span>
      <span><a href="../../index.html">MoreLogix Home</a> · <a href="legal.html">Legal</a> · <a href="mailto:morelogix1@gmail.com">morelogix1@gmail.com</a></span>
      <span class="mlx-site-version" data-mlx-version="{version}">Version {version}</span>
    </footer>
  </main>

  <script src="../../js/site-nav.js"></script>
</body>
</html>
"""


LEGAL_NOTICES_FALLBACK = """
<h1>ComicsKido — Legal Notices</h1>
<p><b>Version 1.0 · Effective 30 November 2026</b><br>
Publisher: MoreLogix · Contact: <a href="mailto:morelogix1@gmail.com">morelogix1@gmail.com</a><br>
Product: ComicsKido · App version 1.0102</p>

<h2>1. Copyright</h2>
<p>© 2026 MoreLogix. ComicsKido and related materials. All rights reserved except third-party open-source components listed in <a href="licenses.html">Open-Source Licenses</a>.</p>

<h2>2. Trademarks and art-style names</h2>
<p>MoreLogix and ComicsKido are used as publisher and product names by MoreLogix. Descriptive art-style labels are stylistic descriptions only. Other names are trademarks of their respective owners. No affiliation or endorsement is claimed.</p>

<h2>3. Related documents</h2>
<ul>
  <li><a href="terms.html">Terms of Service</a></li>
  <li><a href="privacy.html">Privacy &amp; Safety</a></li>
  <li><a href="licenses.html">Open-Source Licenses</a></li>
  <li><a href="legal.html">Legal</a></li>
</ul>
""".strip()


LEGAL_HUB_FALLBACK = """
<h1>ComicsKido — Legal</h1>
<p>Standalone legal documents for ComicsKido, mirrored from the ComicsKido AIStudio <code>legal/</code> folder:</p>
<ol>
  <li><strong><a href="terms.html">Terms of Service + Disclaimer</a></strong> — licence, parental responsibility, AI, fees, ads, liability.</li>
  <li><strong><a href="privacy.html">Privacy &amp; Safety Policy</a></strong> — local-first data, child photos, optional cloud AI.</li>
  <li><strong><a href="licenses.html">Open-Source Licenses</a></strong> — third-party notices.</li>
  <li><strong><a href="licensing.html">Licensing</a></strong> — software distribution and commercial notes.</li>
  <li><strong><a href="legal-notices.html">Legal Notices</a></strong> — copyright, trademarks, contact.</li>
</ol>
<p>Legacy redirect: <code>disclaimer.html</code> → <a href="terms.html#disclaimer">terms.html#disclaimer</a>.</p>
<p>Contact: <a href="mailto:morelogix1@gmail.com">morelogix1@gmail.com</a></p>
""".strip()


def main() -> None:
    version_path = ROOT / "site-version.json"
    display = json.loads(version_path.read_text(encoding="utf-8")).get("display", "1.0107")
    OUT.mkdir(parents=True, exist_ok=True)

    mirrored = []
    for fname, meta in PAGE_META.items():
        src = resolve_source(tuple(meta["sources"]))
        if src is None:
            if meta.get("optional"):
                continue
            raise SystemExit(f"Missing required source for {fname}: {meta['sources']}")
        article = extract_article(src.read_text(encoding="utf-8"))
        (OUT / fname).write_text(
            wrap(meta["title"], meta["description"], meta["active"], article, display),
            encoding="utf-8",
            newline="\n",
        )
        mirrored.append(f"{fname} from {src.name}")
        print(f"mirrored {fname} from {src.name}")

    # Legal notices fallback if optional source missing
    if "legal-notices.html" not in {m.split(" ")[0] for m in mirrored}:
        (OUT / "legal-notices.html").write_text(
            wrap(
                "Legal Notices — ComicsKido | MoreLogix",
                "Legal Notices for ComicsKido.",
                "notices",
                LEGAL_NOTICES_FALLBACK,
                display,
            ),
            encoding="utf-8",
            newline="\n",
        )
        print("wrote legal-notices.html (fallback)")

    # Hub: prefer app index.html article, else built-in summary
    hub_src = resolve_source(("index.html", "legal.html"))
    hub_body = (
        extract_article(hub_src.read_text(encoding="utf-8"))
        if hub_src is not None
        else LEGAL_HUB_FALLBACK
    )
    hub_body = re.sub(
        r"<h2>3\.\s*Aliases &amp; redirects</h2>.*?(?=<h2>4\.)",
        "<h2>3. Document paths on this site</h2>\n"
        "      <ul>\n"
        '        <li><a href="terms.html">terms.html</a> — Terms of Use + Disclaimer</li>\n'
        '        <li><a href="privacy.html">privacy.html</a> — Privacy &amp; Safety</li>\n'
        '        <li><a href="licenses.html">licenses.html</a> — Open-Source Licenses</li>\n'
        '        <li><a href="licensing.html">licensing.html</a> — Licensing</li>\n'
        '        <li><a href="legal-notices.html">legal-notices.html</a> — Legal Notices</li>\n'
        '        <li><a href="disclaimer.html">disclaimer.html</a> → <a href="terms.html#disclaimer">terms.html#disclaimer</a></li>\n'
        "      </ul>\n\n      ",
        hub_body,
        count=1,
        flags=re.S,
    )
    (OUT / "legal.html").write_text(
        wrap(
            "Legal — ComicsKido | MoreLogix",
            "Legal hub for ComicsKido.",
            "legal",
            hub_body,
            display,
        ),
        encoding="utf-8",
        newline="\n",
    )
    print(f"wrote legal.html from {hub_src.name if hub_src else 'fallback'}")

    # Keep disclaimer alias inside legal/ only (no root comicskido/*.html stubs)
    (OUT / "disclaimer.html").write_text(
        """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta http-equiv="refresh" content="0; url=terms.html#disclaimer">
  <title>Moved to Terms Disclaimer</title>
</head>
<body><p><a href="terms.html#disclaimer">Terms of Service</a></p></body>
</html>
""",
        encoding="utf-8",
        newline="\n",
    )
    print("wrote disclaimer.html redirect")
    print("done:", ", ".join(mirrored))


if __name__ == "__main__":
    main()
