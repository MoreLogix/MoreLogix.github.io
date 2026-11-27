import base64
from pathlib import Path

root = Path(__file__).resolve().parents[1]
html_path = root / "index.html"
html = html_path.read_text(encoding="utf-8")
mapping = {
    "images/systems.jpg": root / "images" / "systems.jpg",
    "images/planning.jpg": root / "images" / "planning.jpg",
    "images/android.jpg": root / "images" / "android.jpg",
}
for rel, path in mapping.items():
    data = base64.b64encode(path.read_bytes()).decode("ascii")
    uri = f"data:image/jpeg;base64,{data}"
    html = html.replace(f'src="{rel}"', f'src="{uri}"')
if "images/" in html:
    raise SystemExit("Some image paths remain")
comment = """<!-- Single-file MoreLogix home for Google Sites.
     Insert → Embed → Embed code, then paste this entire file.
     All styles, scripts, and images are inline; no other files needed. -->
"""
if "Single-file MoreLogix" not in html:
    html = html.replace("<!DOCTYPE html>", "<!DOCTYPE html>\n" + comment, 1)
html_path.write_text(html, encoding="utf-8")
print(f"Wrote {html_path} ({html_path.stat().st_size} bytes)")
