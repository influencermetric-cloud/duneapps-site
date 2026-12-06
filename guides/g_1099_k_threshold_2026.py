"""Scheduled guide: 1099-K threshold 2026 (publishes 16 Dec 2026). Research: seo/research/1099-k-threshold-2026.md"""
import charts

_IRS_1099K = "https://www.irs.gov/businesses/understanding-your-form-1099-k"
_IRS_FAQ = "https://www.irs.gov/newsroom/form-1099-k-faqs"
_IRS_FS = "https://www.irs.gov/pub/taxpros/fs-2025-08.pdf"
_IRS_I1099K = "https://www.irs.gov/pub/irs-pdf/i1099k.pdf"
_IRS_N2485 = "https://www.irs.gov/irb/2024-51_IRB"
_IRS_GIG = "https://www.irs.gov/newsroom/the-one-big-beautiful-bill-what-gig-economy-workers-should-know"
_IRS_NEC = "https://www.irs.gov/faqs/small-business-self-employed-other-business/form-1099-nec-independent-contractors/form-1099-nec-independent-contractors"
_MA = "https://www.mass.gov/info-details/ma-reporting-requirements-for-third-party-settlement-orgs-1099-k"
_CA = "https://www.ftb.ca.gov/file/personal/income-types/information-returns-1099.html"
_VT = "https://tax.vermont.gov/business-and-corp/withholding-tax/1099-k"
_IL = "https://tax.illinois.gov/research/publications/pubs/filing-and-storage-requirements-for-employers-and-payers.html"
_MD = "https://mgaleg.maryland.gov/2026RS/Statute_Web/gtg/10-825.pdf"
_VA = "https://law.lis.virginia.gov/vacode/title58.1/chapter3/section58.1-356/"

# Thresholds for payment apps and marketplaces (TPSOs), per calendar year.
# Before: ARPA (calendar years after 2021) as delayed by Notices 2023-10, 2023-74 and 2024-85.
# Now: OBBB retroactively reinstated more than $20,000 and more than 200 transactions.
_CHART = "1099-k-threshold-2026-by-year"
_H = charts.columns(
    _CHART, "1099-K threshold by year: the IRS phase-in, and what applies now",
    ["2021", "2022", "2023", "2024", "2025", "2026"],
    [("Under the IRS notices, before July 2025", "#9DB8B2", [20000, 20000, 20000, 5000, 2500, 600]),
     ("After the OBBB reset (now)", "#1A4B44", [20000, 20000, 20000, 20000, 20000, 20000])],
    unit_fmt=lambda v: f"${v / 1000:g}k" if v >= 1000 else f"${v:,.0f}",
    note="Payment apps and marketplaces only. $20,000 also needs more than 200 transactions; $5,000, $2,500 and $600 had no count test.")

DRAFT = {
 "publish_on": "2026-12-16",
 "link_from": ["delivery-driver-mileage-deduction", "schedule-c-expense-categories", "do-you-need-receipts-for-tax-deductions"],
 "out": "posts/1099-k-threshold-2026.html",
 "slug": "1099-k-threshold-2026",
 "seo_title": "1099-K Threshold 2026: $20,000 and 200, State by State",
 "meta": "1099-K threshold 2026: the IRS rule is over $20,000 and over 200 transactions, back to 2022, plus the lower state rules, checked on each state's site.",
 "title": "1099-K threshold 2026: the federal rule, the states that go lower, and what it does not change",
 "description": "The 2026 Form 1099-K threshold in the IRS's own words, how the $600 plan came and went, the states with their own lower thresholds checked on each state's site, and why the income is taxable either way.",
 "dek": "The $600 rule is gone. For 2026 a payment app sends a 1099-K only above $20,000 and 200 transactions, unless your state says otherwise. None of that changes what you owe.",
 "topic": "Taxes",
 "date_iso": "2026-12-16", "updated": "2026-12-16",
 "og": "og-1099-k-threshold-2026.png",
 "cta": "receiptsnap",
 "cta_title": "A 1099-K shows gross. Your receipts show the rest.",
 "cta_text": "The form reports every payment before fees, refunds and costs. Receipt Snap reads each receipt on your iPhone, with no upload, so the costs that bring gross down to profit are on record when you file. 15 free scans a month.",
 "checked": (f'Checked against the IRS pages <a href="{_IRS_1099K}">Understanding your Form 1099-K</a> and '
             f'<a href="{_IRS_FAQ}">Form 1099-K FAQs</a> (both updated 17 November 2026), <a href="{_IRS_FS}">Fact Sheet 2025-08</a>, '
             f'the <a href="{_IRS_I1099K}">Form 1099-K instructions (Rev. December 2026)</a> and each state\'s own page listed below, on 6 December 2026.'),
 "takeaways": [
   "<strong>Federal rule for 2026:</strong> a payment app or online marketplace must send a 1099-K when your payments for goods or services exceed <strong>$20,000</strong> in <strong>more than 200</strong> transactions. Both tests.",
   "The One, Big, Beautiful Bill put that rule back <strong>retroactively</strong>. The $600, $2,500 and $5,000 thresholds you may have read about no longer apply.",
   "Card payments have <strong>no threshold</strong>. If customers pay you by card through a processor, you get a 1099-K for any amount.",
   "Some states go lower: <strong>Massachusetts $600</strong>, <strong>Vermont $2,000</strong>, California $600 for app-based drivers, and Illinois collects forms above $1,000 with four or more transactions.",
   "The threshold is a reporting rule only. Business income is taxable with or without a form; gifts and split bills from friends are not income.",
 ],
 "faq": [
   ("What is the 1099-K threshold for 2026?",
    "For payment apps and online marketplaces, more than $20,000 in payments for goods or services and more than 200 transactions in the calendar year. The Form 1099-K instructions (Rev. December 2026) state both tests. A platform may still send a form below that, and a state may require one at a lower amount. Card processors have no threshold."),
   ("Did the 1099-K threshold change to $600?",
    "It was scheduled to, and then it was undone. The American Rescue Plan Act set $600 for years after 2021, the IRS delayed it twice, and Notice 2024-85 phased it in at $5,000 for 2024, $2,500 for 2025 and $600 for 2026. The One, Big, Beautiful Bill then retroactively reinstated the $20,000 and 200 transaction rule, so the $600 threshold never took effect federally."),
   ("Do I have to report income if I don't get a 1099-K?",
    "Yes. The IRS says the threshold does not affect whether payments are taxable: \"All income, no matter the amount, is taxable unless the tax law says it isn't\", and that holds even if you don't get a Form 1099-K. Sales, services and gig pay go on your return whether or not a platform sends a form."),
   ("What is the 1099-K threshold in California for 2026?",
    "For most people the federal one: the Franchise Tax Board says you will generally only get a 1099-K above $20,000 and more than 200 transactions, retroactive to 2022. App-based drivers are the exception: you may receive one if you receive $600 or more, regardless of the number of transactions."),
   ("Will Venmo or PayPal report money from friends and family?",
    "It should not. The IRS says money received from friends and family as a gift or as repayment for a personal expense should not be reported on a Form 1099-K and is not taxable income. Its examples include sharing a meal or car ride and a roommate repaying rent. Mark these payments as personal in the app where you can."),
 ],
 "sources": [
   ("IRS: Understanding your Form 1099-K (updated 17 Nov 2026)", _IRS_1099K),
   ("IRS: Form 1099-K FAQs (updated 17 Nov 2026)", _IRS_FAQ),
   ("IRS Fact Sheet 2025-08: Form 1099-K FAQs after the One, Big, Beautiful Bill", _IRS_FS),
   ("IRS: Instructions for Form 1099-K (Rev. December 2026)", _IRS_I1099K),
   ("IRS Bulletin 2024-51: Notice 2024-85 ($5,000 for 2024, $2,500 for 2025, $600 for 2026)", _IRS_N2485),
   ("IRS FS-2026-07: what gig economy workers should know", _IRS_GIG),
   ("IRS: Form 1099-NEC and independent contractors ($2,000 from 2026)", _IRS_NEC),
   ("Massachusetts DOR: Form 1099 filing requirements ($600)", _MA),
   ("California FTB: 1099 guidance for recipients (updated 10 Jun 2026)", _CA),
   ("Vermont Department of Taxes: 1099-K notices ($2,000)", _VT),
   ("Illinois Department of Revenue: Publication 110 (R-10/26)", _IL),
   ("Maryland Tax-General section 10-825", _MD),
   ("Code of Virginia section 58.1-356", _VA),
 ],
 "related": ["delivery-driver-mileage-deduction", "schedule-c-expense-categories", "how-long-to-keep-receipts"],
 "body": """
<p>The 1099-K threshold 2026 answer is short: it is back where it started. Payment apps and online marketplaces send a Form 1099-K only when your payments for goods or services pass <strong>$20,000</strong> and <strong>200 transactions</strong> in the year. The $600 rule that dominated headlines for three years never took effect. Below is the rule in the IRS's own words, how it got here, the states with their own lower lines, and the part that never changed: what you owe.</p>

<h2>The 1099-K threshold for 2026, word for word</h2>

<p>The IRS page Understanding your Form 1099-K, updated 17 November 2026 and checked 6 December 2026:</p>

<blockquote><p>"Third party settlement organizations (TPSOs) (payment apps and online marketplaces) are required to report payments on Form 1099-K when the total amount of payments you receive for goods or services through the platform exceeds $20,000 in more than 200 transactions."</p></blockquote>

<p>The Form 1099-K instructions, revised December 2026, spell out that both tests apply for the calendar year: the gross amount <em>"exceeds $20,000, and"</em> the total number of transactions <em>"exceeds 200."</em> So $25,000 from 150 sales on one marketplace is under the federal line. So is $4,000 from 900 small sales.</p>

<p>Three things sit outside that rule:</p>

<ul>
  <li><strong>Card payments.</strong> If customers pay you by credit, debit or gift card, the IRS says you'll get a 1099-K from your card processor <em>"no matter how many payments you got or how much they were for."</em> Fact Sheet 2025-08 puts it at $0.01.</li>
  <li><strong>Each platform counts separately.</strong> The test is payments <em>"through the platform"</em>, and the IRS notes that <em>"If you accept payments on different platforms, you could get more than one Form 1099-K."</em> $15,000 on one app and $15,000 on another is two totals of $15,000.</li>
  <li><strong>Platforms may report anyway.</strong> The IRS: <em>"You may receive a Form 1099-K even when total payments or transactions are less than the reporting threshold."</em></li>
</ul>

<p>The form comes from the platform, with your copy due by 31 January 2027 for the 2026 year.</p>

<h2>How the $600 rule came and went</h2>

<p>The American Rescue Plan Act of 2021 cut the threshold to more than $600, with no transaction count, for calendar years after 2021. The IRS never enforced it. Notices 2023-10 and 2023-74 kept the old $20,000 and 200 line for 2022 and 2023. Notice 2024-85 then set a phase-in: <em>"more than $5,000 during calendar year 2024; more than $2,500 during calendar year 2025; and more than $600 during calendar year 2026 and after."</em></p>

<p>Then the law changed again. The IRS Form 1099-K FAQs: <em>"The One, Big, Beautiful Bill retroactively reinstated the reporting threshold in effect prior to the passage of the American Rescue Plan Act of 2021 (ARPA) so that third party settlement organizations are not required to file Forms 1099-K unless the gross amount of reportable payment transactions to a payee exceeds $20,000 and the number of transactions exceeds 200."</em> California's Franchise Tax Board describes the same reset as <em>"retroactive to 2022"</em> and says the Notice 2024-85 amounts <em>"are now superseded and no longer apply."</em></p>

""" + charts.figure(_CHART, _H, "1099-K threshold 2026 chart: IRS phase-in of $5,000, $2,500 and $600 against the restored $20,000 and 200 transactions",
                    "What the IRS notices set each year, and what applies now. The phase-in figures were superseded; every year from 2022 is back at $20,000 and 200 transactions.") + """

<h2>States with a lower 1099-K threshold</h2>

<p>A state can require its own form. Fact Sheet 2025-08 warns: <em>"Your state may have a lower reporting threshold for TPSOs, which could result in you receiving a Form 1099-K, even if the total gross payments and transactions did not exceed the federal reporting threshold."</em> These are the ones we read on the state's own site on 6 December 2026. The wording differs, so read the right-hand column.</p>

<table class="facts">
  <thead><tr><th>State</th><th>Threshold</th><th>What the state says</th></tr></thead>
  <tbody>
    <tr><td><a href="__MA__">Massachusetts</a></td><td><strong>$600</strong></td><td><em>"The state filing requirement for Form 1099-K remains at $600 or more in gross payments, regardless of the number of transactions."</em> Applies to payees with a Massachusetts address.</td></tr>
    <tr><td><a href="__VT__">Vermont</a></td><td><strong>$2,000</strong></td><td><em>"a third-party payment processor, gig work platform, or marketplace pays an individual $2,000 or more, they will issue a 1099-K"</em>. The department notes the Vermont threshold has changed.</td></tr>
    <tr><td><a href="__CA__">California</a></td><td><strong>$600</strong>, app-based drivers only</td><td>Everyone else: the federal $20,000 and 200. App-based drivers <em>"may receive a 1099-K if you receive annual gross payments of $600 or more ... regardless of the number of transactions."</em></td></tr>
    <tr><td><a href="__IL__">Illinois</a></td><td><strong>Over $1,000</strong> and 4 transactions</td><td>A filing rule for forms sent to the Illinois Department of Revenue: required when <em>"the payee has four or more separate transactions, and the cumulative total exceeds $1,000."</em></td></tr>
    <tr><td><a href="__MD__">Maryland</a></td><td>Tied to section 6041(a)</td><td>The statute requires reporting when payments meet <em>"the filing threshold under § 6041(a) of the Internal Revenue Code"</em>, not the federal 1099-K line.</td></tr>
    <tr><td><a href="__VA__">Virginia</a></td><td>Tied to section 6041(a)</td><td><em>"the de minimis limitations of § 6041(a) of the Internal Revenue Code shall apply"</em>, for payees with a Virginia mailing address.</td></tr>
  </tbody>
</table>

<p>Section 6041(a) is the threshold behind Forms 1099-NEC and 1099-MISC. Federally it rose from $600 to $2,000 for payments made after 31 December 2025. Neither Maryland nor Virginia had published a 2026 dollar figure that we could find, so ask the state before assuming $600 or $2,000. Other states, including ones third-party lists name, are left out here because we could not confirm them on an official page today.</p>

<!--cta-->

<h2>What the threshold does not change</h2>

<p>The IRS makes the point on its 1099-K page and again in Fact Sheet 2025-08: <em>"the Form 1099-K reporting threshold doesn't affect whether payments are taxable or whether a tax return must be filed. All income, no matter the amount, is taxable unless the tax law says it isn't"</em>, and it adds that this holds even if no Form 1099-K arrives.</p>

<p>What that means by situation:</p>

<table class="facts">
  <thead><tr><th>You were paid for</th><th>Taxable?</th><th>Where it goes</th></tr></thead>
  <tbody>
    <tr><td>Gig work, freelancing, services</td><td>Yes, profit after costs</td><td><a href="/posts/schedule-c-expense-categories.html">Schedule C</a>, plus self-employment tax from $400 of net earnings</td></tr>
    <tr><td>Goods you make or buy to resell</td><td>Yes, profit after cost of goods</td><td>Schedule C</td></tr>
    <tr><td>Personal items sold for less than you paid</td><td>No gain, no tax</td><td>Reported so the 1099-K amount is explained; the IRS shows it in the entry space at the top of Schedule 1</td></tr>
    <tr><td>Personal items sold at a gain</td><td>Yes, the gain</td><td>Form 8949 and Schedule D</td></tr>
    <tr><td>Gifts, split bills, a roommate's rent</td><td>No</td><td>Nowhere. It should not be on a 1099-K at all</td></tr>
  </tbody>
</table>

<p>The IRS is specific about the last row: <em>"Money you received from friends and family as a gift or repayment for a personal expense should not be reported on a Form 1099-K. These payments aren't taxable income."</em> Mark those payments as personal in the app where it gives you the choice.</p>

<p>The 1099-K amount is gross. The instructions say it is the total <em>"without regard to any adjustments for credits, cash equivalents, discount amounts, fees, refunded amounts, shipping amounts, or any other amounts."</em> Your taxable figure is lower by every fee, refund and cost you can prove. That is why the records matter more than the form: <a href="/posts/do-you-need-receipts-for-tax-deductions.html">which receipts you need</a>, and <a href="/posts/how-long-to-keep-receipts.html">how long to keep them</a>.</p>

<h2>Gig workers: 1099-K, 1099-NEC, or both</h2>

<p>The two forms are often confused because both changed for 2026. The 1099-K threshold is the $20,000 and 200 rule above. The 1099-NEC threshold, for platforms and clients who pay you directly for services, rose to $2,000; the IRS wording is <em>"$600 ($2,000 for payments made after December 31, 2025)"</em>. DoorDash, for one, sends Dashers a 1099-NEC, not a 1099-K, from $2,000 in 2026; <a href="/posts/doordash-taxes.html">DoorDash taxes, worked out</a> has the full return.</p>

<p>Under both thresholds, more self-employed people get no form at all. The tax is the same. If you are earning on apps without withholding and expect to owe $1,000 or more, you are expected to pay during the year: see <a href="/posts/estimated-tax-due-dates-2026.html">the 2026 estimated tax due dates</a> and the <a href="/tools/quarterly-estimated-tax-calculator/">quarterly estimated tax calculator</a>. If you bill clients directly rather than through an app, <a href="/invoice-templates/us-invoice.html">a US invoice template</a> keeps that income on record too.</p>
""".replace("__MA__", _MA).replace("__VT__", _VT).replace("__CA__", _CA).replace("__IL__", _IL).replace("__MD__", _MD).replace("__VA__", _VA),
}
