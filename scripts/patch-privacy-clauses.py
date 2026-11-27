#!/usr/bin/env python3
"""Align per-app Privacy & Safety pages with the shared 7-section template.

AdMob advertising section only for: notes, text-editor, visitune.
Contact stays morelogix1@gmail.com / morelogix.github.io (real publisher contacts).
Children's age aligned to 16.
"""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]

CONTACT_EMAIL = "morelogix1@gmail.com"
SITE = "https://morelogix.github.io"

AD_OPT_OUT = """\
<ul>
  <li>You can opt out of personalized advertising by visiting <a href="https://adssettings.google.com/" target="_blank" rel="noopener">Google Ads Settings</a>.</li>
  <li>To learn more about how Google uses data from sites or apps that use its services, visit <a href="https://policies.google.com/technologies/partner-sites" target="_blank" rel="noopener">Google’s Privacy &amp; Terms for Partner Sites</a> and the <a href="https://policies.google.com/privacy" target="_blank" rel="noopener">Google Privacy Policy</a>.</li>
  <li>Where required by law (such as in the EEA, UK, or Switzerland), you will be shown a consent choice allowing you to manage or reject non-essential advertising before personalized ads load.</li>
  <li>On Android you can also reset or delete your Advertising ID, or turn off personalized ads, in device settings (<em>Settings → Google → Ads</em> or <em>Settings → Privacy → Ads</em>).</li>
</ul>"""

NO_ADS = """\
<h2 id="advertising-google-services">3. Advertising &amp; Google Services</h2>
<p><strong>No advertising SDK.</strong> This product does not include Google AdMob or other ad networks for monetization, and MoreLogix does not sell personal data for advertising.</p>"""

RIGHTS_CONTACT = f"""\
<h2>7. Your Privacy Rights &amp; Contact</h2>
<p>Depending on your location (including under GDPR, CCPA, or Israeli Privacy Protection Law), you may have the right to request access to, correction of, or deletion of personal data we hold about you, or to withdraw cookie/ad consent at any time.</p>
<p>To ask privacy questions or submit a data request, contact MoreLogix at:<br>
Email: <a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a><br>
Website: <a href="{SITE}">{SITE}</a></p>
<p><strong>Safety:</strong> Product safety limits and the mandatory Disclaimer are in the <a href="terms.html#disclaimer">Terms of Service</a>.</p>"""


def replace_article(path: Path, new_inner: str) -> None:
    text = path.read_text(encoding="utf-8")
    # Replace everything inside the first <article ...> ... </article>
    pattern = re.compile(r"(<article\b[^>]*>)(.*?)(</article>)", re.DOTALL | re.IGNORECASE)
    m = pattern.search(text)
    if not m:
        raise SystemExit(f"No <article> in {path}")
    updated = text[: m.start()] + m.group(1) + "\n" + new_inner.strip() + "\n    " + m.group(3) + text[m.end() :]
    path.write_text(updated, encoding="utf-8")
    print(f"OK {path.relative_to(ROOT)}")


def timeliner() -> None:
    # Web app, NO AdMob — keep truthful no-ads section despite Timeliner-named template sample
    inner = f"""
<h1>Logix Timeliner — Privacy &amp; Safety Policy</h1>
<p><strong>Publisher:</strong> MoreLogix &nbsp;·&nbsp; <strong>Platform:</strong> Browser Web Application &nbsp;·&nbsp; <strong>Effective:</strong> 28 November 2026</p>
<p>MoreLogix respects your privacy. This Privacy &amp; Safety Policy explains how Logix Timeliner handles your project files, what technical data may be collected when you load the app in your browser, and that Timeliner does <strong>not</strong> use third-party advertising SDKs.</p>

<h2>1. Your Project Files &amp; Local Storage</h2>
<ul>
  <li><strong>Client-Side Processing:</strong> Logix Timeliner runs directly in your web browser. Your project schedules, JSON capsules, spreadsheets, and snapshots are processed and stored locally on your device (such as via browser local storage or your own downloaded files) unless you explicitly use an external sharing or export feature.</li>
  <li><strong>No Server Access to Your Schedules:</strong> MoreLogix does not claim ownership of your project files and does not routinely upload or read your private timeline data on our servers. Because files live locally in your browser, clearing your browser cache or storage may delete unsaved work—always export backups of important projects.</li>
</ul>

<h2>2. Technical &amp; Usage Data We Collect</h2>
<p>When you access Logix Timeliner in your browser, standard web server and diagnostic logs (for example from GitHub Pages hosting) may automatically collect limited technical information, including:</p>
<ul>
  <li>IP address, browser type, operating system, and device screen size.</li>
  <li>Referring pages, timestamps, and basic crash/performance diagnostics used to keep the software running reliably.</li>
</ul>
<p>The fast-load web application may also load standard client-side JavaScript/CSS libraries from public CDNs to render charts and export spreadsheets. Those CDN requests are governed by the respective CDN providers’ network logging policies and do not receive your project contents.</p>

{NO_ADS}

<h2>4. Cookies &amp; Browser Storage</h2>
<p>Logix Timeliner uses:</p>
<ul>
  <li><strong>Essential Browser Storage:</strong> Required to save your workspace preferences and local project state.</li>
  <li><strong>No advertising cookies:</strong> Timeliner does not place Google AdMob/AdSense advertising cookies. You can still clear cookies and site data anytime through your browser settings; doing so may reset workspace preferences or local project state.</li>
</ul>

<h2>5. Data Security &amp; Operational Safety</h2>
<ul>
  <li><strong>Data Security:</strong> We use standard HTTPS encryption to protect communications between your browser and our web servers. However, no internet transmission or browser storage is 100% immune to security risks.</li>
  <li><strong>Operational Safety Notice:</strong> Logix Timeliner is a visual planning and productivity aid only. It is not certified for safety-critical, medical, aviation, or life-safety operations. Never rely solely on unverified timelines or exports where errors could result in physical harm, legal liability, or financial loss.</li>
</ul>

<h2>6. Children’s Privacy</h2>
<p>Logix Timeliner is not directed to children under the age of 16. MoreLogix does not knowingly collect personal information from children. If you believe a child has provided personal data through our service, contact us so we can remove it.</p>

{RIGHTS_CONTACT}
"""
    replace_article(ROOT / "timeliner" / "privacy.html", inner)


def notes() -> None:
    inner = f"""
<h1>Logix Notes — Privacy &amp; Safety Policy</h1>
<p><strong>Publisher:</strong> MoreLogix &nbsp;·&nbsp; <strong>Version:</strong> 2.1 &nbsp;·&nbsp; <strong>Effective:</strong> 28 November 2026</p>
<p>MoreLogix respects your privacy. This Privacy &amp; Safety Policy explains how Logix Notes handles your notes on your device, what technical data may be involved, and how third-party advertising services (Google AdMob) operate in the free app.</p>

<h2>1. Your Notes &amp; Local Storage</h2>
<ul>
  <li><strong>On-Device Processing:</strong> Logix Notes is local-first. Note titles, body content, categories, colors, priority flags, extracted dates/times, timestamps, desk coordinates, and preferences are stored locally using standard Android storage (<code>SQLite</code> and <code>SharedPreferences</code>).</li>
  <li><strong>No Account / No Server Access to Your Notes:</strong> MoreLogix does not require registration and does not ask for your name, email, phone number, or location. We do not claim ownership of your notes and do not routinely upload or read your private note content on our servers. Clearing App Data or uninstalling may delete unsaved work—export backups of important notes.</li>
</ul>

<h2>2. Technical &amp; Usage Data / Permissions</h2>
<ul>
  <li><strong>Microphone (<code>RECORD_AUDIO</code>):</strong> Requested just-in-time only when you tap Record / Mic or enable Auto Note Enter. Audio is passed to the native Android Speech Recognition service for transcription. Logix Notes does not record, store, or upload raw audio files.</li>
  <li><strong>Internet &amp; Network State:</strong> Used to display Google AdMob banner ads (where enabled) and optional user-configured local/self-hosted backend sync.</li>
  <li><strong>Alarm / Calendar / Share Intents:</strong> Triggered only when you explicitly choose Set Alarm, Send to Calendar, Email, WhatsApp, or Share. The App does not request GPS location, contacts, camera, or call logs.</li>
  <li>MoreLogix does not operate developer-controlled analytics or note-storage servers. Limited technical information may be processed by Google when ads load (see section 3).</li>
</ul>

<h2 id="advertising-google-services">3. Advertising &amp; Data Collection by Google</h2>
<p>To keep Logix Notes free to use, we may display advertisements served by Google (Google AdMob).</p>
<ul>
  <li><strong>How Google Collects Data:</strong> Google and its partners may use device identifiers and related signals to serve, personalize, and measure ads.</li>
  <li><strong>Information Shared with Google:</strong> Google may automatically collect your IP address, browser/device identifiers (including Advertising ID), approximate location derived from IP, and ad interaction data (such as views and clicks).</li>
  <li><strong>MoreLogix never sends your notes, titles, categories, or settings to Google AdMob.</strong></li>
</ul>
<p><strong>Your Ad Choices &amp; Opt-Out:</strong></p>
{AD_OPT_OUT}

<h2>4. Cookies &amp; Device Storage</h2>
<ul>
  <li><strong>Essential Local Storage:</strong> Required to save your notes and preferences on device.</li>
  <li><strong>Advertising identifiers:</strong> Used by Google AdMob as described above. You can reset your Advertising ID or opt out of personalized ads in Android settings.</li>
  <li><strong>Unencrypted exports:</strong> Saved backups (<code>.lnt</code> / JSON) are plain text without password protection. Securing exported files is your responsibility.</li>
</ul>

<h2>5. Data Security &amp; Operational Safety</h2>
<ul>
  <li><strong>Data Security:</strong> Data on your device is protected by Android’s app sandbox and your device security. No method of storage or transmission is 100% immune to security risks.</li>
  <li><strong>Operational Safety Notice:</strong> Logix Notes is a personal productivity aid only. Voice transcription and parsing may misinterpret speech. It is not certified for medical, emergency, or life-safety use. See the <a href="terms.html#disclaimer">Terms Disclaimer</a>.</li>
</ul>

<h2>6. Children’s Privacy</h2>
<p>Logix Notes is not directed to children under the age of 16. MoreLogix does not knowingly collect personal information from children. If you believe a child has provided personal data through our service, contact us so we can remove it.</p>

{RIGHTS_CONTACT}
"""
    replace_article(ROOT / "notes" / "privacy.html", inner)


def editor() -> None:
    inner = f"""
<h1>Logix Editor — Privacy &amp; Safety Policy</h1>
<p><strong>Publisher:</strong> MoreLogix &nbsp;·&nbsp; <strong>Effective:</strong> 28 November 2026</p>
<p>MoreLogix respects your privacy. This Privacy &amp; Safety Policy explains how Logix Editor handles your files on your device, what technical data may be involved, and how third-party advertising services (such as Google AdMob) operate in the free edition.</p>

<h2>1. Your Files &amp; Local Storage</h2>
<ul>
  <li><strong>On-Device Processing:</strong> Logix Editor works on your device. Files are read from and written to the locations you choose through the Android file picker. Settings, recent-files, auto-save snapshots, and optional backup copies stay in the app’s private storage.</li>
  <li><strong>No Server Access to Your Files:</strong> MoreLogix does not access, copy, transmit, store, or analyze the content of your files, and does not require a MoreLogix account. Clearing app data or uninstalling permanently deletes local app storage—keep independent backups of important files.</li>
</ul>

<h2>2. Technical &amp; Usage Data / Permissions</h2>
<ul>
  <li><strong>Internet and network state:</strong> used so ad SDKs can load ads, and so links you choose to open (for example, the user guide) can load.</li>
  <li><strong>File access:</strong> granted per file through the Android file picker; you can revoke it in Android settings. The app does not request broad storage permission.</li>
  <li>The app contains no MoreLogix analytics, telemetry, or crash-reporting service. Limited technical information may be processed by ad providers when ads load (see section 3).</li>
</ul>

<h2 id="advertising-google-services">3. Advertising &amp; Data Collection by Google</h2>
<p>To keep the free (Basic) edition free to use, we display advertisements served by Google (Google AdMob) and, through Google’s mediation, by its ad-network partners Meta Audience Network, AppLovin, and Unity Ads.</p>
<ul>
  <li><strong>How Google / partners collect data:</strong> They may use device identifiers and related signals to serve, personalize, and measure ads and to limit fraud.</li>
  <li><strong>Information that may be collected:</strong> advertising ID, IP address, approximate location derived from IP, device and app details, and ad interaction data (views and clicks). They do not receive the content of your files.</li>
</ul>
<p><strong>Your Ad Choices &amp; Opt-Out:</strong></p>
{AD_OPT_OUT}
<p>Each mediation partner also handles information under its own privacy policy. Ad-free use is available as described in the app (Pro).</p>

<h2>4. Cookies &amp; Device Storage</h2>
<ul>
  <li><strong>Essential Local Storage:</strong> settings, preferences, Pro key status, recent files, and optional auto-save / backup copies.</li>
  <li><strong>Advertising identifiers:</strong> used by Google AdMob and mediation partners as described above.</li>
</ul>

<h2>5. Data Security &amp; Operational Safety</h2>
<ul>
  <li><strong>Data Security:</strong> Because MoreLogix does not collect or hold your file contents, there is nothing on our side to retain or lose in a breach. On-device data is protected by Android’s sandbox and your device security. Ad-provider data is retained under their policies.</li>
  <li><strong>Operational Safety Notice:</strong> Logix Editor is a productivity tool. You are solely responsible for backups and for verifying saves. See the <a href="terms.html#disclaimer">Terms Disclaimer</a>.</li>
</ul>
<p>Any purchase through Google Play is processed by Google under the Google Payments Privacy Notice. MoreLogix does not receive your card or bank details.</p>

<h2>6. Children’s Privacy</h2>
<p>Logix Editor is not directed to children under the age of 16. MoreLogix does not knowingly collect personal information from children. If you believe a child has provided personal data through our service, contact us so we can remove it.</p>

{RIGHTS_CONTACT}
"""
    replace_article(ROOT / "text-editor" / "privacy.html", inner)


def visitune() -> None:
    inner = f"""
<h1>visiTune — Privacy &amp; Safety Policy</h1>
<p><strong>Version:</strong> 2.1 &nbsp;·&nbsp; <strong>Effective:</strong> 28 November 2026<br>
Publisher: MoreLogix · Contact: <a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a></p>
<p>MoreLogix respects your privacy. This Privacy &amp; Safety Policy explains how visiTune handles data on your device, what technical information may be involved when you stream radio or load ads, and how third-party advertising services (Google AdMob) operate. It applies on phones, in Car mode, on Android Auto, and on Google Cast devices.</p>

<h2>1. Your Preferences &amp; Local Storage</h2>
<ul>
  <li><strong>On-Device Processing:</strong> Favorites, recently played stations, settings, plan status, cached station lists/logos, and optional diagnostic logs are stored locally using standard Android storage.</li>
  <li><strong>No Account / No Server Collection of Favorites:</strong> visiTune does not require an account and does not ask for your name, email, phone number, or location. We do not run servers that collect your favorites or listening preferences. Clearing App Data or uninstalling deletes local data.</li>
</ul>

<h2>2. Technical &amp; Usage Data / Permissions</h2>
<ul>
  <li><strong>Internet and network state</strong> — to play streams, load logos and ads, and detect connection changes.</li>
  <li><strong>Foreground service, wake lock, notifications</strong> — to keep playing with screen off and show playback controls.</li>
  <li><strong>Phone state</strong> — only to pause/resume on calls; no phone numbers or call history are read or sent.</li>
  <li><strong>Microphone</strong> — optional, only for the audio visualizer analysing playback audio; not for recording your voice.</li>
  <li><strong>Display over other apps / Storage / Bluetooth</strong> — optional features as described in the App permissions prompts.</li>
  <li><strong>Radio stations:</strong> when you play a station, that station’s server may see your IP address and similar connection metadata under the station’s own privacy policy. We do not receive that traffic.</li>
  <li><strong>Android Auto / Google Cast:</strong> station metadata needed for display/playback is handled under the <a href="https://policies.google.com/privacy">Google Privacy Policy</a>.</li>
</ul>

<h2 id="advertising-google-services">3. Advertising &amp; Data Collection by Google</h2>
<p>To keep visiTune free to use, we display advertisements served by Google (Google AdMob) on the phone UI. Ads are not shown on Android Auto.</p>
<ul>
  <li><strong>How Google Collects Data:</strong> Google and its partners may use device identifiers to serve, personalize, and measure ads and to prevent fraud.</li>
  <li><strong>Information Shared with Google:</strong> advertising ID, IP address (which may indicate approximate location), device and app information, and ad interaction data (views and clicks).</li>
  <li>We do not send Google your favorites, listening history, or settings. Users with an ad-free registration code do not see ads.</li>
</ul>
<p><strong>Your Ad Choices &amp; Opt-Out:</strong></p>
{AD_OPT_OUT}

<h2>4. Cookies &amp; Device Storage</h2>
<ul>
  <li><strong>Essential Local Storage:</strong> favorites, settings, cached station data, and optional diagnostic logs.</li>
  <li><strong>Advertising identifiers:</strong> used by Google AdMob as described above.</li>
</ul>

<h2>5. Data Security &amp; Operational Safety</h2>
<ul>
  <li><strong>Data Security:</strong> App data is kept in Android app storage protected by your device security. Some stations stream over unencrypted HTTP, which may expose stream metadata to your network operator. No method of storage or transmission is 100% secure.</li>
  <li><strong>Operational Safety Notice:</strong> Car mode and Android Auto reduce distraction, but your attention must stay on the road. Set up stations while parked and obey traffic laws. See the <a href="terms.html#disclaimer">Terms Disclaimer</a>.</li>
</ul>
<p>If you email support or share diagnostic logs, we use what you send only to answer you and fix problems, and delete it when no longer needed.</p>

<h2>6. Children’s Privacy</h2>
<p>visiTune is not directed to children under the age of 16. MoreLogix does not knowingly collect personal information from children. If you believe a child has provided personal data through our service, contact us so we can remove it.</p>

{RIGHTS_CONTACT}
"""
    replace_article(ROOT / "visitune" / "privacy.html", inner)


def simpanel() -> None:
    inner = f"""
<h1>Logix SimPanel — Privacy &amp; Safety Policy</h1>
<p><strong>Publisher:</strong> MoreLogix &nbsp;·&nbsp; <strong>Effective:</strong> 28 November 2026</p>
<p>MoreLogix respects your privacy. This Privacy &amp; Safety Policy explains how Logix SimPanel (Studio, Station, Central, Bridges, and EFD) handles cockpit files on hardware you control, what technical data may appear on your LAN, and that SimPanel does not use advertising SDKs.</p>

<h2>1. Your Cockpit Files &amp; Local Storage</h2>
<ul>
  <li><strong>Local / Offline-First Processing:</strong> Browser localStorage holds workspace cockpits and UI preferences. When Central is running, SAVE COCKPIT can write JSON library files to this PC’s disk. Export/import (<code>.json</code> / <code>.simpanel</code>) is under your control.</li>
  <li><strong>No Cloud Account Today:</strong> MoreLogix does not claim ownership of your cockpit layouts and does not receive them as a hosted service unless you later opt into a separate online offering (if launched). Clearing browser storage or deleting local library files may remove unsaved work—export backups of important decks.</li>
</ul>

<h2>2. Technical &amp; Usage Data We Collect</h2>
<ul>
  <li>The current local product has no MoreLogix cloud login and no product analytics pipeline. We do not monetize or profile behavior inside the local apps.</li>
  <li>LAN heartbeats between Studio/Station tabs and Central (cockpit name, screen preset, instance id) stay on your local network.</li>
  <li>If you bind an HTTP webhook or open a third-party site (for example GeoFS), that endpoint/site receives only what that connection reveals under its own policy.</li>
  <li>When browsing product pages on {SITE}, standard web host logs may record IP address, browser type, timestamps, and referring pages.</li>
</ul>

{NO_ADS}

<h2>4. Cookies &amp; Browser Storage</h2>
<ul>
  <li><strong>Essential Local Storage:</strong> workspace cockpits, Studio UI preferences, and simulator protocol maps.</li>
  <li><strong>No advertising cookies</strong> in the local product. Clearing site data may reset preferences or local workspace state.</li>
</ul>

<h2>5. Data Security &amp; Operational Safety</h2>
<ul>
  <li><strong>Data Security:</strong> Keep Central/Studio/Station on networks you trust. HTTPS is used for the published website; local LAN traffic depends on your setup. No transmission or local storage is 100% immune to risk.</li>
  <li><strong>Operational Safety Notice:</strong> Logix SimPanel is for entertainment / flight-simulation use only. It is not certified for real-world aircraft operation, navigation, ATC, aviation studies, flight training, or pilot guidance. See the <a href="terms.html#disclaimer">Terms Disclaimer</a>.</li>
</ul>
<p>A possible future online SimPanel service (accounts, cloud sync, sharing) is not available today; if launched, updated privacy terms will be published first.</p>

<h2>6. Children’s Privacy</h2>
<p>Logix SimPanel is not directed to children under the age of 16. MoreLogix does not knowingly collect personal information from children. If you believe a child has provided personal data through our service, contact us so we can remove it.</p>

{RIGHTS_CONTACT}
<p>GitHub issues: <a href="https://github.com/MoreLogix/Logix-Simpanel/issues" target="_blank" rel="noopener">Logix-Simpanel issues</a>.</p>
"""
    replace_article(ROOT / "simpanel" / "privacy.html", inner)


def visidrive() -> None:
    inner = f"""
<h1>Logix visiDrive — Privacy &amp; Safety Policy</h1>
<p><strong>Publisher:</strong> MoreLogix &nbsp;·&nbsp; <strong>Platform:</strong> Windows Desktop &nbsp;·&nbsp; <strong>Effective:</strong> 28 November 2026</p>
<p>MoreLogix respects your privacy. This Privacy &amp; Safety Policy explains how Logix visiDrive handles filesystem scans on your PC, what data stays local, and that visiDrive does not use third-party advertising SDKs.</p>

<h2>1. Your Drive Data &amp; Local Storage</h2>
<ul>
  <li><strong>Local Processing:</strong> Logix visiDrive scans drives, folders, and files strictly on your Windows PC. Directory listings and file names are processed locally for visualization.</li>
  <li><strong>No Server Access:</strong> MoreLogix does not require an account and does not upload directory listings or file names to remote servers. Settings or saved scan snapshots remain on your computer (or next to <code>visiDrive.exe</code> in portable mode). Deleting the application or its local configuration removes stored preferences.</li>
</ul>

<h2>2. Technical &amp; Usage Data We Collect</h2>
<p>visiDrive does not run background telemetry or analytics to MoreLogix. If you browse related pages on {SITE}, standard web host logs may automatically collect limited technical information such as IP address, browser type, operating system, referring pages, and timestamps.</p>

{NO_ADS}

<h2>4. Cookies &amp; Local Storage</h2>
<ul>
  <li><strong>Essential Local Storage:</strong> optional settings or scan snapshots on your PC only.</li>
  <li><strong>No advertising cookies</strong> in the desktop application.</li>
</ul>

<h2>5. Data Security &amp; Operational Safety</h2>
<ul>
  <li><strong>Data Security:</strong> Scans never leave your machine through visiDrive. No local storage is 100% immune to security risks on a compromised PC.</li>
  <li><strong>Operational Safety Notice:</strong> Whenever you delete, move, or modify files (from visiDrive or elsewhere), you are solely responsible for verifying targets and keeping backups. See the <a href="terms.html#disclaimer">Terms Disclaimer</a>.</li>
</ul>

<h2>6. Children’s Privacy</h2>
<p>Logix visiDrive is not directed to children under the age of 16. MoreLogix does not knowingly collect personal information from children. If you believe a child has provided personal data through our service, contact us so we can remove it.</p>

{RIGHTS_CONTACT}
"""
    replace_article(ROOT / "visidrive" / "privacy.html", inner)


def general() -> None:
    path = ROOT / "privacy.html"
    text = path.read_text(encoding="utf-8")
    text = text.replace(
        "<p><strong>Last Updated:</strong> April 4, 2026 &nbsp;·&nbsp; <strong>Publisher:</strong> MoreLogix</p>",
        "<p><strong>Last Updated:</strong> 28 November 2026 &nbsp;·&nbsp; <strong>Publisher:</strong> MoreLogix</p>",
    )
    text = text.replace(
        "<p>Our general services are not intended for children under the age of 13. We do not knowingly collect personal information from children.</p>",
        "<p>Our general services are not directed to children under the age of 16. MoreLogix does not knowingly collect personal information from children. If you believe a child has provided personal data through our website, contact us so we can remove it.</p>",
    )
    old_rights = """      <h2>7. Your Rights</h2>
      <p>Depending on your location, you may have the right to access, correct, or delete your personal data if any were collected. You can contact us at any time to exercise these rights.</p>

      <h2>8. Changes to This Policy</h2>
      <p>We may update our Privacy Policy from time to time. Any changes will be posted on this page with an updated "Last Updated" date.</p>

      <h2>9. Contact Us</h2>
      <p>If you have any questions about this Privacy Policy, please contact us at: <a href="mailto:morelogix1@gmail.com">morelogix1@gmail.com</a></p>"""
    new_rights = f"""      <h2>7. Your Privacy Rights &amp; Contact</h2>
      <p>Depending on your location (including under GDPR, CCPA, or Israeli Privacy Protection Law), you may have the right to request access to, correction of, or deletion of personal data we hold about you.</p>
      <p>To ask privacy questions or submit a data request, contact MoreLogix at:<br>
      Email: <a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a><br>
      Website: <a href="{SITE}">{SITE}</a></p>
      <p>Per-app policies (including AdMob details for Logix Notes, Logix Editor, and visiTune) are listed on <a href="legal-links.html">Per-Application Legal Links</a>.</p>

      <h2>8. Changes to This Policy</h2>
      <p>We may update our Privacy Policy from time to time. Any changes will be posted on this page with an updated "Last Updated" date. Continued use after an update constitutes acceptance of the revised policy.</p>"""
    if old_rights not in text:
        raise SystemExit("general privacy: rights block not found")
    path.write_text(text.replace(old_rights, new_rights), encoding="utf-8")
    print("OK privacy.html")


def main() -> None:
    timeliner()
    notes()
    editor()
    visitune()
    simpanel()
    visidrive()
    general()
    print("All privacy pages patched.")


if __name__ == "__main__":
    main()
