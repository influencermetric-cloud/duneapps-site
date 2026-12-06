"""Scheduled guide: DoorDash taxes (publishes 11 Dec 2026). Research: seo/research/doordash-taxes.md"""
import charts

_DD_TAX = "https://help.doordash.com/en-us/dashers/article/common-dasher-tax-questions?ctry=us"
_IRS_554 = "https://www.irs.gov/taxtopics/tc554"
_IRS_ES = "https://www.irs.gov/pub/irs-pdf/f1040es.pdf"
_IRS_EST = "https://www.irs.gov/businesses/small-businesses-self-employed/estimated-taxes"
_IRS_RATES = "https://www.irs.gov/tax-professionals/standard-mileage-rates"
_IRS_P463 = "https://www.irs.gov/publications/p463"
_IRS_P334 = "https://www.irs.gov/publications/p334"
_IRS_GIG = "https://www.irs.gov/newsroom/the-one-big-beautiful-bill-what-gig-economy-workers-should-know"

# Worked example, 2026, single filer (numbers checked in seo/research/doordash-taxes.md):
# 5,000 miles x $0.725 + 6,000 miles x $0.76 = $8,185; other costs $520; net profit $9,295;
# SE tax 9,295 x 0.9235 x 0.153 = $1,313.34; income tax $0 alone; +$829 with a $30,000 W-2 job.
_CHART = "doordash-taxes-where-18000-goes"
_H = charts.hbars(
    _CHART, "DoorDash taxes, 2026: where $18,000 of Dasher pay goes",
    [("Gross pay (1099-NEC)", 18000), ("Mileage deduction", 8185), ("Phone, bag, parking", 520),
     ("Net profit, Schedule C", 9295), ("Self-employment tax", 1313), ("Income tax, Dashing only", 0),
     ("Income tax, plus a W-2 job", 829)],
    unit_fmt=lambda v: f"${v:,.0f}", highlight=4,
    note="Single filer, 2026 federal figures. 11,000 business miles: 5,000 before 1 July, 6,000 after. W-2 job: $30,000.")

DRAFT = {
 "publish_on": "2026-12-11",
 "link_from": ["delivery-driver-mileage-deduction", "forgot-to-track-doordash-miles", "schedule-c-expense-categories"],
 "out": "posts/doordash-taxes.html",
 "slug": "doordash-taxes",
 "seo_title": "DoorDash Taxes 2026: How to File, Worked Out in Dollars",
 "meta": "DoorDash taxes for 2026, step by step: the $2,000 1099-NEC, Schedule C, the 15.3% self-employment tax, what to write off, and a full $18,000 example.",
 "title": "DoorDash taxes for 2026: how to file, what to set aside, and a full example",
 "description": "DoorDash taxes from the Dasher's seat: the 1099-NEC and its new $2,000 threshold, Schedule C, self-employment tax, write-offs beyond miles, quarterly payments, and a complete 2026 return for a Dasher who made $18,000.",
 "dek": "DoorDash takes nothing out of your pay, so the whole tax bill lands on you in April. Here is how it is worked out, line by line, for a Dasher who made $18,000 in 2026, and how much of each payout to keep back.",
 "topic": "Taxes",
 "date_iso": "2026-12-11", "updated": "2026-12-11",
 "og": "og-doordash-taxes.png",
 "cta": "drivesnap",
 "cta_title": "Miles are half of a Dasher's deduction. Log them as you drive.",
 "cta_text": "DriveSnap detects each drive on its own and you mark it business or personal with a swipe, so the date, distance and route are written down when they happen. Tracking is free and has no drive cap. It is not on the App Store yet.",
 "checked": (f'Checked against the <a href="{_DD_TAX}">DoorDash Dasher Guide to Taxes</a>, '
             f'<a href="{_IRS_554}">IRS Topic 554</a>, the <a href="{_IRS_ES}">2026 Form 1040-ES</a>, '
             f'the <a href="{_IRS_EST}">IRS estimated taxes page</a> and <a href="{_IRS_P463}">Publication 463</a> on 6 December 2026.'),
 "takeaways": [
   "DoorDash sends a <strong>Form 1099-NEC</strong> in the Dasher app by 31 January if you earned <strong>$2,000 or more</strong> in 2026. Below that you can opt in. Either way the income goes on your return.",
   "You file <strong>Schedule C</strong> for the profit and <strong>Schedule SE</strong> for self-employment tax, which applies once net earnings reach <strong>$400</strong>.",
   "Self-employment tax is 15.3% of 92.35% of your profit: about <strong>$14.13 of every $100</strong> you keep after expenses, before any income tax.",
   "With the standard mileage rate, gas is already inside the rate. Parking, tolls, the business share of your phone and delivery gear go on top.",
   "If you expect to owe <strong>$1,000 or more</strong>, pay quarterly. The last 2026 payment is due <strong>15 January 2027</strong>.",
 ],
 "faq": [
   ("Do I have to pay taxes on DoorDash if I made less than $2,000?",
    "Yes, if you have a profit. $2,000 is only the point where DoorDash must send you a Form 1099-NEC for 2026. The IRS says you usually owe self-employment tax once net earnings from self-employment reach $400, and income tax depends on your whole return. The IRS reminder on income without a form is plain: you must report it whether or not a form arrives."),
   ("How much should I set aside for taxes as a DoorDash driver?",
    "Work from profit, not payouts. For each $100 of profit after miles and other costs, self-employment tax is about $14.13. Add income tax at your bracket on what is left after half of that and the 20% QBI deduction: roughly $21.56 in total at the 10% bracket, $23.05 at 12% and $30.49 at 22%. If your only income is Dashing and your profit is below the $16,100 standard deduction, the $14.13 is most of it. Add your state's tax on top."),
   ("Can I write off gas as a DoorDash driver?",
    "Only if you use the actual expense method. With the standard mileage rate, Publication 463 says you cannot also deduct gasoline, oil, repairs, insurance or depreciation, because the rate already covers them. Most Dashers do better on the standard rate: 72.5 cents a mile before 1 July 2026 and 76 cents from 1 July. Parking fees and tolls for deliveries can be added on top."),
   ("Do I have to pay quarterly taxes for DoorDash?",
    "You generally have to if you expect to owe $1,000 or more for 2026 after withholding and credits. A Dasher with $18,000 of pay and no other job can owe about $1,313 in self-employment tax alone, which crosses that line. There is an exception: no 2026 estimated tax is required if you were a US citizen or resident for all of 2025 and had no tax liability for 2025."),
   ("When does DoorDash send the 1099 for 2026?",
    "By 31 January 2027, in the Dasher app under Earnings, View payout details, then Tax documents. If you opt out of electronic delivery by 10 January it comes by post, postmarked by 31 January. DoorDash also emails an on-delivery mileage estimate by 28 February. It counts only on-delivery miles, so it is not a full record of business driving."),
 ],
 "sources": [
   ("DoorDash: Dasher Guide to Taxes ($2,000 1099-NEC for 2026, dates, no withholding)", _DD_TAX),
   ("IRS Topic 554: Self-employment tax ($400, 92.35%, half deductible)", _IRS_554),
   ("IRS: 2026 Form 1040-ES (due dates, $184,500 wage base, $16,100 standard deduction, 2026 tax rates)", _IRS_ES),
   ("IRS: Estimated taxes ($1,000 rule, safe harbor)", _IRS_EST),
   ("IRS: Standard mileage rates (72.5 cents to 30 June 2026, 76 cents from 1 July)", _IRS_RATES),
   ("IRS Publication 463: what the standard mileage rate covers, parking and tolls", _IRS_P463),
   ("IRS Publication 334: ordinary and necessary business expenses", _IRS_P334),
   ("IRS FS-2026-07: what gig economy workers should know (tips deduction)", _IRS_GIG),
 ],
 "related": ["delivery-driver-mileage-deduction", "forgot-to-track-doordash-miles", "schedule-c-expense-categories"],
 "body": """
<p>DoorDash taxes come down to one fact: DoorDash's own help page says it <em>"does not automatically withhold taxes from independent contractors."</em> No income tax, no Social Security, no Medicare. You are a small business, and in April you settle the whole year at once. This guide walks through it from the Dasher's seat, in the order you will meet it, then works out a full 2026 return for a Dasher who made $18,000.</p>

<h2>Step 1: the form DoorDash sends you</h2>

<p>For 2026 the threshold moved. DoorDash, checked 6 December 2026: <em>"If you earned $2,000 or more between January 1 and December 31, 2026, on the DoorDash platform, you'll receive a Form 1099-NEC via the Dasher app. (For the 2025 tax year and earlier, the reporting threshold was $600.)"</em> It is the only tax form DoorDash sends Dashers. Not a W-2, and not a 1099-K.</p>

<table class="facts">
  <thead><tr><th>What</th><th>When, for the 2026 tax year</th></tr></thead>
  <tbody>
    <tr><td>Confirm your address in the Dasher app</td><td>By 31 December 2026</td></tr>
    <tr><td>Opt out of electronic delivery to get it by post</td><td>By 10 January 2027</td></tr>
    <tr><td>1099-NEC in the app (Earnings, View payout details, Tax documents)</td><td>By 31 January 2027</td></tr>
    <tr><td>On-delivery mileage estimate email</td><td>By 28 February 2027</td></tr>
    <tr><td>File your return, or extend</td><td>15 April 2027</td></tr>
  </tbody>
</table>

<p>Three details catch people. Earnings are counted <em>"based on the date the earnings were deposited"</em>, not the date you dashed, so a late December shift paid in January belongs to next year's form. Reimbursements for orders you paid out of pocket are generally not in the 1099 total. And if you earned under $2,000 you can still opt in under Tax Statement Preferences. That matters for the new tips deduction, because the IRS says self-employed workers' tips <em>"must be reported on Form 1099-MISC, 1099-NEC, or 1099-K to be eligible."</em></p>

<p>No form does not mean no tax. Income is taxable whether or not a 1099 arrives, so keep your own record of payouts.</p>

<h2>Step 2: Schedule C, your profit</h2>

<p>The 1099-NEC total is your gross receipts. It goes on line 1 of <a href="/posts/schedule-c-expense-categories.html">Schedule C, where each expense has its own line</a>. Your costs come off it, and what is left is net profit. Every later number on this page is worked out from profit, not from your payouts.</p>

<p>The expense that matters most is the car, and it has its own guide: <a href="/posts/delivery-driver-mileage-deduction.html">the delivery driver mileage deduction</a> covers which miles count, what each app's mileage number misses, and the log you need. In short, 2026 has two rates: 72.5 cents a mile to 30 June and 76 cents from 1 July, set out in <a href="/posts/irs-mileage-rate-2026.html">the 2026 IRS mileage rate guide</a>. Our <a href="/tools/mileage-deduction-calculator/">mileage deduction calculator</a> splits your miles across the two.</p>

<h2>What can I write off as a DoorDash driver?</h2>

<p>The test in Publication 334 is short: <em>"To be deductible, a business expense must be both ordinary and necessary."</em> For a Dasher that usually means:</p>

<ul>
  <li><strong>Car:</strong> the standard mileage rate, or actual expenses. Not both. <a href="/posts/standard-mileage-rate-vs-actual-expenses.html">Standard rate or actual expenses</a> shows which wins for your car.</li>
  <li><strong>Parking and tolls:</strong> Publication 463 says <em>"In addition to using the standard mileage rate, you can deduct any business-related parking fees and tolls."</em></li>
  <li><strong>Phone:</strong> the business share of the phone and plan. If half your phone use is the Dasher app, half the cost.</li>
  <li><strong>Delivery gear:</strong> hot bags, a drink carrier, a phone mount, a car charger.</li>
  <li><strong>Fees:</strong> anything a platform charges you, and tax software used for the business.</li>
</ul>

<p>Gas is the one people get wrong. On the standard rate, Publication 463 lists what you <em>"can't deduct"</em>: <em>"depreciation, lease payments, maintenance and repairs, gasoline (including gasoline taxes), oil, insurance, or vehicle registration fees."</em> The rate already pays for them. Fuel receipts only matter if you use actual expenses. <a href="/posts/do-you-need-receipts-for-tax-deductions.html">Which receipts you actually need</a> covers the rest, and <a href="/posts/how-long-to-keep-receipts.html">how long to keep them</a> covers the clock.</p>

<h2>Step 3: self-employment tax</h2>

<p>This is the part that surprises new Dashers. IRS Topic 554: <em>"You usually must pay self-employment tax if you had net earnings from self-employment of $400 or more. Generally, the amount subject to self-employment tax is 92.35% of your net earnings from self-employment."</em> The rate is 15.3%: 12.4% for Social Security, on earnings up to $184,500 in 2026, and 2.9% for Medicare on all of it. You figure it on Schedule SE, and half of it comes off your income on Schedule 1.</p>

<p>15.3% of 92.35% is 14.13%. So every $100 of profit carries about $14.13 of self-employment tax, even in a year when you owe no income tax at all.</p>

<h2>A full 2026 DoorDash tax example: $18,000 of pay</h2>

<p>Take an example Dasher: single, and she dashes by car. In 2026 her 1099-NEC shows $18,000. She logs 11,000 business miles: 5,000 before 1 July and 6,000 after. Her phone plan is $60 a month and half its use is the app. She buys a $40 hot bag and pays $120 in parking and tolls on deliveries.</p>

<table class="facts">
  <thead><tr><th>Line</th><th>Working</th><th>Amount</th></tr></thead>
  <tbody>
    <tr><td>Gross receipts</td><td>From the 1099-NEC</td><td>$18,000.00</td></tr>
    <tr><td>Mileage, January to June</td><td>5,000 × $0.725</td><td>$3,625.00</td></tr>
    <tr><td>Mileage, July to December</td><td>6,000 × $0.76</td><td>$4,560.00</td></tr>
    <tr><td>Phone, hot bag, parking and tolls</td><td>$360 + $40 + $120</td><td>$520.00</td></tr>
    <tr><td><strong>Net profit (Schedule C)</strong></td><td>$18,000 − $8,185 − $520</td><td><strong>$9,295.00</strong></td></tr>
    <tr><td>Earnings subject to SE tax</td><td>$9,295 × 92.35%</td><td>$8,583.93</td></tr>
    <tr><td><strong>Self-employment tax</strong></td><td>$8,583.93 × 15.3%</td><td><strong>$1,313.34</strong></td></tr>
    <tr><td>Half of SE tax, deducted</td><td>$1,313.34 ÷ 2</td><td>$656.67</td></tr>
    <tr><td>Adjusted gross income</td><td>$9,295 − $656.67</td><td>$8,638.33</td></tr>
    <tr><td>Taxable income</td><td>Below the $16,100 standard deduction</td><td>$0</td></tr>
    <tr><td><strong>Total federal tax</strong></td><td>SE tax only</td><td><strong>$1,313.34</strong></td></tr>
  </tbody>
</table>

<p>Without the mileage log her profit would be $17,480 and her self-employment tax about $2,470. The mileage log is worth about $1,156 in self-employment tax alone, before any income tax.</p>

<p>Now give the same Dasher a $30,000 W-2 job as well, with its own withholding. The dashing profit now lands on top of income that has already used her standard deduction. After half her SE tax and a 20% qualified business income deduction of $1,727.67, the extra taxable income is $6,910.66, taxed at 12%. That adds $829.28 of income tax, so dashing costs her <strong>$2,142.62</strong> in federal tax: 11.9% of her gross pay, 23% of her profit. Nothing withheld from the W-2 covers it unless she changes her W-4.</p>

""" + charts.figure(_CHART, _H, "DoorDash taxes 2026 chart: $18,000 gross, $8,185 mileage deduction, $9,295 profit, $1,313 self-employment tax",
                    "The same $18,000 of DoorDash pay: about $1,313 of federal tax if dashing is all she does, about $2,143 with a $30,000 W-2 job as well.") + """

<!--cta-->

<h2>How much to set aside for DoorDash taxes</h2>

<p>A flat percentage of payouts is the wrong tool, because your profit share depends on how far you drive for each dollar. Set aside a share of <em>profit</em>. Federal only, per $100 of profit:</p>

<table class="facts">
  <thead><tr><th>Your situation</th><th>SE tax</th><th>Income tax</th><th>Set aside</th></tr></thead>
  <tbody>
    <tr><td>Dashing only, profit under the $16,100 standard deduction</td><td>$14.13</td><td>$0</td><td><strong>$14.13</strong></td></tr>
    <tr><td>Other income already fills the 10% bracket</td><td>$14.13</td><td>$7.43</td><td><strong>$21.56</strong></td></tr>
    <tr><td>12% bracket (single, taxable income $12,400 to $50,400)</td><td>$14.13</td><td>$8.92</td><td><strong>$23.05</strong></td></tr>
    <tr><td>22% bracket (single, $50,400 to $105,700)</td><td>$14.13</td><td>$16.36</td><td><strong>$30.49</strong></td></tr>
  </tbody>
</table>

<p>The income tax column takes off half the SE tax and the 20% QBI deduction first, which is why it is less than the bracket rate. Add your state's income tax on top. To turn this into payouts, estimate your profit share once: the example Dasher keeps $9,295 of $18,000, about 52%, so $14.13 of every $100 of profit is about $7.30 of every $100 she is paid. Our <a href="/tools/quarterly-estimated-tax-calculator/">quarterly estimated tax calculator</a> runs it with your own numbers.</p>

<h2>Do I have to pay quarterly taxes for DoorDash?</h2>

<p>Probably. The IRS says individuals <em>"generally have to make estimated tax payments if they expect to owe tax of $1,000 or more when their return is filed."</em> The example Dasher owes $1,313 with no other job, so she crosses it. The 2026 dates, from Form 1040-ES:</p>

<ul>
  <li>15 April 2026, 15 June 2026, 15 September 2026, and <strong>15 January 2027</strong>.</li>
  <li>You can skip the January payment if you file your 2026 return by 1 February 2027 and pay the whole balance with it.</li>
  <li>No 2026 estimated tax is required if you were a US citizen or resident for all of 2025 and had no tax liability for 2025: your total tax was zero, or you did not have to file.</li>
</ul>

<p>To avoid the penalty you generally need to have paid at least 90% of this year's tax or 100% of last year's, whichever is smaller. <a href="/posts/estimated-tax-due-dates-2026.html">The 2026 estimated tax due dates</a> has the periods and how to pay. If you started dashing in the autumn, a single January payment covering the year so far is better than nothing.</p>

<h2>How to file taxes as a DoorDash driver, in order</h2>

<ol>
  <li>Download the 1099-NEC from the Dasher app after 31 January. Add any other platforms' forms.</li>
  <li>Total the business miles from your log, split at 1 July. If you skipped months, <a href="/posts/forgot-to-track-doordash-miles.html">rebuilding missed DoorDash miles</a> shows what can be reconstructed honestly.</li>
  <li>Total phone, gear, parking and tolls, with receipts.</li>
  <li>Schedule C: gross receipts, car expenses, other expenses, net profit. Answer the vehicle questions in Part IV.</li>
  <li>Schedule SE: self-employment tax. Half goes to Schedule 1.</li>
  <li>Form 1040: subtract the standard deduction and the QBI deduction, add SE tax, subtract the estimated payments you made.</li>
</ol>

<p>Then keep the log, the 1099 and the receipts together. Mileage is the line most often questioned, and <a href="/posts/irs-mileage-log-requirements.html">what the IRS wants in a mileage log</a> is the checklist.</p>
""",
}
