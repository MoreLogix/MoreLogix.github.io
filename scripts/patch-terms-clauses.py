#!/usr/bin/env python3
"""Add Acceptance (16+), IP, Ads/Links, Liability cap, Changes & Governing Law to all Terms pages."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def acceptance(name: str) -> str:
    return (
        f"<p><strong>Acceptance:</strong> By accessing or using {name}, you agree to be bound by these Terms of Service "
        f'(including the Disclaimer) and our <a href="privacy.html">Privacy &amp; Safety Policy</a>, '
        f"and confirm you are at least <strong>16</strong> years old. "
        f"If you do not agree, do not use {name}.</p>"
    )


def ip_section(name: str, heading: str) -> str:
    return (
        f"<h2>{heading}</h2>\n"
        f"<p>MoreLogix retains all ownership and intellectual property rights in {name}, "
        f"including its source code, design, UI, and branding. "
        f"You may not copy, modify, reverse-engineer, scrape, resell, or redistribute any part of the software, "
        f"except where the law expressly permits it or an open-source licence grants that right for its own component.</p>"
    )


def ads_section(name: str, heading: str, extra: str = "") -> str:
    extra_bit = f" {extra}" if extra else ""
    return (
        f"<h2>{heading}</h2>\n"
        f"<p>{name} may display advertisements served by third parties (including Google AdMob) "
        f"and links to external websites.{extra_bit} "
        f"MoreLogix does not endorse and is not responsible for the content, accuracy, or practices "
        f"of any third-party advertisers, products, or external sites.</p>"
    )


def links_section(name: str, heading: str) -> str:
    return (
        f"<h2>{heading}</h2>\n"
        f"<p>{name} may include links to external websites or rely on third-party services. "
        f"MoreLogix does not endorse and is not responsible for the content, accuracy, or practices "
        f"of any third-party websites or services.</p>"
    )


def liability_section(heading: str) -> str:
    return (
        f"<h2>{heading}</h2>\n"
        f"<p>To the maximum extent permitted by law, MoreLogix shall not be liable for any indirect, "
        f"incidental, consequential, special, or lost-profit damages. "
        f"MoreLogix’s total cumulative liability arising from your use of the software shall not exceed "
        f"the amount you paid MoreLogix in the twelve (12) months preceding the claim "
        f"(or <strong>$0</strong> for free use). "
        f"Nothing in these Terms limits liability that cannot be limited under applicable law.</p>"
    )


def changes_section(heading: str) -> str:
    return (
        f"<h2>{heading}</h2>\n"
        f"<p>MoreLogix may update these Terms from time to time by posting the revised version on this page or in the app. "
        f"Continued use after an update constitutes acceptance of the revised Terms. "
        f"These Terms are governed by the laws of the <strong>State of Israel</strong>, "
        f"without regard to conflict-of-law principles, with exclusive jurisdiction in the competent courts of "
        f"<strong>Tel Aviv-Yafo</strong>, without prejudice to mandatory consumer-protection laws "
        f"in your country of residence.</p>"
    )


def contact_section(heading: str = "Contact") -> str:
    return (
        f"<h2>{heading}</h2>\n"
        f'<p>Questions about these Terms: <a href="mailto:morelogix1@gmail.com">morelogix1@gmail.com</a></p>'
    )


def patch_timeliner() -> None:
    path = ROOT / "timeliner" / "terms.html"
    text = path.read_text(encoding="utf-8")
    old = """      <p><strong>Publisher:</strong> MoreLogix</p>
      <h2>1. Permitted Use</h2>
      <p>MoreLogix grants you permission to use Logix Timeliner in your browser for personal, educational, or business project planning and presentation diagramming.</p>
      <h2>2. Your Data &amp; Backups</h2>
      <p>You retain full ownership of all project schedules, JSON capsules, spreadsheets, and snapshots you create. You are responsible for saving and backing up your project files.</p>
      <h2>3. Safety</h2>
      <p>Timeliner is a planning aid only. It is not a safety-critical system. You must validate schedules and exports before relying on them for operational, contractual, or life-safety decisions. Details are in the <a href="#disclaimer">Disclaimer</a>.</p>
      <h2>4. Disclaimer of Warranties</h2>
      <p>Logix Timeliner is provided <strong>"as is"</strong> and <strong>"as available"</strong>, without warranties of any kind. MoreLogix is not liable for any data loss, scheduling errors, or business damages arising from use of the application. The highlighted Disclaimer above is part of these Terms.</p>
      <h2>5. Contact</h2>
      <p>Questions about these Terms: <a href="mailto:morelogix1@gmail.com">morelogix1@gmail.com</a></p>"""
    name = "Logix Timeliner"
    new = f"""      <p><strong>Publisher:</strong> MoreLogix</p>
      {acceptance(name)}
      <h2>1. Permitted Use</h2>
      <p>MoreLogix grants you permission to use Logix Timeliner in your browser for personal, educational, or business project planning and presentation diagramming.</p>
      <h2>2. Your Data &amp; Backups</h2>
      <p>You retain full ownership of all project schedules, JSON capsules, spreadsheets, and snapshots you create. You are responsible for saving and backing up your project files.</p>
      <h2>3. Safety</h2>
      <p>Timeliner is a planning aid only. It is not a safety-critical system. You must validate schedules and exports before relying on them for operational, contractual, or life-safety decisions. Details are in the <a href="#disclaimer">Disclaimer</a>.</p>
      <h2>4. Disclaimer of Warranties</h2>
      <p>Logix Timeliner is provided <strong>"as is"</strong> and <strong>"as available"</strong>, without warranties of any kind. MoreLogix is not liable for any data loss, scheduling errors, or business damages arising from use of the application. The highlighted Disclaimer above is part of these Terms.</p>
      {ip_section(name, "5. Intellectual Property &amp; Restrictions")}
      {links_section(name, "6. Third-Party Links &amp; Services")}
      {liability_section("7. Limitation of Liability")}
      {changes_section("8. Changes &amp; Governing Law")}
      {contact_section("9. Contact")}"""
    if old not in text:
        raise SystemExit(f"timeliner: block not found")
    path.write_text(text.replace(old, new), encoding="utf-8")
    print("OK timeliner/terms.html")


def patch_visidrive() -> None:
    path = ROOT / "visidrive" / "terms.html"
    text = path.read_text(encoding="utf-8")
    old = """      <p><strong>Publisher:</strong> MoreLogix &nbsp;·&nbsp; <strong>Platform:</strong> Windows Desktop</p>
      <h2>1. License to Use</h2>
      <p>MoreLogix grants you a personal, non-exclusive, revocable license to run Logix visiDrive on Windows computers you own or control for personal or business disk analysis.</p>
      <h2>2. Safety &amp; Data Responsibility</h2>
      <p>Logix visiDrive visualizes drive, folder, and file sizes. Whenever you delete, move, or modify files on your computer (whether from visiDrive or Windows Explorer), <strong>you are solely responsible</strong> for verifying what is being deleted and maintaining backups of important data.</p>
      <h2>3. As-Is Disclaimer &amp; Limitation of Liability</h2>
      <p>The software is provided <strong>"AS IS"</strong> and <strong>"AS AVAILABLE"</strong>, without warranties of any kind, express or implied. MoreLogix is not liable for any data loss, system issues, or damages arising from use of the software. The highlighted Disclaimer above is part of these Terms.</p>
      <h2>4. Contact</h2>
      <p>Questions: <a href="mailto:morelogix1@gmail.com">morelogix1@gmail.com</a></p>"""
    name = "Logix visiDrive"
    new = f"""      <p><strong>Publisher:</strong> MoreLogix &nbsp;·&nbsp; <strong>Platform:</strong> Windows Desktop</p>
      {acceptance(name)}
      <h2>1. License to Use</h2>
      <p>MoreLogix grants you a personal, non-exclusive, revocable license to run Logix visiDrive on Windows computers you own or control for personal or business disk analysis.</p>
      <h2>2. Safety &amp; Data Responsibility</h2>
      <p>Logix visiDrive visualizes drive, folder, and file sizes. Whenever you delete, move, or modify files on your computer (whether from visiDrive or Windows Explorer), <strong>you are solely responsible</strong> for verifying what is being deleted and maintaining backups of important data.</p>
      <h2>3. As-Is Disclaimer</h2>
      <p>The software is provided <strong>"AS IS"</strong> and <strong>"AS AVAILABLE"</strong>, without warranties of any kind, express or implied. The highlighted Disclaimer above is part of these Terms.</p>
      {ip_section(name, "4. Intellectual Property &amp; Restrictions")}
      {links_section(name, "5. Third-Party Links &amp; Services")}
      {liability_section("6. Limitation of Liability")}
      {changes_section("7. Changes &amp; Governing Law")}
      {contact_section("8. Contact")}"""
    if old not in text:
        raise SystemExit("visidrive: block not found")
    path.write_text(text.replace(old, new), encoding="utf-8")
    print("OK visidrive/terms.html")


def patch_simpanel() -> None:
    path = ROOT / "simpanel" / "terms.html"
    text = path.read_text(encoding="utf-8")
    # Strengthen acceptance + age; expand IP; add liability cap + changes/gov; links (no ads)
    old_accept = (
        "<p>By using Logix SimPanel you agree to these Terms of Service, including the Disclaimer below, "
        'and to the <a href="privacy.html">Privacy &amp; Safety Policy</a>.</p>'
    )
    new_accept = acceptance("Logix SimPanel")
    if old_accept not in text:
        raise SystemExit("simpanel: acceptance not found")
    text = text.replace(old_accept, new_accept)

    old_ip = """      <h2>5. Application Rights &amp; Trademarks</h2>
      <p>MoreLogix owns and reserves all rights, title, and interest in the Logix SimPanel application, branding, and design. Names and marks of aircraft, avionics, and simulator publishers (such as Boeing, Airbus, Garmin, Aspen Avionics, Microsoft, Laminar Research, GeoFS, Eagle Dynamics) are used strictly for identification and compatibility in a flight-sim context and remain trademarks of their respective owners. No affiliation, sponsorship, or endorsement is implied.</p>
    </article>"""
    name = "Logix SimPanel"
    new_tail = f"""      <h2>5. Intellectual Property &amp; Restrictions</h2>
      <p>MoreLogix retains all ownership and intellectual property rights in {name}, including its source code, design, UI, and branding. You may not copy, modify, reverse-engineer, scrape, resell, or redistribute any part of the software, except where the law expressly permits it or an open-source licence grants that right for its own component (see the MIT-licensed application source). Names and marks of aircraft, avionics, and simulator publishers (such as Boeing, Airbus, Garmin, Aspen Avionics, Microsoft, Laminar Research, GeoFS, Eagle Dynamics) are used strictly for identification and compatibility in a flight-sim context and remain trademarks of their respective owners. No affiliation, sponsorship, or endorsement is implied.</p>
      {links_section(name, "6. Third-Party Links &amp; Services")}
      {liability_section("7. Limitation of Liability")}
      {changes_section("8. Changes &amp; Governing Law")}
      {contact_section("9. Contact")}
    </article>"""
    if old_ip not in text:
        raise SystemExit("simpanel: IP block not found")
    path.write_text(text.replace(old_ip, new_tail), encoding="utf-8")
    print("OK simpanel/terms.html")


def patch_notes() -> None:
    path = ROOT / "notes" / "terms.html"
    text = path.read_text(encoding="utf-8")
    name = "Logix Notes"

    old_top = """      <p><strong>Publisher:</strong> MoreLogix &nbsp;·&nbsp; <strong>Version:</strong> 1.1 &nbsp;·&nbsp; <strong>Effective:</strong> 23 November 2026</p>
      <p>By installing or using Logix Notes, you agree to these Terms of Service (including the Disclaimer) and to the <a href="privacy.html">Privacy &amp; Safety Policy</a>. If you do not agree, do not use the App.</p>
      <p><strong>Advertising note:</strong> The free version may be ad-supported. MoreLogix does not endorse third-party advertisements.</p>"""
    new_top = f"""      <p><strong>Publisher:</strong> MoreLogix &nbsp;·&nbsp; <strong>Version:</strong> 1.2 &nbsp;·&nbsp; <strong>Effective:</strong> 28 November 2026</p>
      {acceptance(name)}
      <p><strong>Advertising note:</strong> The free version may be ad-supported via Google AdMob. MoreLogix does not endorse third-party advertisements.</p>"""
    if old_top not in text:
        raise SystemExit("notes: top block not found")
    text = text.replace(old_top, new_top)

    old_licence = """      <h2>1. Licence &amp; Acceptable Use</h2>
      <p>You must be at least 13 years old (or the minimum age required in your country) to use the App. MoreLogix grants you a personal, non-exclusive, non-transferable, revocable licence to install and use the App on Android devices you own or control. Open-source components are governed by their own licences (see <a href="licenses.html">Open-Source Licenses</a>).</p>"""
    new_licence = f"""      <h2>1. Licence &amp; Acceptable Use</h2>
      <p>MoreLogix grants you a personal, non-exclusive, non-transferable, revocable licence to install and use the App on Android devices you own or control. Open-source components are governed by their own licences (see <a href="licenses.html">Open-Source Licenses</a>).</p>
      {ip_section(name, "1A. Intellectual Property &amp; Restrictions")}"""
    # Prefer cleaner numbering: replace section 1 and renumber later sections
    new_licence = """      <h2>1. Licence &amp; Intellectual Property</h2>
      <p>MoreLogix grants you a personal, non-exclusive, non-transferable, revocable licence to install and use the App on Android devices you own or control. MoreLogix retains all ownership and intellectual property rights in Logix Notes, including its source code, design, UI, and branding. You may not copy, modify, reverse-engineer, scrape, resell, or redistribute any part of the software, except where the law expressly permits it or an open-source licence grants that right for its own component (see <a href="licenses.html">Open-Source Licenses</a>).</p>"""
    if old_licence not in text:
        raise SystemExit("notes: licence block not found")
    text = text.replace(old_licence, new_licence)

    old_tail = """      <h2>4. Warranties, Liability &amp; Governing Law</h2>
      <ul>
        <li><strong>Provided “AS IS”:</strong> Subject to applicable law and Sections 7 and 8 of the Apache License 2.0, the App is provided “AS IS” and “AS AVAILABLE” without warranties of any kind.</li>
        <li><strong>Limitation of Liability:</strong> To the fullest extent permitted by law, MoreLogix is not liable for indirect, incidental, special, or consequential damages. Because the App is provided free of charge, aggregate liability for all claims is limited to <strong>USD 50</strong> (where permitted by law).</li>
        <li><strong>Governing Law:</strong> These Terms are governed by the laws of the <strong>State of Israel</strong>, with exclusive jurisdiction in the competent courts of <strong>Tel Aviv-Yafo</strong>, without prejudice to mandatory consumer-protection laws in your country of residence.</li>
      </ul>
      <h2>5. Contact</h2>
      <p><a href="mailto:morelogix1@gmail.com">morelogix1@gmail.com</a></p>"""
    new_tail = f"""      {ads_section(name, "4. Third-Party Advertisements &amp; Links")}
      <h2>5. Warranties</h2>
      <p>Subject to applicable law and Sections 7 and 8 of the Apache License 2.0, the App is provided “AS IS” and “AS AVAILABLE” without warranties of any kind. The highlighted Disclaimer above is part of these Terms.</p>
      {liability_section("6. Limitation of Liability")}
      {changes_section("7. Changes &amp; Governing Law")}
      {contact_section("8. Contact")}"""
    if old_tail not in text:
        raise SystemExit("notes: tail block not found")
    path.write_text(text.replace(old_tail, new_tail), encoding="utf-8")
    print("OK notes/terms.html")


def patch_editor() -> None:
    path = ROOT / "text-editor" / "terms.html"
    text = path.read_text(encoding="utf-8")
    name = "Logix Editor"

    old_top = """      <p><strong>Publisher:</strong> MoreLogix</p>
      <p>By installing or using Logix Editor, you agree to these Terms of Service (including the Disclaimer) and to the <a href="privacy.html">Privacy &amp; Safety Policy</a>. If you do not agree, do not use the App.</p>
      <p><strong>Advertising note:</strong> The free (Basic) version is ad-supported. MoreLogix does not endorse third-party advertisements.</p>"""
    new_top = f"""      <p><strong>Publisher:</strong> MoreLogix</p>
      {acceptance(name)}
      <p><strong>Advertising note:</strong> The free (Basic) version is ad-supported via Google AdMob. MoreLogix does not endorse third-party advertisements.</p>"""
    if old_top not in text:
        raise SystemExit("editor: top block not found")
    text = text.replace(old_top, new_top)

    # Expand IP line to include scrape/resell explicitly (already has reverse-engineer)
    old_ip_li = (
        "<li>You may not copy, modify, redistribute, decompile, reverse-engineer, or create derivative works "
        "from the app, except where the law expressly permits it or an open-source license grants that right "
        "for its own component.</li>"
    )
    new_ip_li = (
        "<li>MoreLogix retains all ownership and intellectual property rights in Logix Editor, including its "
        "source code, design, UI, and branding. You may not copy, modify, redistribute, decompile, "
        "reverse-engineer, scrape, resell, or create derivative works from the app, except where the law "
        "expressly permits it or an open-source license grants that right for its own component.</li>"
    )
    if old_ip_li not in text:
        raise SystemExit("editor: IP li not found")
    text = text.replace(old_ip_li, new_ip_li)

    # Replace section 5 liability with user's cap wording if different, strengthen ads in 6, add changes/gov
    old_liability = """      <h2>5. Limitation of liability</h2>
      <p>To the maximum extent permitted by applicable law, in no event will MoreLogix be liable for any indirect, incidental, special, consequential, exemplary, or punitive damages, or for any loss of data, profits, revenue, business, or goodwill, arising from or related to the use of, or inability to use, the app, even if advised of the possibility of such damages. Where liability cannot be excluded, MoreLogix’s total liability is limited to the amount you paid for the app or Pro license in the twelve (12) months before the claim, or, if you paid nothing, to zero.</p>
      <h2>6. Third-party services and your statutory rights</h2>
      <p>Advertising, payments, app distribution, and storage providers are operated by third parties, such as Google, under their own terms and policies. MoreLogix is not responsible for their services, content, or data practices. Nothing in this disclaimer limits any right you have under mandatory consumer-protection law that cannot be waived by contract. In that case, these terms apply to the fullest extent the law allows.</p>
      <h2>7. Contact</h2>
      <p><a href="mailto:morelogix1@gmail.com">morelogix1@gmail.com</a></p>"""
    new_liability = f"""      {liability_section("5. Limitation of Liability")}
      {ads_section(name, "6. Third-Party Advertisements &amp; Links")}
      <h2>7. Third-party services and your statutory rights</h2>
      <p>Advertising, payments, app distribution, and storage providers are operated by third parties, such as Google, under their own terms and policies. MoreLogix is not responsible for their services, content, or data practices. Nothing in these Terms limits any right you have under mandatory consumer-protection law that cannot be waived by contract. In that case, these Terms apply to the fullest extent the law allows.</p>
      {changes_section("8. Changes &amp; Governing Law")}
      {contact_section("9. Contact")}"""
    if old_liability not in text:
        raise SystemExit("editor: liability block not found")
    path.write_text(text.replace(old_liability, new_liability), encoding="utf-8")
    print("OK text-editor/terms.html")


def patch_visitune() -> None:
    path = ROOT / "visitune" / "terms.html"
    text = path.read_text(encoding="utf-8")

    # Age 13 -> 16; acceptance already present — strengthen with Acceptance label + 16
    old_accept = (
        'These Terms of Service (“Terms”) are an agreement between you and MoreLogix (“we”, “us”) about the visiTune app (“the App”). '
        'By installing or using the App you agree to these Terms (including the Disclaimer) and to the <a href="privacy.html">Privacy &amp; Safety Policy</a>. '
        "If you do not agree, do not use the App."
    )
    new_accept = (
        'These Terms of Service (“Terms”) are an agreement between you and MoreLogix (“we”, “us”) about the visiTune app (“the App”). '
        "<strong>Acceptance:</strong> By accessing or using visiTune, you agree to be bound by these Terms (including the Disclaimer) "
        'and our <a href="privacy.html">Privacy &amp; Safety Policy</a>, and confirm you are at least <strong>16</strong> years old. '
        "If you do not agree, do not use the App."
    )
    if old_accept not in text:
        raise SystemExit("visitune: accept not found")
    text = text.replace(old_accept, new_accept)

    old_age = "You must be at least 13 years old (or the minimum age in your country) to use the App. "
    if old_age not in text:
        raise SystemExit("visitune: age sentence not found")
    text = text.replace(old_age, "")

    # Expand restrictions with scrape
    old_re = "<li>copy, modify, reverse engineer, decompile or disassemble the App, except where the law expressly allows it;</li>"
    new_re = (
        "<li>copy, modify, reverse engineer, decompile, disassemble or scrape the App, "
        "except where the law expressly allows it;</li>"
    )
    if old_re not in text:
        raise SystemExit("visitune: reverse engineer li not found")
    text = text.replace(old_re, new_re)

    # Strengthen ads section with full disclaimer wording
    old_ads = (
        "<h3>5. Ads</h3>\n"
        "<p>The App shows ads served by Google AdMob; this is how the free App is funded. "
        "We do not control the content of individual ads; please report inappropriate ads to us. "
        "Ads are not shown on Android Auto.</p>"
    )
    new_ads = (
        "<h3>5. Third-Party Advertisements &amp; Links</h3>\n"
        "<p>visiTune may display advertisements served by third parties (including Google AdMob) and links to external websites. "
        "This is how the free App is funded. MoreLogix does not endorse and is not responsible for the content, accuracy, "
        "or practices of any third-party advertisers, products, or external sites. "
        "We do not control the content of individual ads; please report inappropriate ads to us. "
        "Ads are not shown on Android Auto.</p>"
    )
    if old_ads not in text:
        raise SystemExit("visitune: ads block not found")
    text = text.replace(old_ads, new_ads)

    # Align liability with user's $0 / 12-month wording while keeping existing paid-service nuance
    old_liab = (
        "<h3>10. Limitation of liability</h3>\n"
        "<p>To the extent the law allows, MoreLogix is not liable for indirect, incidental, special or consequential damages, "
        "or for loss of data, profits or opportunity, arising from the App, from radio content, or from third-party services "
        "such as stations, Google or your network operator. Because the App is provided free of charge, our total liability "
        "for all claims relating to the App is limited to USD 50. If you have bought a paid service from us, the limit is "
        "instead the greater of USD 50 or the amount you paid us for that service in the 12 months before the claim. "
        "These limits do not apply to death or personal injury caused by negligence, to fraud, or to any liability that "
        "cannot be limited by law.</p>"
    )
    new_liab = (
        "<h3>10. Limitation of liability</h3>\n"
        "<p>To the maximum extent permitted by law, MoreLogix shall not be liable for any indirect, incidental, "
        "consequential, special, or lost-profit damages arising from the App, from radio content, or from third-party "
        "services such as stations, Google or your network operator. MoreLogix’s total cumulative liability arising from "
        "your use of the software shall not exceed the amount you paid MoreLogix in the twelve (12) months preceding the "
        "claim (or <strong>$0</strong> for free use). These limits do not apply to death or personal injury caused by "
        "negligence, to fraud, or to any liability that cannot be limited by law.</p>"
    )
    if old_liab not in text:
        raise SystemExit("visitune: liability not found")
    text = text.replace(old_liab, new_liab)

    # Strengthen governing law with conflict-of-law language
    old_gov = (
        "<h3>15. Governing law</h3>\n"
        "<p>These Terms are governed by the laws of the State of Israel, and the competent courts in Tel Aviv-Yafo have "
        "exclusive jurisdiction. If you are a consumer living elsewhere, you also keep the protection of the mandatory "
        "laws of your country and may bring a claim in your local courts.</p>"
    )
    new_gov = (
        "<h3>15. Governing law</h3>\n"
        "<p>These Terms are governed by the laws of the <strong>State of Israel</strong>, without regard to "
        "conflict-of-law principles, and the competent courts in <strong>Tel Aviv-Yafo</strong> have exclusive "
        "jurisdiction. If you are a consumer living elsewhere, you also keep the protection of the mandatory laws of "
        "your country of residence and may bring a claim in your local courts.</p>"
    )
    if old_gov not in text:
        raise SystemExit("visitune: gov not found")
    text = text.replace(old_gov, new_gov)

    # Version bump
    text = text.replace(
        "<p><b>Version 1.1 · Effective 3 November 2026</b><br>",
        "<p><b>Version 1.2 · Effective 28 November 2026</b><br>",
    )

    path.write_text(text, encoding="utf-8")
    print("OK visitune/terms.html")


def main() -> None:
    patch_timeliner()
    patch_visidrive()
    patch_simpanel()
    patch_notes()
    patch_editor()
    patch_visitune()
    print("All terms pages patched.")


if __name__ == "__main__":
    main()
