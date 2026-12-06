# Keyword map: one search, one page (started 6 Dec 2026)

Rule: every indexable page has ONE target search, chosen from the research below. No two pages share a target.
A page that touches a topic it does not own links TO the owner in body text (varied anchors), and never
competes with it in its title. Before building any new page, look here; if a page owns the search, improve it.
`seo/page_audit.py` reads the Page column of the map table below and checks title, h1, first 100 words and h2.

Sources: Google US autocomplete (suggestqueries, gl=us, 6 Dec 2026, `seo/research/autosuggest-2026-12-06.txt`),
Google US top 10 (WebSearch, 6 Dec), Search Console (sc-domain:duneapps.com, 90 days to 6 Dec: 2 queries,
"dune app" pos 40 and "dune application" pos 71, 0 clicks; nothing else is indexed enough to show).

## What the top results look like (6 Dec)
- "mileage deduction calculator 2026": sparkreceipt, nationaltaxtools, jupid, mpgcalculators, themodernwallet,
  workmoneytax, taxottic, billbooks, taxtidy, taxloot. Several still apply 72.5 cents to the whole year (mpgcalculators,
  taxloot, nationaltaxtools). Few show the per-half split, a chart, or what the deduction is worth in tax. Ours: split by
  half or by month, a chart, the tax value at SE + income tax, the log that has to back it.
- "quarterly estimated tax calculator 2026 / 1099": rize, keepertax, fino, mytaxquarter (gives Q2 as 16 June, wrong),
  vestlyfi, calchelm, taxsaveiq, readyfileco, quarterly1099, selfemployedcalc. All federal only or state as a flat rate;
  most hide the formula. Ours: shows every line (SE tax worksheet, std deduction, QBI, brackets), the safe harbor
  (90/100/110) with the 1040-ES wording, the four dates and the 1 Feb 2027 file-early rule, and runs in the browser.
- "free invoice generator (no sign up)": flowlu, invoicequick, portant, finli, invoices.tools, invoiso, plaininvoice,
  invoicepdf.app, fastinvoicebuilder, getinvoicefree. Almost none apply a country's legal invoice rules. Ours: six
  country rule sets (US, UK VAT, Canada GST/HST by province, Australia GST, UAE VAT with AED conversion, India CGST/SGST
  or IGST), nothing leaves the browser, prints to PDF.

## Map
| Target search | Page | Why this page / evidence |
|---|---|---|
| dune apps | / | Brand; GSC "dune app" pos 40 |
| guides receipts mileage invoices | /writing/ | Hub; links every guide |
| free tax calculators for self employed | /tools/ | Hub for the three tools (new 6 Dec) |
| mileage deduction calculator 2026 | /tools/mileage-deduction-calculator/ | Autosuggest: mileage deduction calculator 2026, irs mileage calculator 2026, mileage calculator for taxes 2026 |
| quarterly estimated tax calculator 2026 | /tools/quarterly-estimated-tax-calculator/ | Autosuggest: quarterly estimated tax calculator 2026, 1099 tax calculator 2026, estimated tax calculator 1099, self employment tax calculator 2026 |
| free invoice generator | /tools/invoice-generator/ | Autosuggest: free invoice generator no sign up / online / pdf, free invoice maker no sign up |
| drivesnap mileage tracker app | /drivesnap/ | Brand + "mileage tracker app (free, for doordash)" |
| receipt snap receipt scanner app | /receiptsnap/ | Brand + "receipt scanner app for iphone / for taxes" |
| paidsnap invoice app | /paidsnap/ | Brand + "free invoice maker for iphone" |
| todo app | /todo/ | Brand page; "todo" is generic on purpose (owner) |
| drivesnap vs mileiq | /compare/drivesnap-vs-mileiq/ | Comparison; "mileiq alternative" variants |
| printable mileage log | /templates/mileage-log/ | Autosuggest: printable mileage log free / pdf / sheet |
| mileage log template | /posts/mileage-log-template.html | Autosuggest: mileage log template excel / google sheets |
| irs mileage rate 2026 | /posts/irs-mileage-rate-2026.html | Autosuggest: mid year increase, vs 2025, does it include gas. "calculator" variant belongs to the tool |
| hmrc mileage rates 2026 | /posts/hmrc-mileage-rates-2026.html | Autosuggest: hmrc mileage rates 2026/27, electric cars |
| irs mileage log requirements | /posts/irs-mileage-log-requirements.html | Autosuggest: mileage log requirements for irs, 2026, pdf |
| mileage log for irs audit | /posts/mileage-log-for-irs-audit.html | Autosuggest: mileage log for irs audit, mileage log example |
| doordash mileage deduction | /posts/delivery-driver-mileage-deduction.html | Autosuggest: doordash mileage deduction 2026 / calculator / rate |
| forgot to track doordash miles | /posts/forgot-to-track-doordash-miles.html | Autosuggest: forgot to track miles for doordash (reddit), i forgot to track mileage for taxes |
| standard mileage rate vs actual expenses | /posts/standard-mileage-rate-vs-actual-expenses.html | Autosuggest: 9 variants incl. "should i use standard mileage rate or actual expenses" |
| is mileiq free | /posts/is-mileiq-free.html | Autosuggest: is mileiq free, does mileiq cost money, is mileiq worth it |
| do you need receipts for tax deductions | /posts/do-you-need-receipts-for-tax-deductions.html | Autosuggest: do you need receipts for taxes / tax write offs |
| how long to keep receipts for taxes | /posts/how-long-to-keep-receipts.html | Autosuggest: how long to keep receipts for taxes / for business / for irs |
| schedule c expense categories | /posts/schedule-c-expense-categories.html | Autosuggest: list, explained, pdf |
| expense tracker apps that don't sell your data | /posts/expense-tracker-apps-that-dont-sell-your-data.html | Privacy angle on "expense tracker app" |
| why receipt apps pay you | /posts/receipt-apps-pay-you-pennies.html | "receipt scanner app for money / for rewards" intent, privacy angle |
| uae vat record keeping | /posts/uae-vat-record-keeping.html | Autosuggest: uae vat record keeping |
| the bug that would have shipped | /posts/the-bug-that-would-have-shipped.html | Building in public; no search target, kept for people and links |
| invoice templates by country | /invoice-templates/ | Hub for the six country templates |
| uae tax invoice template | /invoice-templates/uae-tax-invoice.html | Autosuggest: uae tax invoice format / template / requirements fta |
| gst invoice format | /invoice-templates/india-gst-invoice.html | Autosuggest: gst invoice format (excel / pdf / word) |
| uk invoice template | /invoice-templates/uk-vat-invoice.html | Autosuggest: uk invoice template (no vat / with vat / free) |
| invoice template | /invoice-templates/us-invoice.html | US default; "invoice template pdf / free / fillable" |
| canada invoice template | /invoice-templates/canada-gst-hst-invoice.html | Autosuggest: canadian invoice template with hst / gst |
| australia tax invoice template | /invoice-templates/australia-tax-invoice.html | Autosuggest: australia tax invoice template / requirements |
| estimated tax due dates 2026 | /posts/estimated-tax-due-dates-2026.html | Draft, 9 Dec. Autosuggest: estimated tax due dates 2026 (irs), quarterly tax due dates 2026, form 1040-es 2026 |
| doordash taxes | /posts/doordash-taxes.html | Draft, 11 Dec. Autosuggest: doordash taxes (calculator, explained, how much, 2026), how to file taxes as a doordash driver |
| what happens if you don't pay quarterly taxes | /posts/what-happens-if-you-dont-pay-quarterly-taxes.html | Draft, 14 Dec. Autosuggest: underpayment penalty (2026, safe harbor, calculator) |
| 1099-k threshold 2026 | /posts/1099-k-threshold-2026.html | Draft, 16 Dec. Autosuggest: 1099-k threshold 2026 (irs, california, illinois, massachusetts) |
| invoice vs receipt | /posts/invoice-vs-receipt.html | Draft, 18 Dec. Autosuggest: invoice vs receipt (vs bill, difference, for reimbursement) |

## Deliberately not separate pages (owned above)
- "irs mileage rate 2026 calculator", "mileage reimbursement calculator 2026": the mileage tool (the rate post links to it).
- "doordash mileage deduction calculator": stays on the delivery-driver post; it links the general tool.
- "self employment tax calculator 2026", "1099 tax calculator", "how much to set aside for taxes 1099": the quarterly tool
  answers them (set-aside % is an output). Build a separate page only if Search Console shows the tool ranking for them.
- "invoice template pdf", "free invoice maker no sign up": the US template and the generator; never a third page.

## Next candidates (researched, not built)
- home office deduction 2026 (simplified method) · can i deduct my phone bill (doordash) · late payment invoice
  (interest, wording, UK statutory interest) · invoice number (numbering system) · net 30 payment terms ·
  how to keep track of receipts for small business · 1099 deductions list 2026.
