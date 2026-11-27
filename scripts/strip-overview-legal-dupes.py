#!/usr/bin/env python3
"""
1) Merge unique overview legal content into dedicated legal docs.
2) Replace long in-page legal sections on product overviews with a short Legal card.
"""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]

LEGAL_CARD = """
  <section id="legal" class="section">
    <div class="container">
      <div class="section-header">
        <div class="section-eyebrow">Legal</div>
        <h2 class="section-title">Legal documents</h2>
        <p class="section-desc">Full legal text lives on dedicated pages in the same order as <a href="../legal-links.html">Per-Application Legal Links</a>. Product overviews no longer duplicate those documents.</p>
      </div>
      <div class="policy-box">
        <ol style="margin:0 0 12px 1.2rem; line-height:1.7;">
          <li><strong><a href="terms.html">Terms of Service + Disclaimer</a></strong> — licence, mandatory Disclaimer, and product-specific limits.</li>
          <li><strong><a href="privacy.html">Privacy &amp; Safety Policy</a></strong> — data handling and safety{ads}.</li>
          <li><strong><a href="licenses.html">Open-Source Licensing Declaration</a></strong> — third-party component table and license texts only.</li>
        </ol>
        <p style="margin:0;"><a href="legal.html">Legal Hub</a> · <a href="../legal-links.html">Per-App Legal Links</a>{extra}</p>
      </div>
    </div>
  </section>
"""


def replace_article_inner(path: Path, inner: str) -> None:
    text = path.read_text(encoding="utf-8")
    pattern = re.compile(r"(<article\b[^>]*>)(.*?)(</article>)", re.DOTALL | re.IGNORECASE)
    m = pattern.search(text)
    if not m:
        raise SystemExit(f"No article in {path}")
    path.write_text(
        text[: m.start()] + m.group(1) + "\n" + inner.strip() + "\n    " + m.group(3) + text[m.end() :],
        encoding="utf-8",
    )


def cut_sections(html: str, start_pat: str, end_pat: str, label: str) -> str:
    m = re.search(start_pat, html, flags=re.IGNORECASE)
    if not m:
        print(f"  skip cut ({label}): start not found")
        return html
    n = re.search(end_pat, html[m.start() :], flags=re.IGNORECASE)
    if not n:
        raise SystemExit(f"{label}: end not found")
    end = m.start() + n.start()
    return html[: m.start()] + html[end:]


def insert_before_footer(html: str, card: str) -> str:
    # Prefer before lightbox, else before footer
    for marker in (
        "  <!-- Lightbox Modal -->",
        '  <div id="lightboxModal"',
        "  <footer class=\"footer\">",
        "<footer class=\"footer\">",
    ):
        if marker in html:
            return html.replace(marker, card + "\n" + marker, 1)
    raise SystemExit("footer/lightbox marker not found")


def enrich_simpanel_privacy() -> None:
    path = ROOT / "simpanel" / "privacy.html"
    text = path.read_text(encoding="utf-8")
    needle = "<h2>2. Technical &amp; Usage Data We Collect</h2>"
    if "LAN and local network" in text:
        print("simpanel privacy already enriched")
        return
    extra = """
<h2>2. Technical &amp; Usage Data We Collect</h2>
<ul>
  <li>The current local product has no MoreLogix cloud login and no product analytics pipeline (no Google Analytics, Mixpanel, or similar). We do not monetize or profile behavior inside the local apps, and we do not ask for names, email addresses, phone numbers, or SimPanel accounts.</li>
  <li><strong>LAN and local network only:</strong> Central (typically port 3000), Studio (3001), and Station (3002) are meant for this machine and devices on your Wi‑Fi or Ethernet. Open tabs send heartbeats to Central on the host PC (cockpit name, screen preset, instance id) so Live Clients can list them — that traffic stays on your LAN.</li>
  <li><strong>Simulators, bridges, and telemetry:</strong> When you connect MSFS, X‑Plane, DCS, GeoFS, vJoy, or other adapters, SimPanel exchanges sim variables and commands between your sim and your browsers/bridges on the local network. Bridge logs and config files stay local. A GeoFS bridge WebView follows GeoFS’s own site policies.</li>
  <li><strong>Webhooks and URLs you configure:</strong> If you bind an HTTP webhook or custom URL on a control, SimPanel sends requests only to the endpoint you entered. MoreLogix is not in that path unless you deliberately point a webhook at us.</li>
  <li><strong>Browser permissions:</strong> Studio or Station may ask for microphone / audio-output listing permission so speaker labels appear in settings. Denying permission still allows clicks via the default playback device.</li>
  <li>When browsing product pages on https://morelogix.github.io, standard web host logs may record IP address, browser type, timestamps, and referring pages.</li>
</ul>
"""
    # Replace existing section 2 block through section 3
    pat = re.compile(
        r"<h2>2\. Technical &amp; Usage Data We Collect</h2>.*?(?=<h2 id=\"advertising-google-services\">)",
        re.DOTALL,
    )
    if not pat.search(text):
        raise SystemExit("simpanel privacy section 2 not found")
    text = pat.sub(extra.strip() + "\n\n", text)
    # Expand future online note if short
    if "By choosing to upload or publish a cockpit" not in text:
        text = text.replace(
            "<p>A possible future online SimPanel service (accounts, cloud sync, sharing) is not available today; if launched, updated privacy terms will be published first.</p>",
            "<p><strong>Possible future online service (not available today):</strong> MoreLogix may later offer an optional server-based SimPanel experience with user accounts and sync. That service does not exist in the current offline-first release. If launched, updated privacy and terms will be published first. By choosing to upload or publish a cockpit to such a service, you would not retain exclusive ownership of that design within the platform rules — do not upload material you are not willing to have redistributed. Local LAN/desktop workflows remain separate unless you explicitly opt in.</p>",
        )
    path.write_text(text, encoding="utf-8")
    print("OK enriched simpanel/privacy.html")


def enrich_simpanel_licenses() -> None:
    path = ROOT / "simpanel" / "licenses.html"
    text = path.read_text(encoding="utf-8")
    if "CTrue.FsConnect" in text and "Source (GitHub)" in text:
        print("simpanel licenses already enriched")
        return
    old = """<h2>3. Connected simulators &amp; SDKs (not open-source notices)</h2>
<p>Flight simulators and browser sims (MSFS, GeoFS, DCS, X-Plane, FlightGear, Prepar3D, etc.) are third-party products under their own EULAs. Microsoft SimConnect (via CTrue.FsConnect) is not open source. SimPanel only connects locally to software you already run.</p>
<p>Regenerate full machine notices from the SimPanel repo with <code>npm run licenses:notices</code>. See also GitHub <code>LICENSE</code> and release <code>THIRD_PARTY_NOTICES.txt</code>.</p>"""
    new = """<h2>3. Distribution notices &amp; connected simulators</h2>
<p>The full MIT license text for MoreLogix application source also appears in <strong>Studio / Station → Settings → About → License used</strong>, and in the <a href="https://github.com/MoreLogix/Logix-Simpanel/blob/main/LICENSE" target="_blank" rel="noopener">project LICENSE file</a> on GitHub.</p>
<table>
  <thead><tr><th>Channel</th><th>What to include</th></tr></thead>
  <tbody>
    <tr><td><strong>Source (GitHub / clone)</strong></td><td>Root <code>LICENSE</code> (MIT), <code>THIRD_PARTY_NOTICES.txt</code>, and legal notice files in the repository.</td></tr>
    <tr><td><strong>Binary / zip release</strong></td><td>Same files in the bundle; MSFS bridge publish copies notices beside <code>SimPanel.MsfsBridge.exe</code>.</td></tr>
  </tbody>
</table>
<p>Flight simulators and browser sims (MSFS, GeoFS, DCS, X-Plane, FlightGear, Prepar3D, etc.) are third-party products under their own EULAs. SimPanel only connects locally to software you already run and does not grant a game or sim license.</p>
<ul>
  <li><strong>MSFS bridge:</strong> CTrue.FsConnect (MIT) may include <strong>Microsoft SimConnect</strong> binaries (SDK terms, not open source / not MIT).</li>
  <li>Per-platform notes and trademarks are also listed in-app under <strong>About → License used</strong>.</li>
</ul>
<p>Regenerate full machine notices from the SimPanel repo with <code>npm run licenses:notices</code>. See also <a href="https://github.com/MoreLogix/Logix-Simpanel/blob/main/legal/THIRD_PARTY_NOTICES.txt" target="_blank" rel="noopener">THIRD_PARTY_NOTICES.txt</a> and <a href="https://github.com/MoreLogix/Logix-Simpanel/blob/main/legal/THIRD_PARTY_LICENSES.md" target="_blank" rel="noopener">THIRD_PARTY_LICENSES.md</a>.</p>"""
    if old not in text:
        raise SystemExit("simpanel licenses section 3 not found")
    path.write_text(text.replace(old, new), encoding="utf-8")
    print("OK enriched simpanel/licenses.html")


def rewrite_visidrive_licenses() -> None:
    inner = """
<h1>Logix visiDrive — Open-Source Licensing Declaration</h1>
<p><strong>Publisher:</strong> MoreLogix &nbsp;·&nbsp; <strong>Platform:</strong> Windows portable / installer &nbsp;·&nbsp; <strong>Updated:</strong> 28 November 2026 &nbsp;·&nbsp; <strong>Product version:</strong> 1.0.0</p>
<p>This page is document <strong>#3</strong> (open-source notices only). Terms: <a href="terms.html">terms.html</a>. Privacy: <a href="privacy.html">privacy.html</a>.</p>
<p>Logix visiDrive itself is proprietary MoreLogix software. The Windows build includes the third-party components listed below (from the shipped dependency / installer set).</p>

<h2>1. Summary of Third-Party Components</h2>
<table>
  <thead>
    <tr>
      <th>Component / Library</th>
      <th>Version</th>
      <th>License Type</th>
      <th>Copyright Holder</th>
    </tr>
  </thead>
  <tbody>
    <tr><td><strong>Logix visiDrive (application)</strong></td><td>1.0.0</td><td>Proprietary — All rights reserved</td><td>Copyright (c) 2026 MoreLogix</td></tr>
    <tr><td><strong>.NET runtime and WPF</strong></td><td>as shipped with the Windows build</td><td>MIT License</td><td>.NET Foundation and Contributors</td></tr>
    <tr><td><strong>SkiaSharp</strong></td><td>as shipped</td><td>MIT License</td><td>Microsoft Corporation</td></tr>
    <tr><td><strong>Skia</strong> (graphics engine used by SkiaSharp)</td><td>as shipped via SkiaSharp</td><td>BSD 3-Clause License</td><td>Google LLC</td></tr>
    <tr><td><strong>CommunityToolkit.Mvvm</strong></td><td>as shipped</td><td>MIT License</td><td>.NET Foundation and Contributors</td></tr>
    <tr><td><strong>Inno Setup</strong> (installer only)</td><td>as used for setup builds</td><td>Inno Setup License</td><td>Jordan Russell and Martijn Laan</td></tr>
  </tbody>
</table>
<p>Optional accompanying files typically include help HTML and language files under <code>lang\\</code>. Settings may live beside the executable (portable mode) or under <code>%LOCALAPPDATA%\\MoreLogix\\visiDrive\\</code>.</p>

<h2>2. Full License Texts</h2>
<p>Only the license families used by the open-source components above are summarized here. Full upstream texts are linked from each project.</p>
<h3>A. MIT License</h3>
<pre style="white-space:pre-wrap;font-size:0.85rem;line-height:1.45;background:#f8fafc;border:1px solid #dbe4f0;border-radius:8px;padding:14px;">Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:
The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.
THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</pre>
<p>Upstream MIT texts: <a href="https://github.com/dotnet/runtime/blob/main/LICENSE.TXT" target="_blank" rel="noopener">.NET</a>, <a href="https://github.com/mono/SkiaSharp/blob/main/LICENSE.md" target="_blank" rel="noopener">SkiaSharp</a>, <a href="https://github.com/CommunityToolkit/dotnet/blob/main/License.md" target="_blank" rel="noopener">CommunityToolkit.Mvvm</a>.</p>
<h3>D. BSD 3-Clause License (Skia)</h3>
<pre style="white-space:pre-wrap;font-size:0.85rem;line-height:1.45;background:#f8fafc;border:1px solid #dbe4f0;border-radius:8px;padding:14px;">Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:
1. Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.
2. Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.
3. Neither the name of the copyright holder nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.
THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS" AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES.</pre>
<p>Full Skia license: <a href="https://skia.googlesource.com/skia/+/main/LICENSE" target="_blank" rel="noopener">skia LICENSE</a>. Inno Setup: <a href="https://jrsoftware.org/files/is/license.txt" target="_blank" rel="noopener">Inno Setup License</a>.</p>

<h2>3. Trademarks</h2>
<p>Windows, .NET, OneDrive and SmartScreen are trademarks of the Microsoft group of companies. All other names are the property of their respective owners. Logix visiDrive is not affiliated with or endorsed by any of them.</p>

<h2>4. Contact</h2>
<p>License inquiries: <a href="mailto:morelogix1@gmail.com">morelogix1@gmail.com</a></p>
"""
    replace_article_inner(ROOT / "visidrive" / "licenses.html", inner)
    print("OK rewrote visidrive/licenses.html from overview package list")


def strip_file(path: Path, ads: str, extra: str, patterns: list[tuple[str, str, str]]) -> None:
    html = path.read_text(encoding="utf-8")
    for start, end, label in patterns:
        html = cut_sections(html, start, end, f"{path.name}:{label}")
    # Update about/support blurb if it still says summaries appear below
    html = html.replace(
        " Short summaries also appear below on this page.",
        "",
    )
    html = html.replace(
        " Summaries also appear below; full hub: <a href=\"legal.html\">legal.html</a>.",
        " Full hub: <a href=\"legal.html\">legal.html</a>.",
    )
    html = html.replace(
        " Summaries also appear below.",
        "",
    )
    card = LEGAL_CARD.format(ads=ads, extra=extra)
    if 'id="legal"' not in html:
        html = insert_before_footer(html, card)
    path.write_text(html, encoding="utf-8")
    print(f"OK stripped legal dupes: {path.relative_to(ROOT)}")


def fix_visitune_stations() -> None:
    path = ROOT / "visitune" / "stations-downloads.html"
    text = path.read_text(encoding="utf-8")
    old = """      <a href="stations-downloads.html" class="active">Stations Downloads</a>
      <a href="privacy.html">Privacy Policy</a>
      <a href="terms.html">Terms of Use</a>
      <a href="legal-notices.html">Legal Notices</a>
      <a href="licensing.html">Open Source Licenses</a>"""
    new = """      <a href="stations-downloads.html" class="active">Stations Downloads</a>
      <a href="terms.html">1. Terms of Service</a>
      <a href="privacy.html">2. Privacy &amp; Safety</a>
      <a href="licenses.html">3. Open-Source Licenses</a>
      <a href="legal.html">Legal Hub</a>"""
    if old in text:
        text = text.replace(old, new)
        text = text.replace(
            '<a href="../privacy.html">Privacy</a>',
            '<a href="../legal-links.html">Legal Links</a>',
        )
        text = text.replace(
            '<a href="../privacy.html">Privacy</a>',
            '<a href="../legal-links.html">Legal Links</a>',
        )
        # footer
        text = text.replace(
            '<span><a href="../index.html">MoreLogix Home</a> · <a href="../privacy.html">Privacy</a> · <a href="mailto:morelogix1@gmail.com">morelogix1@gmail.com</a></span>',
            '<span><a href="../index.html">MoreLogix Home</a> · <a href="legal.html">Legal Hub</a> · <a href="../legal-links.html">Per-App Legal Links</a> · <a href="mailto:morelogix1@gmail.com">morelogix1@gmail.com</a></span>',
        )
        path.write_text(text, encoding="utf-8")
        print("OK visitune/stations-downloads.html")


def main() -> None:
    enrich_simpanel_privacy()
    enrich_simpanel_licenses()
    rewrite_visidrive_licenses()

    sim_extra = ' · <a href="terms.html#disclaimer">Aviation / simulation Disclaimer</a>'
    strip_file(
        ROOT / "simpanel" / "index.html",
        " (no ad SDK)",
        sim_extra,
        [
            (r'<!-- Section: Privacy Disclaimer \(In-Page\) -->\s*<section id="privacy"', r'<!-- Lightbox Modal -->', "privacy"),
            (r'<!-- Section: Software Licenses \(In-Page\) -->\s*<section id="licenses"', r'(?:<!-- Lightbox Modal -->|<div id="lightboxModal")', "licenses"),
        ],
    )
    # If privacy cut left licenses still there, cut again more loosely
    html = (ROOT / "simpanel" / "index.html").read_text(encoding="utf-8")
    if 'id="privacy"' in html or 'id="licenses"' in html:
        html = cut_sections(html, r'<section id="privacy" class="section">', r'(?:<section id="legal"|<!-- Lightbox|<div id="lightboxModal"|<footer class="footer">)', "privacy2")
        html = cut_sections(html, r'<section id="licenses" class="section">', r'(?:<section id="legal"|<!-- Lightbox|<div id="lightboxModal"|<footer class="footer">)', "licenses2")
        if 'id="legal"' not in html:
            html = insert_before_footer(html, LEGAL_CARD.format(ads=" (no ad SDK)", extra=sim_extra))
        (ROOT / "simpanel" / "index.html").write_text(html, encoding="utf-8")
        print("OK simpanel second-pass strip")

    for name, ads in (("notes", " (includes AdMob)"), ("text-editor", " (includes AdMob)")):
        path = ROOT / name / "index.html"
        strip_file(
            path,
            ads,
            "",
            [
                (r'<section id="disclaimer" class="section">', r'<section id="privacy-summary" class="section">', "terms"),
                (r'<section id="privacy-summary" class="section">', r'<section id="licensing" class="section">', "privacy"),
                (r'<section id="licensing" class="section">', r'<footer class="footer">', "licenses"),
            ],
        )

    strip_file(
        ROOT / "visidrive" / "index.html",
        " (no ad SDK)",
        "",
        [
            (r'<section id="licensing" class="section">', r'<section id="disclaimer" class="section">', "licenses"),
            (r'<section id="disclaimer" class="section">', r'<footer class="footer">', "disclaimer"),
        ],
    )

    # Standalone mirrors
    for folder, ads, patterns in (
        (
            "simpanel",
            " (no ad SDK)",
            [
                (r'<!-- Section: Privacy Disclaimer \(In-Page\) -->\s*<section id="privacy"', r'<!-- Lightbox Modal -->', "privacy"),
                (r'<!-- Section: Software Licenses \(In-Page\) -->\s*<section id="licenses"', r'(?:<!-- Lightbox Modal -->|<div id="lightboxModal")', "licenses"),
            ],
        ),
        (
            "notes",
            " (includes AdMob)",
            [
                (r'<section id="disclaimer" class="section">', r'<section id="privacy-summary" class="section">', "terms"),
                (r'<section id="privacy-summary" class="section">', r'<section id="licensing" class="section">', "privacy"),
                (r'<section id="licensing" class="section">', r'<footer class="footer">', "licenses"),
            ],
        ),
        (
            "text-editor",
            " (includes AdMob)",
            [
                (r'<section id="disclaimer" class="section">', r'<section id="privacy-summary" class="section">', "terms"),
                (r'<section id="privacy-summary" class="section">', r'<section id="licensing" class="section">', "privacy"),
                (r'<section id="licensing" class="section">', r'<footer class="footer">', "licenses"),
            ],
        ),
        (
            "visidrive",
            " (no ad SDK)",
            [
                (r'<section id="licensing" class="section">', r'<section id="disclaimer" class="section">', "licenses"),
                (r'<section id="disclaimer" class="section">', r'<footer class="footer">', "disclaimer"),
            ],
        ),
    ):
        stand = ROOT / folder / "standalone.html"
        if stand.exists():
            # For simpanel standalone, reuse loose second-pass style if needed
            try:
                extra = ' · <a href="terms.html#disclaimer">Aviation / simulation Disclaimer</a>' if folder == "simpanel" else ""
                strip_file(stand, ads, extra, patterns)
            except SystemExit as e:
                html = stand.read_text(encoding="utf-8")
                for sid in ("privacy", "licenses", "disclaimer", "privacy-summary", "licensing"):
                    html = cut_sections(
                        html,
                        rf'<section id="{sid}" class="section">',
                        r'(?:<section id="legal"|<!-- Lightbox|<div id="lightboxModal"|<footer class="footer">)',
                        f"{folder}-stand-{sid}",
                    )
                if 'id="legal"' not in html:
                    html = insert_before_footer(html, LEGAL_CARD.format(ads=ads, extra=extra if folder == "simpanel" else ""))
                stand.write_text(html, encoding="utf-8")
                print(f"OK standalone fallback: {folder} ({e})")

    fix_visitune_stations()
    print("Overview legal dedupe complete.")


if __name__ == "__main__":
    main()
