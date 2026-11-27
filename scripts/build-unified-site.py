#!/usr/bin/env python3
"""
Builds the unified MoreLogix website from:
  - Current folder (Home + brand assets)
  - Google Sites (https://sites.google.com/view/morelogix/*)
  - All 7 local MoreLogix project folders:
      1. Logix SimPanel
      2. Logix Notes
      3. Android LogixEditor (Logix Editor)
      4. visiDrive (website + website github)
      5. WebApp Logix Timeliner
      6. Android/MyFMRadio (visiTune)
"""

import html as html_mod
import os
import re
import shutil
import sys
import urllib.request
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent.parent

SRC_SIMPANEL = Path(r"L:\Users\YossiD\Google Drive\Projects\Logix SimPanel")
SRC_NOTES = Path(r"L:\Users\YossiD\Google Drive\Projects\Logix Notes\website")
SRC_EDITOR = Path(r"L:\Users\YossiD\Google Drive\Projects\Android LogixEditor\dev\website")
SRC_VISIDRIVE_WEB = Path(r"L:\Users\YossiD\Google Drive\Projects\visiDrive\website")
SRC_VISIDRIVE_GH = Path(r"L:\Users\YossiD\Google Drive\Projects\visiDrive\website github")
SRC_TIMELINER = Path(r"L:\Users\YossiD\Google Drive\Projects\WebApp Logix Timeliner")
SRC_VISITUNE = Path(r"L:\Users\YossiD\Google Drive\Projects\Android\MyFMRadio")


def topbar_html(prefix: str, active: str) -> str:
    """Return the unified MoreLogix top navigation bar HTML."""
    items = [
        ("home", f"{prefix}index.html", "Home"),
        ("simpanel", f"{prefix}simpanel/index.html", "SimPanel"),
        ("timeliner", f"{prefix}timeliner/index.html", "Timeliner"),
        ("notes", f"{prefix}notes/index.html", "Logix Notes"),
        ("text-editor", f"{prefix}text-editor/index.html", "Logix Editor"),
        ("visidrive", f"{prefix}visidrive/index.html", "visiDrive"),
        ("visitune", f"{prefix}visitune/index.html", "visiTune"),
        ("privacy", f"{prefix}privacy.html", "Privacy"),
    ]
    links = []
    for key, href, label in items:
        cls = ' class="mlx-active"' if key == active else ""
        links.append(f'        <a href="{href}"{cls}>{label}</a>')
    nav_links = "\n".join(links)
    return f"""  <div class="mlx-topbar">
    <div class="mlx-topbar-inner">
      <a class="mlx-topbar-brand" href="{prefix}index.html">
        <img src="{prefix}assets/morelogix-logo.svg" alt="MoreLogix logo">
        <span>MORELOGIX</span>
      </a>
      <button type="button" class="mlx-topbar-toggle" aria-expanded="false" aria-label="Toggle navigation">☰ Menu</button>
      <nav class="mlx-topbar-nav" aria-label="MoreLogix Sites">
{nav_links}
      </nav>
    </div>
  </div>"""


def inject_topbar(html_text: str, prefix: str, active: str) -> str:
    """Inject site-nav.css, favicon, topbar HTML, and site-nav.js into an existing HTML page."""
    css_link = f'  <link rel="stylesheet" href="{prefix}css/site-nav.css">\n'
    favicon_link = f'  <link rel="icon" href="{prefix}assets/morelogix-logo.svg" type="image/svg+xml">\n'
    js_tag = f'  <script src="{prefix}js/site-nav.js"></script>\n'

    # Avoid double injection
    if "mlx-topbar" not in html_text:
        if "rel=\"icon\"" not in html_text and "rel='icon'" not in html_text:
            html_text = re.sub(r"</head>", favicon_link + css_link + "</head>", html_text, count=1, flags=re.I)
        else:
            html_text = re.sub(r"</head>", css_link + "</head>", html_text, count=1, flags=re.I)

        bar = topbar_html(prefix, active)
        html_text = re.sub(r"(<body[^>]*>)", r"\1\n" + bar + "\n", html_text, count=1, flags=re.I)
        html_text = re.sub(r"</body>", js_tag + "</body>", html_text, count=1, flags=re.I)
    return html_text


def wrap_doc_page(title: str, desc: str, active: str, subnav: list, body_html: str, prefix: str = "../") -> str:
    subnav_html = ""
    if subnav:
        pills = []
        for href, label, is_active in subnav:
            cls = ' class="active"' if is_active else ""
            pills.append(f'      <a href="{href}"{cls}>{html_mod.escape(label)}</a>')
        subnav_html = '    <div class="mlx-doc-subnav">\n' + "\n".join(pills) + "\n    </div>\n"

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{html_mod.escape(title)}</title>
  <meta name="description" content="{html_mod.escape(desc)}">
  <link rel="icon" href="{prefix}assets/morelogix-logo.svg" type="image/svg+xml">
  <link rel="stylesheet" href="{prefix}css/site-nav.css">
</head>
<body class="mlx-doc-body">
{topbar_html(prefix, active)}

  <main class="mlx-doc-wrap">
{subnav_html}    <article class="mlx-doc-card">
{body_html}
    </article>

    <footer class="mlx-doc-footer">
      <span>© 2026 MoreLogix</span>
      <span><a href="{prefix}index.html">MoreLogix Home</a> · <a href="{prefix}privacy.html">Privacy</a> · <a href="mailto:morelogix1@gmail.com">morelogix1@gmail.com</a></span>
    </footer>
  </main>

  <script src="{prefix}js/site-nav.js"></script>
</body>
</html>
"""


def fetch_url(url: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    return urllib.request.urlopen(req, timeout=20).read().decode("utf-8", errors="ignore")


def extract_gsites_sections_html(url: str) -> str:
    """Extract readable paragraphs/headings/lists from a Google Sites page."""
    raw = fetch_url(url)
    # Check for data-code embed first
    embeds = re.findall(r'data-code="([^"]{100,})"', raw)
    if embeds:
        return html_mod.unescape(embeds[0])

    sections = re.findall(r"<section[^>]*>(.*?)</section>", raw, re.S)
    out = []
    for sec in sections:
        sec_clean = re.sub(r"<script.*?</script>", "", sec, flags=re.S)
        sec_clean = re.sub(r"<style.*?</style>", "", sec_clean, flags=re.S)
        # Extract blocks by <h1..h4>, <p>, <li>
        blocks = re.findall(r"<(h[1-4]|p|li)[^>]*>(.*?)</\1>", sec_clean, re.S | re.I)
        in_ul = False
        for tag, inner in blocks:
            tag = tag.lower()
            # Keep links, bold, code; strip other tags
            inner = re.sub(r'<a[^>]+href="(https?://[^"]+)"[^>]*>(.*?)</a>', r'<a href="\1" target="_blank" rel="noopener">\2</a>', inner, flags=re.S)
            inner = re.sub(r"<(?!/?(?:a|strong|b|em|i|code|br)\b)[^>]+>", "", inner)
            inner = html_mod.unescape(inner).strip()
            inner = re.sub(r"\s+", " ", inner)
            if not inner:
                continue
            if tag == "li":
                if not in_ul:
                    out.append("<ul>")
                    in_ul = True
                out.append(f"<li>{inner}</li>")
            else:
                if in_ul:
                    out.append("</ul>")
                    in_ul = False
                out.append(f"<{tag}>{inner}</{tag}>")
        if in_ul:
            out.append("</ul>")
    return "\n".join(out)


def md_inline(text: str) -> str:
    """Convert inline markdown (links, bold, italic, code) to HTML."""
    text = html_mod.escape(text)
    # inline code
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    # links [label](href)
    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', text)
    # bold
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    # italic
    text = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", text)
    return text


def slugify(text: str) -> str:
    s = re.sub(r"[^a-zA-Z0-9\s-]", "", text).strip().lower()
    return re.sub(r"[\s]+", "-", s)


def markdown_to_html(md_text: str) -> str:
    """Clean Markdown -> HTML converter supporting headings, tables, lists, code blocks, blockquotes, hr."""
    lines = md_text.splitlines()
    out = []
    i = 0
    in_code = False
    code_buf = []
    in_ul = False
    in_ol = False

    def close_lists():
        nonlocal in_ul, in_ol
        if in_ul:
            out.append("</ul>")
            in_ul = False
        if in_ol:
            out.append("</ol>")
            in_ol = False

    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        # Fenced code block
        if stripped.startswith("```"):
            close_lists()
            if not in_code:
                in_code = True
                code_buf = []
            else:
                in_code = False
                out.append("<pre><code>" + html_mod.escape("\n".join(code_buf)) + "</code></pre>")
            i += 1
            continue
        if in_code:
            code_buf.append(line)
            i += 1
            continue

        if not stripped:
            close_lists()
            i += 1
            continue

        # Horizontal rule
        if re.match(r"^-{3,}$", stripped):
            close_lists()
            out.append("<hr>")
            i += 1
            continue

        # Headings
        hm = re.match(r"^(#{1,4})\s+(.*)$", stripped)
        if hm:
            close_lists()
            lvl = len(hm.group(1))
            title = hm.group(2).strip()
            aid = slugify(title)
            out.append(f'<h{lvl} id="{aid}">{md_inline(title)}</h{lvl}>')
            i += 1
            continue

        # Tables
        if stripped.startswith("|") and i + 1 < len(lines) and re.match(r"^\|[\s\-:|]+\|$", lines[i + 1].strip()):
            close_lists()
            headers = [c.strip() for c in stripped.strip("|").split("|")]
            out.append("<table><thead><tr>" + "".join(f"<th>{md_inline(h)}</th>" for h in headers) + "</tr></thead><tbody>")
            i += 2
            while i < len(lines) and lines[i].strip().startswith("|"):
                cols = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                out.append("<tr>" + "".join(f"<td>{md_inline(c)}</td>" for c in cols) + "</tr>")
                i += 1
            out.append("</tbody></table>")
            continue

        # Unordered list
        um = re.match(r"^[-*•]\s+(.*)$", stripped)
        if um:
            if in_ol:
                out.append("</ol>")
                in_ol = False
            if not in_ul:
                out.append("<ul>")
                in_ul = True
            out.append(f"<li>{md_inline(um.group(1))}</li>")
            i += 1
            continue

        # Ordered list
        om = re.match(r"^\d+\.\s+(.*)$", stripped)
        if om:
            if in_ul:
                out.append("</ul>")
                in_ul = False
            if not in_ol:
                out.append("<ol>")
                in_ol = True
            out.append(f"<li>{md_inline(om.group(1))}</li>")
            i += 1
            continue

        # Blockquote
        if stripped.startswith(">"):
            close_lists()
            out.append(f"<blockquote><p>{md_inline(stripped.lstrip('> '))}</p></blockquote>")
            i += 1
            continue

        # Paragraph
        close_lists()
        out.append(f"<p>{md_inline(stripped)}</p>")
        i += 1

    close_lists()
    return "\n".join(out)


# =============================================================================
# 1. LOGIX SIMPANEL
# =============================================================================
def build_simpanel():
    print("Building simpanel/ ...")
    dest = ROOT / "simpanel"
    dest_img = dest / "images"
    dest_img.mkdir(parents=True, exist_ok=True)

    gs_dir = SRC_SIMPANEL / "docs" / "google-sites"
    # Copy images
    for img in (gs_dir / "images").glob("*.jpg"):
        shutil.copy2(img, dest_img / img.name)
    # Copy PFD preview
    pfd_src = SRC_SIMPANEL / "docs" / "catalog-previews" / "deck_garmin_g1000_pfd_complete_suite.png"
    if pfd_src.exists():
        shutil.copy2(pfd_src, dest_img / "SimPanel-EFD-PFD.png")

    pfd_mfd_btns = (
        '<button type="button" class="snapshot-tab-btn " onclick="switchSnapshot(\'efd-pfd\')">PFD Display</button>\n'
        '        <button type="button" class="snapshot-tab-btn " onclick="switchSnapshot(\'efd-mfd\')">MFD NAV</button>\n'
        '        <button type="button" class="snapshot-tab-btn " onclick="switchSnapshot(\'station-pfd\')">PFD + six-pack</button>'
    )
    pfd_mfd_cards = """
      <!-- Tab EFD PFD -->
      <div id="tab-efd-pfd" class="snapshot-display-card ">
        <div class="snapshot-grid-layout">
          <div class="snapshot-frame" onclick="openLightbox('images/SimPanel-EFD-PFD.png', 'SimPanel EFD — Primary Flight Display (PFD)', 'Full glass PFD with attitude indicator, airspeed/altitude tapes, HSI compass, inset map, and softkeys')">
            <img src="images/SimPanel-EFD-PFD.png" alt="SimPanel EFD — Primary Flight Display (PFD)">
            <div class="snapshot-zoom-tag">Click to Enlarge</div>
          </div>
          <div class="snapshot-details">
            <span class="snapshot-badge station">EFD Glass · PFD</span>
            <h3>SimPanel EFD — Primary Flight Display (PFD)</h3>
            <p>High-contrast glass Primary Flight Display with artificial horizon, airspeed and altitude tapes, vertical speed, HSI compass rose, NAV/COM frequency bar, inset map, and interactive bezel softkeys.</p>
            <ul class="snapshot-specs">
              <li><strong>Flight instruments:</strong> Live pitch/roll attitude, IAS tape, barometric altitude, VSI, and heading/course bugs.</li>
              <li><strong>Navigation &amp; AP:</strong> GPS/LOC annunciators, CDI needle, inset route preview, and softkey bar.</li>
              <li><strong>Secondary screen ready:</strong> Runs fullscreen on dedicated cockpit displays or tablets.</li>
            </ul>
          </div>
        </div>
      </div>

      <!-- Tab EFD MFD -->
      <div id="tab-efd-mfd" class="snapshot-display-card ">
        <div class="snapshot-grid-layout">
          <div class="snapshot-frame" onclick="openLightbox('images/SimPanel-EFD-MFD.png', 'SimPanel EFD — Multi-Function Display (MFD NAV)', 'Live moving-map navigation display with topographic layers, range ring, route line, and track trail')">
            <img src="images/SimPanel-EFD-MFD.png" alt="SimPanel EFD — Multi-Function Display (MFD NAV)">
            <div class="snapshot-zoom-tag">Click to Enlarge</div>
          </div>
          <div class="snapshot-details">
            <span class="snapshot-badge station">EFD Glass · MFD NAV</span>
            <h3>SimPanel EFD — Multi-Function Display (MFD NAV)</h3>
            <p>Interactive moving-map navigation display showing real-time aircraft position, groundspeed, altitude, ETE/distance to destination, compass range ring, planned route, and actual flight track.</p>
            <ul class="snapshot-specs">
              <li><strong>Moving map layers:</strong> Topographic, OpenStreetMap, and aviation chart overlays with smooth North-Up / Track-Up orientation.</li>
              <li><strong>Live flight data:</strong> Heading, coordinates, groundspeed (KTS), altitude (FT), and destination ETE/DIS readouts.</li>
              <li><strong>Route &amp; trail:</strong> Magenta planned route overlay with cyan live aircraft track history.</li>
            </ul>
          </div>
        </div>
      </div>

      <div id="tab-station-pfd" class="snapshot-display-card ">"""

    # app.html -> index.html
    for src_name, dst_name in [("app.html", "index.html"), ("privacy.html", "privacy.html"), ("licenses.html", "licenses.html")]:
        txt = (gs_dir / src_name).read_text(encoding="utf-8", errors="ignore")
        txt = txt.replace("./BRIDGE-LICENSING.md", "https://github.com/MoreLogix/Logix-Simpanel/blob/main/legal/BRIDGE-LICENSING.md")
        if dst_name == "index.html":
            txt = txt.replace('<a href="privacy.html"', '<a href="terms.html">Terms</a>\n        <a href="privacy.html"', 1)
            txt = txt.replace(
                '<button type="button" class="snapshot-tab-btn " onclick="switchSnapshot(\'station-pfd\')">PFD + six-pack</button>',
                pfd_mfd_btns,
                1,
            )
            txt = txt.replace('<div id="tab-station-pfd" class="snapshot-display-card ">', pfd_mfd_cards, 1)
        txt = inject_topbar(txt, "../", "simpanel")
        (dest / dst_name).write_text(txt, encoding="utf-8")

    # Dedicated Terms of Use page from legal/TERMS.md
    terms_md = (SRC_SIMPANEL / "legal" / "TERMS.md").read_text(encoding="utf-8", errors="ignore")
    terms_md = terms_md.replace("https://sites.google.com/view/morelogix", "https://morelogix.github.io")
    terms_md = terms_md.replace("../../LICENSE", "https://github.com/MoreLogix/Logix-Simpanel/blob/main/LICENSE")
    sim_subnav = [
        ("index.html", "SimPanel Overview", False),
        ("privacy.html", "Privacy Policy", False),
        ("terms.html", "Terms of Use", True),
        ("licenses.html", "Licenses", False),
    ]
    (dest / "terms.html").write_text(
        wrap_doc_page(
            "Terms of Use — Logix SimPanel | MoreLogix",
            "Terms of Use & Aviation Safety Disclaimer for Logix SimPanel.",
            "simpanel",
            sim_subnav,
            markdown_to_html(terms_md),
            "../",
        ),
        encoding="utf-8",
    )
    print("  simpanel/ built successfully.")


# =============================================================================
# 2. LOGIX NOTES
# =============================================================================
def build_notes():
    print("Building notes/ ...")
    dest = ROOT / "notes"
    dest.mkdir(parents=True, exist_ok=True)

    # logix-notes.html -> index.html
    main_html = (SRC_NOTES / "logix-notes.html").read_text(encoding="utf-8", errors="ignore")
    main_html = main_html.replace(
        '<a href="#privacy-summary">Privacy</a>',
        '<a href="privacy.html">Privacy</a>\n        <a href="terms.html">Terms</a>\n        <a href="licenses.html">Licenses</a>\n        <a href="legal.html">Full Legal</a>',
    )
    main_html = inject_topbar(main_html, "../", "notes")
    (dest / "index.html").write_text(main_html, encoding="utf-8")

    # logix-notes-legal.html -> legal.html (combined hub)
    legal_raw = (SRC_NOTES / "logix-notes-legal.html").read_text(encoding="utf-8", errors="ignore")
    legal_html = legal_raw.replace("logix-notes.html", "index.html")
    legal_html = inject_topbar(legal_html, "../", "notes")
    (dest / "legal.html").write_text(legal_html, encoding="utf-8")

    # Split standalone Google-Play-ready legal pages: privacy.html, terms.html, licenses.html
    notes_subnav_base = [
        ("index.html", "Logix Notes Overview", False),
        ("privacy.html", "Privacy Policy", False),
        ("terms.html", "Terms of Use", False),
        ("licenses.html", "Open Source Licenses", False),
        ("legal.html", "Combined Legal Page", False),
    ]
    for sec_id, dst_name, title, desc, active_idx in [
        ("privacy", "privacy.html", "Privacy Policy — Logix Notes | MoreLogix", "Privacy Policy for Logix Notes on Android.", 1),
        ("terms", "terms.html", "Terms of Use — Logix Notes | MoreLogix", "Terms of Use for Logix Notes on Android.", 2),
        ("licensing", "licenses.html", "Open Source Licenses — Logix Notes | MoreLogix", "Licensing and Open Source Notices for Logix Notes.", 3),
    ]:
        m = re.search(rf'<section[^>]+id="{sec_id}"[^>]*>(.*?)</section>', legal_raw, re.S)
        body = m.group(1) if m else ""
        # Strip wrapper container div if present
        body = re.sub(r'^\s*<div class="container">\s*', "", body)
        body = re.sub(r'\s*</div>\s*$', "", body)
        # Convert first h2 to h1 for standalone document semantics
        body = re.sub(r"<h2([^>]*)>(.*?)</h2>", r"<h1>Logix Notes — \2</h1>", body, count=1, flags=re.S)
        body = body.replace("logix-notes.html", "index.html")
        subnav = [(h, l, idx == active_idx) for idx, (h, l, _) in enumerate(notes_subnav_base)]
        (dest / dst_name).write_text(wrap_doc_page(title, desc, "notes", subnav, body, "../"), encoding="utf-8")
    print("  notes/ built successfully.")


# =============================================================================
# 3. LOGIX TEXT EDITOR
# =============================================================================
def build_text_editor():
    print("Building text-editor/ ...")
    dest = ROOT / "text-editor"
    dest.mkdir(parents=True, exist_ok=True)

    main_html = (SRC_EDITOR / "logix-text-editor.html").read_text(encoding="utf-8", errors="ignore")
    # Enhance navbar with links to User Guide, Privacy, Terms, Licenses
    main_html = main_html.replace(
        '<a href="#privacy-summary">Privacy</a>',
        '<a href="user-guide.html">User Guide</a>\n        <a href="privacy.html">Privacy</a>\n        <a href="terms.html">Terms</a>\n        <a href="licenses.html">Licenses</a>',
    )
    main_html = inject_topbar(main_html, "../", "text-editor")
    (dest / "index.html").write_text(main_html, encoding="utf-8")

    subnav_base = [
        ("index.html", "Overview", False),
        ("user-guide.html", "User Guide", False),
        ("privacy.html", "Privacy Policy", False),
        ("terms.html", "Terms of Use", False),
        ("licenses.html", "Open Source Licenses", False),
    ]

    gs_pages = [
        ("user-guide.html", "User Guide — Logix Editor | MoreLogix", "Complete English User Guide for Logix Editor on Android.",
         "https://sites.google.com/view/morelogix/logix-text-editor_1/logix-text-editor-user-guide", 1),
        ("privacy.html", "Privacy Policy — Logix Editor | MoreLogix", "Privacy Policy for Logix Editor (com.morelogix.logixtexteditor).",
         "https://sites.google.com/view/morelogix/logix-text-editor_1/logix-text-editor-privacy", 2),
        ("terms.html", "Terms of Use — Logix Editor | MoreLogix", "Terms of Use for Logix Editor (com.morelogix.logixtexteditor).",
         "https://sites.google.com/view/morelogix/logix-text-editor_1/logix-text-editor-terms-of-use", 3),
        ("licenses.html", "Open Source Licenses — Logix Editor | MoreLogix", "Third-party open source notices for Logix Editor.",
         "https://sites.google.com/view/morelogix/logix-text-editor_1/logix-text-editor-liscenses", 4),
    ]

    for fname, title, desc, url, active_idx in gs_pages:
        print(f"  Fetching {fname} from Google Sites ...")
        body = extract_gsites_sections_html(url)
        if fname == "user-guide.html":
            body = re.sub(r'<a href="HELP_[a-z]+\.html"[^>]*>(.*?)</a>', r'\1', body)
        if fname == "licenses.html":
            # Wrap plain-text license dump nicely if needed
            if "<pre>" not in body and "COMPONENT / ATTRIBUTION LIST" in body:
                # Format nicely
                body = body.replace("<h1>Logix Editor Privacy Policy</h1>", "<h1>Logix Editor — Open Source Licenses</h1>")
        if fname == "terms.html":
            body = body.replace("<h1>Logix Editor Privacy Policy</h1>", "<h1>Logix Editor — Terms of Use</h1>")
        subnav = [(h, l, idx == active_idx) for idx, (h, l, _) in enumerate(subnav_base)]
        page_html = wrap_doc_page(title, desc, "text-editor", subnav, body, "../")
        (dest / fname).write_text(page_html, encoding="utf-8")
    print("  text-editor/ built successfully.")


# =============================================================================
# 4. LOGIX VISIDRIVE
# =============================================================================
def build_visidrive():
    print("Building visidrive/ ...")
    dest = ROOT / "visidrive"
    dest.mkdir(parents=True, exist_ok=True)

    main_html = (SRC_VISIDRIVE_WEB / "logix-visiDrive.html").read_text(encoding="utf-8", errors="ignore")
    main_html = main_html.replace("https://sites.google.com/view/morelogix/home", "../index.html")
    # Also link to standalone licensing & disclaimer pages in footer/nav
    main_html = inject_topbar(main_html, "../", "visidrive")
    (dest / "index.html").write_text(main_html, encoding="utf-8")

    # Also include privacy.html, licensing.html, and disclaimer.html wrapped cleanly in MoreLogix theme
    subnav_base = [
        ("index.html", "visiDrive Overview", False),
        ("privacy.html", "Privacy Policy", False),
        ("licensing.html", "Licensing", False),
        ("disclaimer.html", "Disclaimer", False),
    ]
    vd_privacy_body = """
      <h1>Logix visiDrive — Privacy Policy</h1>
      <p><strong>Publisher:</strong> MoreLogix &nbsp;·&nbsp; <strong>Platform:</strong> Windows Desktop (Portable Executable)</p>
      <h2>1. Offline-First &amp; Local Operation</h2>
      <p><strong>Logix visiDrive</strong> scans drives, folders, and files strictly locally on your Windows PC. It does not require an account, does not upload directory listings or file names to any remote server, and does not run background telemetry or analytics.</p>
      <h2>2. Data Stored Locally</h2>
      <p>Any settings or saved scan snapshots remain exclusively on your computer (or in the portable folder next to <code>visiDrive.exe</code> when portable mode is enabled). Deleting the application or its local configuration removes all stored preferences.</p>
      <h2>3. No Ads or Third-Party Tracking</h2>
      <p>Logix visiDrive does not include advertising SDKs and does not sell, share, or transmit your personal data or filesystem contents to third parties.</p>
      <h2>4. Support Correspondence</h2>
      <p>If you contact MoreLogix by email at <a href="mailto:morelogix1@gmail.com">morelogix1@gmail.com</a>, we use the information you choose to send solely to respond to your support request.</p>
    """
    (dest / "privacy.html").write_text(
        wrap_doc_page(
            "Privacy Policy — Logix visiDrive | MoreLogix",
            "Privacy Policy for Logix visiDrive Windows disk visualizer.",
            "visidrive",
            [(h, l, idx == 1) for idx, (h, l, _) in enumerate(subnav_base)],
            vd_privacy_body,
            "../",
        ),
        encoding="utf-8",
    )
    for src_name, title, desc, active_idx in [
        ("licensing.html", "Licensing — Logix visiDrive | MoreLogix", "Licensing and third-party notices for Logix visiDrive.", 2),
        ("disclaimer.html", "Disclaimer — Logix visiDrive | MoreLogix", "Warranty disclaimer and safety notice for Logix visiDrive.", 3),
    ]:
        raw = (SRC_VISIDRIVE_GH / src_name).read_text(encoding="utf-8", errors="ignore")
        # Extract sections after </header> and before <footer
        m = re.search(r"<header class=\"page-hero[^>]*>(.*?)<footer", raw, re.S)
        body = m.group(1) if m else raw
        body = re.sub(r"</?header[^>]*>", "", body)
        body = re.sub(r"</?section[^>]*>", "", body)
        body = body.replace('href="download.html"', 'href="index.html#download"')
        subnav = [(h, l, idx == active_idx) for idx, (h, l, _) in enumerate(subnav_base)]
        (dest / src_name).write_text(wrap_doc_page(title, desc, "visidrive", subnav, body, "../"), encoding="utf-8")
    print("  visidrive/ built successfully.")


def build_legal_hubs():
    """Ensure every app has a consistent legal.html hub plus standardized terms.html / licenses.html aliases."""
    print("Building standardized per-app legal hubs ...")

    # Add visidrive/terms.html (combining Terms of Use + Disclaimer & Safety)
    vd_terms_subnav = [
        ("index.html", "visiDrive Overview", False),
        ("legal.html", "Legal Hub", False),
        ("privacy.html", "Privacy Policy", False),
        ("terms.html", "Terms & Disclaimer", True),
        ("licenses.html", "Licenses", False),
    ]
    vd_terms_body = """
      <h1>Logix visiDrive — Terms of Use &amp; Safety Disclaimer</h1>
      <p><strong>Publisher:</strong> MoreLogix &nbsp;·&nbsp; <strong>Platform:</strong> Windows Desktop</p>
      <h2>1. License to Use</h2>
      <p>MoreLogix grants you a personal, non-exclusive, revocable license to run Logix visiDrive on Windows computers you own or control for personal or business disk analysis.</p>
      <h2>2. Safety &amp; Data Responsibility</h2>
      <p>Logix visiDrive visualizes drive, folder, and file sizes. Whenever you delete, move, or modify files on your computer (whether from visiDrive or Windows Explorer), <strong>you are solely responsible</strong> for verifying what is being deleted and maintaining backups of important data.</p>
      <h2>3. As-Is Disclaimer &amp; Limitation of Liability</h2>
      <p>The software is provided <strong>"AS IS"</strong> and <strong>"AS AVAILABLE"</strong>, without warranties of any kind, express or implied. MoreLogix is not liable for any data loss, system issues, or damages arising from use of the software. See also the standalone <a href="disclaimer.html">Disclaimer</a>.</p>
      <h2>4. Contact</h2>
      <p>Questions: <a href="mailto:morelogix1@gmail.com">morelogix1@gmail.com</a></p>
    """
    (ROOT / "visidrive" / "terms.html").write_text(
        wrap_doc_page("Terms of Use & Disclaimer — Logix visiDrive | MoreLogix", "Terms of Use and Safety Disclaimer for Logix visiDrive.", "visidrive", vd_terms_subnav, vd_terms_body, "../"),
        encoding="utf-8",
    )
    # Mirror visidrive/licensing.html -> visidrive/licenses.html and visitune/licensing.html -> visitune/licenses.html for consistent URLs
    shutil.copy2(ROOT / "visidrive" / "licensing.html", ROOT / "visidrive" / "licenses.html")
    shutil.copy2(ROOT / "visitune" / "licensing.html", ROOT / "visitune" / "licenses.html")

    hubs = [
        ("simpanel", "Logix SimPanel", "Flight simulation cockpit decks for PC & tablets (offline-first). Includes Aviation Safety Disclaimer (entertainment only, not for real-world flight).",
         [("privacy.html", "Privacy Policy", "Offline-first local LAN architecture; no cloud accounts or telemetry."),
          ("terms.html", "Terms of Use", "Entertainment-only aviation safety notice, as-is warranty, third-party simulator EULAs."),
          ("disclaimer.html", "Aviation Safety Disclaimer", "Entertainment-only aviation safety notice; not for real-world flight."),
          ("licenses.html", "Development & Open Source Licenses", "MIT application license, npm runtime packages, and MSFS SimConnect SDK notices.")]),
        ("timeliner", "Logix Timeliner", "Browser-based Gantt, Timeline, and PERT/CPM project planner (v2.0.11).",
         [("privacy.html", "Privacy Policy", "Local-first browser processing; JSON capsules stay on your device."),
          ("terms.html", "Terms of Use", "Permitted use, user data ownership & backup responsibility, as-is disclaimer."),
          ("disclaimer.html", "Product Disclaimer", "Planning-aid notice, backup responsibility, and as-is warranty."),
          ("licenses.html", "Development & Open Source Licenses", "Application rights and client-side open-source libraries used in development.")]),
        ("text-editor", "Logix Editor", "Android code & text editor (com.morelogix.logixtexteditor).",
         [("privacy.html", "Privacy Policy", "On-device SAF file access, AdMob & mediation disclosures, UMP consent, Pro key handling."),
          ("terms.html", "Terms of Use", "App license, user content ownership, free/Pro tiers, warranty disclaimer, governing law."),
          ("disclaimer.html", "Product Disclaimer", "File backup responsibility and as-is warranty for editing."),
          ("licenses.html", "Development & Open Source Licenses", "Full third-party open-source component attribution list and license texts.")]),
        ("visidrive", "Logix visiDrive", "Windows portable disk space visualizer (Treemap, Sunburst, Flame Graph).",
         [("privacy.html", "Privacy Policy", "100% offline local disk scanning; zero telemetry, zero uploads."),
          ("terms.html", "Terms of Use & Safety Disclaimer", "Permitted use, file deletion safety notice, and as-is warranty disclaimer."),
          ("disclaimer.html", "Product Disclaimer", "Standalone warranty and safety notice."),
          ("licenses.html", "Development & Open Source Licenses", ".NET, SkiaSharp, CommunityToolkit, and Inno Setup notices.")]),
        ("visitune", "visiTune", "Visual streaming radio for Android phones, Car Mode, Android Auto, and Google Cast.",
         [("privacy.html", "Privacy Policy", "On-device favorites/settings, direct station streams, Google AdMob disclosure."),
          ("terms.html", "Terms of Use", "App license, safe driving / Android Auto notice, third-party streams, warranty disclaimer."),
          ("disclaimer.html", "Safe Driving Disclaimer", "Driving safety, third-party streams, and as-is warranty."),
          ("legal-notices.html", "Legal Notices", "Publisher contact, copyright, and trademark notices."),
          ("licenses.html", "Development & Open Source Licenses", "Android/Kotlin open-source libraries and Apache-2.0 notices.")]),
    ]

    for folder, app_name, summary, items in hubs:
        cards = []
        for href, label, desc in items:
            cards.append(f'      <li><strong><a href="{href}">{html_mod.escape(label)}</a></strong> — {html_mod.escape(desc)}</li>')
        body = f"""
      <h1>{html_mod.escape(app_name)} — Legal Center</h1>
      <p>{html_mod.escape(summary)}</p>
      <h2>Standalone Legal Documents</h2>
      <p>Each document below has its own direct URL (ready for Google Play Store listings, in-app menus, and documentation):</p>
      <ul>
{chr(10).join(cards)}
      </ul>
      <h2>Contact</h2>
      <p>Legal or privacy questions regarding {html_mod.escape(app_name)}: <a href="mailto:morelogix1@gmail.com">morelogix1@gmail.com</a></p>
"""
        subnav = [
            ("index.html", f"{app_name} Overview", False),
            ("legal.html", "Legal Hub", True),
            ("privacy.html", "Privacy Policy", False),
            ("terms.html", "Terms of Use", False),
            ("disclaimer.html", "Disclaimer", False),
            ("licenses.html", "Licenses", False),
        ]
        (ROOT / folder / "legal.html").write_text(
            wrap_doc_page(f"Legal Center — {app_name} | MoreLogix", f"Privacy Policy, Terms of Use, Safety Disclaimer, and Open Source Licenses for {app_name}.", folder, subnav, body, "../"),
            encoding="utf-8",
        )
    print("  All per-app legal hubs built successfully.")


def build_standalone_indexes():
    """Generate a standalone.html in each product folder without the global MoreLogix suite topbar,
    ready to be dropped as index.html into a dedicated single-product website."""
    print("Building standalone.html for each product ...")
    folders = ["simpanel", "timeliner", "notes", "text-editor", "visidrive", "visitune"]
    for folder in folders:
        src = ROOT / folder / "index.html"
        txt = src.read_text(encoding="utf-8", errors="ignore")
        # Remove global MoreLogix topbar block
        txt = re.sub(r'\s*<div class="mlx-topbar">.*?</div>\s*</div>\s*', "\n", txt, count=1, flags=re.S)
        # Remove ../css/site-nav.css and ../js/site-nav.js references
        txt = re.sub(r'\s*<link[^>]+href="\.\./css/site-nav\.css"[^>]*>\s*', "\n", txt)
        txt = re.sub(r'\s*<script[^>]+src="\.\./js/site-nav\.js"[^>]*></script>\s*', "\n", txt)
        # Point any ../index.html or ../privacy.html links to full https://morelogix.github.io/ URLs so standalone deployment works anywhere
        txt = txt.replace('href="../index.html"', 'href="https://morelogix.github.io/"')
        txt = txt.replace('href="../privacy.html"', 'href="https://morelogix.github.io/privacy.html"')
        txt = txt.replace('href="../assets/morelogix-logo.svg"', 'href="https://morelogix.github.io/assets/morelogix-logo.svg"')
        (ROOT / folder / "standalone.html").write_text(txt, encoding="utf-8")
    print("  All 6 standalone.html files built successfully.")


# =============================================================================
# 5. LOGIX TIMELINER
# =============================================================================
def build_timeliner():
    print("Building timeliner/ ...")
    dest = ROOT / "timeliner"
    dest_img = dest / "images"
    dest_img.mkdir(parents=True, exist_ok=True)

    # Copy live web app (v2.0.11 fast load) untouched so it runs 100% natively!
    app_src = SRC_TIMELINER / "Logix Timeliner fast load.html"
    shutil.copy2(app_src, dest / "app.html")

    # Copy Timeliner preview snapshots
    pert_src = SRC_TIMELINER / "snapshots" / "pert_diagram.png"
    if pert_src.exists():
        shutil.copy2(pert_src, dest_img / "pert_diagram.png")
    # Prefer curated full-app snapshot for the portal hero if already present in this website folder
    curated = dest_img / "timeliner-app-snapshot.png"
    if not curated.exists() and pert_src.exists():
        shutil.copy2(pert_src, curated)

    # Copy help.html with unified topbar
    help_txt = (SRC_TIMELINER / "help.html").read_text(encoding="utf-8", errors="ignore")
    help_txt = inject_topbar(help_txt, "../", "timeliner")
    (dest / "help.html").write_text(help_txt, encoding="utf-8")

    # Convert User Manual.md -> manual.html
    manual_md = (SRC_TIMELINER / "User Manual.md").read_text(encoding="utf-8", errors="ignore")
    manual_body = markdown_to_html(manual_md)
    timeliner_subnav = [
        ("index.html", "Overview", False),
        ("app.html", "Launch App (v2.0.11)", False),
        ("manual.html", "User Manual", True),
        ("help.html", "Quick Help", False),
    ]
    (dest / "manual.html").write_text(
        wrap_doc_page(
            "User Manual — Logix Timeliner | MoreLogix",
            "Complete User Manual for Logix Timeliner (Interactive Gantt Timeline Assistant & PERT/CPM).",
            "timeliner",
            timeliner_subnav,
            manual_body,
            "../",
        ),
        encoding="utf-8",
    )

    # Build rich Logix Timeliner landing page (recreated from Google Sites + screenshots + Run App / Manual / Help)
    landing_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Logix Timeliner — The Interactive Bridge Between Tasks Planning and Diagramming | MoreLogix</title>
  <meta name="description" content="Logix Timeliner is an interactive browser-based Gantt, Timeline, and PERT/CPM assistant built for planners who need presentation-ready visuals without losing data integrity.">
  <link rel="icon" href="../assets/morelogix-logo.svg" type="image/svg+xml">
  <link rel="stylesheet" href="../css/site-nav.css">
  <style>
    :root {{
      --bg-dark: #e7eef8;
      --bg-page: #f4f7fc;
      --bg-card: #ffffff;
      --border: #c9d7ee;
      --border-strong: #8eafd8;
      --heading: #0c2f5c;
      --text: #10233f;
      --body: #1e3352;
      --muted: #5b6f8c;
      --accent: #1565c0;
      --purple: #5e35b1;
      --emerald: #059669;
    }}
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{
      background: linear-gradient(165deg, #d5e4f6 0%, var(--bg-dark) 28%, var(--bg-page) 62%, #eef3fa 100%);
      background-attachment: fixed;
      color: var(--text);
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Oxygen, Ubuntu, Cantarell, "Helvetica Neue", sans-serif;
      line-height: 1.65;
    }}
    .container {{ max-width: 1120px; margin: 0 auto; padding: 0 24px; }}
    .sub-navbar {{
      position: sticky; top: 0; z-index: 90;
      background: rgba(255, 255, 255, 0.9);
      backdrop-filter: blur(12px);
      border-bottom: 1px solid var(--border);
      padding: 14px 0;
    }}
    .sub-navbar-inner {{
      display: flex; align-items: center; justify-content: space-between; gap: 16px; flex-wrap: wrap;
    }}
    .brand-title {{
      font-weight: 800; font-size: 1.15rem; color: var(--heading); display: flex; align-items: center; gap: 10px; text-decoration: none;
    }}
    .brand-dot {{
      width: 12px; height: 12px; border-radius: 50%; background: linear-gradient(135deg, #7e57c2, #4527a0);
    }}
    .sub-links {{ display: flex; gap: 18px; flex-wrap: wrap; align-items: center; }}
    .sub-links a {{ color: var(--muted); text-decoration: none; font-weight: 600; font-size: 0.92rem; }}
    .sub-links a:hover {{ color: var(--accent); }}
    .hero {{ padding: 68px 0 48px; text-align: center; }}
    .pill {{
      display: inline-flex; align-items: center; gap: 8px;
      background: rgba(255,255,255,0.9); border: 1px solid var(--border-strong);
      padding: 6px 16px; border-radius: 999px; font-size: 0.85rem; font-weight: 700; color: var(--purple); margin-bottom: 20px;
    }}
    .hero h1 {{
      font-size: clamp(2.1rem, 4.8vw, 3.4rem); font-weight: 800; color: var(--heading);
      letter-spacing: -0.03em; line-height: 1.14; margin-bottom: 18px;
    }}
    .hero-highlight {{
      background: linear-gradient(135deg, #5e35b1, #1565c0);
      -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    }}
    .hero p {{
      max-width: 780px; margin: 0 auto 32px; font-size: 1.12rem; color: var(--muted);
    }}
    .cta-row {{ display: flex; justify-content: center; gap: 14px; flex-wrap: wrap; margin-bottom: 40px; }}
    .btn {{
      display: inline-flex; align-items: center; gap: 8px; padding: 14px 26px;
      border-radius: 10px; font-weight: 700; font-size: 0.98rem; text-decoration: none; transition: all 0.2s ease;
    }}
    .btn-primary {{
      background: linear-gradient(135deg, #5e35b1, #1565c0); color: #fff;
      box-shadow: 0 6px 20px rgba(94, 53, 177, 0.3);
    }}
    .btn-primary:hover {{ transform: translateY(-2px); box-shadow: 0 10px 26px rgba(94, 53, 177, 0.42); }}
    .btn-secondary {{
      background: #fff; color: var(--heading); border: 1px solid var(--border-strong);
    }}
    .btn-secondary:hover {{ border-color: var(--accent); transform: translateY(-2px); }}
    .preview-card {{
      background: #fff; border: 1px solid var(--border); border-radius: 16px; padding: 18px;
      box-shadow: 0 18px 40px rgba(12, 47, 92, 0.1); max-width: 960px; margin: 0 auto;
    }}
    .preview-card img {{ width: 100%; border-radius: 10px; display: block; }}
    .preview-caption {{ text-align: center; font-size: 0.88rem; color: var(--muted); margin-top: 12px; }}
    .section {{ padding: 60px 0; border-top: 1px solid rgba(201, 215, 238, 0.9); }}
    .section-head {{ text-align: center; max-width: 760px; margin: 0 auto 40px; }}
    .eyebrow {{ color: var(--purple); font-size: 0.82rem; font-weight: 800; text-transform: uppercase; letter-spacing: 0.12em; margin-bottom: 10px; }}
    .section-head h2 {{ font-size: clamp(1.7rem, 3.2vw, 2.3rem); color: var(--heading); margin-bottom: 12px; }}
    .section-head p {{ color: var(--muted); font-size: 1.02rem; }}
    .story-box {{
      background: #fff; border: 1px solid var(--border); border-radius: 16px; padding: 34px 36px;
      max-width: 880px; margin: 0 auto; box-shadow: 0 10px 28px rgba(12, 47, 92, 0.06);
    }}
    .story-quote {{
      font-size: 1.35rem; font-weight: 700; color: var(--purple); margin-bottom: 16px;
    }}
    .story-box p {{ color: var(--body); margin-bottom: 14px; }}
    .story-box ul {{ margin: 14px 0 18px 22px; color: var(--body); }}
    .story-box li {{ margin-bottom: 8px; }}
    .grid-3 {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 22px; }}
    .card {{
      background: #fff; border: 1px solid var(--border); border-radius: 14px; padding: 28px 24px;
      box-shadow: 0 8px 22px rgba(12, 47, 92, 0.05);
    }}
    .card h3 {{ color: var(--heading); font-size: 1.2rem; margin-bottom: 10px; }}
    .card p {{ color: var(--muted); font-size: 0.95rem; }}
    .card ul {{ margin-top: 12px; padding-left: 18px; color: var(--body); font-size: 0.92rem; }}
    .card li {{ margin-bottom: 6px; }}
    .cta-banner {{
      background: linear-gradient(135deg, #0c2f5c, #1565c0 60%, #5e35b1);
      color: #fff; border-radius: 18px; padding: 44px 32px; text-align: center;
      box-shadow: 0 16px 36px rgba(12, 47, 92, 0.22);
    }}
    .cta-banner h2 {{ font-size: clamp(1.6rem, 3vw, 2.2rem); margin-bottom: 12px; }}
    .cta-banner p {{ color: #d8e6f8; max-width: 640px; margin: 0 auto 24px; }}
    .footer {{
      border-top: 1px solid var(--border); padding: 28px 0; font-size: 0.9rem; color: var(--muted);
    }}
    .footer-inner {{ display: flex; justify-content: space-between; flex-wrap: wrap; gap: 12px; }}
    .footer a {{ color: var(--accent); text-decoration: none; }}
    .footer a:hover {{ text-decoration: underline; }}
  </style>
</head>
<body>
{topbar_html("../", "timeliner")}

  <header class="sub-navbar">
    <div class="container sub-navbar-inner">
      <a class="brand-title" href="index.html"><span class="brand-dot"></span> Logix Timeliner</a>
      <nav class="sub-links">
        <a href="#origin">Origin Story</a>
        <a href="#workflow">No-Loss Workflow</a>
        <a href="#advantages">Key Advantages</a>
        <a href="manual.html">User Manual</a>
        <a href="help.html">Help</a>
        <a href="app.html" style="color:#5e35b1;font-weight:800;">Launch App →</a>
      </nav>
    </div>
  </header>

  <main>
    <section class="hero">
      <div class="container">
        <div class="pill">Web Application · Version 2.0.11 · Browser-Based</div>
        <h1>Logix Timeliner<br><span class="hero-highlight">The Interactive Bridge Between Tasks Planning and Diagramming.</span></h1>
        <p>An interactive Gantt, Timeline, and PERT/CPM assistant built for planners who need presentation-quality visuals without losing the integrity of their structured project data.</p>
        <div class="cta-row">
          <a class="btn btn-primary" href="app.html" target="_blank" rel="noopener">▶ Run Timeliner App (v2.0.11)</a>
          <a class="btn btn-secondary" href="manual.html">📘 Read User Manual</a>
          <a class="btn btn-secondary" href="help.html">❓ Quick Help</a>
        </div>
        <div class="preview-card">
          <img src="images/timeliner-app-snapshot.png" alt="Logix Timeliner Interactive Gantt Timeline Assistant with Gantt chart and PERT diagram">
          <div class="preview-caption">Interactive Gantt timeline &amp; PERT/CPM network — exportable as high-resolution PNG snapshots and JSON/CSV/XLSX.</div>
        </div>
      </div>
    </section>

    <section class="section" id="origin">
      <div class="container">
        <div class="section-head">
          <div class="eyebrow">The Origin Story</div>
          <h2>Why Logix Timeliner Exists</h2>
        </div>
        <div class="story-box">
          <div class="story-quote">"I just wanted a clean way to draw a timeline."</div>
          <p>Logix Timeliner started from a personal frustration: needing a simple, professional way to drop timelines into planning presentations—specifically PowerPoint. In practice, the available tools didn't fit:</p>
          <ul>
            <li><strong>Diagramming tools &amp; Mermaid:</strong> Too cumbersome for a "quick" workflow.</li>
            <li><strong>PowerPoint:</strong> Too slow and unfriendly for manual drawing.</li>
            <li><strong>MS Project:</strong> Too heavy, with outputs that weren't presentation-ready.</li>
          </ul>
          <p>So we built a <strong>lightweight diagrammer</strong> that produces high-quality visuals while keeping the data in a structured, readable format. Traditionally, you are forced to choose: manage data in heavy tools like MS Project, Excel, or Planner, or manually draw beautiful visuals in PowerPoint—and when the plan changes, update both manually. <strong>Logix Timeliner ends that cycle.</strong></p>
        </div>
      </div>
    </section>

    <section class="section" id="workflow">
      <div class="container">
        <div class="section-head">
          <div class="eyebrow">The "No-Loss" Workflow</div>
          <h2>One Workspace for Logic &amp; Visuals</h2>
          <p>Runs directly in Chrome or Edge. Projects save as self-contained JSON capsules with full CSV and XLSX import/export.</p>
        </div>
        <div class="grid-3">
          <div class="card">
            <h3>🔄 Bidirectional Sync</h3>
            <p>Transform raw planning data into presentation-quality communication in seconds. Unlike static images, the data remains "live." Move from the visual back to the management layer instantly.</p>
          </div>
          <div class="card">
            <h3>🚫 Eliminate Application Fatigue</h3>
            <p>Stop jumping between spreadsheets for tracking and presentation tools for reporting. One dynamic workspace handles both:</p>
            <ul>
              <li><strong>The Logic:</strong> Dependencies, durations, milestones, and CPM critical-path schedules.</li>
              <li><strong>The Visual:</strong> Clean, professional Gantt &amp; PERT diagrams ready for stakeholders.</li>
            </ul>
          </div>
          <div class="card">
            <h3>📦 Portable Data Capsules</h3>
            <p>One JSON project capsule holds tasks, metadata, dependency styling, display settings, and independent PERT node positions—plus one-click CSV, XLSX, and PNG snapshot exports.</p>
          </div>
        </div>
      </div>
    </section>

    <section class="section" id="advantages">
      <div class="container">
        <div class="section-head">
          <div class="eyebrow">Key Advantages</div>
          <h2>Built for Real Planning Iterations</h2>
        </div>
        <div class="grid-3">
          <div class="card">
            <h3>Structured Continuity</h3>
            <p>Because your project is stored as a structured data capsule, you manage the plan and the diagram in one place. No more "breaking" the layout when a date shifts.</p>
          </div>
          <div class="card">
            <h3>Presentation Ready in Seconds</h3>
            <p>Move from deep operational details to a high-level executive summary without manual rework or copy-pasting frustration.</p>
          </div>
          <div class="card">
            <h3>Safe Iteration</h3>
            <p>Update your tasks, refresh the visual, lock panes as needed, and export. Your original data remains intact, structured, and ready for the next update.</p>
          </div>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="cta-banner">
          <h2>Stop Drawing. Start Planning.</h2>
          <p>Keep your data. Perfect your presentation. All in one browser-based application—no installation required.</p>
          <div class="cta-row" style="margin-bottom:0;">
            <a class="btn btn-secondary" href="app.html" target="_blank" rel="noopener">▶ Launch Logix Timeliner v2.0.11</a>
            <a class="btn btn-secondary" href="manual.html" style="background:rgba(255,255,255,0.14);color:#fff;border-color:rgba(255,255,255,0.35);">📘 User Manual</a>
          </div>
        </div>
      </div>
    </section>
  </main>

  <footer class="footer">
    <div class="container footer-inner">
      <span>© 2026 MoreLogix — Logix Timeliner</span>
      <span><a href="../index.html">MoreLogix Home</a> · <a href="../privacy.html">Privacy</a> · <a href="mailto:morelogix1@gmail.com">morelogix1@gmail.com</a></span>
    </div>
  </footer>

  <script src="../js/site-nav.js"></script>
</body>
</html>
"""
    (dest / "index.html").write_text(landing_html, encoding="utf-8")

    # Dedicated Timeliner legal pages: privacy.html, terms.html, licenses.html
    tl_legal_subnav = [
        ("index.html", "Timeliner Overview", False),
        ("app.html", "Launch App", False),
        ("privacy.html", "Privacy Policy", False),
        ("terms.html", "Terms of Use", False),
        ("licenses.html", "Licenses", False),
    ]
    tl_privacy = """
      <h1>Logix Timeliner — Privacy Policy</h1>
      <p><strong>Publisher:</strong> MoreLogix &nbsp;·&nbsp; <strong>Platform:</strong> Browser Web Application</p>
      <h2>1. Local-First Project Data</h2>
      <p><strong>Logix Timeliner</strong> runs directly in your web browser. Project schedules, tasks, Gantt timelines, PERT/CPM layouts, and notes are processed locally in your browser and saved only where you choose (for example, as local JSON, CSV, XLSX, or PNG files on your device).</p>
      <h2>2. No Account or Cloud Storage</h2>
      <p>MoreLogix does not require an account and does not collect, upload, or store your project schedules on MoreLogix servers.</p>
      <h2>3. External Libraries</h2>
      <p>The fast-load web application may load standard client-side JavaScript/CSS libraries from public CDNs to render charts and export spreadsheets. Those CDN requests are governed by the respective CDN providers' standard network logging policies and do not receive your project contents.</p>
      <h2>4. Contact</h2>
      <p>Questions about Logix Timeliner privacy: <a href="mailto:morelogix1@gmail.com">morelogix1@gmail.com</a></p>
    """
    tl_terms = """
      <h1>Logix Timeliner — Terms of Use</h1>
      <p><strong>Publisher:</strong> MoreLogix</p>
      <h2>1. Permitted Use</h2>
      <p>MoreLogix grants you permission to use Logix Timeliner in your browser for personal, educational, or business project planning and presentation diagramming.</p>
      <h2>2. Your Data &amp; Backups</h2>
      <p>You retain full ownership of all project schedules, JSON capsules, spreadsheets, and snapshots you create. You are responsible for saving and backing up your project files.</p>
      <h2>3. Disclaimer of Warranties</h2>
      <p>Logix Timeliner is provided <strong>"as is"</strong> and <strong>"as available"</strong>, without warranties of any kind. MoreLogix is not liable for any data loss, scheduling errors, or business damages arising from use of the application.</p>
      <h2>4. Contact</h2>
      <p>Questions about these Terms: <a href="mailto:morelogix1@gmail.com">morelogix1@gmail.com</a></p>
    """
    tl_licenses = """
      <h1>Logix Timeliner — Licenses &amp; Third-Party Notices</h1>
      <p><strong>Publisher:</strong> MoreLogix</p>
      <h2>1. Application Rights</h2>
      <p>Logix Timeliner © MoreLogix. All rights reserved unless otherwise specified in the distribution package.</p>
      <h2>2. Third-Party Libraries</h2>
      <p>Logix Timeliner uses open-source client-side libraries (such as SheetJS/XLSX utilities, HTML/Canvas snapshot helpers, and standard web fonts) subject to their respective open-source licenses (MIT / Apache-2.0).</p>
      <h2>3. Contact</h2>
      <p>License inquiries: <a href="mailto:morelogix1@gmail.com">morelogix1@gmail.com</a></p>
    """
    for fname, title, desc, body, idx in [
        ("privacy.html", "Privacy Policy — Logix Timeliner | MoreLogix", "Privacy Policy for Logix Timeliner.", tl_privacy, 2),
        ("terms.html", "Terms of Use — Logix Timeliner | MoreLogix", "Terms of Use for Logix Timeliner.", tl_terms, 3),
        ("licenses.html", "Licenses — Logix Timeliner | MoreLogix", "Licenses and notices for Logix Timeliner.", tl_licenses, 4),
    ]:
        sub = [(h, l, i == idx) for i, (h, l, _) in enumerate(tl_legal_subnav)]
        (dest / fname).write_text(wrap_doc_page(title, desc, "timeliner", sub, body, "../"), encoding="utf-8")

    print("  timeliner/ built successfully.")


# =============================================================================
# 6. VISITUNE
# =============================================================================
def build_visitune():
    print("Building visitune/ ...")
    dest = ROOT / "visitune"
    dest.mkdir(parents=True, exist_ok=True)

    # Main visiTune.html -> index.html
    main_html = (SRC_VISITUNE / "website" / "visiTune.html").read_text(encoding="utf-8", errors="ignore")
    main_html = main_html.replace("https://sites.google.com/view/morelogix/home", "../index.html")
    main_html = main_html.replace("https://sites.google.com/view/morelogix/visiTune/visitune-privacy", "privacy.html")
    main_html = main_html.replace("https://sites.google.com/view/morelogix/visiTune/stations-downloads", "stations-downloads.html")
    main_html = main_html.replace("https://sites.google.com/view/morelogix/visiTune/visitune-about", "#about")
    # Add Terms, Legal Notices, Licensing links next to Privacy in navbar/footer if helpful
    main_html = main_html.replace(
        '<a href="privacy.html">Privacy</a>',
        '<a href="privacy.html">Privacy</a>\n        <a href="terms.html">Terms</a>\n        <a href="licensing.html">Licensing</a>',
    )
    main_html = inject_topbar(main_html, "../", "visitune")
    (dest / "index.html").write_text(main_html, encoding="utf-8")

    # Wrap all 4 legal HTML fragments in unified MoreLogix doc layout
    legal_dir = SRC_VISITUNE / "legal"
    visitune_subnav_base = [
        ("index.html", "visiTune Overview", False),
        ("stations-downloads.html", "Stations Downloads", False),
        ("privacy.html", "Privacy Policy", False),
        ("terms.html", "Terms of Use", False),
        ("legal-notices.html", "Legal Notices", False),
        ("licensing.html", "Open Source Licenses", False),
    ]
    legal_map = [
        ("privacy-policy.html", "privacy.html", "Privacy Policy — visiTune | MoreLogix", "visiTune Privacy Policy.", 2),
        ("terms-of-use.html", "terms.html", "Terms of Use — visiTune | MoreLogix", "visiTune Terms of Use.", 3),
        ("legal-notices.html", "legal-notices.html", "Legal Notices — visiTune | MoreLogix", "visiTune Legal Notices.", 4),
        ("open-source-licenses.html", "licensing.html", "Open Source Licenses — visiTune | MoreLogix", "visiTune Open Source Licenses.", 5),
    ]
    for src_name, dst_name, title, desc, active_idx in legal_map:
        txt = (legal_dir / src_name).read_text(encoding="utf-8", errors="ignore")
        txt = txt.replace("privacy-policy.html", "privacy.html")
        txt = txt.replace("terms-of-use.html", "terms.html")
        txt = txt.replace("open-source-licenses.html", "licensing.html")
        txt = txt.replace("https://sites.google.com/view/morelogix/visiTune/visitune-legal", "https://morelogix.github.io/visitune/legal-notices.html")
        txt = txt.replace("sites.google.com/view/morelogix/visiTune/visitune-legal", "morelogix.github.io/visitune/legal-notices.html")
        subnav = [(h, l, idx == active_idx) for idx, (h, l, _) in enumerate(visitune_subnav_base)]
        (dest / dst_name).write_text(wrap_doc_page(title, desc, "visitune", subnav, txt, "../"), encoding="utf-8")

    # Create stations-downloads.html (embedding the Google Apps Script from Google Sites)
    stations_script_url = "https://script.google.com/macros/s/AKfycbzDw9SruluLojB7hJbthMIuZv5mLeccuHykIzM4AbW49t6lD9hOg-af0T-giv9SBYptfg/exec"
    stations_body = f"""
      <h1>visiTune — Stations Downloads</h1>
      <p>Browse and download station packs and presets for <strong>visiTune</strong> directly below, or <a href="{stations_script_url}" target="_blank" rel="noopener">open the Stations Downloads portal in a new tab</a>.</p>
      <div style="margin-top:20px;border:1px solid #c9d7ee;border-radius:12px;overflow:hidden;background:#f4f7fc;">
        <iframe src="{stations_script_url}" title="visiTune Stations Downloads" style="width:100%;min-height:760px;border:0;display:block;" loading="lazy"></iframe>
      </div>
"""
    visitune_subnav = [
        ("index.html", "visiTune Overview", False),
        ("stations-downloads.html", "Stations Downloads", True),
        ("privacy.html", "Privacy Policy", False),
        ("terms.html", "Terms of Use", False),
        ("legal-notices.html", "Legal Notices", False),
        ("licensing.html", "Open Source Licenses", False),
    ]
    (dest / "stations-downloads.html").write_text(
        wrap_doc_page(
            "Stations Downloads — visiTune | MoreLogix",
            "Download radio station lists and presets for visiTune.",
            "visitune",
            visitune_subnav,
            stations_body,
            "../",
        ),
        encoding="utf-8",
    )
    print("  visitune/ built successfully.")


if __name__ == "__main__":
    build_simpanel()
    build_notes()
    build_text_editor()
    build_visidrive()
    build_timeliner()
    build_visitune()
    build_legal_hubs()
    build_standalone_indexes()
    print("\nALL 6 PRODUCT SITES + LEGAL HUBS + STANDALONE INDEXES BUILT SUCCESSFULLY!")
