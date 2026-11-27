#!/usr/bin/env python3
"""Align every product portal's legal links with legal-links.html document order."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]

LEGAL_HUB_BODY = """\
      <h1>{name} — Legal Hub</h1>
      <p>Standalone legal documents for {name}, in the same order as <a href="../legal-links.html">Per-Application Legal Links</a>:</p>
      <ol>
        <li><strong><a href="terms.html">Terms of Service + Disclaimer</a></strong> — licence and mandatory Disclaimer (AS-IS / no professional advice) plus product-specific limits.{ads_terms}</li>
        <li><strong><a href="privacy.html">Privacy &amp; Safety Policy</a></strong> — data handling and safety{ads_privacy}.</li>
        <li><strong><a href="licenses.html">Open-Source Licensing Declaration</a></strong> — open-source acknowledgments and license texts only (AdMob is not listed as open source).</li>
      </ol>
      <p>Old <code>disclaimer.html</code> links redirect to <a href="terms.html#disclaimer">terms.html#disclaimer</a>.</p>
      <p>Contact: <a href="mailto:morelogix1@gmail.com">morelogix1@gmail.com</a></p>
"""


def replace_once(text: str, old: str, new: str, label: str) -> str:
    if old not in text:
        raise SystemExit(f"{label}: pattern not found")
    return text.replace(old, new, 1)


def patch_home() -> None:
    path = ROOT / "index.html"
    text = path.read_text(encoding="utf-8")

    replacements = [
        (
            """              <a class="p-btn-main" href="simpanel/index.html">Open portal →</a>
              <a class="p-btn-sub" href="simpanel/privacy.html">Privacy &amp; Safety</a>
              <a class="p-btn-sub" href="simpanel/terms.html">Terms of Service</a>
              <a class="p-btn-sub" href="simpanel/licenses.html">Open-Source Licenses</a>""",
            """              <a class="p-btn-main" href="simpanel/index.html">Open portal →</a>
              <a class="p-btn-sub" href="simpanel/terms.html">1. Terms of Service</a>
              <a class="p-btn-sub" href="simpanel/privacy.html">2. Privacy &amp; Safety</a>
              <a class="p-btn-sub" href="simpanel/licenses.html">3. Open-Source Licenses</a>
              <a class="p-btn-sub" href="simpanel/legal.html">Legal Hub</a>""",
        ),
        (
            """              <a class="p-btn-main" href="timeliner/index.html">Open portal →</a>
              <a class="p-btn-sub" href="timeliner/app.html" target="_blank" rel="noopener">▶ Launch App</a>
              <a class="p-btn-sub" href="timeliner/manual.html">Manual</a>
              <a class="p-btn-sub" href="timeliner/privacy.html">Privacy &amp; Safety</a>
              <a class="p-btn-sub" href="timeliner/terms.html">Terms of Service</a>""",
            """              <a class="p-btn-main" href="timeliner/index.html">Open portal →</a>
              <a class="p-btn-sub" href="timeliner/app.html" target="_blank" rel="noopener">▶ Launch App</a>
              <a class="p-btn-sub" href="timeliner/manual.html">Manual</a>
              <a class="p-btn-sub" href="timeliner/terms.html">1. Terms of Service</a>
              <a class="p-btn-sub" href="timeliner/privacy.html">2. Privacy &amp; Safety</a>
              <a class="p-btn-sub" href="timeliner/licenses.html">3. Open-Source Licenses</a>
              <a class="p-btn-sub" href="timeliner/legal.html">Legal Hub</a>""",
        ),
        (
            """              <a class="p-btn-main" href="notes/index.html">Open portal →</a>
              <a class="p-btn-sub" href="notes/privacy.html">Privacy &amp; Safety</a>
              <a class="p-btn-sub" href="notes/terms.html">Terms of Service</a>
              <a class="p-btn-sub" href="notes/licenses.html">Open-Source Licenses</a>""",
            """              <a class="p-btn-main" href="notes/index.html">Open portal →</a>
              <a class="p-btn-sub" href="notes/terms.html">1. Terms of Service</a>
              <a class="p-btn-sub" href="notes/privacy.html">2. Privacy &amp; Safety</a>
              <a class="p-btn-sub" href="notes/licenses.html">3. Open-Source Licenses</a>
              <a class="p-btn-sub" href="notes/legal.html">Legal Hub</a>""",
        ),
        (
            """              <a class="p-btn-main" href="text-editor/index.html">Open portal →</a>
              <a class="p-btn-sub" href="text-editor/user-guide.html">User Guide</a>
              <a class="p-btn-sub" href="text-editor/privacy.html">Privacy &amp; Safety</a>
              <a class="p-btn-sub" href="text-editor/terms.html">Terms of Service</a>""",
            """              <a class="p-btn-main" href="text-editor/index.html">Open portal →</a>
              <a class="p-btn-sub" href="text-editor/user-guide.html">User Guide</a>
              <a class="p-btn-sub" href="text-editor/terms.html">1. Terms of Service</a>
              <a class="p-btn-sub" href="text-editor/privacy.html">2. Privacy &amp; Safety</a>
              <a class="p-btn-sub" href="text-editor/licenses.html">3. Open-Source Licenses</a>
              <a class="p-btn-sub" href="text-editor/legal.html">Legal Hub</a>""",
        ),
        (
            """              <a class="p-btn-main" href="visidrive/index.html">Open portal →</a>
              <a class="p-btn-sub" href="visidrive/privacy.html">Privacy &amp; Safety</a>
              <a class="p-btn-sub" href="visidrive/terms.html">Terms of Service</a>
              <a class="p-btn-sub" href="visidrive/licenses.html">Open-Source Licenses</a>""",
            """              <a class="p-btn-main" href="visidrive/index.html">Open portal →</a>
              <a class="p-btn-sub" href="visidrive/terms.html">1. Terms of Service</a>
              <a class="p-btn-sub" href="visidrive/privacy.html">2. Privacy &amp; Safety</a>
              <a class="p-btn-sub" href="visidrive/licenses.html">3. Open-Source Licenses</a>
              <a class="p-btn-sub" href="visidrive/legal.html">Legal Hub</a>""",
        ),
        (
            """              <a class="p-btn-main" href="visitune/index.html">Open portal →</a>
              <a class="p-btn-sub" href="visitune/stations-downloads.html">Stations</a>
              <a class="p-btn-sub" href="visitune/privacy.html">Privacy &amp; Safety</a>
              <a class="p-btn-sub" href="visitune/terms.html">Terms of Service</a>""",
            """              <a class="p-btn-main" href="visitune/index.html">Open portal →</a>
              <a class="p-btn-sub" href="visitune/stations-downloads.html">Stations</a>
              <a class="p-btn-sub" href="visitune/terms.html">1. Terms of Service</a>
              <a class="p-btn-sub" href="visitune/privacy.html">2. Privacy &amp; Safety</a>
              <a class="p-btn-sub" href="visitune/licenses.html">3. Open-Source Licenses</a>
              <a class="p-btn-sub" href="visitune/legal.html">Legal Hub</a>""",
        ),
        (
            """      <div class="footer-links">
        <a href="simpanel/index.html">SimPanel</a>
        <a href="timeliner/index.html">Timeliner</a>
        <a href="notes/index.html">Logix Notes</a>
        <a href="text-editor/index.html">Logix Editor</a>
        <a href="visidrive/index.html">visiDrive</a>
        <a href="visitune/index.html">visiTune</a>
        <a href="mailto:morelogix1@gmail.com">morelogix1@gmail.com</a>
      </div>""",
            """      <div class="footer-links">
        <a href="simpanel/index.html">SimPanel</a>
        <a href="timeliner/index.html">Timeliner</a>
        <a href="notes/index.html">Logix Notes</a>
        <a href="text-editor/index.html">Logix Editor</a>
        <a href="visidrive/index.html">visiDrive</a>
        <a href="visitune/index.html">visiTune</a>
        <a href="legal-links.html">Per-App Legal Links</a>
        <a href="privacy.html">General Privacy</a>
        <a href="mailto:morelogix1@gmail.com">morelogix1@gmail.com</a>
      </div>""",
        ),
    ]
    for old, new in replacements:
        text = replace_once(text, old, new, "index.html")
    path.write_text(text, encoding="utf-8")
    print("OK index.html")


def patch_legal_hub(folder: str, name: str, admob: bool) -> None:
    path = ROOT / folder / "legal.html"
    text = path.read_text(encoding="utf-8")
    ads_terms = (
        " Optional one-line AdMob note for the free version."
        if admob
        else ""
    )
    ads_privacy = (
        " (includes Advertising &amp; Google Services for AdMob)"
        if admob
        else " (no ad SDK)"
    )
    body = LEGAL_HUB_BODY.format(name=name, ads_terms=ads_terms, ads_privacy=ads_privacy)
    pattern = re.compile(r"(<article\b[^>]*>)(.*?)(</article>)", re.DOTALL | re.IGNORECASE)
    m = pattern.search(text)
    if not m:
        raise SystemExit(f"{folder}/legal.html: no article")
    updated = text[: m.start()] + m.group(1) + "\n" + body + "\n    " + m.group(3) + text[m.end() :]
    path.write_text(updated, encoding="utf-8")
    print(f"OK {folder}/legal.html")


def patch_simpanel() -> None:
    path = ROOT / "simpanel" / "index.html"
    text = path.read_text(encoding="utf-8")
    text = replace_once(
        text,
        """        <li><a href="terms.html">Terms</a>
        <a href="privacy.html" class="nav-btn">Privacy Disclaimer</a></li>
        <li><a href="licenses.html" class="nav-btn">Software Licenses</a></li>""",
        """        <li><a href="terms.html">1. Terms of Service</a></li>
        <li><a href="privacy.html">2. Privacy &amp; Safety</a></li>
        <li><a href="licenses.html">3. Open-Source Licenses</a></li>
        <li><a class="nav-btn" href="legal.html">Legal Hub</a></li>""",
        "simpanel nav",
    )
    text = replace_once(
        text,
        """          <h5>Legal &amp; Policy</h5>
          <ul>
            <li><a href="privacy.html">Privacy Disclaimer</a></li>
            <li><a href="licenses.html">Software Licenses</a></li>
            <li><a href="licenses.html#third-party">Third-Party Notices</a></li>
            <li><a href="licenses.html">Aviation Safety Notice</a></li>
            <li><a href="licenses.html">Trademarks Notice</a></li>
          </ul>""",
        """          <h5>Legal &amp; Policy</h5>
          <ul>
            <li><a href="terms.html">1. Terms of Service + Disclaimer</a></li>
            <li><a href="privacy.html">2. Privacy &amp; Safety</a></li>
            <li><a href="licenses.html">3. Open-Source Licenses</a></li>
            <li><a href="licenses.html#third-party">Third-Party Notices</a></li>
            <li><a href="legal.html">Legal Hub</a></li>
            <li><a href="../legal-links.html">Per-App Legal Links</a></li>
          </ul>""",
        "simpanel footer",
    )
    # Fix topbar Privacy → legal-links for discoverability
    text = text.replace(
        '<a href="../privacy.html">Privacy</a>',
        '<a href="../legal-links.html">Legal Links</a>',
        1,
    )
    path.write_text(text, encoding="utf-8")
    print("OK simpanel/index.html")

    # standalone mirror if present
    stand = ROOT / "simpanel" / "standalone.html"
    if stand.exists():
        st = stand.read_text(encoding="utf-8")
        if 'Privacy Disclaimer' in st:
            st = st.replace(
                """        <li><a href="terms.html">Terms</a>
        <a href="privacy.html" class="nav-btn">Privacy Disclaimer</a></li>
        <li><a href="licenses.html" class="nav-btn">Software Licenses</a></li>""",
                """        <li><a href="terms.html">1. Terms of Service</a></li>
        <li><a href="privacy.html">2. Privacy &amp; Safety</a></li>
        <li><a href="licenses.html">3. Open-Source Licenses</a></li>
        <li><a class="nav-btn" href="legal.html">Legal Hub</a></li>""",
            )
            st = st.replace(
                """            <li><a href="privacy.html">Privacy Disclaimer</a></li>
            <li><a href="licenses.html">Software Licenses</a></li>
            <li><a href="licenses.html#third-party">Third-Party Notices</a></li>
            <li><a href="licenses.html">Aviation Safety Notice</a></li>
            <li><a href="licenses.html">Trademarks Notice</a></li>""",
                """            <li><a href="terms.html">1. Terms of Service + Disclaimer</a></li>
            <li><a href="privacy.html">2. Privacy &amp; Safety</a></li>
            <li><a href="licenses.html">3. Open-Source Licenses</a></li>
            <li><a href="licenses.html#third-party">Third-Party Notices</a></li>
            <li><a href="legal.html">Legal Hub</a></li>""",
            )
            stand.write_text(st, encoding="utf-8")
            print("OK simpanel/standalone.html")


def patch_notes() -> None:
    path = ROOT / "notes" / "index.html"
    text = path.read_text(encoding="utf-8")
    text = replace_once(
        text,
        """        <li><a href="#disclaimer">Terms of Service</a></li>
        <li><a href="#privacy-summary">Privacy &amp; Safety</a></li>
        <li><a class="nav-btn" href="#licensing">Open-Source Licenses</a></li>""",
        """        <li><a href="terms.html">1. Terms of Service</a></li>
        <li><a href="privacy.html">2. Privacy &amp; Safety</a></li>
        <li><a href="licenses.html">3. Open-Source Licenses</a></li>
        <li><a class="nav-btn" href="legal.html">Legal Hub</a></li>""",
        "notes nav",
    )
    text = replace_once(
        text,
        """          <h5>Legal and contact</h5>
          <ul>
            <li><a href="#disclaimer">1. Terms of Service</a></li>
            <li><a href="#privacy-summary">2. Privacy &amp; Safety</a></li>
            <li><a href="#licensing">3. Open-Source Licenses</a></li>
""",
        """          <h5>Legal and contact</h5>
          <ul>
            <li><a href="terms.html">1. Terms of Service + Disclaimer</a></li>
            <li><a href="privacy.html">2. Privacy &amp; Safety</a></li>
            <li><a href="licenses.html">3. Open-Source Licenses</a></li>
            <li><a href="legal.html">Legal Hub</a></li>
            <li><a href="../legal-links.html">Per-App Legal Links</a></li>
""",
        "notes footer",
    )
    text = text.replace(
        '<a href="../privacy.html">Privacy</a>',
        '<a href="../legal-links.html">Legal Links</a>',
        1,
    )
    # Point summary intros to full pages more clearly
    text = text.replace(
        "Full pages: <a href=\"terms.html\">terms.html</a>, <a href=\"privacy.html\">privacy.html</a>, <a href=\"licenses.html\">licenses.html</a>.",
        "Full pages (same order as <a href=\"../legal-links.html\">legal-links.html</a>): "
        "<a href=\"terms.html\">terms.html</a>, <a href=\"privacy.html\">privacy.html</a>, "
        "<a href=\"licenses.html\">licenses.html</a>, <a href=\"legal.html\">legal.html</a>.",
    )
    path.write_text(text, encoding="utf-8")
    print("OK notes/index.html")


def patch_editor() -> None:
    path = ROOT / "text-editor" / "index.html"
    text = path.read_text(encoding="utf-8")
    text = replace_once(
        text,
        """        <li><a href="#disclaimer">Disclaimer</a></li>
        <li><a href="#licensing">Licensing</a></li>
        <li><a href="#notes">Support</a></li>
        <li><a href="#disclaimer">Terms of Service</a></li>
        <li><a href="#privacy-summary">Privacy &amp; Safety</a></li>
        <li><a class="nav-btn" href="#licensing">Open-Source Licenses</a></li>""",
        """        <li><a href="#notes">Support</a></li>
        <li><a href="user-guide.html">User Guide</a></li>
        <li><a href="terms.html">1. Terms of Service</a></li>
        <li><a href="privacy.html">2. Privacy &amp; Safety</a></li>
        <li><a href="licenses.html">3. Open-Source Licenses</a></li>
        <li><a class="nav-btn" href="legal.html">Legal Hub</a></li>""",
        "editor nav",
    )
    text = replace_once(
        text,
        """          <h5>Legal and contact</h5>
          <ul>
            <li><a href="#disclaimer">1. Terms of Service</a></li>
            <li><a href="#privacy-summary">2. Privacy &amp; Safety</a></li>
            <li><a href="#licensing">3. Open-Source Licenses</a></li><!--keep-->
""",
        """          <h5>Legal and contact</h5>
          <ul>
            <li><a href="terms.html">1. Terms of Service + Disclaimer</a></li>
            <li><a href="privacy.html">2. Privacy &amp; Safety</a></li>
            <li><a href="licenses.html">3. Open-Source Licenses</a></li>
            <li><a href="legal.html">Legal Hub</a></li>
            <li><a href="../legal-links.html">Per-App Legal Links</a></li>
""",
        "editor footer",
    )
    text = text.replace(
        '<a href="../privacy.html">Privacy</a>',
        '<a href="../legal-links.html">Legal Links</a>',
        1,
    )
    text = text.replace(
        "Full pages: <a href=\"terms.html\">terms.html</a>, <a href=\"privacy.html\">privacy.html</a>, <a href=\"licenses.html\">licenses.html</a>.",
        "Full pages (same order as <a href=\"../legal-links.html\">legal-links.html</a>): "
        "<a href=\"terms.html\">terms.html</a>, <a href=\"privacy.html\">privacy.html</a>, "
        "<a href=\"licenses.html\">licenses.html</a>, <a href=\"legal.html\">legal.html</a>.",
    )
    path.write_text(text, encoding="utf-8")
    print("OK text-editor/index.html")


def patch_visitune() -> None:
    path = ROOT / "visitune" / "index.html"
    text = path.read_text(encoding="utf-8")
    text = replace_once(
        text,
        """        <li><a class="nav-btn" href="privacy.html">Privacy</a></li>
        <li><a class="nav-btn" href="stations-downloads.html">Stations</a></li>""",
        """        <li><a href="stations-downloads.html">Stations</a></li>
        <li><a href="terms.html">1. Terms of Service</a></li>
        <li><a href="privacy.html">2. Privacy &amp; Safety</a></li>
        <li><a href="licenses.html">3. Open-Source Licenses</a></li>
        <li><a class="nav-btn" href="legal.html">Legal Hub</a></li>""",
        "visitune nav",
    )
    text = replace_once(
        text,
        """          <h5>MoreLogix</h5>
          <ul>
            <li><a href="../index.html">Home</a></li>
            <li><a href="#about">visiTune About</a></li>
            <li><a href="privacy.html">visiTune Privacy</a></li>
            <li><a href="stations-downloads.html">Stations Downloads</a></li>
            <li><a href="mailto:morelogix1@gmail.com">morelogix1@gmail.com</a></li>
          </ul>""",
        """          <h5>Legal &amp; MoreLogix</h5>
          <ul>
            <li><a href="../index.html">Home</a></li>
            <li><a href="stations-downloads.html">Stations Downloads</a></li>
            <li><a href="terms.html">1. Terms of Service + Disclaimer</a></li>
            <li><a href="privacy.html">2. Privacy &amp; Safety</a></li>
            <li><a href="licenses.html">3. Open-Source Licenses</a></li>
            <li><a href="legal.html">Legal Hub</a></li>
            <li><a href="../legal-links.html">Per-App Legal Links</a></li>
            <li><a href="mailto:morelogix1@gmail.com">morelogix1@gmail.com</a></li>
          </ul>""",
        "visitune footer",
    )
    text = text.replace(
        "Privacy details are on the <a href=\"privacy.html\">visiTune Privacy</a> page.",
        "Legal documents: <a href=\"terms.html\">Terms</a>, <a href=\"privacy.html\">Privacy &amp; Safety</a>, "
        "<a href=\"licenses.html\">Open-Source Licenses</a>, <a href=\"legal.html\">Legal Hub</a>.",
    )
    text = text.replace(
        '<a href="../privacy.html">Privacy</a>',
        '<a href="../legal-links.html">Legal Links</a>',
        1,
    )
    path.write_text(text, encoding="utf-8")
    print("OK visitune/index.html")


def patch_visidrive() -> None:
    path = ROOT / "visidrive" / "index.html"
    text = path.read_text(encoding="utf-8")
    text = replace_once(
        text,
        """        <li><a href="#licensing">Licensing</a></li>
        <li><a href="#disclaimer">Disclaimer</a></li>
        <li><a class="nav-btn" href="#download">Download</a></li>""",
        """        <li><a href="terms.html">1. Terms of Service</a></li>
        <li><a href="privacy.html">2. Privacy &amp; Safety</a></li>
        <li><a href="licenses.html">3. Open-Source Licenses</a></li>
        <li><a href="legal.html">Legal Hub</a></li>
        <li><a class="nav-btn" href="#download">Download</a></li>""",
        "visidrive nav",
    )
    text = replace_once(
        text,
        """            <li><a href="#download">Download</a></li>
            <li><a href="#licensing">Licensing</a></li>
            <li><a href="#disclaimer">Disclaimer</a></li>
          </ul>
        </div>
        <div class="footer-col">
          <h5>MoreLogix</h5>
          <ul>
            <li><a href="../index.html">Home</a></li>
            <li><a href="mailto:morelogix1@gmail.com">morelogix1@gmail.com</a></li>
          </ul>""",
        """            <li><a href="#download">Download</a></li>
            <li><a href="#licensing">Licensing summary</a></li>
          </ul>
        </div>
        <div class="footer-col">
          <h5>Legal &amp; MoreLogix</h5>
          <ul>
            <li><a href="../index.html">Home</a></li>
            <li><a href="terms.html">1. Terms of Service + Disclaimer</a></li>
            <li><a href="privacy.html">2. Privacy &amp; Safety</a></li>
            <li><a href="licenses.html">3. Open-Source Licenses</a></li>
            <li><a href="legal.html">Legal Hub</a></li>
            <li><a href="../legal-links.html">Per-App Legal Links</a></li>
            <li><a href="mailto:morelogix1@gmail.com">morelogix1@gmail.com</a></li>
          </ul>""",
        "visidrive footer",
    )
    text = text.replace(
        'By downloading or using Logix visiDrive you accept the <a href="#licensing">licensing terms</a> and the <a href="#disclaimer">disclaimer</a> below.',
        'By downloading or using Logix visiDrive you accept the '
        '<a href="terms.html">Terms of Service + Disclaimer</a>, '
        '<a href="privacy.html">Privacy &amp; Safety</a>, and '
        '<a href="licenses.html">Open-Source Licenses</a>. '
        'Summaries also appear below; full hub: <a href="legal.html">legal.html</a>.',
    )
    text = text.replace(
        '<a href="../privacy.html">Privacy</a>',
        '<a href="../legal-links.html">Legal Links</a>',
        1,
    )
    path.write_text(text, encoding="utf-8")
    print("OK visidrive/index.html")


def patch_timeliner() -> None:
    path = ROOT / "timeliner" / "index.html"
    text = path.read_text(encoding="utf-8")
    # Already has good order; add legal-links to footer and topbar
    text = text.replace(
        '<a href="../privacy.html">Privacy</a>',
        '<a href="../legal-links.html">Legal Links</a>',
        1,
    )
    old_footer = (
        '<span><a href="../index.html">MoreLogix Home</a> · <a href="terms.html">Terms of Service</a> · '
        '<a href="privacy.html">Privacy &amp; Safety</a> · <a href="licenses.html">Open-Source Licenses</a> · '
        '<a href="mailto:morelogix1@gmail.com">morelogix1@gmail.com</a></span>'
    )
    new_footer = (
        '<span><a href="../index.html">MoreLogix Home</a> · <a href="terms.html">1. Terms</a> · '
        '<a href="privacy.html">2. Privacy &amp; Safety</a> · <a href="licenses.html">3. Licenses</a> · '
        '<a href="legal.html">Legal Hub</a> · <a href="../legal-links.html">Per-App Legal Links</a> · '
        '<a href="mailto:morelogix1@gmail.com">morelogix1@gmail.com</a></span>'
    )
    if old_footer in text:
        text = text.replace(old_footer, new_footer)
    path.write_text(text, encoding="utf-8")
    print("OK timeliner/index.html")

    stand = ROOT / "timeliner" / "standalone.html"
    if stand.exists():
        st = stand.read_text(encoding="utf-8")
        st_old = (
            '<span><a href="https://morelogix.github.io/">MoreLogix Home</a> · <a href="terms.html">Terms of Service</a> · '
            '<a href="privacy.html">Privacy &amp; Safety</a> · <a href="licenses.html">Open-Source Licenses</a> · '
            '<a href="mailto:morelogix1@gmail.com">morelogix1@gmail.com</a></span>'
        )
        st_new = (
            '<span><a href="https://morelogix.github.io/">MoreLogix Home</a> · <a href="terms.html">1. Terms</a> · '
            '<a href="privacy.html">2. Privacy &amp; Safety</a> · <a href="licenses.html">3. Licenses</a> · '
            '<a href="legal.html">Legal Hub</a> · '
            '<a href="mailto:morelogix1@gmail.com">morelogix1@gmail.com</a></span>'
        )
        if st_old in st:
            stand.write_text(st.replace(st_old, st_new), encoding="utf-8")
            print("OK timeliner/standalone.html")


def patch_doc_footers() -> None:
    """Ensure legal doc footers mention legal hub / legal-links where missing is fine; skip."""
    pass


def main() -> None:
    patch_home()
    patch_legal_hub("simpanel", "Logix SimPanel", False)
    patch_legal_hub("timeliner", "Logix Timeliner", False)
    patch_legal_hub("notes", "Logix Notes", True)
    patch_legal_hub("text-editor", "Logix Editor", True)
    patch_legal_hub("visidrive", "Logix visiDrive", False)
    patch_legal_hub("visitune", "visiTune", True)
    patch_simpanel()
    patch_notes()
    patch_editor()
    patch_visitune()
    patch_visidrive()
    patch_timeliner()
    print("Portal legal links organized.")


if __name__ == "__main__":
    main()
