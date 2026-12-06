"""Draft: estimated tax due dates 2026 (publishes 9 Dec 2026). Facts checked 6 Dec 2026."""
import charts

_ES = "https://www.irs.gov/pub/irs-pdf/f1040es.pdf"
_P505 = "https://www.irs.gov/publications/p505"
_PEN = "https://www.irs.gov/payments/underpayment-of-estimated-tax-by-individuals-penalty"
_RATES = "https://www.irs.gov/payments/quarterly-interest-rates"
_IR144 = "https://www.irs.gov/newsroom/interest-rates-increase-for-the-first-quarter-of-2027"
_I2210 = "https://www.irs.gov/instructions/i2210"
_PAY = "https://www.irs.gov/payments"

# --- charts (numbers from the 2026 Form 1040-ES and Publication 505) -------------
_H_TIMELINE = charts.timeline(
    "estimated-tax-due-dates-2026-timeline",
    "Estimated tax due dates 2026: the four federal payments",
    [("Apr 15, 2026", "Jan 1 to Mar 31\nincome"),
     ("Jun 15, 2026", "Apr 1 to May 31\nincome"),
     ("Sep 15, 2026", "Jun 1 to Aug 31\nincome"),
     ("Jan 15, 2027", "Sep 1 to Dec 31\nincome")],
    active=3,
    note="Source: 2026 Form 1040-ES and IRS Publication 505, checked 6 December 2026. The lime point is the next payment.",
)

_H_MONTHS = charts.hbars(
    "estimated-tax-payment-periods-2026-months",
    "Months of income each 2026 estimated tax payment covers",
    [("1st, due Apr 15, 2026", 3), ("2nd, due Jun 15, 2026", 2),
     ("3rd, due Sep 15, 2026", 3), ("4th, due Jan 15, 2027", 4)],
    unit_fmt=lambda v: f"{v:.0f} months",
    note="The four periods are uneven: 3, 2, 3 and 4 months. Source: IRS Publication 505 (2026).",
    highlight=3,
)

_H_CATCHUP = charts.hbars(
    "estimated-tax-catch-up-penalty-2026",
    "Penalty for a missed 2026 year, by the day you catch up",
    [("Pay it all Dec 15, 2026", 161.84), ("Pay it all Jan 15, 2027", 193.71),
     ("File and pay Feb 1, 2027", 212.38), ("Pay with return Apr 15, 2027", 325.56)],
    unit_fmt=lambda v: f"${v:,.2f}",
    note="Four missed $1,671.06 installments, IRS underpayment rates 6% to 8%, same driver as in the text.",
    highlight=0,
)

DRAFT = {
 "publish_on": "2026-12-09",
 "link_from": ["delivery-driver-mileage-deduction", "schedule-c-expense-categories", "forgot-to-track-doordash-miles"],
 "out": "posts/estimated-tax-due-dates-2026.html",
 "slug": "estimated-tax-due-dates-2026",
 "seo_title": "Estimated Tax Due Dates 2026: The Jan 15 Payment",
 "meta": "Estimated tax due dates 2026: April 15, June 15, Sept 15 and Jan 15, 2027, the uneven periods, the Feb 1 file-early option, how to pay and how to catch up.",
 "title": "Estimated tax due dates 2026, and what to do before January 15",
 "description": "The four 2026 federal estimated tax due dates with the income period each one covers, the February 1 file-early alternative to the January payment, how to pay online, and a worked example of catching up on missed payments.",
 "dek": "Three of the four 2026 payments have passed. Here is what each date covered, what the January 15 payment is for, the one way to skip it, and what catching up now costs in dollars.",
 "topic": "Taxes",
 "date_iso": "2026-12-09", "updated": "2026-12-09",
 "og": "og-estimated-tax-due-dates-2026.png",
 "cta": "drivesnap",
 "cta_title": "Your estimate starts with your profit, and miles cut it.",
 "cta_text": "Every business mile you can prove lowers the profit your estimated tax is worked out on. DriveSnap detects drives on its own, you mark each one business or personal with a swipe, and the year-end report and CSV export give you the total. Tracking is free and has no drive cap.",
 "checked": (f'Checked against the <a href="{_ES}">2026 Form 1040-ES</a>, <a href="{_P505}">Publication 505 (2026)</a>, '
             f'the <a href="{_RATES}">IRS quarterly interest rates page</a> and <a href="{_IR144}">IR-2026-144</a> on 6 December 2026.'),
 "takeaways": [
   "The estimated tax due dates for 2026 are <strong>April 15, June 15 and September 15, 2026, and January 15, 2027</strong>. None falls on a weekend or holiday, so none moves.",
   "The periods are uneven: the payments cover <strong>3, 2, 3 and 4 months</strong> of income. The January payment covers September to December.",
   "You can skip the January 15 payment if you <strong>file your 2026 return by February 1, 2027 and pay the whole balance</strong> with it.",
   "Missed the first three? Pay now. The penalty is interest that runs per payment, per day, and stops on the day you pay. In our example, paying in December instead of April halves it.",
   "The 2027 Form 1040-ES was not out on 6 December 2026, so the 2027 dates are not yet official.",
 ],
 "faq": [
   ("Do I have to make the January 15, 2027 estimated tax payment?",
    "Only if you will not file early. The 2026 Form 1040-ES says: \"You don't have to make the payment due January 15, 2027, if you file your 2026 tax return by February 1, 2027, and pay the entire balance due with your return.\" Filing early only covers the January payment. Any penalty for missing April, June or September still runs up to the day you file and pay."),
   ("Can I pay all my estimated taxes at once?",
    "Yes, early. Publication 505 lists paying all of your estimated tax by the due date of your first payment as one of your options. Paying it all at the end of the year is different: each payment is due by its own date, so a single payment in December or January still leaves a penalty on the earlier quarters for the days they were unpaid."),
   ("What happens if I miss a quarterly estimated tax payment?",
    "You may owe the underpayment penalty, which is interest on the missed amount at the IRS underpayment rate, counted in days from that payment's due date to the day you pay. The rate was 7% for most of 2026 and is 8% from 1 January 2027. Pay as soon as you can: a payment goes to the oldest missed installment first, and the clock stops on what you pay."),
   ("How do I pay estimated taxes online?",
    "The 2026 Form 1040-ES lists your IRS Online Account, IRS Direct Pay from a checking or savings account at no cost, EFTPS (free, but you must enroll), a debit card, credit card or digital wallet through a provider that charges a fee, and electronic funds withdrawal when you e-file. All of them start at IRS.gov/Payments."),
   ("Where do I get Form 1040-ES for 2026?",
    "From irs.gov/pub/irs-pdf/f1040es.pdf. It holds the 2026 Estimated Tax Worksheet, the 2026 tax rate schedules, the standard deductions ($16,100 single, $32,200 married filing jointly, $24,150 head of household) and four payment vouchers. You only need a voucher if you pay by check or money order. Paying online needs no form at all."),
 ],
 "sources": [
   ("IRS: Form 1040-ES (2026), Estimated Tax for Individuals", _ES),
   ("IRS Publication 505 (2026): Tax Withholding and Estimated Tax, chapter 2", _P505),
   ("IRS: Underpayment of estimated tax by individuals penalty", _PEN),
   ("IRS: Quarterly interest rates (2026)", _RATES),
   ("IRS News Release IR-2026-144: interest rates increase for the first quarter of 2027", _IR144),
   ("IRS: Instructions for Form 2210 (2025)", _I2210),
   ("IRS: Payments", _PAY),
 ],
 "related": ["delivery-driver-mileage-deduction", "schedule-c-expense-categories", "irs-mileage-rate-2026"],
 "body": """
<p>Estimated tax due dates 2026, in one line: April 15, June 15 and September 15, 2026, then January 15, 2027. It is December, so three have passed and one is left. This guide covers what each payment was for, the January payment and the one way to skip it, how to pay online, and what it costs to catch up if you paid nothing so far. The numbers are from the 2026 Form 1040-ES and Publication 505, checked on 6 December 2026.</p>

<h2>The four estimated tax due dates for 2026</h2>

<p>The year is split into four payment periods, and each has its own due date. Publication 505 sets them out like this:</p>

<table class="facts">
  <thead><tr><th>Payment</th><th>Income earned</th><th>Months</th><th>Due date</th><th>Day of the week</th></tr></thead>
  <tbody>
    <tr><td>1st</td><td>January 1 to March 31, 2026</td><td>3</td><td>April 15, 2026</td><td>Wednesday</td></tr>
    <tr><td>2nd</td><td>April 1 to May 31, 2026</td><td>2</td><td>June 15, 2026</td><td>Monday</td></tr>
    <tr><td>3rd</td><td>June 1 to August 31, 2026</td><td>3</td><td>September 15, 2026</td><td>Tuesday</td></tr>
    <tr><td><strong>4th</strong></td><td><strong>September 1 to December 31, 2026</strong></td><td><strong>4</strong></td><td><strong>January 15, 2027</strong></td><td><strong>Friday</strong></td></tr>
  </tbody>
</table>

""" + charts.figure("estimated-tax-due-dates-2026-timeline", _H_TIMELINE,
                    "Timeline of the estimated tax due dates 2026: April 15, June 15, September 15, 2026 and January 15, 2027",
                    "The four federal estimated tax due dates for 2026, with the income period each payment covers.") + """

<p>Every date lands on a weekday this year. That matters because of the Saturday, Sunday, holiday rule in Publication 505: <em>"If the due date for an estimated tax payment falls on a Saturday, Sunday, or legal holiday, the payment will be on time if you make it on the next day that isn't a Saturday, Sunday, or a holiday."</em> In 2026 no date needed it. A calendar that shows June 16 for the second payment is wrong for 2026.</p>

<p>These are federal dates. States that tax income set their own, and some differ, so check your state's revenue department as well.</p>

<h2>Why the quarterly tax due dates are not every three months</h2>

<p>People call them quarterly taxes, but the periods are not quarters. The second payment covers two months. The fourth covers four.</p>

""" + charts.figure("estimated-tax-payment-periods-2026-months", _H_MONTHS,
                    "Bar chart of how many months of income each 2026 estimated tax payment covers: 3, 2, 3 and 4",
                    "The 2026 payment periods run 3, 2, 3 and 4 months, so equal payments do not match equal months.") + """

<p>For a steady earner this makes no difference. The 1040-ES worksheet still splits the required annual payment into four equal parts, and paying a quarter of it on each date avoids the penalty. It matters when your income is lumpy. A driver who earns most of the year's money in November and December has the four-month period working for them. Someone with a big summer has the short June period working against them. For uneven income the IRS lets you match payments to when the money came in, using the annualized income installment method on Form 2210, Schedule AI.</p>

<h2>The next one: January 15, 2027, or file by February 1</h2>

<p>The fourth payment covers September 1 to December 31, 2026, and is due on Friday, January 15, 2027. There is one way to skip it. The 2026 Form 1040-ES: <em>"You don't have to make the payment due January 15, 2027, if you file your 2026 tax return by February 1, 2027, and pay the entire balance due with your return."</em></p>

<p>Publication 505 says January 31, 2027 for the same rule. January 31 is a Sunday, so the weekend rule moves it to Monday, February 1, which is the date the form prints. Either way, the conditions are the same: the whole return filed, and the whole balance paid, by then.</p>

<p>This suits a gig worker who has every 1099 by the end of January and a clean mileage total. It does not suit anyone waiting on a late form. Note what it does not do. Publication 505's example: you pay no estimated tax, then file and pay on January 26, 2027. The fourth payment counts as on time, <em>"However, you may owe a penalty for not making the first three estimated tax payments, if required."</em> That penalty is figured up to the day you file and pay.</p>

<h2>How to pay estimated taxes online, and by mail</h2>

<p>The 2026 Form 1040-ES lists these methods, and all of the online ones start at IRS.gov/Payments:</p>

<table class="facts">
  <thead><tr><th>Method</th><th>Cost</th><th>Good to know</th></tr></thead>
  <tbody>
    <tr><td>IRS Online Account</td><td>Free</td><td>Pay estimated tax and see your payment history in one place.</td></tr>
    <tr><td>IRS Direct Pay</td><td>Free</td><td>From a checking or savings account. No enrollment.</td></tr>
    <tr><td>EFTPS</td><td>Free</td><td>Online or by phone, but you must enroll first, so not for a payment due tomorrow.</td></tr>
    <tr><td>Debit card, credit card, digital wallet</td><td>Provider fee</td><td>The form: <em>"A fee is charged by these service providers."</em></td></tr>
    <tr><td>Electronic funds withdrawal</td><td>Free</td><td>Only when you e-file a return, so it fits the February 1 route.</td></tr>
    <tr><td>Check or money order with a voucher</td><td>Postage</td><td>Payable to "United States Treasury", with the 2026 voucher for that payment.</td></tr>
  </tbody>
</table>

<p>If you mail it, read the new caution in the 2026 form. A postmark counts as the payment date, but <em>"the postmarked date of a return/payment is the date the return is processed at a facility. This date may or may not be the date you drop your payment off in the mailbox."</em> A check posted on January 15 may carry a later postmark. Pay online for the January payment if you can.</p>

<p>You can also make more than four payments. The form allows it, as long as the total paid in each period is at least what that period required.</p>

<!--cta-->

<h2>Missed the earlier payments? What catching up costs</h2>

<p>The penalty for missing a payment is not a flat fine. The Form 1040-ES puts it plainly: <em>"The penalty is imposed on each underpayment for the number of days it remains unpaid."</em> The rate is the IRS underpayment rate. On the <a href="{RATES}">quarterly rates page</a> that was 7% for January to March 2026, 6% for April to June, 7% for July to September and 7% for October to December. IR-2026-144 raises it to 8% from January 1, 2027.</p>

<p>Take a single delivery driver with $40,000 of net profit for 2026, after her <a href="/posts/delivery-driver-mileage-deduction.html">mileage deduction</a>, no other income and no withholding. Using the 2026 Form 1040-ES figures, her self-employment tax is $5,651.82 ($40,000 × 92.35% × 15.3%) and her income tax, after the $16,100 standard deduction, half the SE tax and the qualified business income deduction, is $1,775.11. Total tax: $7,426.93. Ninety percent of that is $6,684.24, so each of the four required payments is $1,671.06. She has paid nothing.</p>

<table class="facts">
  <thead><tr><th>What she does</th><th>Estimated penalty</th></tr></thead>
  <tbody>
    <tr><td>Pays all four installments, $6,684.24, on December 15, 2026</td><td><strong>$161.84</strong></td></tr>
    <tr><td>Pays all four on January 15, 2027</td><td>$193.71</td></tr>
    <tr><td>Files and pays everything on February 1, 2027</td><td>$212.38</td></tr>
    <tr><td>Pays with the return on April 15, 2027</td><td>$325.56</td></tr>
  </tbody>
</table>

""" + charts.figure("estimated-tax-catch-up-penalty-2026", _H_CATCHUP,
                    "Chart of the estimated tax penalty for a missed 2026 year, from $161.84 if paid in December to $325.56 if paid in April",
                    "Same driver, same tax, four catch-up dates. Each day a payment stays unpaid adds interest.") + """

<p>We worked these the way the Form 2210 penalty worksheet does: each missed installment, times the days it stayed unpaid in each rate period, divided by 365, times that period's rate. The 2026 worksheet is not out yet, so treat the cents as an estimate. The shape will not change. Paying in December roughly halves what waiting until April costs.</p>

<p>Two rules help when you catch up. The Form 2210 instructions say <em>"Your payments are applied first to any underpayment balance on an earlier installment even if you designate a payment for a later period."</em> So a catch-up payment stops the oldest, most expensive clock first. And you do not have to work the penalty out: the IRS will figure it and send a bill if you leave the line blank. The <a href="/tools/quarterly-estimated-tax-calculator/">2026 quarterly estimated tax calculator</a> gives your own four amounts with the self-employment tax and the safe harbor built in.</p>

<h2>Who has to pay, and how much each time</h2>

<p>The 2026 Form 1040-ES says you generally must pay estimated tax if you expect to owe at least $1,000 after withholding and refundable credits, and your withholding and credits will be less than the smaller of 90% of your 2026 tax or 100% of your 2025 tax. If your 2025 adjusted gross income was over $150,000, or $75,000 if married filing separately, that 100% becomes 110%. If you had no tax liability for the full 12 months of 2025 and were a U.S. citizen or resident all year, you do not have to pay at all.</p>

<p>For most 1099 workers the size of the payment comes down to profit, and profit comes down to records. Business miles are usually the biggest deduction a driver has, at 72.5 cents a mile to June 30 and 76 cents from July 1 (<a href="/posts/irs-mileage-rate-2026.html">the 2026 rate change explained</a>), and the rest are the <a href="/posts/schedule-c-expense-categories.html">Schedule C expense lines</a> you can back with receipts. If you lost track of miles this year, <a href="/posts/forgot-to-track-doordash-miles.html">how to rebuild a mileage log</a> covers what the IRS accepts.</p>

<h2>What about the 2027 estimated tax due dates?</h2>

<p>On 6 December 2026 the IRS had not published the 2027 Form 1040-ES, which is where the official dates appear. The general pattern in Publication 505 is April 15, June 15 and September 15, then January 15 of the next year, with the weekend rule on top. We will add the 2027 dates here once the form is out. Until then, the payment that matters is the one on January 15, 2027.</p>
""".replace("{RATES}", _RATES),
}
