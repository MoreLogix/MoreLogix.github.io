"""Update embedded index.html: software track instead of hardware."""
import re
from pathlib import Path

root = Path(__file__).resolve().parents[1]
html_path = root / "index.html"
html = html_path.read_text(encoding="utf-8")

planning_img = re.search(
    r'id="tab-planning"[\s\S]*?<img src="(data:image/jpeg;base64,[^"]+)"',
    html,
)
if not planning_img:
    raise SystemExit("Could not find planning image base64")
planning_src = planning_img.group(1)

html = html.replace('data-tab="systems"', 'data-tab="software"')
html = html.replace('id="tab-systems"', 'id="tab-software"')
html = html.replace(
    '<button type="button" class="snapshot-tab-btn active" data-tab="software">Hardware</button>',
    '<button type="button" class="snapshot-tab-btn active" data-tab="software">Software</button>',
)

html = re.sub(
    r'(<div id="tab-software" class="snapshot-display-card active">[\s\S]*?<img src=")data:image/jpeg;base64,[^"]+(" alt=")[^"]*(")',
    rf'\1{planning_src}\2A monitor showing project-planning software\3',
    html,
    count=1,
)

replacements = [
    (
        'content="MoreLogix brings hardware, software, and systems management together. Project planning, desktop and industrial software, and Android development."',
        'content="MoreLogix builds software for simulation, planning, mail, mobile editing, and audio—practical tools across several fields."',
    ),
    ("<span>Hardware, software, and systems</span>", "<span>Software across many fields</span>"),
    (
        "Engineering the synergy between hardware, software, and systems management to bring more logic to your projects.",
        "Engineering the synergy between planning, desktop, browser, mobile, and in-account tools to bring more logic to your projects.",
    ),
    ("<div class=\"badge-chip\">Hardware integration</div>", "<div class=\"badge-chip\">In-account Gmail tools</div>"),
    (
        "ranging from strategic project planning and management to advanced software and hardware engineering.",
        "ranging from strategic project planning and management to advanced software for desktop, browser, and mobile.",
    ),
    (
        "whether it involves hardware architecture, server-side efficiency, or user interface requirements",
        "whether it involves system design, server-side efficiency, or user interface requirements",
    ),
    (
        "<p class=\"section-desc\">From the plan, to the software, to the device in someone’s hand.</p>",
        "<p class=\"section-desc\">From a cockpit deck on the LAN to a plan in the browser, mail in Gmail, and editors on the phone.</p>",
    ),
    (
        """        <div class="card">
          <div class="card-icon">◈</div>
          <h3>Project management and systems</h3>
          <p>We guide projects from the conceptual stage to a finished product, so every component aligns with the broader business and technical goals.</p>
          <ul>
            <li>Milestones, timelines, and resource allocation</li>
            <li>Structural design for industrial and commercial systems</li>
            <li>Circuits, electronic hardware, and troubleshooting</li>
            <li>Hardware that talks cleanly to its software</li>
          </ul>
        </div>
        <div class="card">
          <div class="card-icon">{ }</div>
          <h3>Desktop and industrial software</h3>
          <p>Robust software for professional, industrial, and specialized environments, built for stability and speed.</p>
          <ul>
            <li>Custom desktop applications</li>
            <li>Tools that cut manual work out of a workflow</li>
            <li>Interfaces that make complex data usable</li>
          </ul>
        </div>
        <div class="card">
          <div class="card-icon">▣</div>
          <h3>Android development</h3>
          <p>Mobile apps with a focus on hardware interaction and performance, laid out for a modern professional user.</p>
          <ul>
            <li>Native Android applications</li>
            <li>Bluetooth, USB, and Wi-Fi device links</li>
            <li>Responsive layouts for phones and tablets</li>
          </ul>
        </div>""",
        """        <div class="card">
          <div class="card-icon">✈</div>
          <h3>Simulation and desktop</h3>
          <p>Tools that run on your PC or LAN, without turning the work into another hosted account.</p>
          <ul>
            <li><strong>Logix SimPanel</strong> — cockpit decks for simulators (Studio, Station, Central)</li>
            <li>Offline-first layouts bound to live sim traffic</li>
            <li>Custom desktop and automation software</li>
          </ul>
        </div>
        <div class="card">
          <div class="card-icon">{ }</div>
          <h3>Planning and productivity</h3>
          <p>Software for schedules, tasks, and the structure behind a delivery plan.</p>
          <ul>
            <li><strong>Logix Timeliner</strong> — task grid, Gantt, and PERT in the browser</li>
            <li>JSON, CSV, and XLSX import and export</li>
            <li>Project planning and systems engineering support</li>
          </ul>
        </div>
        <div class="card">
          <div class="card-icon">▣</div>
          <h3>Mobile and audio</h3>
          <p>Apps built for Android and listening on the go.</p>
          <ul>
            <li><strong>Logix Editor</strong> — code and text on Android</li>
            <li><strong>visiTune</strong> — radio and station listening experiences</li>
          </ul>
        </div>""",
    ),
    (
        "<p class=\"section-desc\">Hardware beside the software, a plan you can see, and an app on a phone. Select a picture. Tap it to enlarge.</p>",
        "<p class=\"section-desc\">Software on the desk, a plan on screen, and apps on the phone. Select a picture. Tap it to enlarge.</p>",
    ),
    (
        'data-title="Hardware and software together" data-desc="The board and the program are one job: design the circuit, then the software that drives it."',
        'data-title="Software across fields" data-desc="Logix SimPanel, Logix Timeliner, Logix Editor, and visiTune—each aimed at one practical job."',
    ),
    ('<span class="snapshot-badge badge-phone">Hardware</span>', '<span class="snapshot-badge badge-phone">Software</span>'),
    ("<h3>The board and the program</h3>", "<h3>Applications for different jobs</h3>"),
    (
        "<p>Physical components and the software that controls them, designed so they communicate without a gap in the middle.</p>",
        "<p>The Logix line spans simulation, planning, mail, mobile editing, and audio. Each product does one job well.</p>",
    ),
    (
        """            <ul class="snapshot-specs">
              <li><strong>Electronics:</strong> Circuits and hardware you can build and troubleshoot.</li>
              <li><strong>Software:</strong> The controller that sits on the other side of the connector.</li>
              <li><strong>Together:</strong> One system, not two vendors guessing at each other.</li>
            </ul>""",
        """            <ul class="snapshot-specs">
              <li><strong>Simulation:</strong> Logix SimPanel — cockpit decks on your LAN.</li>
              <li><strong>Planning:</strong> Logix Timeliner — Gantt and PERT in the browser.</li>
              <li><strong>Mobile &amp; audio:</strong> Logix Editor (Android), visiTune (audio).</li>
            </ul>""",
        1,
    ),
    (
        'data-title="From a sketch to a schedule" data-desc="A plan on paper becomes a timeline you can follow from concept to a finished product."',
        'data-title="Logix Timeliner" data-desc="A browser workspace with a task grid, Gantt timeline, and PERT network—projects saved as JSON."',
    ),
    ("<h3>From a sketch to a schedule</h3>", "<h3>Logix Timeliner</h3>"),
    (
        "<p>Projects start as a structure and become milestones, timelines, and a clear path to delivery.</p>",
        "<p>Open the fast-load HTML in Chrome or Edge. Drag tasks on the Gantt, zoom from day to year, and export when you need a report.</p>",
    ),
    (
        """            <ul class="snapshot-specs">
              <li><strong>Structure:</strong> What depends on what, before the dates are filled in.</li>
              <li><strong>Timeline:</strong> Milestones and the work that sits between them.</li>
              <li><strong>Delivery:</strong> The plan stays tied to the technical goal.</li>
            </ul>""",
        """            <ul class="snapshot-specs">
              <li><strong>Grid:</strong> Tasks, dates, duration, progress, and notes.</li>
              <li><strong>Gantt:</strong> Drag, resize, and critical-path analysis.</li>
              <li><strong>Files:</strong> JSON capsule projects plus CSV and XLSX.</li>
            </ul>""",
        1,
    ),
    (
        'data-title="An app that can reach the hardware" data-desc="Native Android apps, including ones that talk to devices over Bluetooth, USB, or Wi-Fi."',
        'data-title="Mobile and in-pocket tools" data-desc="Logix Editor on Android and visiTune for listening—built for a phone screen."',
    ),
    ("<h3>An app close to the hardware</h3>", "<h3>On the phone</h3>"),
    (
        "<p>Native Android work, including apps that reach a device over Bluetooth, USB, or Wi-Fi.</p>",
        "<p><strong>Logix Editor</strong> is a native editor for code and data files. <strong>visiTune</strong> covers radio and station experiences on mobile.</p>",
    ),
    (
        """            <ul class="snapshot-specs">
              <li><strong>Native:</strong> Built for the Android system, not a thin wrapper.</li>
              <li><strong>Devices:</strong> Phones and tablets talking to something beside them.</li>
              <li><strong>Layout:</strong> Clear screens for a professional user.</li>
            </ul>""",
        """            <ul class="snapshot-specs">
              <li><strong>Editor:</strong> Syntax highlighting, search, themes—<code>com.morelogix.logixtexteditor</code>.</li>
              <li><strong>visiTune:</strong> Listening and station-focused mobile experiences.</li>
            </ul>""",
        1,
    ),
    ("<h2 class=\"section-title\">Bits and atoms, in one place</h2>", "<h2 class=\"section-title\">One publisher, many tools</h2>"),
    (
        "<p class=\"section-desc\">A range of work that stays connected, from the plan to the circuit to the application.</p>",
        "<p class=\"section-desc\">A range of software that stays narrow in scope, so each tool stays usable in its field.</p>",
    ),
    ("<h3>The full stack</h3>", "<h3>Focused products</h3>"),
    (
        "<p>We can develop the physical circuit board and the application that controls it.</p>",
        "<p>SimPanel, Timeliner, Logix Editor, and visiTune—each does one job instead of a single bloated suite.</p>",
    ),
    ("<p>Project management, electronics, and high-level software, across more than one field.</p>", "<p>Simulation, planning, mail, mobile editing, and audio—across more than one field.</p>"),
]

for item in replacements:
    if len(item) == 3:
        old, new, count = item
        html = html.replace(old, new, count)
    else:
        old, new = item
        html = html.replace(old, new)

if "Hardware" in html or "tab-systems" in html or "Circuits, electronic" in html:
    raise SystemExit("Patch incomplete: hardware strings remain")

html_path.write_text(html, encoding="utf-8")
print(f"Patched {html_path} ({html_path.stat().st_size} bytes)")
