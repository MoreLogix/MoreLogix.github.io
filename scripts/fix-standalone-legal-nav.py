#!/usr/bin/env python3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

LEGAL_NAV = """        <li><a href="terms.html">1. Terms of Service</a></li>
        <li><a href="privacy.html">2. Privacy &amp; Safety</a></li>
        <li><a href="licenses.html">3. Open-Source Licenses</a></li>
        <li><a class="nav-btn" href="legal.html">Legal Hub</a></li>"""

LEGAL_FOOTER = """            <li><a href="terms.html">1. Terms of Service + Disclaimer</a></li>
            <li><a href="privacy.html">2. Privacy &amp; Safety</a></li>
            <li><a href="licenses.html">3. Open-Source Licenses</a></li>
            <li><a href="legal.html">Legal Hub</a></li>"""


def must_replace(text: str, old: str, new: str, label: str) -> str:
    if old not in text:
        raise SystemExit(f"{label}: not found")
    return text.replace(old, new, 1)


def main() -> None:
    # notes
    p = ROOT / "notes" / "standalone.html"
    t = p.read_text(encoding="utf-8")
    t = must_replace(
        t,
        """        <li><a href="#disclaimer">Terms</a></li>
        <li><a href="#licensing">Licensing</a></li>
        <li><a class="nav-btn" href="#privacy-summary">Privacy</a></li>""",
        LEGAL_NAV,
        "notes nav",
    )
    t = must_replace(
        t,
        """            <li><a href="#privacy-summary">Privacy policy</a></li>
            <li><a href="#disclaimer">Terms of use</a></li>
            <li><a href="#licensing">Licensing</a></li>""",
        LEGAL_FOOTER,
        "notes footer",
    )
    t = t.replace(
        'Legal documents are summarized in full below: see <a href="#privacy-summary">Privacy Policy</a>, <a href="#disclaimer">Terms of Use</a>, and <a href="#licensing">Licensing</a>.',
        'Legal documents: <a href="terms.html">1. Terms of Service</a>, <a href="privacy.html">2. Privacy &amp; Safety</a>, <a href="licenses.html">3. Open-Source Licenses</a>, <a href="legal.html">Legal Hub</a>. Summaries also appear below.',
    )
    p.write_text(t, encoding="utf-8")
    print("OK notes/standalone.html")

    # editor
    p = ROOT / "text-editor" / "standalone.html"
    t = p.read_text(encoding="utf-8")
    t = must_replace(
        t,
        """        <li><a href="#disclaimer">Disclaimer</a></li>
        <li><a href="#licensing">Licensing</a></li>
        <li><a href="#notes">Support</a></li>
        <li><a class="nav-btn" href="#privacy-summary">Privacy</a></li>""",
        """        <li><a href="#notes">Support</a></li>
        <li><a href="user-guide.html">User Guide</a></li>
"""
        + LEGAL_NAV,
        "editor nav",
    )
    if 'href="#privacy-summary">Your data</a>' in t:
        t = must_replace(
            t,
            """            <li><a href="#privacy-summary">Your data</a></li>
            <li><a href="#disclaimer">Disclaimer</a></li>
            <li><a href="#licensing">Licensing</a></li>""",
            """            <li><a href="#notes">Availability</a></li>""",
            "editor on-page",
        )
    t = must_replace(
        t,
        """            <li><a href="#privacy-summary">Privacy policy</a></li>
            <li><a href="#disclaimer">Disclaimer</a></li>
            <li><a href="#licensing">Licensing</a></li>""",
        LEGAL_FOOTER,
        "editor footer",
    )
    t = t.replace(
        'Privacy, disclaimer, and licensing terms are on this page: see <a href="#privacy-summary">Privacy policy</a>, <a href="#disclaimer">Disclaimer</a>, and <a href="#licensing">Licensing</a>.',
        'Legal documents: <a href="terms.html">1. Terms of Service</a>, <a href="privacy.html">2. Privacy &amp; Safety</a>, <a href="licenses.html">3. Open-Source Licenses</a>, <a href="legal.html">Legal Hub</a>. Summaries also appear below.',
    )
    p.write_text(t, encoding="utf-8")
    print("OK text-editor/standalone.html")

    # visitune
    p = ROOT / "visitune" / "standalone.html"
    t = p.read_text(encoding="utf-8")
    t = must_replace(
        t,
        """        <li><a class="nav-btn" href="privacy.html">Privacy</a></li>
        <li><a class="nav-btn" href="stations-downloads.html">Stations</a></li>""",
        """        <li><a href="stations-downloads.html">Stations</a></li>
"""
        + LEGAL_NAV,
        "visitune nav",
    )
    t = must_replace(
        t,
        """            <li><a href="privacy.html">visiTune Privacy</a></li>
            <li><a href="stations-downloads.html">Stations Downloads</a></li>""",
        """            <li><a href="stations-downloads.html">Stations Downloads</a></li>
"""
        + LEGAL_FOOTER,
        "visitune footer",
    )
    t = t.replace(
        'Privacy details are on the <a href="privacy.html">visiTune Privacy</a> page.',
        'Legal documents: <a href="terms.html">Terms</a>, <a href="privacy.html">Privacy &amp; Safety</a>, <a href="licenses.html">Open-Source Licenses</a>, <a href="legal.html">Legal Hub</a>.',
    )
    p.write_text(t, encoding="utf-8")
    print("OK visitune/standalone.html")

    # visidrive
    p = ROOT / "visidrive" / "standalone.html"
    t = p.read_text(encoding="utf-8")
    t = must_replace(
        t,
        """        <li><a href="#licensing">Licensing</a></li>
        <li><a href="#disclaimer">Disclaimer</a></li>
        <li><a class="nav-btn" href="#download">Download</a></li>""",
        LEGAL_NAV
        + """
        <li><a class="nav-btn" href="#download">Download</a></li>""",
        "visidrive nav",
    )
    t = must_replace(
        t,
        """            <li><a href="#licensing">Licensing</a></li>
            <li><a href="#disclaimer">Disclaimer</a></li>""",
        LEGAL_FOOTER,
        "visidrive footer",
    )
    t = t.replace(
        'By downloading or using Logix visiDrive you accept the <a href="#licensing">licensing terms</a> and the <a href="#disclaimer">disclaimer</a> below.',
        'By downloading or using Logix visiDrive you accept the <a href="terms.html">Terms of Service + Disclaimer</a>, <a href="privacy.html">Privacy &amp; Safety</a>, and <a href="licenses.html">Open-Source Licenses</a>.',
    )
    p.write_text(t, encoding="utf-8")
    print("OK visidrive/standalone.html")

    # timeliner
    p = ROOT / "timeliner" / "standalone.html"
    t = p.read_text(encoding="utf-8")
    t = must_replace(
        t,
        """        <a href="terms.html">Terms of Service</a>
        <a href="privacy.html">Privacy &amp; Safety</a>
        <a href="licenses.html">Open-Source Licenses</a>
        <a href="legal.html">Legal Hub</a>""",
        """        <a href="terms.html">1. Terms of Service</a>
        <a href="privacy.html">2. Privacy &amp; Safety</a>
        <a href="licenses.html">3. Open-Source Licenses</a>
        <a href="legal.html">Legal Hub</a>""",
        "timeliner nav",
    )
    p.write_text(t, encoding="utf-8")
    print("OK timeliner/standalone.html")

    # also fix notes in-page licensing pointer inside index if still #licensing
    notes = ROOT / "notes" / "index.html"
    nt = notes.read_text(encoding="utf-8")
    nt2 = nt.replace('see <a href="#licensing">Licensing</a>', 'see <a href="licenses.html">Open-Source Licenses</a>')
    if nt2 != nt:
        notes.write_text(nt2, encoding="utf-8")
        print("OK notes/index.html in-body license link")

    print("Standalone legal nav fixed.")


if __name__ == "__main__":
    main()
