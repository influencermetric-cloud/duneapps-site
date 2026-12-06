"""Draft: what happens if you don't pay quarterly taxes (publishes 14 Dec 2026). Facts checked 6 Dec 2026."""
import charts

_ES = "https://www.irs.gov/pub/irs-pdf/f1040es.pdf"
_P505 = "https://www.irs.gov/publications/p505"
_PEN = "https://www.irs.gov/payments/underpayment-of-estimated-tax-by-individuals-penalty"
_RATES = "https://www.irs.gov/payments/quarterly-interest-rates"
_IR144 = "https://www.irs.gov/newsroom/interest-rates-increase-for-the-first-quarter-of-2027"
_I2210 = "https://www.irs.gov/instructions/i2210"
_FTA = "https://www.irs.gov/payments/penalty-relief-due-to-first-time-abate-or-other-administrative-waiver"
_FTP = "https://www.irs.gov/payments/failure-to-pay-penalty"

# --- charts -----------------------------------------------------------------------
_H_RATES = charts.columns(
    "underpayment-penalty-rate-2026-by-quarter",
    "Underpayment penalty rate 2026, by quarter",
    ["Jan to Mar 2026", "Apr to Jun 2026", "Jul to Sep 2026", "Oct to Dec 2026", "Jan to Mar 2027"],
    [("Annual rate, individuals", charts.TEAL, [7, 6, 7, 7, 8])],
    unit_fmt=lambda v: f"{v:.0f}%",
    note="Source: IRS quarterly interest rates page and IR-2026-144, checked 6 December 2026.",
)

_H_PENALTY = charts.hbars(
    "underpayment-penalty-2026-example-by-installment",
    "Underpayment penalty on each missed 2026 payment",
    [("1st, due Apr 15, 2026", 118.30), ("2nd, due Jun 15, 2026", 101.55),
     ("3rd, due Sep 15, 2026", 72.75), ("4th, due Jan 15, 2027", 32.96)],
    unit_fmt=lambda v: f"${v:,.2f}",
    note="$1,671.06 missed each time, all paid April 15, 2027. Total $325.56.",
    highlight=0,
)

_EX_ROWS = [
    ("1st, April 15, 2026", "$20.88", "$29.48", "$29.48", "$38.46", "$118.30"),
    ("2nd, June 15, 2026", "$4.12", "$29.48", "$29.48", "$38.46", "$101.55"),
    ("3rd, September 15, 2026", "", "$4.81", "$29.48", "$38.46", "$72.75"),
    ("4th, January 15, 2027", "", "", "", "$32.96", "$32.96"),
]


def _ex_table():
    head = ("<thead><tr><th>Missed payment</th><th>Apr 16 to Jun 30, 6%</th><th>Jul 1 to Sep 30, 7%</th>"
            "<th>Oct 1 to Dec 31, 7%</th><th>Jan 1 to Apr 15, 2027, 8%</th><th>Penalty</th></tr></thead>")
    rows = "".join("<tr>" + "".join(f"<td>{c or 'not yet due'}</td>" for c in r[:-1]) + f"<td><strong>{r[-1]}</strong></td></tr>"
                   for r in _EX_ROWS)
    rows += '<tr><td><strong>Total</strong></td><td></td><td></td><td></td><td></td><td><strong>$325.56</strong></td></tr>'
    return f'<table class="facts">{head}<tbody>{rows}</tbody></table>'


DRAFT = {
 "publish_on": "2026-12-14",
 "link_from": ["estimated-tax-due-dates-2026", "delivery-driver-mileage-deduction", "schedule-c-expense-categories"],
 "out": "posts/what-happens-if-you-dont-pay-quarterly-taxes.html",
 "slug": "what-happens-if-you-dont-pay-quarterly-taxes",
 "seo_title": "What Happens If You Don't Pay Quarterly Taxes (2026)",
 "meta": "What happens if you don't pay quarterly taxes: the 2026 underpayment penalty rates, how the IRS counts it by the day, a worked example and the safe harbor.",
 "title": "What happens if you don't pay quarterly taxes: the 2026 penalty, worked out",
 "description": "The underpayment penalty explained with the 2026 IRS rates, the Form 2210 method, a full worked example for a gig driver who paid nothing, the safe harbor rules, the annualized income method and the waivers that exist.",
 "dek": "No letter arrives in June and nobody freezes your account. What happens is quieter: interest, counted by the day on each payment you skipped. Here is the exact maths for 2026, and how to make it small or zero.",
 "topic": "Taxes",
 "date_iso": "2026-12-14", "updated": "2026-12-14",
 "og": "og-what-happens-if-you-dont-pay-quarterly-taxes.png",
 "cta": "receiptsnap",
 "cta_title": "Smaller profit, smaller estimate, smaller penalty.",
 "cta_text": "Every expense you can prove comes off the profit your estimated tax and any penalty are worked out on. Receipt Snap reads the merchant, date, total and tax from a photo on your iPhone and keeps the record there. 15 free scans a month, nothing uploaded.",
 "checked": (f'Checked against the <a href="{_PEN}">IRS underpayment penalty page</a>, the <a href="{_RATES}">quarterly interest rates page</a>, '
             f'<a href="{_IR144}">IR-2026-144</a>, the <a href="{_I2210}">Form 2210 instructions</a> and the <a href="{_ES}">2026 Form 1040-ES</a> on 6 December 2026.'),
 "takeaways": [
   "If you don't pay quarterly taxes you owe, the IRS charges the <strong>underpayment penalty</strong>: interest on each missed payment, by the day, from its due date until you pay or until April 15.",
   "The rate for 2026 was <strong>7%, 6%, 7% and 7%</strong> by quarter, and it is <strong>8%</strong> from January 1, 2027.",
   "A single gig driver with $40,000 of 2026 profit who paid nothing owes about <strong>$326</strong> in penalty if she pays everything on April 15, 2027. Paying in December cuts it to about $162.",
   "No penalty if you owe under $1,000, or paid the smaller of 90% of this year's tax or 100% of last year's (110% if last year's AGI was over $150,000).",
   "First Time Abate does not cover it, and reasonable cause generally does not either. The waivers that exist are narrow: casualty, disaster, unusual circumstances, or retirement after 62 or disability.",
 ],
 "faq": [
   ("Is there a penalty for not paying quarterly taxes?",
    "Yes, if you were required to pay. The 2026 Form 1040-ES says you generally must pay estimated tax if you expect to owe at least $1,000 after withholding and refundable credits, and your withholding and credits will be less than the smaller of 90% of your 2026 tax or 100% of your 2025 tax. If you were required and did not pay, the underpayment penalty applies, even if you pay everything with your return and even if you get a refund."),
   ("What is the underpayment penalty rate for 2026?",
    "It follows the IRS underpayment interest rate, which changes each quarter. For individuals in 2026 it was 7% for January to March, 6% for April to June, 7% for July to September and 7% for October to December. IR-2026-144 sets 8% for January 1 to March 31, 2027, the period in which the last stretch of any 2026 penalty is counted."),
   ("How do I calculate the underpayment penalty?",
    "For each missed payment, multiply the amount by the days it stayed unpaid in each rate period, divide by 365, and multiply by that period's rate. Add the pieces. This is the Form 2210 penalty worksheet. You do not have to do it: the Form 2210 instructions say the IRS will figure any penalty and send you a bill if you leave the penalty line on your return blank."),
   ("Does first-time penalty abatement apply to the estimated tax penalty?",
    "No. The IRS page on First Time Abate lists the penalties eligible for relief as failure to file, failure to pay and failure to deposit. The estimated tax penalty is not on the list. The IRS penalty page adds that it \"generally cannot be waived due to reasonable cause\", with narrow exceptions for casualty, disaster, unusual circumstances, and retirement after 62 or disability."),
   ("What is the safe harbor for the underpayment penalty in 2026?",
    "Pay, through withholding and on-time estimated payments, at least the smaller of 90% of your 2026 tax or 100% of your 2025 tax. If your 2025 AGI was over $150,000, or $75,000 if you are married filing separately for 2026, use 110% of your 2025 tax. Owing less than $1,000 after withholding and credits also means no penalty."),
 ],
 "sources": [
   ("IRS: Underpayment of estimated tax by individuals penalty", _PEN),
   ("IRS: Quarterly interest rates (2026)", _RATES),
   ("IRS News Release IR-2026-144: interest rates increase for the first quarter of 2027", _IR144),
   ("IRS: Instructions for Form 2210 (2025), penalty worksheet, waivers and Schedule AI", _I2210),
   ("IRS: Form 1040-ES (2026), who must pay and the 2026 tax figures", _ES),
   ("IRS Publication 505 (2026): Tax Withholding and Estimated Tax", _P505),
   ("IRS: Penalty relief due to First Time Abate or other administrative waiver", _FTA),
   ("IRS: Failure to pay penalty", _FTP),
 ],
 "related": ["estimated-tax-due-dates-2026", "delivery-driver-mileage-deduction", "schedule-c-expense-categories"],
 "body": """
<p>What happens if you don't pay quarterly taxes is, for most 1099 workers, one specific charge: the underpayment of estimated tax penalty. It is not a flat fine and it is not a crime. It is interest, worked out separately on each payment you missed, for the number of days it stayed unpaid. Below are the 2026 rates, the exact method, a worked example in dollars for a driver who paid nothing all year, and the rules that make the penalty zero. Every figure was checked on irs.gov on 6 December 2026.</p>

<h2>What happens if you don't pay quarterly taxes: the short answer</h2>

<p>The IRS penalty page starts with the principle: <em>"Taxes are pay-as-you-go. This means that you need to pay most of your tax during the year, as you receive income, rather than paying at the end of the year."</em> Wages have tax withheld. Gig and freelance income does not, so the four estimated payments do that job. The <a href="/posts/estimated-tax-due-dates-2026.html">estimated tax due dates for 2026</a> were April 15, June 15 and September 15, 2026, and January 15, 2027.</p>

<p>Skip them and four things are true:</p>

<ul>
  <li><strong>Nothing happens during the year.</strong> The IRS penalty page: <em>"We send you a notice if you owe the Underpayment of Estimated Tax by Individuals Penalty."</em> That comes after you file.</li>
  <li><strong>Each payment is its own debt.</strong> The Form 2210 instructions: <em>"The penalty is figured separately for each installment due date. Therefore, you may owe the penalty for an earlier due date even if you paid enough tax later to make up the underpayment. This is true even if you're due a refund when you file your tax return."</em></li>
  <li><strong>The cost is time multiplied by a rate.</strong> The IRS counts it from <em>"The amount of the underpayment"</em>, <em>"The period when the underpayment was due and underpaid"</em> and <em>"The published quarterly interest rates for underpayments."</em></li>
  <li><strong>You still owe the tax itself in April.</strong> If you cannot pay it then, a separate penalty starts. More on that below.</li>
</ul>

<h2>The underpayment penalty rate for 2026, quarter by quarter</h2>

<p>The rate is the IRS underpayment interest rate, which for individuals is the federal short-term rate plus 3 percentage points, reset every quarter. These are the figures from the IRS quarterly interest rates page and the 24 November 2026 release for the first quarter of 2027:</p>

""" + charts.figure("underpayment-penalty-rate-2026-by-quarter", _H_RATES,
                    "Column chart of the underpayment penalty rate 2026 by quarter: 7%, 6%, 7%, 7%, then 8% from January 2027",
                    "The underpayment rate for individuals, by quarter. The 8% for early 2027 applies to the last stretch of any 2026 penalty.") + """

<p>The 2027 rate matters for 2026 taxes. A 2026 penalty keeps running into 2027 until you pay or until April 15, 2027, so the last three and a half months are charged at 8%. IR-2026-144 put it this way: <em>"For individuals, the rate for overpayments and underpayments will be 8% per year, compounded daily."</em></p>

<p>Pages that say the 2026 penalty rate is 8% have mixed up the years. The 2026 rates were 7%, 6%, 7% and 7%.</p>

<h2>How the underpayment penalty is worked out</h2>

<p>The Form 2210 penalty worksheet breaks the time after each due date into rate periods, and charges each piece at that period's rate:</p>

<blockquote><p>Missed amount × days unpaid in the rate period ÷ 365 × the rate for that period. Repeat for each period, then for each missed payment, and add.</p></blockquote>

<p>Three rules from the Form 2210 instructions shape the total:</p>

<ul>
  <li>The clock on each payment stops on the day you pay it, or at the return due date, whichever is earlier. On the 2025 worksheet the last rate period ends on April 15, 2026, and the 2026 form follows the same pattern.</li>
  <li><em>"Your payments are applied first to any underpayment balance on an earlier installment even if you designate a payment for a later period."</em> A late payment stops the oldest clock first.</li>
  <li>The required payment is normally a quarter of your required annual payment each time, unless you use the annualized income method below.</li>
</ul>

<h2>Worked example: a gig driver who paid nothing in 2026</h2>

<p>A single delivery driver has $40,000 of net profit on Schedule C for 2026, after her <a href="/posts/delivery-driver-mileage-deduction.html">mileage deduction</a>. No wages, no withholding, no estimated payments. Her 2025 tax was higher than her 2026 tax, so the 90% test applies. The tax, using the 2026 Form 1040-ES figures:</p>

<table class="facts">
  <thead><tr><th>Step</th><th>Amount</th></tr></thead>
  <tbody>
    <tr><td>Self-employment tax: $40,000 × 92.35% × 15.3%</td><td>$5,651.82</td></tr>
    <tr><td>Adjusted gross income: $40,000 less half the SE tax ($2,825.91)</td><td>$37,174.09</td></tr>
    <tr><td>Less the 2026 standard deduction, single</td><td>$16,100.00</td></tr>
    <tr><td>Less the qualified business income deduction, 20% of $21,074.09</td><td>$4,214.82</td></tr>
    <tr><td>Taxable income</td><td>$16,859.27</td></tr>
    <tr><td>Income tax: $1,240 + 12% of the amount over $12,400</td><td>$1,775.11</td></tr>
    <tr><td><strong>Total 2026 tax</strong></td><td><strong>$7,426.93</strong></td></tr>
    <tr><td>Required annual payment, 90%</td><td>$6,684.24</td></tr>
    <tr><td>Each of the four required payments</td><td>$1,671.06</td></tr>
  </tbody>
</table>

<p>She pays the full $7,426.93 with her return on April 15, 2027. The penalty on each missed payment, piece by piece:</p>

""" + _ex_table() + """

""" + charts.figure("underpayment-penalty-2026-example-by-installment", _H_PENALTY,
                    "Bar chart of the underpayment penalty 2026 on each missed payment: $118.30, $101.55, $72.75 and $32.96",
                    "The earliest missed payment costs the most because it stays unpaid the longest.") + """

<p>So the answer for her is $325.56: about 4.4% of her tax bill. That is real money, but it is far from the "25% penalty" people fear. Two things would change it a lot:</p>

<ul>
  <li><strong>Paying late is still worth it.</strong> If she pays all four amounts on December 15, 2026, the penalty falls to about $161.84. If she files and pays by February 1, 2027, the January payment counts as on time and the penalty on the first three is about $212.38.</li>
  <li><strong>Lower 2025 tax lowers the target.</strong> If her 2025 tax had been $3,000, the 100% rule would make her required annual payment $3,000, not $6,684.24. Four payments of $750 would have meant no penalty at all, even with $4,426.93 still to pay in April.</li>
</ul>

<p>The <a href="/tools/quarterly-estimated-tax-calculator/">quarterly estimated tax calculator</a> runs the same steps on your own numbers and shows both safe harbor targets.</p>

<!--cta-->

<h2>The underpayment penalty safe harbor</h2>

<p>You owe no penalty if any one of these is true. The rules are from the 2026 Form 1040-ES:</p>

<table class="facts">
  <thead><tr><th>Rule</th><th>What it means for 2026</th></tr></thead>
  <tbody>
    <tr><td>Under $1,000</td><td>You owe less than $1,000 after withholding and refundable credits.</td></tr>
    <tr><td>90% of this year</td><td>Withholding plus on-time payments reach 90% of your 2026 tax.</td></tr>
    <tr><td>100% of last year</td><td>They reach 100% of the tax on your 2025 return, which must cover 12 months.</td></tr>
    <tr><td>110% for higher incomes</td><td>Replaces 100% if your 2025 AGI was over $150,000, or $75,000 if married filing separately for 2026.</td></tr>
    <tr><td>No 2025 liability</td><td>You were a U.S. citizen or resident all of 2025 and your 2025 total tax was zero, or you did not have to file.</td></tr>
    <tr><td>Farming or fishing</td><td>Two-thirds of gross income from farming or fishing: 66 2/3% replaces 90%.</td></tr>
  </tbody>
</table>

<p>The prior-year rule is the one to use in a growing year, because you know the number in January. Divide last year's total tax by four and pay that on each date. You may still owe a lot in April, but no penalty.</p>

<h2>Uneven income: the annualized income installment method</h2>

<p>Equal payments assume you earn evenly. If you earned most of 2026 in the last few months, the standard method says you underpaid in April and June, when in fact you had little income then. The Form 2210 instructions allow for it: <em>"If your income varied during the year because, for example, you operated your business on a seasonal basis or had a large capital gain late in the year, you may be able to lower or eliminate the amount of one or more required installments by using the annualized income installment method."</em></p>

<p>You do this on Form 2210, Schedule AI, and attach it to your return. It needs your income for each period: January to March, January to May, January to August, and the full year. That is where dated records pay off. A mileage log with dates, and receipts with dates, let you split the year into those windows. See <a href="/posts/irs-mileage-log-requirements.html">what the IRS requires in a mileage log</a> and <a href="/posts/schedule-c-expense-categories.html">the Schedule C expense lines</a> to keep the split clean.</p>

<h2>Can the underpayment penalty be waived?</h2>

<p>Less often than most articles suggest. The IRS penalty page: <em>"While the penalty for underpayment of estimated tax generally cannot be waived due to reasonable cause, the penalty may be removed or reduced if the underpayment is the result of a casualty, local disaster, or other unusual circumstance when it would not be fair to impose the penalty."</em></p>

<p>The Form 2210 instructions list two waivers: you retired after reaching age 62 or became disabled, in the tax year or the year before, and the underpayment was due to reasonable cause; or the underpayment was due to a casualty, disaster or other unusual circumstance. For federally declared disasters the IRS applies the relief automatically. You ask for the others on Form 2210 with a statement and documents.</p>

<p>First Time Abate is not an option. The IRS page lists the penalties it covers as failure to file, failure to pay and failure to deposit. The estimated tax penalty is not among them.</p>

<h2>If you still can't pay in April</h2>

<p>The underpayment penalty stops at the return due date. If the tax is still unpaid after that, a different charge begins. The IRS failure to pay page: <em>"The failure to pay penalty is 0.5% of the unpaid taxes for each month or part of a month the tax remains unpaid. The penalty won't exceed 25% of your unpaid taxes."</em> Interest runs on top. If you filed on time and set up a payment plan, the monthly rate drops to 0.25%. File on time even if you cannot pay, and pay what you can.</p>

<h2>What to do now, in December</h2>

<ul>
  <li>Work out your 2026 profit from your records: income from every 1099 and app, less the expenses you can prove. Business miles are usually the biggest line; the <a href="/posts/irs-mileage-rate-2026.html">2026 mileage rate</a> changed on July 1.</li>
  <li>Pay what you missed now through IRS Direct Pay or your Online Account. Every day earlier makes the penalty smaller.</li>
  <li>Pay the January 15, 2027 amount on time, or plan to file and pay in full by February 1.</li>
  <li>For 2027, pay a quarter of your 2026 tax on each date, or a quarter of 110% if your 2026 AGI is over $150,000. That is the safe harbor, and you know the number as soon as your 2026 return is done.</li>
</ul>
""",
}
