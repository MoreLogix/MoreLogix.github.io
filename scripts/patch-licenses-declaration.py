#!/usr/bin/env python3
"""Rewrite licenses.html pages to Summary table + Full License Texts template."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]

PRE = """\
<pre style="white-space:pre-wrap;font-size:0.85rem;line-height:1.45;background:#f8fafc;border:1px solid #dbe4f0;border-radius:8px;padding:14px;">"""
PRE_END = "</pre>"

MIT_TEXT = f"""{PRE}Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.
{PRE_END}"""

APACHE_TEXT = f"""{PRE}Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at:

https://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License.
{PRE_END}"""

ISC_TEXT = f"""{PRE}Permission to use, copy, modify, and/or distribute this software for any purpose with or without fee is hereby granted, provided that the above copyright notice and this permission notice appear in all copies.

THE SOFTWARE IS PROVIDED "AS IS" AND THE AUTHOR DISCLAIMS ALL WARRANTIES WITH REGARD TO THIS SOFTWARE INCLUDING ALL IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS. IN NO EVENT SHALL THE AUTHOR BE LIABLE FOR ANY SPECIAL, DIRECT, INDIRECT, OR CONSEQUENTIAL DAMAGES OR ANY DAMAGES WHATSOEVER RESULTING FROM LOSS OF USE, DATA OR PROFITS, WHETHER IN AN ACTION OF CONTRACT, NEGLIGENCE OR OTHER TORTIOUS ACTION, ARISING OUT OF OR IN CONNECTION WITH THE USE OR PERFORMANCE OF THIS SOFTWARE.
{PRE_END}"""

BSD3_TEXT = f"""{PRE}Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:

1. Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.
2. Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.
3. Neither the name of the copyright holder nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.

THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS" AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES.
{PRE_END}"""

BSD0_TEXT = f"""{PRE}Permission to use, copy, modify, and/or distribute this software for any purpose with or without fee is hereby granted.

THE SOFTWARE IS PROVIDED "AS IS" AND THE AUTHOR DISCLAIMS ALL WARRANTIES WITH REGARD TO THIS SOFTWARE INCLUDING ALL IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS. IN NO EVENT SHALL THE AUTHOR BE LIABLE FOR ANY SPECIAL, DIRECT, INDIRECT, OR CONSEQUENTIAL DAMAGES OR ANY DAMAGES WHATSOEVER RESULTING FROM LOSS OF USE, DATA OR PROFITS, WHETHER IN AN ACTION OF CONTRACT, NEGLIGENCE OR OTHER TORTIOUS ACTION, ARISING OUT OF OR IN CONNECTION WITH THE USE OR PERFORMANCE OF THIS SOFTWARE.
{PRE_END}"""


def table(rows: list[tuple[str, str, str, str]]) -> str:
    body = "\n".join(
        f"          <tr><td><strong>{c}</strong></td><td>{v}</td><td>{lic}</td><td>{copy}</td></tr>"
        for c, v, lic, copy in rows
    )
    return f"""\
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
{body}
        </tbody>
      </table>"""


def license_blocks(need: set[str]) -> str:
    parts = ['      <h2>2. Full License Texts</h2>',
             '      <p>Only the license families used by the components in the table above are reproduced below.</p>']
    order = [
        ("MIT", "A. MIT License", MIT_TEXT),
        ("Apache-2.0", "B. Apache License, Version 2.0", APACHE_TEXT),
        ("ISC", "C. ISC License", ISC_TEXT),
        ("BSD-3-Clause", "D. BSD 3-Clause License", BSD3_TEXT),
        ("0BSD", "E. Zero-Clause BSD (0BSD)", BSD0_TEXT),
    ]
    letter_map = {k: v for k, v, _ in [(a, b, c) for a, b, c in order]}
    for key, title, text in order:
        if key in need:
            parts.append(f"      <h3>{title}</h3>")
            parts.append(f"      {text}")
    extras = []
    if "OFL-1.1" in need:
        extras.append(
            '      <h3>SIL Open Font License 1.1</h3>\n'
            '      <p>Full text: <a href="https://openfontlicense.org/" target="_blank" rel="noopener">https://openfontlicense.org/</a> (Manrope).</p>'
        )
    if "LGPL-2.1" in need:
        extras.append(
            '      <h3>GNU LGPL 2.1</h3>\n'
            '      <p>Full text: <a href="https://www.gnu.org/licenses/old-licenses/lgpl-2.1.html" target="_blank" rel="noopener">https://www.gnu.org/licenses/old-licenses/lgpl-2.1.html</a> (sora-editor).</p>'
        )
    if "EPL-2.0" in need:
        extras.append(
            '      <h3>Eclipse Public License 2.0</h3>\n'
            '      <p>Full text: <a href="https://www.eclipse.org/legal/epl-2.0/" target="_blank" rel="noopener">https://www.eclipse.org/legal/epl-2.0/</a> (Eclipse tm4e).</p>'
        )
    if "EPL-1.0" in need:
        extras.append(
            '      <h3>Eclipse Public License 1.0</h3>\n'
            '      <p>Full text: <a href="https://www.eclipse.org/legal/epl-v10.html" target="_blank" rel="noopener">https://www.eclipse.org/legal/epl-v10.html</a> (JUnit 4).</p>'
        )
    parts.extend(extras)
    return "\n".join(parts)


def replace_article(path: Path, inner: str) -> None:
    text = path.read_text(encoding="utf-8")
    pattern = re.compile(r"(<article\b[^>]*>)(.*?)(</article>)", re.DOTALL | re.IGNORECASE)
    m = pattern.search(text)
    if not m:
        raise SystemExit(f"No article in {path}")
    updated = text[: m.start()] + m.group(1) + "\n" + inner.strip() + "\n    " + m.group(3) + text[m.end() :]
    path.write_text(updated, encoding="utf-8")
    print(f"OK {path.relative_to(ROOT)}")


def timeliner() -> None:
    rows = [
        ("React", "18 (UMD, unpkg)", "MIT License", "Copyright (c) Meta Platforms, Inc. and affiliates"),
        ("ReactDOM", "18 (UMD, unpkg)", "MIT License", "Copyright (c) Meta Platforms, Inc. and affiliates"),
        ("Tailwind CSS", "CDN play build (cdn.tailwindcss.com)", "MIT License", "Copyright (c) Tailwind Labs, Inc."),
        ("html2canvas", "1.4.1 (cdnjs)", "MIT License", "Copyright (c) 2012 Niklas von Hertzen"),
        ("Papa Parse", "5.4.1 (cdnjs)", "MIT License", "Copyright (c) 2015 Matthew Holt"),
        ("SheetJS / xlsx", "Community build (cdn.sheetjs.com xlsx.full.min.js)", "Apache License 2.0", "Copyright (C) 2012-present SheetJS LLC"),
        ("@popperjs/core", "2 (unpkg)", "MIT License", "Copyright (c) 2019 Floating UI contributors"),
        ("tippy.js", "6 (unpkg)", "MIT License", "Copyright (c) 2017-present atomiks"),
        ("Open Props", "1.7.16 (unpkg)", "MIT License", "Copyright (c) Argyle Ink / Open Props authors"),
        ("Manrope (Google Fonts)", "wght 400–800", "SIL OFL 1.1", "Copyright 2018 The Manrope Project Authors"),
        ("Material Symbols Rounded", "variable icon font", "Apache License 2.0", "Copyright Google Inc. / Material Design authors"),
    ]
    inner = f"""
<h1>Logix Timeliner — Open-Source Licensing Declaration</h1>
<p><strong>Publisher:</strong> MoreLogix &nbsp;·&nbsp; <strong>Product:</strong> Logix Timeliner &nbsp;·&nbsp; <strong>Source:</strong> browser app <code>app.html</code> CDN imports (no local <code>package.json</code> in this site repo)</p>
<p>This page is document <strong>#3</strong> (open-source notices only). Terms: <a href="terms.html">terms.html</a>. Privacy: <a href="privacy.html">privacy.html</a>.</p>

<h2>1. Summary of Third-Party Components</h2>
<p>Libraries loaded by the shipped Timeliner web app:</p>
{table(rows)}

{license_blocks({"MIT", "Apache-2.0", "OFL-1.1"})}

<h2>3. Contact</h2>
<p>License inquiries: <a href="mailto:morelogix1@gmail.com">morelogix1@gmail.com</a></p>
"""
    replace_article(ROOT / "timeliner" / "licenses.html", inner)


def notes() -> None:
    rows = [
        ("Logix Notes (application)", "1.0.0011", "Apache License 2.0", "Copyright (c) 2026 MoreLogix"),
        ("AndroidX / Jetpack (core-ktx, activity-compose, lifecycle, annotation)", "as resolved in release build", "Apache License 2.0", "Copyright (c) The Android Open Source Project"),
        ("Jetpack Compose &amp; Material 3", "as resolved in release build", "Apache License 2.0", "Copyright (c) The Android Open Source Project"),
        ("Kotlin Standard Library &amp; kotlinx.coroutines", "as resolved in release build", "Apache License 2.0", "Copyright (c) JetBrains s.r.o. and contributors"),
        ("JUnit 4", "test-only", "Eclipse Public License 1.0", "Copyright (c) JUnit contributors"),
        ("AndroidX Test / Espresso", "test-only", "Apache License 2.0", "Copyright (c) The Android Open Source Project"),
        ("FastAPI (optional backend)", "optional local sync", "MIT License", "Copyright (c) Sebastián Ramírez"),
        ("Uvicorn (optional backend)", "optional local sync", "BSD 3-Clause", "Copyright (c) Encode OSS Ltd."),
        ("Pydantic (optional backend)", "optional local sync", "MIT License", "Copyright (c) Samuel Colvin and contributors"),
        ("Pytest (optional backend)", "test-only", "MIT License", "Copyright (c) Holger Krekel and others"),
    ]
    inner = f"""
<h1>Logix Notes — Open-Source Licensing Declaration</h1>
<p><strong>Publisher:</strong> MoreLogix &nbsp;·&nbsp; <strong>Updated:</strong> 28 November 2026 &nbsp;·&nbsp; <strong>Build:</strong> 1.0.0011</p>
<p>This page is document <strong>#3</strong> (open-source notices only). Terms: <a href="terms.html">terms.html</a>. Privacy: <a href="privacy.html">privacy.html</a>.</p>
<p><strong>Not open source:</strong> Google AdMob and related advertising SDKs are proprietary. See <a href="privacy.html#advertising-google-services">Privacy &amp; Safety — Advertising</a>.</p>

<h2>1. Summary of Third-Party Components</h2>
<p>Components from the Android / optional backend dependency set used with Logix Notes:</p>
{table(rows)}

{license_blocks({"MIT", "Apache-2.0", "BSD-3-Clause", "EPL-1.0"})}

<h2>3. Contact</h2>
<p>License inquiries: <a href="mailto:morelogix1@gmail.com">morelogix1@gmail.com</a></p>
"""
    replace_article(ROOT / "notes" / "licenses.html", inner)


def editor() -> None:
    rows = [
        ("sora-editor (editor, language-textmate)", "as shipped (Rosemoe)", "GNU LGPL 2.1", "Copyright (c) Rosemoe / sora-editor contributors"),
        ("Eclipse tm4e", "via sora-editor", "Eclipse Public License 2.0", "Copyright (c) Eclipse Foundation / tm4e contributors"),
        ("AndroidX (Core, AppCompat, ConstraintLayout, Preference, Lifecycle)", "as resolved in release build", "Apache License 2.0", "Copyright (c) The Android Open Source Project"),
        ("Material Components for Android", "as resolved in release build", "Apache License 2.0", "Copyright (c) Google LLC"),
        ("Kotlin Standard Library &amp; kotlinx.coroutines", "as resolved in release build", "Apache License 2.0", "Copyright (c) JetBrains s.r.o. and contributors"),
        ("Markwon", "as resolved in release build", "Apache License 2.0", "Copyright (c) Dimitry Ivanov / Markwon contributors"),
    ]
    inner = f"""
<h1>Logix Editor — Open-Source Licensing Declaration</h1>
<p><strong>Publisher:</strong> MoreLogix &nbsp;·&nbsp; <strong>Updated:</strong> 28 November 2026</p>
<p>This page is document <strong>#3</strong> (open-source notices only). Terms: <a href="terms.html">terms.html</a>. Privacy: <a href="privacy.html">privacy.html</a>.</p>
<p>Logix Editor is proprietary software, © 2026 MoreLogix. Open-source licenses below govern only their own components. Proprietary advertising SDKs (Google AdMob and mediation partners) are described in <a href="privacy.html#advertising-google-services">Privacy &amp; Safety</a>, not listed as open-source here. Full notices also appear in-app under <em>About → Open source licenses</em>.</p>

<h2>1. Summary of Third-Party Components</h2>
{table(rows)}

{license_blocks({"Apache-2.0", "LGPL-2.1", "EPL-2.0"})}

<h2>3. Contact</h2>
<p>License inquiries: <a href="mailto:morelogix1@gmail.com">morelogix1@gmail.com</a></p>
"""
    replace_article(ROOT / "text-editor" / "licenses.html", inner)


def visitune() -> None:
    rows = [
        ("AndroidX / Jetpack (core-ktx, appcompat, activity, constraintlayout, media, mediarouter, car.app, room, work, …)", "as in releaseRuntimeClasspath (e.g. core-ktx 1.13.1, lifecycle 2.7.0)", "Apache License 2.0", "Copyright (c) The Android Open Source Project"),
        ("AndroidX Media3 / ExoPlayer", "1.3.1", "Apache License 2.0", "Copyright (c) The Android Open Source Project"),
        ("Material Components for Android", "1.11.0", "Apache License 2.0", "Copyright (c) Google LLC"),
        ("Kotlin standard library", "2.0.0", "Apache License 2.0", "Copyright (c) JetBrains s.r.o. and Kotlin contributors"),
        ("kotlinx.coroutines", "1.7.3", "Apache License 2.0", "Copyright (c) JetBrains s.r.o."),
        ("JetBrains Java Annotations", "23.0.0", "Apache License 2.0", "Copyright (c) JetBrains s.r.o."),
        ("Gson", "2.13.1", "Apache License 2.0", "Copyright (c) Google LLC"),
        ("Guava (android) + failureaccess", "32.1.3-android / 1.0.1", "Apache License 2.0", "Copyright (c) The Guava Authors"),
        ("Error Prone annotations", "2.38.0", "Apache License 2.0", "Copyright (c) The Error Prone Authors"),
        ("JSR-305 annotations", "3.0.2", "Apache License 2.0", "Copyright (c) JSR-305 expert group / FindBugs"),
        ("OkHttp + logging-interceptor", "4.12.0", "Apache License 2.0", "Copyright (c) Square, Inc."),
        ("Okio", "3.6.0", "Apache License 2.0", "Copyright (c) Square, Inc."),
        ("Timber", "5.0.1", "Apache License 2.0", "Copyright (c) Jake Wharton"),
        ("Checker Framework qualifiers (checker-qual)", "3.37.0", "MIT License", "Copyright (c) 2004-present Checker Framework developers"),
    ]
    inner = f"""
<h1>visiTune — Open-Source Licensing Declaration</h1>
<p><strong>Updated:</strong> 28 November 2026 &nbsp;·&nbsp; <strong>App build:</strong> 1.1.0432</p>
<p>This page is document <strong>#3</strong> (open-source notices only). Terms: <a href="terms.html">terms.html</a>. Privacy: <a href="privacy.html">privacy.html</a>.</p>
<p>The list matches libraries resolved for the release build (<em>releaseRuntimeClasspath</em>). Proprietary Google libraries (AdMob / Mobile Ads, UMP, Cast / Play services) are <strong>not</strong> open source — see <a href="privacy.html#advertising-google-services">Privacy &amp; Safety — Advertising</a>.</p>

<h2>1. Summary of Third-Party Components</h2>
{table(rows)}

{license_blocks({"MIT", "Apache-2.0"})}

<h2>3. Other third-party material</h2>
<p>Radio station names and logos belong to their owners and are not licensed under the licences above.</p>

<h2>4. Contact</h2>
<p>License inquiries: <a href="mailto:morelogix1@gmail.com">morelogix1@gmail.com</a></p>
"""
    replace_article(ROOT / "visitune" / "licenses.html", inner)
    # Keep licensing.html in sync if it duplicates
    lic_path = ROOT / "visitune" / "licensing.html"
    if lic_path.exists():
        # Replace article content similarly but keep shell of licensing.html
        text = lic_path.read_text(encoding="utf-8")
        if "<article" in text:
            replace_article(lic_path, inner.replace("Open-Source Licensing Declaration", "Licenses &amp; Notices (same as licenses.html)"))
        print("Synced visitune/licensing.html")


def simpanel() -> None:
    rows = [
        ("Logix SimPanel (MoreLogix application source)", "current release", "MIT License", "Copyright (c) 2026 MoreLogix"),
        (
            "Node.js (Central Hub runtime)",
            "as required by the shipped Central build (LTS)",
            "MIT License",
            'Copyright Node.js contributors. See <a href="https://nodejs.org/" target="_blank" rel="noopener">nodejs.org</a>',
        ),
        ("npm packages (Central / Studio / Station)", "from project package.json", "Various (see rows below)", "Respective package authors"),
        ("react", "18.3.1", "MIT License", "Copyright (c) Meta Platforms, Inc. and affiliates"),
        ("react-dom", "18.3.1", "MIT License", "Copyright (c) Meta Platforms, Inc. and affiliates"),
        ("scheduler", "0.23.2", "MIT License", "Copyright (c) Meta Platforms, Inc. and affiliates"),
        ("framer-motion", "11.18.2", "MIT License", "Copyright (c) Framer / Motion authors"),
        ("motion-dom", "11.18.1", "MIT License", "Copyright (c) Framer / Motion authors"),
        ("motion-utils", "11.18.1", "MIT License", "Copyright (c) Framer / Motion authors"),
        ("lucide-react", "0.344.0", "ISC License", "Copyright (c) Lucide Contributors"),
        ("clsx", "2.1.1", "MIT License", "Copyright (c) Luke Edwards"),
        ("tailwind-merge", "2.6.1", "MIT License", "Copyright (c) Dany Castillo / tailwind-merge authors"),
        ("ws", "8.21.3", "MIT License", "Copyright (c) Einar Otto Stangvik / ws contributors"),
        ("js-tokens", "4.0.0", "MIT License", "Copyright (c) 2014, 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2023, 2024 Simon Lydell"),
        ("loose-envify", "1.4.0", "MIT License", "Copyright (c) 2015 Andres Suarez"),
        ("tslib", "2.8.1", "0BSD", "Copyright (c) Microsoft Corp."),
    ]
    # Preserve connected-sims brief notice after full texts
    sims = """
<h2>3. Connected simulators &amp; SDKs (not open-source notices)</h2>
<p>Flight simulators and browser sims (MSFS, GeoFS, DCS, X-Plane, FlightGear, Prepar3D, etc.) are third-party products under their own EULAs. Microsoft SimConnect (via CTrue.FsConnect) is not open source. SimPanel only connects locally to software you already run.</p>
<p>Regenerate full machine notices from the SimPanel repo with <code>npm run licenses:notices</code>. See also GitHub <code>LICENSE</code> and release <code>THIRD_PARTY_NOTICES.txt</code>.</p>
"""
    inner = f"""
<h1>Logix SimPanel — Open-Source Licensing Declaration</h1>
<p><strong>Publisher:</strong> MoreLogix &nbsp;·&nbsp; <strong>Updated:</strong> 28 November 2026</p>
<p>This page is document <strong>#3</strong> (open-source notices only). Terms: <a href="terms.html">terms.html</a>. Privacy: <a href="privacy.html">privacy.html</a>.</p>
<p>SimPanel application source is MIT. <strong>SimPanel Central Hub runs on Node.js</strong> and feeds Studio / Station over the local network (WebSockets / UDP). Studio, Station, and Central ship a JavaScript stack installed and resolved with <strong>npm</strong> (see the <code>package.json</code> / lockfile in the SimPanel repository). The packages below are taken from that shipped dependency set.</p>
<p>Windows sim bridges (for example MSFS / SimConnect) are separate native executables and are not Node.js; their notices are covered in section 3.</p>

<h2 id="third-party">1. Summary of Third-Party Components</h2>
{table(rows)}

{license_blocks({"MIT", "ISC", "0BSD"})}
{sims}
<h2>4. Contact</h2>
<p>License inquiries: <a href="mailto:morelogix1@gmail.com">morelogix1@gmail.com</a></p>
"""
    replace_article(ROOT / "simpanel" / "licenses.html", inner)


def visidrive() -> None:
    rows = [
        ("Logix visiDrive (application)", "1.0.0 portable", "Proprietary — All rights reserved", "Copyright (c) 2026 MoreLogix"),
    ]
    inner = f"""
<h1>Logix visiDrive — Open-Source Licensing Declaration</h1>
<p><strong>Publisher:</strong> MoreLogix &nbsp;·&nbsp; <strong>Platform:</strong> Windows portable executable &nbsp;·&nbsp; <strong>Updated:</strong> 28 November 2026</p>
<p>This page is document <strong>#3</strong> (open-source notices only). Terms: <a href="terms.html">terms.html</a>. Privacy: <a href="privacy.html">privacy.html</a>.</p>
<p>visiDrive is distributed as a portable package (<code>visiDrive.exe</code>). No separate third-party <code>package.json</code> dependency table is published for this website build. If a future release bundles disclosed open-source components, they will be listed in the table below and in the distributed package notices.</p>

<h2>1. Summary of Third-Party Components</h2>
{table(rows)}
<p>Optional accompanying files typically include help HTML and language files under <code>lang\\</code>. Settings may live beside the executable (portable mode) or under <code>%LOCALAPPDATA%\\MoreLogix\\visiDrive\\</code>.</p>

<h2>2. Full License Texts</h2>
<p>No MIT / Apache / ISC / BSD open-source package list is declared for the current portable build on this site. Use of Logix visiDrive is subject to the <a href="terms.html">Terms of Service</a> (including the Disclaimer).</p>

<h2>3. Contact</h2>
<p>License inquiries: <a href="mailto:morelogix1@gmail.com">morelogix1@gmail.com</a></p>
"""
    replace_article(ROOT / "visidrive" / "licenses.html", inner)


def main() -> None:
    timeliner()
    notes()
    editor()
    visitune()
    simpanel()
    visidrive()
    print("All licenses pages patched.")


if __name__ == "__main__":
    main()
