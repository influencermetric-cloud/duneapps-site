"""Per-page Open Graph cards. Every page shared one generic image, so every
link looked identical when shared."""
import pathlib, subprocess, tempfile
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
ROOT = pathlib.Path(__file__).resolve().parent

CARDS = [
 ("og.png", "Dune Apps", "iPhone tools that keep your data on your phone", "duneapps.com"),
 ("og-drivesnap.png", "DriveSnap", "A mileage log that never leaves your phone", "No drive caps · Free to track"),
 ("og-receiptsnap.png", "Receipt Snap", "Receipts read on your phone and kept there", "Data Not Collected · Free"),
 ("og-paidsnap.png", "PaidSnap", "Invoices that get you paid", "Real PDF \u00b7 No account \u00b7 3 free a month"),
 ("og-todo.png", "ToDo", "A list that doesn\u2019t want your email address", "No account \u00b7 No subscription \u00b7 Free"),
 ("og-compare.png", "DriveSnap vs MileIQ", "No drive caps. Nothing uploaded. Free to track.", "An honest comparison · 2026"),
 ("og-writing.png", "Guides", "What tax authorities actually require from your records", "duneapps.com/writing"),
]
from content_posts import POSTS
for _p in POSTS:
    CARDS.append((_p["og"], _p["title"], _p["topic"] + " · a Dune Apps guide", "duneapps.com/" + _p["out"]))
from gen5 import PAGES as _INV
CARDS.append(("og-invoice-templates.png", "Invoice templates by country", "The fields each tax authority requires, with the rule cited", "UAE · India · UK · US · Canada · Australia"))
for _p in _INV:
    CARDS.append((_p["og"], _p["title"], "Free PDF and fill in online · a Dune Apps template", "duneapps.com/" + _p["out"]))

TPL = '''<!doctype html><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
 *{{margin:0;padding:0;box-sizing:border-box}}
 body{{width:1200px;height:630px;background:#F1F3F5;font-family:Inter,sans-serif;
   position:relative;overflow:hidden;padding:74px}}
 .bubble{{position:absolute;right:-180px;top:50%;transform:translateY(-50%);
   width:660px;height:660px;border-radius:50%;
   background:radial-gradient(circle at 30% 28%,#FFE9A8 0%,transparent 42%),
     radial-gradient(circle at 68% 22%,#A8E4FF 0%,transparent 46%),
     radial-gradient(circle at 74% 74%,#D8B4FE 0%,transparent 48%),
     radial-gradient(circle at 26% 76%,#9BF6D2 0%,transparent 46%),
     conic-gradient(from 210deg,#FDE2E4,#CDE7FF,#E0D4FF,#D6F5E3,#FFF3C4,#FDE2E4);
   filter:blur(2px) saturate(1.1);opacity:.9}}
 .inner{{position:relative;z-index:2;max-width:660px;height:100%;
   display:flex;flex-direction:column;justify-content:center}}
 .brand{{display:flex;align-items:center;gap:14px;margin-bottom:34px}}
 .brand img{{width:46px;height:46px}}
 .brand span{{font-size:24px;font-weight:600;color:#0E1315;letter-spacing:-.03em}}
 h1{{font-size:{size}px;font-weight:600;color:#0E1315;letter-spacing:-.035em;line-height:1.05}}
 p{{font-size:27px;color:#59666A;margin-top:20px;line-height:1.35}}
 .foot{{position:absolute;bottom:74px;left:74px;font-size:19px;color:#8B979B;z-index:2}}
</style>
<div class="bubble"></div>
<div class="inner">
  <div class="brand"><img src="{mark}"><span>Dune Apps</span></div>
  <h1>{title}</h1><p>{sub}</p>
</div>
<div class="foot">{foot}</div>'''

CARDS += [
 ("og-tools.png", "Free tools", "Mileage deduction, quarterly tax, invoice generator", "duneapps.com/tools"),
 ("og-tool-mileage-deduction-calculator.png", "Mileage deduction calculator 2026", "72.5\u00a2 to 30 June, 76\u00a2 from 1 July, worked out", "Free \u00b7 runs in your browser"),
 ("og-tool-quarterly-estimated-tax-calculator.png", "Quarterly estimated tax calculator 2026", "For 1099 and gig workers, with the safe harbor", "Free \u00b7 every step shown"),
 ("og-tool-invoice-generator.png", "Free invoice generator", "No sign up. A real PDF. Your country's tax rules.", "US \u00b7 UK \u00b7 Canada \u00b7 Australia \u00b7 UAE \u00b7 India"),
]
import sys
ONLY = set(sys.argv[1:])
mark = (ROOT / "brand" / "dune-mark.svg").as_uri()
for name, title, sub, foot in CARDS:
    if ONLY and name not in ONLY:
        continue
    size = 60 if len(title) <= 44 else 50 if len(title) <= 64 else 42 if len(title) <= 90 else 36
    html = TPL.format(mark=mark, title=title, sub=sub, foot=foot, size=size)
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False) as f:
        f.write(html); page = f.name
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars",
      "--allow-file-access-from-files", "--force-device-scale-factor=1",
      "--window-size=1200,630", f"--screenshot={ROOT/name}", f"file://{page}"],
      check=True, capture_output=True)
    print("  ", name)
