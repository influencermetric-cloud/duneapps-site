"""One-off upgrade of the live guides, 6 Dec 2026 (kept for the record; safe to re-run: every edit
checks whether it is already applied). Run from the repo root: python3 seo/upgrade_2026_12_06.py

For each guide: the target search (seo/KEYWORD-MAP.md) goes into the dek and one h2, a chart or a
real screenshot goes in, and a link to the matching free tool where it helps the reader.
Charts are drawn by charts.py from numbers already verified in each post (rates re-checked
on irs.gov and gov.uk on 6 Dec 2026).
"""
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import charts  # noqa: E402

FILES = {"content_posts.py": (ROOT / "content_posts.py").read_text(),
         "content_drafts.py": (ROOT / "content_drafts.py").read_text()}


def where(slug):
    for f, s in FILES.items():
        if f'"slug": "{slug}"' in s:
            return f
    raise SystemExit("no post " + slug)


def region(slug):
    f = where(slug); s = FILES[f]
    a = s.index(f'"slug": "{slug}"')
    nxt = s.find('"slug": "', a + 10)
    return f, a, (nxt if nxt > 0 else len(s))


def sub(slug, old, new):
    f, a, b = region(slug); s = FILES[f]
    seg = s[a:b]
    if new in seg:
        return
    assert seg.count(old) == 1, (slug, old[:60], seg.count(old))
    FILES[f] = s[:a] + seg.replace(old, new) + s[b:]


def before_h2(slug, h2, html):
    sub(slug, f"<h2>{h2}</h2>", html + f"\n\n<h2>{h2}</h2>")


def dek(slug, prefix):
    f, a, b = region(slug); s = FILES[f]
    seg = s[a:b]
    if '"dek": "' + prefix in seg:
        return
    i = seg.index('"dek": "') + len('"dek": "')
    FILES[f] = s[:a] + seg[:i] + prefix + " " + seg[i:] + s[b:]


def updated(slug):
    f, a, b = region(slug); s = FILES[f]
    seg = s[a:b]
    i = seg.index('"updated": "') + len('"updated": "')
    FILES[f] = s[:a] + seg[:i] + "2026-12-06" + seg[i + 10:] + s[b:]


def shot(src, w, h, alt, cap):
    return (f'<figure class="shot"><img src="/assets/{src}" width="{w}" height="{h}" alt="{alt}" loading="lazy" '
            f'decoding="async"><figcaption>{cap}</figcaption></figure>')


F = charts.figure
money = lambda v: f"${v:,.0f}"

# --- IRS mileage rate 2026 -------------------------------------------------
s = "irs-mileage-rate-2026"
dek(s, "The IRS mileage rate for 2026 is two numbers: 72.5 cents a mile to 30 June and 76 cents from 1 July.")
sub(s, "<h2>The 2026 rates</h2>", "<h2>IRS mileage rate 2026: the two rates</h2>")
h = charts.columns("irs-mileage-rate-2026-history", "IRS business mileage rate, cents per mile, 2022 to 2026",
                   ["2022 H1", "2022 H2", "2023", "2024", "2025", "2026 H1", "2026 H2"],
                   [("Business rate", charts.TEAL, [58.5, 62.5, 65.5, 67, 70, 72.5, 76])],
                   unit_fmt=lambda v: f"{v:g}¢", note="Source: IRS standard mileage rates table, last reviewed 28 Jul 2026; checked 6 Dec 2026.")
before_h2(s, "Why there are two rates this year",
          F("irs-mileage-rate-2026-history", h, "IRS mileage rate 2026 compared with earlier years: 72.5 cents to June and 76 cents from July, up from 70 cents in 2025",
            "Two years in this run had a midyear change: 2022 and 2026."))
before_h2(s, "What the rate includes, and what it does not",
          '<p>Want the tax value too, or only know your total miles for the year? The <a href="/tools/mileage-deduction-calculator/">2026 mileage deduction calculator</a> splits a yearly total by the month you started, adds parking and tolls, and estimates what the deduction saves in income and self-employment tax.</p>')
updated(s)

# --- HMRC mileage rates 2026 -----------------------------------------------
s = "hmrc-mileage-rates-2026"
dek(s, "HMRC mileage rates for 2026/27: 55p a mile for the first 10,000 business miles in a car or van, then 25p.")
sub(s, "<h2>The 2026/27 rates</h2>", "<h2>HMRC mileage rates 2026/27</h2>")
rows = [(f"{m:,} business miles", min(m, 10000) * 0.55 + max(0, m - 10000) * 0.25) for m in (5000, 10000, 15000, 20000)]
h = charts.hbars("hmrc-mileage-rates-2026-approved-amount", "HMRC approved amount for a car or van, 2026/27",
                 rows, unit_fmt=lambda v: f"£{v:,.0f}", highlight=1,
                 note="55p a mile to 10,000 business miles, 25p after. GOV.UK, checked 6 Dec 2026.")
before_h2(s, "What changed on 6 April",
          F("hmrc-mileage-rates-2026-approved-amount", h, "HMRC mileage rates 2026/27 worked out: 5,000 miles £2,750, 10,000 miles £5,500, 15,000 miles £6,750, 20,000 miles £8,000",
            "The rate drops to 25p after the 10,000th business mile in the tax year, so the line flattens. Motorcycles stay at 24p and bicycles at 20p for every mile."))
updated(s)

# --- Do you need receipts for tax deductions -------------------------------
s = "do-you-need-receipts-for-tax-deductions"
dek(s, "Do you need receipts for tax deductions in the US, UK, Australia or Canada?")
sub(s, "<h2>The short answer</h2>", "<h2>Do you need receipts for tax deductions? The short answer</h2>")
h = charts.flow("do-you-need-receipts-for-tax-deductions-us-75-rule", "US business expense: is a receipt required? (Publication 463)",
                [("Lodging?", "always keep the\nreceipt or bill"), ("$75 or more?", "keep the receipt,\nbill or invoice"),
                 ("Under $75?", "a record is enough:\namount, date, place"), ("Every expense", "the business purpose,\nwritten down")],
                note="The $75 threshold is from IRS Publication 463 and applies to travel, gift and car expenses. Proof of payment alone is not enough.")
before_h2(s, "United States: the $75 rule",
          F("do-you-need-receipts-for-tax-deductions-us-75-rule", h, "Do you need receipts for tax deductions in the US: lodging always, $75 or more yes, under $75 a written record, and the business purpose every time",
            "The US rule in four boxes. The record of amount, date, place and purpose is needed for every expense; the receipt is what changes with the amount."))
before_h2(s, "When the receipt is lost",
          shot("receiptsnap-1.png", 414, 900, "Receipt Snap home screen on iPhone showing a month of receipts read on the phone, with totals by category",
               "Receipt Snap on iPhone: each receipt photographed, read on the phone, and filed with merchant, date and total. Screenshot from the app, September 2026 sample data."))
before_h2(s, "The record that survives all four",
          '<p>Every receipt you can prove lowers your profit, and with it the tax you pay each quarter. The <a href="/tools/quarterly-estimated-tax-calculator/">quarterly estimated tax calculator</a> shows how much a year of deductions changes the payment.</p>')
updated(s)

# --- Expense tracker apps that don't sell your data -------------------------
s = "expense-tracker-apps-that-dont-sell-your-data"
dek(s, "Expense tracker apps that don't sell your data are easy to find once you know where to look.")
sub(s, "<h2>The 30-second check</h2>", "<h2>The 30-second check: does this expense tracker sell your data?</h2>")
h = charts.table_card("expense-tracker-that-doesnt-sell-your-data-privacy-labels", "The four App Store privacy label headings, read for a receipt app",
                      ["Label heading", "What it means for your receipts"],
                      [["Data Used to Track You", "linked with other companies' data, for ads or brokers"],
                       ["Data Linked to You", "kept on the developer's side, tied to your account"],
                       ["Data Not Linked to You", "collected, but not tied to your identity"],
                       ["Data Not Collected", "the developer collects nothing from the app"]],
                      col_w=[300, 516], note="Headings as Apple shows them on every App Store product page, under App Privacy.")
before_h2(s, "Why receipt apps became data businesses",
          F("expense-tracker-that-doesnt-sell-your-data-privacy-labels", h, "Expense tracker that doesn't sell your data: the four App Store privacy label headings from Data Used to Track You to Data Not Collected",
            "Read top to bottom: the further down the label an app sits, the less of your spending leaves your phone."))
updated(s)

# --- Mileage log template --------------------------------------------------
s = "mileage-log-template"
sub(s, "\"seo_title\": 'Free Mileage Log Template: Excel, PDF, CSV'", "\"seo_title\": 'Mileage Log Template (Free): Excel, PDF, CSV'")
dek(s, "This mileage log template is free, with no sign up.")
sub(s, "<h2>Get the template</h2>", "<h2>Get the mileage log template</h2>")
before_h2(s, "What the columns are, and why each one is there",
          '<figure class="chart"><img src="/assets/shots/printable-mileage-log-template.png" width="1100" height="910" '
          'alt="Free mileage log template, printable page: date, from and to, business purpose, odometer start and end, miles, parking and tolls, with page totals" loading="lazy" decoding="async">'
          '<figcaption>The printable mileage log template as it comes out of the printer: 22 trips a page, odometer readings for the year at the top, totals at the bottom. Screenshot of our own <a href="/templates/mileage-log/">print page</a>, 6 December 2026.</figcaption></figure>')
before_h2(s, "Common mistakes the template is designed to prevent",
          '<p>The page totals give you business miles. To turn them into a deduction with both 2026 rates, enter the January to June and July to December totals in the <a href="/tools/mileage-deduction-calculator/">mileage deduction calculator</a>.</p>')
updated(s)

# --- IRS mileage log requirements -------------------------------------------
s = "irs-mileage-log-requirements"
sub(s, "\"seo_title\": 'What the IRS Requires in a Mileage Log (2026)'", "\"seo_title\": 'IRS Mileage Log Requirements: The 2026 Rules'")
sub(s, '"title": "What the IRS actually requires in a mileage log",', '"title": "IRS mileage log requirements: what a log has to show",')
dek(s, "The IRS mileage log requirements are short.")
sub(s, "<h2>The four things every trip needs</h2>", "<h2>IRS mileage log requirements: four things every trip needs</h2>")
h = charts.flow("irs-mileage-log-requirements-four-elements", "IRS mileage log requirements: one line per business trip",
                [("Date", "the day you\nused the car"), ("Destination", "where you went"), ("Purpose", "why the trip\nwas for business"),
                 ("Miles", "for the trip, plus\nthe year's total")],
                note="Publication 463, How To Prove Expenses. Record it at or near the time of the trip; a weekly log counts as timely.")
before_h2(s, "Write it down at the time",
          F("irs-mileage-log-requirements-four-elements", h, "IRS mileage log requirements: date, destination, business purpose and miles for each trip, plus total miles for the year",
            "The four elements, in the order a log reads. The year's total miles, from odometer readings on 1 January and 31 December, is what the business share is measured against.")
          + "\n\n" + shot("drivesnap-2.png", 414, 900, "DriveSnap classify screen: a detected drive to Newark warehouse with distance and time, swiped business or personal",
                          "DriveSnap's classify screen: the date, place and miles are captured on their own; the purpose is one swipe. Screenshot from the app, sample data."))
updated(s)

# --- How long to keep receipts ---------------------------------------------
s = "how-long-to-keep-receipts"
dek(s, "How long to keep receipts for taxes depends on where you file.")
h = charts.hbars("how-long-to-keep-receipts-for-taxes-by-country", "How long to keep receipts for taxes, in years",
                 [("United States (IRS)", 3), ("Australia (ATO)", 5), ("UAE VAT (FTA)", 5), ("UK self-employed", 5),
                  ("UK VAT and companies", 6), ("Canada (CRA)", 6), ("UAE real estate VAT", 15)],
                 unit_fmt=lambda v: f"{v:g} years", highlight=0,
                 note="US: 6 years if income is understated by more than 25%. UK self-employed: 5 years after the 31 January filing deadline.")
first_h2 = "What actually has to be on the record"
before_h2(s, first_h2,
          "<h2>How long to keep receipts for taxes, by country</h2>\n\n"
          + F("how-long-to-keep-receipts-for-taxes-by-country", h, "How long to keep receipts for taxes: 3 years US, 5 years Australia, UAE and UK self-employed, 6 years UK companies and Canada, 15 years UAE real estate",
              "The shortest and the longest are fifteen years apart. The clock starts at different points too: the IRS counts from the date you filed, HMRC from the 31 January deadline, the CRA from the end of the tax year.")
          + '\n\n<p>Count from the right start date, not from the date on the receipt. A US receipt from January 2026 supports the 2026 return, filed in April 2027, so it is kept until at least April 2030. Keep the longer period whenever two apply: a UK sole trader who is also VAT registered keeps VAT records for six years, not five. And keep anything that supports the cost of an asset, such as a car or equipment, until the period runs out for the year you sell it, because the cost is still in your figures until then.</p>'
          + '\n\n<p>A practical rule that covers every country on this list except UAE property: keep seven years, then shred in batches each spring. If you scan or photograph as you go, the paper can go sooner, as long as the image is legible and complete; see <a href="/posts/do-you-need-receipts-for-tax-deductions.html">what counts as proof</a>.</p>')
updated(s)

# --- UAE VAT record keeping --------------------------------------------------
s = "uae-vat-record-keeping"
sub(s, '"title": "What records UAE VAT actually requires you to keep",', '"title": "UAE VAT record keeping: what to keep, and for how long",')
dek(s, "UAE VAT record keeping, in short:")
sub(s, "<h2>How long</h2>", "<h2>UAE VAT record keeping: how long</h2>")
h = charts.timeline("uae-vat-record-keeping-einvoicing-timeline", "UAE VAT records and e-invoicing: the dates that matter",
                    [("1 Jan 2018", "VAT starts\nat 5%"), ("1 Jan 2027", "e-invoicing for\nAED 50m+ revenue"),
                     ("31 Mar 2027", "under AED 50m:\nappoint a provider"), ("1 Jul 2027", "under AED 50m:\ne-invoicing live")],
                    active=3, note="E-invoicing dates: Ministerial Decision 244 of 2025, as published by the UAE Ministry of Finance; checked 15 Nov 2026.")
sub(s, "<h2>Electronic records are fine</h2>",
    "<h2>Electronic records are fine</h2>")
before_h2(s, "Electronic records are fine",
          "<h2>What e-invoicing changes for record keeping</h2>\n\n"
          + F("uae-vat-record-keeping-einvoicing-timeline", h, "UAE VAT record keeping timeline: VAT from 1 January 2018, e-invoicing from 1 January 2027 above AED 50 million and from 1 July 2027 below it",
              "Retention periods do not change with e-invoicing. What changes is how a business-to-business invoice is issued.")
          + '\n\n<p>From 2027, invoices between UAE businesses move to the national e-invoicing system under Ministerial Decision 244 of 2025. A business with revenue under AED 50 million must appoint an accredited service provider by 31 March 2027 and issue through the system from 1 July 2027; above AED 50 million it starts on 1 January 2027. Sales to consumers stay outside it.</p>'
          + '\n\n<p>The record-keeping duty stays the same: five years for most records, fifteen for real estate. A business that sends e-invoices still keeps its own copies, its purchase invoices and the ledger that ties them to the return. Until your start date, a correct PDF tax invoice is still valid; the <a href="/invoice-templates/uae-tax-invoice.html">UAE tax invoice template</a> carries every Article 59 field, and the <a href="/tools/invoice-generator/">free invoice generator</a> fills one in with VAT shown in AED.</p>')
updated(s)

# --- Forgot to track DoorDash miles -----------------------------------------
s = "forgot-to-track-doordash-miles"
dek(s, "Forgot to track DoorDash miles?")
sub(s, "<h2>What you can do</h2>", "<h2>Forgot to track DoorDash miles: what you can do</h2>")
h = charts.flow("forgot-to-track-doordash-miles-rebuild-steps", "Forgot to track DoorDash miles: the rebuild, in order",
                [("1. Export", "the delivery history\nbefore it ages out"), ("2. Bracket", "two dated\nodometer readings"),
                 ("3. Log today", "date, place,\npurpose, miles"), ("4. Reconstruct", "trip by trip, with\na written statement")],
                note="From the section What to do this week, below. Keep all of it in one place you control.")
before_h2(s, "Forgot to track DoorDash miles: what you can do",
          F("forgot-to-track-doordash-miles-rebuild-steps", h, "Forgot to track DoorDash miles: export the delivery history, find two odometer readings, start a log today, reconstruct trip by trip",
            "Four steps. The third one starts the contemporaneous record that makes the reconstructed months easier to believe."))
before_h2(s, "What to do this week",
          '<p>Once the miles are rebuilt, the <a href="/tools/mileage-deduction-calculator/">mileage deduction calculator</a> applies 72.5 cents to the January to June miles and 76 cents to the rest. Taxes on Dasher pay go beyond mileage: self-employment tax and quarterly payments are in the <a href="/tools/quarterly-estimated-tax-calculator/">quarterly estimated tax calculator</a>.</p>')
updated(s)

# --- Is MileIQ free -----------------------------------------------------------
s = "is-mileiq-free"
sub(s, "<h2>The short answer</h2>", "<h2>Is MileIQ free? The short answer</h2>")
before_h2(s, "Where DriveSnap sits, said plainly",
          shot("drivesnap-1.png", 414, 900, "DriveSnap home screen: deductible this month, business miles and recent drives with map thumbnails",
               "DriveSnap's home screen with sample data: no drive counter, because there is no drive cap. Screenshot from the app."))
updated(s)

# --- Mileage log for IRS audit ------------------------------------------------
s = "mileage-log-for-irs-audit"
dek(s, "A mileage log for an IRS audit is judged on four elements.")
sub(s, "<h2>What an examiner is actually checking</h2>", "<h2>How a mileage log for an IRS audit is read</h2>")
h = charts.table_card("mileage-log-for-irs-audit-rejection-reasons", "Mileage log for an IRS audit: what gets one rejected",
                      ["What the examiner sees", "Why it fails"],
                      [["1. Round numbers: 20, 15, 30", "you can't deduct amounts you approximate"],
                       ["2. Empty purpose column", "a written statement of business purpose"],
                       ["3. A whole year in one sitting", "record at or near the time"],
                       ["4. Rebuilt with nothing behind it", "sufficient documentary evidence"],
                       ["5. Commuting counted as business", "home to regular work is commuting"],
                       ["6. Two numbers that disagree", "the log and the return must match"]],
                      col_w=[360, 456], note="Each one, with the quote behind it, is in the section below.")
before_h2(s, "Six things that get a log rejected",
          F("mileage-log-for-irs-audit-rejection-reasons", h, "Mileage log for an IRS audit: six reasons a log is rejected, from round numbers and no business purpose to commuting counted as business",
            "Five of the six come straight from a sentence in Publication 463; the sixth is arithmetic. Each is explained below."))
updated(s)

# --- Delivery driver mileage deduction --------------------------------------
s = "delivery-driver-mileage-deduction"
sub(s, "\"seo_title\": \"DoorDash and Uber Eats Mileage Deduction 2026: Calculator\"", "\"seo_title\": \"DoorDash Mileage Deduction 2026: Calculator for Drivers\"")
sub(s, "<h2>The sum</h2>", "<h2>The DoorDash mileage deduction, as a sum</h2>")
rows = [(f"{m:,} miles", m / 2 * 0.725 + m / 2 * 0.76) for m in (6000, 12000, 20000, 30000)]
h = charts.hbars("doordash-mileage-deduction-2026-by-miles", "DoorDash mileage deduction 2026, miles split evenly across the year",
                 rows, unit_fmt=lambda v: f"${v:,.0f}", highlight=2,
                 note="Half the miles at 72.5¢ (Jan to Jun), half at 76¢ (Jul to Dec). Parking and tolls on top. IRS rates checked 6 Dec 2026.")
before_h2(s, "What each app's mileage number counts",
          F("doordash-mileage-deduction-2026-by-miles", h, "DoorDash mileage deduction 2026: 6,000 miles $4,455, 12,000 miles $8,910, 20,000 miles $14,850, 30,000 miles $22,275",
            "What the deduction comes to at common yearly mileages. Run your own split in the <a href=\"/tools/mileage-deduction-calculator/\">mileage deduction calculator</a>.")
          + '\n\n<p>The deduction lowers both income tax and self-employment tax, which a Dasher pays on profit with nothing withheld. To see what that leaves you owing each quarter, put your pay minus the deduction into the <a href="/tools/quarterly-estimated-tax-calculator/">quarterly estimated tax calculator</a>.</p>')
updated(s)

# --- Standard mileage rate vs actual expenses (draft file, live) -------------
s = "standard-mileage-rate-vs-actual-expenses"
sub(s, '"dek": "One number settles it: what your car costs', '"dek": "Standard mileage rate vs actual expenses comes down to one number: what your car costs')
sub(s, "<h2>The one division that decides it</h2>", "<h2>Standard mileage rate vs actual expenses: the one division</h2>")
h = charts.columns("standard-mileage-rate-vs-actual-expenses-two-examples", "Standard mileage rate vs actual expenses, 2026: two drivers",
                   ["Delivery driver, paid-off sedan", "Realtor, leased SUV"],
                   [("Standard rate", charts.TEAL, [17820, 6682.5]), ("Actual expenses", charts.SAND, [7600, 11475])],
                   unit_fmt=lambda v: f"${v:,.0f}", note="Worked examples from this guide: cost per mile 31.7¢ (sedan) and $1.275 (SUV), against 72.5¢ and 76¢.")
before_h2(s, "What each method lets you deduct, line by line",
          F("standard-mileage-rate-vs-actual-expenses-two-examples", h, "Standard mileage rate vs actual expenses: delivery driver $17,820 standard vs $7,600 actual; realtor $6,683 standard vs $11,475 actual",
            "Same rules, opposite winners. The cheap car driven hard takes the rate; the expensive car driven less takes actual expenses."))
updated(s)

# --- Schedule C expense categories (draft file, live) ------------------------
s = "schedule-c-expense-categories"
dek(s, "The Schedule C expense categories, line by line, for 2026.")
sub(s, "<h2>Every 2026 expense line, and what goes on it</h2>", "<h2>Schedule C expense categories: every 2026 line</h2>")
h = charts.flow("schedule-c-expense-categories-2026-interest-lines", "Schedule C expense categories: the 2026 interest lines",
                [("2025 form", "16a mortgage\n16b other interest"), ("2026 form: 16a", "mortgage interest\n(paid to banks)"),
                 ("2026: 16c", "other business interest\n(the old 16b)"), ("2026: 16b, new", "business share of\nvehicle loan interest")],
                note="From the draft 2026 Schedule C instructions (8 Oct 2026), What's New. Line 16b applies under either car method.")
before_h2(s, "Where the awkward expenses go",
          F("schedule-c-expense-categories-2026-interest-lines", h, "Schedule C expense categories 2026: line 16a mortgage interest, new line 16b vehicle loan interest, line 16c other interest",
            "The one structural change on the 2026 form. Lists that still show two interest lines are last year's.")
          + '\n\n<p>The total of these lines is what separates your income from your profit, and profit is what your quarterly tax is worked out on. The <a href="/tools/quarterly-estimated-tax-calculator/">quarterly estimated tax calculator</a> takes that profit and shows the payment.</p>')
updated(s)

for f, s in FILES.items():
    (ROOT / f).write_text(s)
print("upgraded")
