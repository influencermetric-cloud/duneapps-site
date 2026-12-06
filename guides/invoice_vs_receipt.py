"""Scheduled guide: invoice vs receipt (publishes 18 Dec 2026). Research: seo/research/invoice-vs-receipt.md"""
import charts

_IRS_P463 = "https://www.irs.gov/publications/p463"
_IRS_P583 = "https://www.irs.gov/publications/p583"
_IRS_RECORDS = "https://www.irs.gov/businesses/small-businesses-self-employed/what-kind-of-records-should-i-keep"
_GOVUK = "https://www.gov.uk/invoicing-and-taking-payment-from-customers/invoices-what-they-must-include"

_CHART = "invoice-vs-receipt-sale-flow"
_H = charts.flow(
    _CHART, "Invoice vs receipt: where each one sits in a sale",
    [("1. Quote", "Before the work.\nA price offered.\nNothing is owed yet."),
     ("2. Invoice", "After the work.\nAsks for payment:\namount, terms, due date."),
     ("3. Payment", "Card, transfer, cash\nor check. The bank\nrecord proves it moved."),
     ("4. Receipt", "After payment.\nConfirms it was paid:\ndate, amount, method.")],
    note="To the buyer, the invoice is a bill. Pay at the counter and there is no invoice: payment and receipt come together.")

DRAFT = {
 "publish_on": "2026-12-18",
 "link_from": ["do-you-need-receipts-for-tax-deductions", "how-long-to-keep-receipts", "schedule-c-expense-categories"],
 "out": "posts/invoice-vs-receipt.html",
 "slug": "invoice-vs-receipt",
 "seo_title": "Invoice vs Receipt: The Difference, and Which the IRS Wants",
 "meta": "Invoice vs receipt: an invoice asks to be paid, a receipt proves you were. What each must show, where a bill fits, and what the IRS accepts as proof.",
 "title": "Invoice vs receipt: what each one is, when you issue it, and which one proves an expense",
 "description": "Invoice vs receipt, side by side: what each document is, when it is issued, what it must show in the US, UK and other countries, how a bill differs, and what IRS Publications 463 and 583 accept as proof of a business expense.",
 "dek": "An invoice asks to be paid. A receipt says you were. The difference sounds small until a client, an employer or the IRS asks for the wrong one.",
 "topic": "Invoices",
 "date_iso": "2026-12-18", "updated": "2026-12-18",
 "og": "og-invoice-vs-receipt.png",
 "cta": "paidsnap",
 "cta_title": "Send the invoice from your phone, and the receipt when it is paid.",
 "cta_text": "PaidSnap builds the invoice with your country's tax lines for 16 countries and sends it as a real PDF. Mark it paid and it offers to send a receipt. No account to make. Free plan: three documents a month.",
 "checked": (f'Checked against IRS <a href="{_IRS_P463}">Publication 463</a> and <a href="{_IRS_P583}">Publication 583</a> '
             f'and <a href="{_GOVUK}">GOV.UK: Invoices, what they must include</a> on 6 December 2026.'),
 "takeaways": [
   "<strong>Invoice:</strong> issued after the work or delivery and before payment. It asks for money: what, how much, by when.",
   "<strong>Receipt:</strong> issued after payment. It confirms money changed hands: when, how much, how paid.",
   "A <strong>bill</strong> is the same document as an invoice, seen from the buyer's side. A paid bill is not yet a receipt unless it is marked paid with the date and method.",
   "For an expense, the IRS wants evidence that shows the <strong>amount, date, place and essential character</strong>. A payment record alone is not enough; Publication 583 says to keep invoices or sales slips too.",
   "There is no federal invoice format in the US. The UK, Canada, Australia, the UAE and India each set required fields for tax invoices.",
 ],
 "faq": [
   ("Is an invoice the same as a receipt?",
    "No. An invoice is a request for payment, sent before the customer pays. A receipt is a confirmation of payment, sent after. One sale can produce both: the invoice when the work is done, the receipt when the money arrives. If the customer pays on the spot, there is usually no invoice, only a receipt."),
   ("Can an invoice be used as a receipt?",
    "Only once it shows the payment. An invoice marked paid, with the payment date and method, works as proof of payment for most purposes. An unpaid invoice proves only that someone asked for money. For an expense claim, pair the invoice with the bank or card record that shows it was paid."),
   ("What is the difference between an invoice, a receipt and a bill?",
    "The invoice and the bill are the same document: the seller calls it an invoice, the buyer calls it a bill. Both come before payment. The receipt comes after payment and confirms it. In restaurants the word bill is used for the check you get before you pay, which fits the same pattern."),
   ("Do I need an invoice or a receipt for taxes?",
    "For an expense, keep what shows what you bought and that you paid for it. Publication 463 says you generally need documentary evidence such as receipts, canceled checks or bills, and that a canceled check together with a bill from the payee ordinarily establishes the cost. Publication 583 adds that proof of payment by itself does not establish the deduction. For your own income, your invoices are the record of what you billed."),
   ("Which do I need for reimbursement, an invoice or a receipt?",
    "Usually the receipt, because a reimbursement repays money you already spent, and the receipt is what shows you spent it. Employers set their own rules, so check the expense policy. If you only have an invoice, add the card or bank record showing the payment."),
 ],
 "sources": [
   ("IRS Publication 463 (2025): documentary evidence, adequate evidence, canceled checks", _IRS_P463),
   ("IRS Publication 583 (12/2024): supporting documents, proof of payment", _IRS_P583),
   ("IRS: What kind of records should I keep", _IRS_RECORDS),
   ("GOV.UK: Invoices, what they must include", _GOVUK),
 ],
 "related": ["do-you-need-receipts-for-tax-deductions", "how-long-to-keep-receipts", "schedule-c-expense-categories"],
 "body": """
<p>Invoice vs receipt, in one line each: an invoice asks to be paid, and a receipt confirms that you were. The invoice comes after the work and before the money. The receipt comes after the money. Everything else on this page follows from that order: what each must show, which one a client or employer needs, and what the IRS accepts when you claim an expense.</p>

<h2>The difference between an invoice and a receipt</h2>

<table class="facts">
  <thead><tr><th></th><th>Invoice</th><th>Receipt</th></tr></thead>
  <tbody>
    <tr><td><strong>Purpose</strong></td><td>Requests payment</td><td>Confirms payment</td></tr>
    <tr><td><strong>When</strong></td><td>After the work or delivery, before payment</td><td>At or after payment</td></tr>
    <tr><td><strong>Who sends it</strong></td><td>The seller</td><td>The seller (or the till, card terminal or app)</td></tr>
    <tr><td><strong>Key fields</strong></td><td>Invoice number, both parties, what was supplied, amount due, due date, how to pay</td><td>Date paid, amount paid, payment method, what was bought</td></tr>
    <tr><td><strong>Money owed after it?</strong></td><td>Yes, until it is paid</td><td>No</td></tr>
    <tr><td><strong>In your books</strong></td><td>Seller: money owed to you. Buyer: money you owe</td><td>Closes the invoice</td></tr>
    <tr><td><strong>For the buyer's taxes</strong></td><td>Shows what was bought and what it cost</td><td>Shows it was paid</td></tr>
    <tr><td><strong>Country tax rules</strong></td><td>Many countries set fields for a tax invoice</td><td>Fewer rules; often enough for small purchases</td></tr>
  </tbody>
</table>

<p>A shop sale skips the invoice: you pay at the counter and get a receipt. A freelancer's job usually has both: an invoice when the work is delivered, then a receipt when the client pays. Deposits produce both early, a receipt for the deposit and an invoice for the balance.</p>

""" + charts.figure(_CHART, _H, "Invoice vs receipt diagram: quote, then invoice, then payment, then receipt",
                    "The order of documents in a sale. The invoice asks; the receipt confirms.") + """

<h2>One job, four documents: a worked example</h2>

<p>A web designer quotes a cafe $1,200 for a new menu site on 2 March. The cafe accepts and pays a $300 deposit the same day by card. The designer sends receipt R-001: $300 received on 2 March, card, deposit against quote Q-014.</p>

<p>The site goes live on 20 March. The designer sends invoice #0052: $1,200 for the work, less the $300 deposit, <strong>$900 due by 19 April</strong>, bank details at the foot. The cafe pays $900 by transfer on 2 April. The designer marks #0052 paid and sends receipt R-002: $900 received on 2 April, bank transfer, settles invoice #0052.</p>

<table class="facts">
  <thead><tr><th>Date</th><th>Document</th><th>Amount</th><th>What it does</th></tr></thead>
  <tbody>
    <tr><td>2 March</td><td>Quote Q-014</td><td>$1,200</td><td>Offers a price. Nothing owed.</td></tr>
    <tr><td>2 March</td><td>Receipt R-001</td><td>$300</td><td>Confirms the deposit.</td></tr>
    <tr><td>20 March</td><td>Invoice #0052</td><td>$900 due</td><td>Asks for the balance by 19 April.</td></tr>
    <tr><td>2 April</td><td>Receipt R-002</td><td>$900</td><td>Confirms the balance. The job is closed.</td></tr>
  </tbody>
</table>

<p>The cafe's tax file for this expense is the invoice, which says what was bought and for how much, plus the two receipts, which say it was paid in full. The designer's income record is the invoice, and the bank deposits match the receipts.</p>

<h2>Invoice vs receipt vs bill</h2>

<p>A bill is not a third document. It is the invoice, named from the other side. The seller sends an invoice; the buyer receives a bill and pays it. Both exist before payment, which is why a paid bill is not automatically a receipt. Mark it paid, with the date and how it was paid, and it starts to do a receipt's job.</p>

<p>Two more names turn up in the same searches. A <strong>quote</strong> or estimate comes before the work and commits nobody to pay. A <strong>statement</strong> lists several invoices and payments over a period, usually to chase what is still open. Neither replaces an invoice or a receipt.</p>

<h2>What an invoice must show</h2>

<p>In the US, no federal law sets an invoice format. The IRS treats your invoices as records of the income you billed, and Publication 583 lists invoices among the documents that show gross receipts. What decides whether you get paid on time is what the client's accounts team needs, covered in <a href="/invoice-templates/us-invoice.html">the US invoice template</a>.</p>

<p>Other countries do set the fields, and they matter, because a business customer often needs a correct tax invoice to reclaim the tax. GOV.UK, checked 6 December 2026, opens its list with <em>"a unique identification number"</em> and then names your details, the customer's, a description, the supply date, the invoice date, the amounts, VAT if applicable and <em>"the total amount owed."</em> The rest, country by country, is on our template pages:</p>

<ul>
  <li><a href="/invoice-templates/uk-vat-invoice.html">UK invoice</a>, VAT registered or not, with the simplified invoice rule</li>
  <li><a href="/invoice-templates/canada-gst-hst-invoice.html">Canada GST/HST invoice</a>, with the CRA's three amount bands</li>
  <li><a href="/invoice-templates/australia-tax-invoice.html">Australian tax invoice</a>, with the ATO's seven details</li>
  <li><a href="/invoice-templates/uae-tax-invoice.html">UAE tax invoice</a>, with the TRN and VAT in AED</li>
  <li><a href="/invoice-templates/india-gst-invoice.html">India GST invoice</a>, with every Rule 46 field</li>
</ul>

<p>Or start from <a href="/tools/invoice-generator/">the free invoice generator</a>, which fills in the fields for you and saves a PDF.</p>

<h2>What a receipt should show</h2>

<p>Receipts have fewer formal rules, but the IRS standard for proving an expense tells you what a useful one contains. Publication 463: <em>"Documentary evidence will ordinarily be considered adequate if it shows the amount, date, place, and essential character of the expense."</em> So a receipt should name the seller and where they are, the date, what was bought, the amount, and how it was paid. A card slip that shows only a total and a date misses <em>"essential character"</em>: it does not say what you bought.</p>

<p>If you are the one issuing receipts, give them a number that ties back to the invoice they settle. Then the pair reads as one sale.</p>

<figure class="shot"><img src="/assets/paidsnap-1.png" width="390" height="844" alt="Invoice vs receipt in PaidSnap: an invoice ready to email to Meridian Cafe for $1,342.30, due 27 September 2026" loading="lazy"><figcaption>The invoice: PaidSnap's screen once invoice #0048 is built. It asks for $1,342.30 by 27 September.</figcaption></figure>

<figure class="shot"><img src="/assets/paidsnap-3.png" width="390" height="844" alt="Invoice vs receipt in PaidSnap: invoice #0048 marked paid on 21 September 2026 by bank transfer, with a Send a receipt button" loading="lazy"><figcaption>The receipt moment: the same invoice marked paid on 21 September by bank transfer, with Send a receipt as the next step.</figcaption></figure>

<!--cta-->

<h2>Invoice vs receipt for taxes: what the IRS accepts</h2>

<p>This is the question that matters most, and the IRS answer is <em>both kinds of evidence</em>: something that shows what the expense was, and something that shows you paid it.</p>

<p>Publication 463, checked 6 December 2026: <em>"You must generally have documentary evidence such as receipts, canceled checks, or bills, to support your expenses."</em> On payments alone it is direct: <em>"A canceled check, together with a bill from the payee, ordinarily establishes the cost. However, a canceled check by itself doesn't prove a business expense without other evidence to show that it was for a business purpose."</em></p>

<p>Publication 583 says the same about bank and card statements. It lists what a statement must show to prove payment, then adds: <em>"Proof of payment of an amount, by itself, does not establish you are entitled to a tax deduction. You should also keep other documents, such as credit card sales slips and invoices, to show that you also incurred the cost."</em></p>

<table class="facts">
  <thead><tr><th>What you have</th><th>Proves what was bought?</th><th>Proves payment?</th><th>Enough on its own?</th></tr></thead>
  <tbody>
    <tr><td>Itemized receipt</td><td>Yes</td><td>Yes</td><td>Usually</td></tr>
    <tr><td>Invoice marked paid, with date and method</td><td>Yes</td><td>Yes</td><td>Usually</td></tr>
    <tr><td>Unpaid invoice or bill</td><td>Yes</td><td>No</td><td>No: add the bank or card record</td></tr>
    <tr><td>Bank or card statement line</td><td>No</td><td>Yes</td><td>No: add the invoice or receipt</td></tr>
    <tr><td>Card slip with only a total</td><td>Weakly</td><td>Yes</td><td>Add a note of what it was for</td></tr>
  </tbody>
</table>

<p>There is a small-expense exception in Publication 463: documentary evidence is not needed when <em>"Your expense, other than lodging, is less than $75."</em> Publication 463 still expects your own written record of the expense, such as a log or account book. <a href="/posts/do-you-need-receipts-for-tax-deductions.html">Do you need receipts for tax deductions</a> goes through that rule, and <a href="/posts/how-long-to-keep-receipts.html">how long to keep receipts</a> covers the years. Where each expense lands on the return is in <a href="/posts/schedule-c-expense-categories.html">the Schedule C expense categories</a>.</p>

<h2>Invoice vs receipt for reimbursement</h2>

<p>A reimbursement repays money you already spent, so the document that matters is the one that shows you spent it: the receipt. If you hold only an invoice, attach the card or bank record that shows it was paid. Employers set their own expense rules, so check the policy, but the pairing above is what holds up under any of them.</p>

<p>If you are the supplier and a client asks for a receipt after paying your invoice, send one. It costs a minute, it closes the invoice in both sets of books, and it is the document their finance team was asked for.</p>
""",
}
