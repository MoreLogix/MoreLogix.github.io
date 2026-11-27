#!/usr/bin/env python3
"""Restructure each app's legal pages into the 3-doc model WHILE PRESERVING
existing article body content from terms/privacy/licenses/disclaimer pages.
"""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

APPS = {
    "simpanel": {"name": "Logix SimPanel", "overview": "SimPanel Overview", "extra": "", "ads": False},
    "timeliner": {"name": "Logix Timeliner", "overview": "Timeliner Overview", "extra": '      <a href="app.html">Launch App</a>\n', "ads": False},
    "notes": {"name": "Logix Notes", "overview": "Logix Notes Overview", "extra": "", "ads": True},
    "text-editor": {"name": "Logix Editor", "overview": "Overview", "extra": '      <a href="user-guide.html">User Guide</a>\n', "ads": True},
    "visidrive": {"name": "Logix visiDrive", "overview": "visiDrive Overview", "extra": "", "ads": False},
    "visitune": {"name": "visiTune", "overview": "visiTune Overview", "extra": '      <a href="stations-downloads.html">Stations</a>\n', "ads": True},
}

MANDATORY_DISCLAIMER = """
<h2 id="disclaimer">DISCLAIMER (MANDATORY — PLEASE READ)</h2>
<div style="border:2px solid #b91c1c;background:#fef2f2;padding:16px 18px;border-radius:10px;margin:16px 0;">
  <p style="margin:0 0 12px;font-weight:800;letter-spacing:0.04em;text-transform:uppercase;color:#7f1d1d;">Important liability limitation</p>
  <p><strong>AS-IS SOFTWARE WARRANTY:</strong> THE APP / SOFTWARE IS PROVIDED <strong>“AS IS”</strong> AND <strong>“AS AVAILABLE”</strong>, WITHOUT WARRANTIES OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE, NON-INFRINGEMENT, UNINTERRUPTED ACCESS, BUG-FREE OPERATION, OR COMPLETE ACCURACY. MORELOGIX DOES NOT GUARANTEE 100% UPTIME OR ERROR-FREE RESULTS.</p>
  <p style="margin-bottom:0;"><strong>NO PROFESSIONAL ADVICE:</strong> INFORMATION, TOOLS, CALCULATIONS, DIAGRAMS, TRANSCRIPTIONS, STREAMS, OR OUTPUTS ARE FOR GENERAL INFORMATIONAL / PRODUCTIVITY PURPOSES ONLY. THEY ARE <strong>NOT</strong> A SUBSTITUTE FOR LICENSED MEDICAL, LEGAL, FINANCIAL, AVIATION, ENGINEERING, OR OTHER PROFESSIONAL ADVICE.</p>
</div>
"""

ADS_TERMS_SENTENCE = (
    "<p><strong>Advertising note:</strong> The free version may be ad-supported. "
    "MoreLogix does not endorse third-party advertisements.</p>\n"
)

ADS_PRIVACY_SECTION = """
<h2 id="advertising-google-services">Advertising &amp; Google Services</h2>
<p>Where the free App displays ads, they are served by <strong>Google AdMob</strong> (and mediation partners if configured). Google may process device advertising identifiers and related data under Google&rsquo;s own policies.</p>
<ul>
  <li>Google Privacy Policy: <a href="https://policies.google.com/privacy" target="_blank" rel="noopener">https://policies.google.com/privacy</a></li>
  <li>Ad settings / opt-out: <a href="https://adssettings.google.com/" target="_blank" rel="noopener">https://adssettings.google.com/</a></li>
  <li>On Android you can also reset or opt out of personalized ads in system settings.</li>
</ul>
<p>MoreLogix does not control individual ad creatives. Report inappropriate ads to <a href="mailto:morelogix1@gmail.com">morelogix1@gmail.com</a>.</p>
"""

NO_ADS_PRIVACY_SECTION = """
<h2 id="advertising-google-services">Advertising &amp; Google Services</h2>
<p><strong>No advertising SDK.</strong> This product does not include Google AdMob or other ad networks for monetization, and MoreLogix does not sell personal data for advertising.</p>
"""


def topbar(active: str) -> str:
    items = ['        <a href="../index.html">Home</a>']
    for folder, label in [
        ("simpanel", "SimPanel"),
        ("timeliner", "Timeliner"),
        ("notes", "Logix Notes"),
        ("text-editor", "Logix Editor"),
        ("visidrive", "visiDrive"),
        ("visitune", "visiTune"),
    ]:
        cls = ' class="mlx-active"' if folder == active else ""
        items.append(f'        <a href="../{folder}/index.html"{cls}>{label}</a>')
    return "\n".join(items)


def subnav(folder: str, meta: dict, active: str) -> str:
    def a(href, label, key):
        cls = ' class="active"' if active == key else ""
        return f'      <a href="{href}"{cls}>{label}</a>'

    parts = [
        f'      <a href="index.html">{meta["overview"]}</a>',
        meta.get("extra", ""),
        a("terms.html", "1. Terms of Service", "terms"),
        a("privacy.html", "2. Privacy &amp; Safety", "privacy"),
        a("licenses.html", "3. Open-Source Licenses", "licenses"),
        a("legal.html", "Legal Hub", "legal"),
    ]
    return "\n".join(p for p in parts if p)


def wrap(folder: str, meta: dict, title: str, desc: str, active: str, body_inner: str) -> str:
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <link rel="icon" href="../assets/morelogix-logo.svg" type="image/svg+xml">
  <link rel="stylesheet" href="../css/site-nav.css">
</head>
<body class="mlx-doc-body">
  <div class="mlx-topbar">
    <div class="mlx-topbar-inner">
      <a class="mlx-topbar-brand" href="../index.html">
        <img src="../assets/morelogix-logo.svg" alt="MoreLogix logo">
        <span>MORELOGIX</span>
      </a>
      <button type="button" class="mlx-topbar-toggle" aria-expanded="false" aria-label="Toggle navigation">☰ Menu</button>
      <nav class="mlx-topbar-nav" aria-label="MoreLogix Sites">
{topbar(folder)}
      </nav>
    </div>
  </div>

  <main class="mlx-doc-wrap">
    <div class="mlx-doc-subnav">
{subnav(folder, meta, active)}
    </div>
    <article class="mlx-doc-card">
{body_inner}
    </article>

    <footer class="mlx-doc-footer">
      <span>© 2026 MoreLogix</span>
      <span><a href="../index.html">MoreLogix Home</a> · <a href="legal.html">Legal Hub</a> · <a href="mailto:morelogix1@gmail.com">morelogix1@gmail.com</a></span>
    </footer>
  </main>

  <script src="../js/site-nav.js"></script>
</body>
</html>
"""


def extract_article_inner(html: str) -> str:
    m = re.search(r"<article[^>]*>(.*?)</article>", html, flags=re.S | re.I)
    if m:
        return m.group(1).strip()
    # fallback: main content
    m = re.search(r"<main[^>]*>(.*?)</main>", html, flags=re.S | re.I)
    if m:
        inner = m.group(1)
        inner = re.sub(r"<nav[^>]*>.*?</nav>", "", inner, flags=re.S | re.I)
        inner = re.sub(r"<header[^>]*>.*?</header>", "", inner, count=1, flags=re.S | re.I)
        inner = re.sub(r"<footer[^>]*>.*?</footer>", "", inner, flags=re.S | re.I)
        return inner.strip()
    return html


def extract_disclaimer_body(html: str) -> str:
    inner = extract_article_inner(html)
    # drop outer h1 only
    inner = re.sub(r"<h1[^>]*>.*?</h1>", "", inner, count=1, flags=re.S | re.I)
    return inner.strip()


def clean_terms_links(body: str) -> str:
    # Point old standalone disclaimer links to #disclaimer
    body = re.sub(
        r'href="disclaimer\.html"',
        'href="#disclaimer"',
        body,
        flags=re.I,
    )
    body = body.replace("Terms of Use", "Terms of Service")
    return body


def ensure_terms(folder: str, meta: dict) -> None:
    terms_path = ROOT / folder / "terms.html"
    disc_path = ROOT / folder / "disclaimer.html"
    body = extract_article_inner(terms_path.read_text(encoding="utf-8", errors="ignore"))
    body = clean_terms_links(body)

    # Merge existing disclaimer page content (product-specific) if present and not already inlined
    if disc_path.exists():
        dhtml = disc_path.read_text(encoding="utf-8", errors="ignore")
        # skip if it's already a redirect
        if "terms.html#disclaimer" not in dhtml and "http-equiv=\"refresh\"" not in dhtml.lower():
            dbody = extract_disclaimer_body(dhtml)
            dbody = dbody.replace(" ? ", " — ").replace("Logix Timeliner ? Disclaimer", "Logix Timeliner — Disclaimer")
            dbody = dbody.replace("Logix SimPanel ? Disclaimer", "Logix SimPanel — Disclaimer")
            if len(dbody) > 80 and "Product-specific disclaimer details" not in body:
                body += "\n<h2>Product-specific disclaimer details</h2>\n" + dbody + "\n"

    if 'id="disclaimer"' not in body:
        # Insert mandatory block after first paragraph block / after h1
        if re.search(r"</h1>", body, flags=re.I):
            body = re.sub(r"(</h1>)", r"\1\n" + MANDATORY_DISCLAIMER, body, count=1, flags=re.I)
        else:
            body = MANDATORY_DISCLAIMER + body

    if meta["ads"] and "ad-supported" not in body.lower() and "Advertising note" not in body:
        body = re.sub(r"(</h1>)", r"\1\n" + ADS_TERMS_SENTENCE, body, count=1, flags=re.I)

    # Ensure title mentions Terms of Service
    body = re.sub(
        r"(<h1[^>]*>)(.*?)(</h1>)",
        lambda m: m.group(1) + re.sub(r"Terms of Use", "Terms of Service", m.group(2), flags=re.I) + m.group(3),
        body,
        count=1,
        flags=re.S | re.I,
    )

    html = wrap(
        folder,
        meta,
        f"Terms of Service — {meta['name']} | MoreLogix",
        f"Terms of Service and mandatory Disclaimer for {meta['name']}.",
        "terms",
        body,
    )
    terms_path.write_text(html, encoding="utf-8")

    # Redirect old disclaimer URL
    (ROOT / folder / "disclaimer.html").write_text(
        """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta http-equiv="refresh" content="0; url=terms.html#disclaimer">
  <link rel="canonical" href="terms.html#disclaimer">
  <title>Disclaimer moved — see Terms of Service</title>
  <script>location.replace("terms.html#disclaimer");</script>
</head>
<body>
  <p>The product Disclaimer is inside the <a href="terms.html#disclaimer">Terms of Service</a>.</p>
</body>
</html>
""",
        encoding="utf-8",
    )
    print(f"  terms+disclaimer redirect: {folder}")


def ensure_privacy(folder: str, meta: dict) -> None:
    path = ROOT / folder / "privacy.html"
    body = extract_article_inner(path.read_text(encoding="utf-8", errors="ignore"))
    # Rename heading Privacy Policy -> Privacy & Safety Policy when present
    body = re.sub(
        r"Privacy Policy",
        "Privacy &amp; Safety Policy",
        body,
        count=2,
    )
    body = re.sub(
        r"(<h1[^>]*>)(.*?)(</h1>)",
        lambda m: m.group(1)
        + (
            m.group(2)
            if "Privacy" in m.group(2)
            else f"{meta['name']} — Privacy &amp; Safety Policy"
        )
        + m.group(3),
        body,
        count=1,
        flags=re.S | re.I,
    )

    if "Advertising &amp; Google Services" not in body and "Advertising & Google Services" not in body:
        section = ADS_PRIVACY_SECTION if meta["ads"] else NO_ADS_PRIVACY_SECTION
        # insert before contact if possible
        if re.search(r"<h2[^>]*>.*Contact", body, flags=re.I | re.S):
            body = re.sub(r"(<h2[^>]*>[^<]*Contact)", section + r"\1", body, count=1, flags=re.I)
        else:
            body += "\n" + section

    # Safety pointer to terms disclaimer
    if "terms.html#disclaimer" not in body:
        body += (
            "\n<p><strong>Safety:</strong> Product safety limits and the mandatory Disclaimer "
            "are in the <a href=\"terms.html#disclaimer\">Terms of Service</a>.</p>\n"
        )

    html = wrap(
        folder,
        meta,
        f"Privacy & Safety Policy — {meta['name']} | MoreLogix",
        f"Privacy and Safety Policy for {meta['name']}.",
        "privacy",
        body,
    )
    path.write_text(html, encoding="utf-8")
    print(f"  privacy: {folder}")


def ensure_licenses(folder: str, meta: dict) -> None:
    path = ROOT / folder / "licenses.html"
    # Prefer existing licenses; for visidrive/visitune licensing.html may be duplicate
    if not path.exists() and (ROOT / folder / "licensing.html").exists():
        path = ROOT / folder / "licensing.html"
    raw = path.read_text(encoding="utf-8", errors="ignore")
    body = extract_article_inner(raw)

    # Remove Terms/Disclaimer/aviation-safety blocks that don't belong on licenses
    # SimPanel-specific cleanup of known non-license sections
    body = re.sub(
        r'<div class="license-card"><h2>Aviation safety.*?</div>',
        "",
        body,
        flags=re.S | re.I,
    )
    body = re.sub(
        r"<h2[^>]*>\s*Aviation safety.*?(?=<h2|</article>|$)",
        "",
        body,
        flags=re.S | re.I,
    )
    # Remove "Terms of Use" wording from titles
    body = re.sub(r"Software Licenses?\s*&amp;\s*Terms of Use", "Open-Source Licensing Declaration", body, flags=re.I)
    body = re.sub(r"Legal Terms, Open-Source Permissions, and Flight Simulation Disclaimers", "Open-source acknowledgments and third-party license notices", body, flags=re.I)

    if not re.search(r"Acknowledgment|third-party open-source|Open Source|Open-Source", body, flags=re.I):
        body = (
            f"<h1>{meta['name']} — Open-Source Licensing Declaration</h1>\n"
            "<p>This software includes third-party open-source components governed by their respective licenses.</p>\n"
            + body
        )

    # Ensure intro says licenses-only
    if "licenses only" not in body.lower() and "open-source licensing declaration" not in body.lower():
        body = re.sub(
            r"(</h1>)",
            r"\1\n<p>This page is the Open-Source Licensing Declaration only (document #3). "
            r'Terms/Disclaimer: <a href="terms.html">terms.html</a>. '
            r'Privacy &amp; Safety: <a href="privacy.html">privacy.html</a>.</p>',
            body,
            count=1,
            flags=re.I,
        )

    html = wrap(
        folder,
        meta,
        f"Open-Source Licenses — {meta['name']} | MoreLogix",
        f"Open-source licensing declaration for {meta['name']}.",
        "licenses",
        body,
    )
    (ROOT / folder / "licenses.html").write_text(html, encoding="utf-8")
    if folder in {"visidrive", "visitune"}:
        (ROOT / folder / "licensing.html").write_text(html, encoding="utf-8")
    print(f"  licenses: {folder}")


def ensure_legal_hub(folder: str, meta: dict) -> None:
    ads_note = (
        "including Advertising &amp; Google Services"
        if meta["ads"]
        else "no ad SDK"
    )
    body = f"""
      <h1>{meta['name']} — Legal Hub</h1>
      <p>Standalone legal documents for {meta['name']}, in required order. Content on each page comes from that app&rsquo;s existing legal text, reorganized into this structure:</p>
      <ol>
        <li><strong><a href="terms.html">Terms of Service + Disclaimer</a></strong> — licence and mandatory Disclaimer (AS-IS / no professional advice) plus product-specific limits.</li>
        <li><strong><a href="privacy.html">Privacy &amp; Safety Policy</a></strong> — data handling and safety ({ads_note}).</li>
        <li><strong><a href="licenses.html">Open-Source Licensing Declaration</a></strong> — open-source acknowledgments and license texts only.</li>
      </ol>
      <p>Old <code>disclaimer.html</code> links redirect to <a href="terms.html#disclaimer">terms.html#disclaimer</a>.</p>
      <p>Contact: <a href="mailto:morelogix1@gmail.com">morelogix1@gmail.com</a></p>
"""
    html = wrap(
        folder,
        meta,
        f"Legal Hub — {meta['name']} | MoreLogix",
        f"Legal hub for {meta['name']}.",
        "legal",
        body,
    )
    (ROOT / folder / "legal.html").write_text(html, encoding="utf-8")
    print(f"  legal hub: {folder}")


def patch_index() -> None:
    path = ROOT / "index.html"
    txt = path.read_text(encoding="utf-8")
    txt = re.sub(r'\s*<a class="p-btn-sub" href="[^"]+/disclaimer\.html">Disclaimer</a>', "", txt)
    replacements = [
        (">Privacy</a>", ">Privacy &amp; Safety</a>"),
        (">Privacy &amp; Safety &amp; Safety</a>", ">Privacy &amp; Safety</a>"),
        (">Terms</a>", ">Terms of Service</a>"),
        (">Terms of Service of Service</a>", ">Terms of Service</a>"),
        (">Licenses</a>", ">Open-Source Licenses</a>"),
        (">Open-Source Licenses of Service</a>", ">Open-Source Licenses</a>"),
    ]
    # more careful: only catalog p-btn-sub
    for folder in APPS:
        txt = txt.replace(
            f'href="{folder}/terms.html">Terms</a>',
            f'href="{folder}/terms.html">Terms of Service</a>',
        )
        txt = txt.replace(
            f'href="{folder}/terms.html">Terms of Service</a>',
            f'href="{folder}/terms.html">Terms of Service</a>',
        )
        txt = txt.replace(
            f'href="{folder}/privacy.html">Privacy</a>',
            f'href="{folder}/privacy.html">Privacy &amp; Safety</a>',
        )
        txt = txt.replace(
            f'href="{folder}/licenses.html">Licenses</a>',
            f'href="{folder}/licenses.html">Open-Source Licenses</a>',
        )
    path.write_text(txt, encoding="utf-8")
    print("patched index catalog labels")


def patch_timeliner_portal() -> None:
    for name in ["index.html", "standalone.html"]:
        p = ROOT / "timeliner" / name
        if not p.exists():
            continue
        txt = p.read_text(encoding="utf-8")
        txt = re.sub(
            r'<a href="privacy\.html">Privacy</a>\s*'
            r'<a href="terms\.html">Terms</a>\s*'
            r'<a href="disclaimer\.html">Disclaimer</a>\s*'
            r'<a href="licenses\.html">Licenses</a>\s*'
            r'<a href="legal\.html">Legal Hub</a>',
            '<a href="terms.html">Terms of Service</a>\n'
            '        <a href="privacy.html">Privacy &amp; Safety</a>\n'
            '        <a href="licenses.html">Open-Source Licenses</a>\n'
            '        <a href="legal.html">Legal Hub</a>',
            txt,
        )
        txt = re.sub(
            r'<a href="terms\.html">Terms of Service</a>\s*'
            r'<a href="privacy\.html">Privacy &amp; Safety</a>\s*'
            r'<a href="licenses\.html">Open-Source Licenses</a>\s*'
            r'<a href="legal\.html">Legal Hub</a>',
            '<a href="terms.html">Terms of Service</a>\n'
            '        <a href="privacy.html">Privacy &amp; Safety</a>\n'
            '        <a href="licenses.html">Open-Source Licenses</a>\n'
            '        <a href="legal.html">Legal Hub</a>',
            txt,
        )
        txt = txt.replace(
            '<a href="privacy.html">Privacy</a> · <a href="terms.html">Terms</a> · <a href="disclaimer.html">Disclaimer</a> · <a href="licenses.html">Licenses</a>',
            '<a href="terms.html">Terms of Service</a> · <a href="privacy.html">Privacy &amp; Safety</a> · <a href="licenses.html">Open-Source Licenses</a>',
        )
        p.write_text(txt, encoding="utf-8")
    print("patched timeliner portal nav")


def patch_readme() -> None:
    path = ROOT / "README.md"
    txt = path.read_text(encoding="utf-8")
    start = "## What each legal document means"
    end = "## Product notes"
    if start in txt and end in txt:
        before, rest = txt.split(start, 1)
        _, after = rest.split(end, 1)
        mid = """## What each legal document means

Each app uses the **same three documents**, in this order (content is the existing per-app legal text, reorganized):

1. **Terms of Service + Disclaimer (`terms.html`)**  
   Licence plus mandatory AS-IS / no-professional-advice Disclaimer and product-specific safety limits. Optional one-line ad note for free ad-supported apps. `disclaimer.html` redirects here.

2. **Privacy & Safety Policy (`privacy.html`)**  
   Data handling and safety. Ad-supported apps include **Advertising & Google Services** with opt-out links.

3. **Open-Source Licensing Declaration (`licenses.html`)**  
   Open-source acknowledgments / package lists / license texts only.

Directory of live URLs: [legal-links.html](https://morelogix.github.io/legal-links.html).

"""
        path.write_text(before + mid + end + after, encoding="utf-8")
        print("patched README")


def main() -> None:
    for folder, meta in APPS.items():
        print("==", folder)
        ensure_terms(folder, meta)
        ensure_privacy(folder, meta)
        ensure_licenses(folder, meta)
        ensure_legal_hub(folder, meta)
    patch_index()
    patch_timeliner_portal()
    patch_readme()
    print("DONE — existing content preserved and reorganized")


if __name__ == "__main__":
    main()
