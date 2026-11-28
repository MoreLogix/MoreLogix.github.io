#!/usr/bin/env python3
"""Lock SimPanel architecture to the exact approved schematic."""
from pathlib import Path

INDEX = Path(__file__).resolve().parents[1] / "simpanel" / "index.html"

NEW_CSS = r"""    /* Architecture schematic — EXACT approved layout (no freestyle):
              [Simulator]
                   ↕
            [Bridge] ↔ [Six-pack|Buttons]
                   ↕
         [Studio] ↔ [Central] ↔ [Stations]
    */
    .arch-wrap {
      margin-top: 8px;
      background: linear-gradient(160deg, #eff8ff 0%, #ffffff 45%, #f0f9ff 100%);
      border: 1px solid var(--border-strong);
      border-radius: 18px;
      padding: 24px 14px 18px;
      box-shadow: 0 18px 40px rgba(12, 74, 110, 0.08);
    }
    .arch-diagram {
      display: grid;
      grid-template-columns: minmax(0, 1fr) auto minmax(0, 1.2fr) auto minmax(0, 1fr);
      grid-template-areas:
        "sim     sim  sim      sim  sim"
        ".       .    v1       .    ."
        ".       .    bridge   h1   subset"
        ".       .    v2       .    ."
        "studio  h2   central  h3   stations";
      column-gap: 8px;
      row-gap: 10px;
      align-items: center;
      justify-items: center;
      max-width: 1120px;
      margin: 0 auto;
    }
    .arch-sim { grid-area: sim; width: min(720px, 100%); }
    .arch-v1 { grid-area: v1; }
    .arch-bridge { grid-area: bridge; width: 100%; max-width: 300px; justify-self: stretch; }
    .arch-h1 { grid-area: h1; }
    .arch-subset { grid-area: subset; width: 100%; max-width: 340px; justify-self: stretch; }
    .arch-v2 { grid-area: v2; }
    .arch-studio { grid-area: studio; width: 100%; max-width: 340px; justify-self: stretch; }
    .arch-h2 { grid-area: h2; }
    .arch-central { grid-area: central; width: 100%; max-width: 420px; justify-self: stretch; }
    .arch-h3 { grid-area: h3; }
    .arch-stations { grid-area: stations; width: 100%; max-width: 340px; justify-self: stretch; }

    .arch-card {
      background: #fff;
      border: 1px solid var(--border-strong);
      border-radius: 14px;
      padding: 12px;
      box-shadow: 0 10px 24px rgba(12, 74, 110, 0.06);
      text-align: center;
      width: 100%;
    }
    .arch-card h4 {
      margin: 0 0 10px;
      color: var(--heading);
      font-size: 1rem;
      font-weight: 800;
    }
    .arch-card img {
      display: block;
      width: 100%;
      height: auto;
      border-radius: 10px;
      border: 1px solid var(--border-color);
      background: #0b1220;
    }
    .arch-sim img {
      max-height: 210px;
      object-fit: cover;
      object-position: center top;
    }
    .arch-pills {
      display: flex;
      flex-wrap: wrap;
      justify-content: center;
      gap: 8px;
      margin-top: 10px;
    }
    .arch-pills span {
      padding: 5px 11px;
      border-radius: 999px;
      border: 1px solid var(--border-color);
      background: #f8fbff;
      color: var(--heading);
      font-size: 0.78rem;
      font-weight: 700;
    }
    .arch-bridge { padding: 8px; }
    .arch-bridge h4 { font-size: 0.9rem; margin-bottom: 6px; }
    .arch-bridge img {
      max-height: 108px;
      object-fit: cover;
      object-position: top left;
    }
    .arch-subset-grid {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 8px;
    }
    .arch-subset-grid figure {
      margin: 0;
      background: #fff;
      border: 1px solid var(--border-color);
      border-radius: 10px;
      padding: 6px;
    }
    .arch-subset-grid img {
      width: 100%;
      height: 92px;
      object-fit: cover;
      border-radius: 7px;
      display: block;
      border: 0;
    }
    .arch-subset-grid figcaption {
      margin-top: 5px;
      font-size: 0.75rem;
      font-weight: 700;
      color: var(--heading);
      text-align: center;
    }
    .arch-central img {
      max-height: 210px;
      object-fit: cover;
      object-position: top left;
    }
    .arch-studio img {
      max-height: 170px;
      object-fit: cover;
      object-position: top left;
    }
    .arch-tablets {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 8px;
    }
    .arch-tablet {
      margin: 0;
      background: #111827;
      border: 2px solid #374151;
      border-radius: 14px;
      padding: 8px 8px 10px;
    }
    .arch-tablet img {
      width: 100%;
      height: 96px;
      object-fit: cover;
      border-radius: 8px;
      display: block;
      border: 0;
    }
    .arch-tablet figcaption {
      margin-top: 6px;
      color: #e5e7eb;
      font-size: 0.68rem;
      font-weight: 700;
      text-align: center;
    }
    .arch-arrow {
      color: #0284c7;
      font-weight: 900;
      font-size: clamp(2.6rem, 5.5vw, 3.8rem);
      line-height: 1;
      user-select: none;
      display: flex;
      align-items: center;
      justify-content: center;
      min-width: 2.4rem;
    }
    .arch-arrow.v { min-height: 2.6rem; }
    .arch-caption {
      margin: 18px auto 0;
      text-align: center;
      font-size: 0.92rem;
      color: var(--text-muted);
      line-height: 1.55;
      max-width: 780px;
    }
    @media (max-width: 900px) {
      .arch-diagram {
        grid-template-columns: 1fr;
        grid-template-areas:
          "sim"
          "v1"
          "bridge"
          "h1"
          "subset"
          "v2"
          "central"
          "h2"
          "studio"
          "h3"
          "stations";
      }
      .arch-sim,
      .arch-bridge,
      .arch-subset,
      .arch-studio,
      .arch-central,
      .arch-stations {
        max-width: 100%;
        width: 100%;
        justify-self: stretch;
      }
      .arch-arrow.side { transform: rotate(90deg); }
    }
"""

NEW_HTML = r"""      <div class="arch-wrap">
        <div class="arch-diagram">
          <div class="arch-card arch-sim">
            <h4>Simulator</h4>
            <img src="images/SimPanel-Arch-Simulator.jpg" alt="Flight simulator aircraft cockpit window view" loading="lazy">
            <div class="arch-pills" aria-label="Supported simulators">
              <span>MSFS</span><span>GeoFS</span><span>X-Plane</span><span>FlightGear</span><span>DCS</span>
            </div>
          </div>

          <div class="arch-arrow v arch-v1" aria-hidden="true">↕</div>

          <div class="arch-card arch-bridge">
            <h4>SimPanel Unified Bridge</h4>
            <img src="images/SimPanel-MSFS-Bridge.jpg" alt="SimPanel Unified Bridge snapshot" loading="lazy">
          </div>
          <div class="arch-arrow side arch-h1" aria-hidden="true">↔</div>
          <div class="arch-subset">
            <div class="arch-subset-grid">
              <figure>
                <img src="images/SimPanel-Station-PFD-SixPack.jpg" alt="Six-pack" loading="lazy">
                <figcaption>Six-pack</figcaption>
              </figure>
              <figure>
                <img src="images/SimPanel-Station-Switches-Panels.jpg" alt="Buttons" loading="lazy">
                <figcaption>Buttons</figcaption>
              </figure>
            </div>
          </div>

          <div class="arch-arrow v arch-v2" aria-hidden="true">↕</div>

          <div class="arch-card arch-studio">
            <h4>SimPanel Studio</h4>
            <img src="images/SimPanel-Studio-Design-Canvas.jpg" alt="SimPanel Studio" loading="lazy">
          </div>
          <div class="arch-arrow side arch-h2" aria-hidden="true">↔</div>
          <div class="arch-card arch-central">
            <h4>SimPanel Central</h4>
            <img src="images/SimPanel-Central.jpg" alt="SimPanel Central console" loading="lazy">
          </div>
          <div class="arch-arrow side arch-h3" aria-hidden="true">↔</div>
          <div class="arch-card arch-stations">
            <h4>SimPanel Stations</h4>
            <div class="arch-tablets">
              <figure class="arch-tablet">
                <img src="images/SimPanel-EFD-PFD.png" alt="PFD on tablet" loading="lazy">
                <figcaption>Tablet / iPad · PFD</figcaption>
              </figure>
              <figure class="arch-tablet">
                <img src="images/SimPanel-Station-FCU.jpg" alt="FCU on tablet" loading="lazy">
                <figcaption>Tablet / iPad · FCU</figcaption>
              </figure>
            </div>
          </div>
        </div>

        <p class="arch-caption">
          Simulator ↔ Unified Bridge ↔ Central. Central ↔ Studio and Central ↔ Stations.
          Six-pack and buttons are a Bridge subset. Studio, Central, and Stations are web apps on your LAN.
        </p>
      </div>
"""


def main() -> None:
    text = INDEX.read_text(encoding="utf-8")

    css_start = text.find("    /* Architecture schematic")
    css_end = text.find("  </style>", css_start)
    if css_start < 0 or css_end < 0:
        raise SystemExit("architecture CSS block not found")
    text = text[:css_start] + NEW_CSS + text[css_end:]

    html_start = text.find('      <div class="arch-wrap">')
    html_end = text.find('      <div class="card-grid-3"', html_start)
    if html_start < 0 or html_end < 0:
        raise SystemExit("architecture HTML block not found")
    text = text[:html_start] + NEW_HTML + "\n\n" + text[html_end:]

    INDEX.write_text(text, encoding="utf-8", newline="\n")
    print("architecture locked to exact approved schematic")


if __name__ == "__main__":
    main()
