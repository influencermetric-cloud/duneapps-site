"""Free tools, each on its own page (added 6 Dec 2026):

  /tools/                                   hub
  /tools/mileage-deduction-calculator/      "mileage deduction calculator 2026"
  /tools/quarterly-estimated-tax-calculator/ "quarterly estimated tax calculator 2026"
  /tools/invoice-generator/                 "free invoice generator"

Each one is a guide-shaped page (render_article) so it carries the FAQ, sources,
Article + Breadcrumb schema and a WebApplication node. Every calculator runs in the
browser; nothing typed is sent anywhere, and no user text is ever written with innerHTML.
The worked examples are computed here in Python with the same formulas the page's
JavaScript uses, so the numbers in the text and the calculator always agree.
"""
import html
import json

import charts
import gen5
from build import render, render_article, SITE, APPS

CHECKED = "6 December 2026"
IRS_RATES = "https://www.irs.gov/tax-professionals/standard-mileage-rates"
IRS_P463 = "https://www.irs.gov/publications/p463"
IRS_ES = "https://www.irs.gov/pub/irs-pdf/f1040es.pdf"
IRS_ES_ABOUT = "https://www.irs.gov/forms-pubs/about-form-1040-es"
IRS_EST = "https://www.irs.gov/businesses/small-businesses-self-employed/estimated-taxes"
IRS_P505 = "https://www.irs.gov/publications/p505"
IRS_TC554 = "https://www.irs.gov/taxtopics/tc554"
IRS_DIRECTPAY = "https://www.irs.gov/payments/direct-pay"
IRS_RECORDS = "https://www.irs.gov/businesses/small-businesses-self-employed/what-kind-of-records-should-i-keep"


def money(v, cents=False):
    return f"${v:,.2f}" if cents else f"${v:,.0f}"


def webapp(name, url, desc):
    return {"@type": "WebApplication", "name": name, "url": url, "applicationCategory": "FinanceApplication",
            "operatingSystem": "Any (runs in the browser)", "isAccessibleForFree": True, "description": desc,
            "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
            "publisher": {"@id": SITE + "/#org"}}


TOOL_CSS = """
  .calc .row3 { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 14px; }
  .calc .row + .row, .calc .row3, .calc .row + .row3, .calc .row3 + .row { margin-top: 14px; }
  .calc .chk { display: flex; gap: 10px; align-items: flex-start; font-weight: 500; margin-top: 14px; }
  .calc .chk input { width: auto; margin-top: 4px; }
  .calc .split { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 12px; margin-top: 18px; }
  .calc .split div { background: var(--bg, #F1F3F5); border-radius: 12px; padding: 12px 14px; }
  .calc .split b { display: block; font-size: 1.15rem; color: var(--text); }
  .calc .split span { font-size: .82rem; color: var(--faint); }
  .calc .split .past b { color: var(--faint); text-decoration: line-through; }
  .calc .split .next { outline: 2px solid var(--teal); }
  .calc .live-chart { margin-top: 18px; }
  .calc .live-chart svg { width: 100%; height: auto; display: block; }
  .calc .tabs { display: flex; gap: 8px; margin-bottom: 14px; flex-wrap: wrap; }
  .calc .tabs button { font: inherit; font-size: .9rem; padding: 8px 14px; border-radius: 999px; border: 1px solid var(--line);
    background: transparent; cursor: pointer; color: var(--text); }
  .calc .tabs button[aria-pressed=true] { background: var(--teal); color: #fff; border-color: var(--teal); }
  .calc [hidden] { display: none !important; }
  @media (max-width: 640px) { .calc .row, .calc .row3 { grid-template-columns: 1fr; } }
"""

# Live bar chart drawn with DOM calls only (numbers, never user text into markup).
BARS_JS = r"""
function duneBars(host, rows){
  var NS='http://www.w3.org/2000/svg', W=380, rh=50, h=rows.length*rh+6, max=0;
  rows.forEach(function(r){ if(r[1]>max) max=r[1]; });
  while(host.firstChild) host.removeChild(host.firstChild);
  if(!max) return;
  var svg=document.createElementNS(NS,'svg'); svg.setAttribute('viewBox','0 0 '+W+' '+h); svg.setAttribute('role','img');
  svg.setAttribute('aria-label', rows.map(function(r){return r[0]+': '+r[2];}).join('; '));
  var add=function(tag,attrs,txt){var e=document.createElementNS(NS,tag);for(var k in attrs)e.setAttribute(k,attrs[k]);if(txt!=null)e.textContent=txt;svg.appendChild(e);};
  rows.forEach(function(r,i){
    var y=i*rh, bw=Math.max(2,(W-110)*r[1]/max);
    add('text',{x:0,y:y+15,'font-size':14,fill:'#59666A'},r[0]);
    add('rect',{x:0,y:y+22,width:bw,height:20,rx:5,fill:r[3]||'#1A4B44'});
    add('text',{x:bw+8,y:y+37,'font-size':15,'font-weight':600,fill:'#0E1315'},r[2]);
  });
  host.appendChild(svg);
}
"""

# ===========================================================================
# 1. Mileage deduction calculator
# ===========================================================================
def mileage_page():
    h1 = charts.hbars(
        "mileage-deduction-calculator-2026-one-rate-vs-split",
        "12,000 business miles in 2026: the same miles, three answers",
        [("72.5¢ all year (wrong)", 8700), ("Split at 30 June (right)", 8910), ("76¢ all year (wrong)", 9120)],
        unit_fmt=lambda v: f"${v:,.0f}", highlight=1,
        note="6,000 miles each half. 6,000 × $0.725 + 6,000 × $0.76 = $8,910. Rates: irs.gov, checked 6 Dec 2026.")
    h2 = charts.columns(
        "irs-mileage-rate-history-2022-2026",
        "IRS business mileage rate, cents per mile",
        ["2022 H1", "2022 H2", "2023", "2024", "2025", "2026 H1", "2026 H2"],
        [("Business rate", charts.TEAL, [58.5, 62.5, 65.5, 67, 70, 72.5, 76])],
        unit_fmt=lambda v: f"{v:g}¢", note="Source: IRS standard mileage rates table, last reviewed 28 Jul 2026.")
    calc = '''
<div class="calc" id="mi-calc">
  <h3>Mileage deduction calculator, 2026</h3>
  <div class="tabs" role="group" aria-label="How do you know your miles?">
    <button type="button" data-mode="half" aria-pressed="true">I know each half</button>
    <button type="button" data-mode="total" aria-pressed="false">I only know the year's total</button>
  </div>
  <div class="row" data-show="half">
    <div><label for="mi-a">Business miles, 1 Jan to 30 Jun 2026</label><input id="mi-a" type="number" inputmode="decimal" min="0" placeholder="e.g. 5000"></div>
    <div><label for="mi-b">Business miles, 1 Jul to 31 Dec 2026</label><input id="mi-b" type="number" inputmode="decimal" min="0" placeholder="e.g. 7000"></div>
  </div>
  <div class="row" data-show="total" hidden>
    <div><label for="mi-t">Business miles for all of 2026</label><input id="mi-t" type="number" inputmode="decimal" min="0" placeholder="e.g. 12000"></div>
    <div><label for="mi-s">Month you started driving for work</label><select id="mi-s">
      <option value="1">January</option><option value="2">February</option><option value="3">March</option><option value="4">April</option>
      <option value="5">May</option><option value="6">June</option><option value="7">July</option><option value="8">August</option>
      <option value="9">September</option><option value="10">October</option><option value="11">November</option><option value="12">December</option></select></div>
  </div>
  <div class="row">
    <div><label for="mi-p">Business parking and tolls, $ (optional)</label><input id="mi-p" type="number" inputmode="decimal" min="0" placeholder="0"></div>
    <div><label for="mi-r">Your federal tax bracket (for the tax it saves)</label><select id="mi-r">
      <option value="0.10">10%</option><option value="0.12" selected>12%</option><option value="0.22">22%</option><option value="0.24">24%</option>
      <option value="0.32">32%</option><option value="0.35">35%</option><option value="0.37">37%</option></select></div>
  </div>
  <label class="chk"><input type="checkbox" id="mi-se" checked> <span>I am self-employed (1099, Schedule C), so the deduction also cuts self-employment tax</span></label>
  <div class="out"><span class="n" id="mi-out">$0.00</span><small>2026 standard mileage deduction, parking and tolls included</small></div>
  <p class="lines" id="mi-lines">Enter your miles to see each half worked out.</p>
  <div class="live-chart" id="mi-chart" aria-live="polite"></div>
</div>'''
    js = "<script>(function(){" + BARS_JS + r"""
  var $=function(i){return document.getElementById(i);}; if(!$('mi-calc')) return;
  var mode='half', f=function(n){return n.toLocaleString('en-US',{style:'currency',currency:'USD'});};
  var num=function(el){var n=parseFloat(el.value);return isFinite(n)&&n>0?n:0;};
  document.querySelectorAll('#mi-calc .tabs button').forEach(function(b){ b.addEventListener('click',function(){
    mode=b.getAttribute('data-mode');
    document.querySelectorAll('#mi-calc .tabs button').forEach(function(x){x.setAttribute('aria-pressed',String(x===b));});
    document.querySelectorAll('#mi-calc [data-show]').forEach(function(r){r.hidden=r.getAttribute('data-show')!==mode;});
    go(); }); });
  function go(){
    var a, b, note='';
    if(mode==='half'){ a=num($('mi-a')); b=num($('mi-b')); }
    else { var t=num($('mi-t')), s=parseInt($('mi-s').value,10), months=13-s, first=Math.max(0,7-s);
      a=t*first/months; b=t-a; note=' (spread evenly from the month you started; your log decides the real split)'; }
    var p=num($('mi-p')), x=a*0.725, y=b*0.76, d=x+y+p;
    var r=parseFloat($('mi-r').value), se=$('mi-se').checked?0.9235*0.153:0, save=d*(r+se);
    $('mi-out').textContent=f(d);
    $('mi-lines').textContent=(a||b)? (Math.round(a).toLocaleString()+' mi × 72.5¢ = '+f(x)+'  ·  '+Math.round(b).toLocaleString()+' mi × 76¢ = '+f(y)+(p?'  ·  parking and tolls '+f(p):'')+'  ·  worth about '+f(save)+' in federal tax'+note) : 'Enter your miles to see each half worked out.';
    duneBars($('mi-chart'), (a||b)? [['Jan to Jun at 72.5¢',x,f(x)],['Jul to Dec at 76¢',y,f(y)],['Parking and tolls',p,f(p),'#9DB8B2'],['Tax it saves (est.)',save,f(save),'#C3F04C']] : []);
  }
  ['mi-a','mi-b','mi-t','mi-s','mi-p','mi-r','mi-se'].forEach(function(i){$(i).addEventListener('input',go);$(i).addEventListener('change',go);});
})();</script>"""

    ex2_a, ex2_b = 9000 * 0.725, 9000 * 0.76
    ex2 = ex2_a + ex2_b + 240
    save2 = ex2 * (0.12 + 0.9235 * 0.153)
    body = f"""
<p>This <strong>mileage deduction calculator for 2026</strong> uses both IRS rates for the year: <strong>72.5 cents a mile from 1 January to 30 June</strong> and <strong>76 cents a mile from 1 July to 31 December</strong>. Put in your business miles for each half, add business parking and tolls, and it shows the deduction, each half worked out, and roughly what it is worth in federal tax. Nothing you type leaves this page.</p>

<h2>Mileage deduction calculator 2026</h2>
{calc}

<p>If you only know the year's total, switch to the second tab. It spreads the miles evenly from the month you started, which is a fair guess but not a record. The IRS wants the split your log shows, trip by trip. If months are missing from your log, read <a href="/posts/forgot-to-track-doordash-miles.html">what to do when you forgot to track your miles</a> before you file.</p>

<h2>Why one rate for 2026 gives the wrong answer</h2>

<p>The IRS raised the business rate in the middle of the year. Its rates table, last reviewed on 28 July 2026, lists two rows for 2026: <em>"2026 (Jan. 1 – June 30) 72.5"</em> and <em>"2026 (July 1 – Dec. 31) 76"</em>, from IR-2025-128 and IR-2026-29. A mile driven on 30 June earns 72.5 cents. A mile driven on 1 July earns 76 cents. The rate follows the date of the trip, not the date you file.</p>

{charts.figure("mileage-deduction-calculator-2026-one-rate-vs-split", h1, "Mileage deduction calculator 2026 example: 12,000 miles at 72.5 cents all year gives $8,700, split at 30 June gives $8,910, 76 cents all year gives $9,120", "Same 12,000 miles, three totals. Only the split is right. Several calculators that rank for this search still apply 72.5¢ to the whole year.")}

<p>Applying 72.5 cents to everything costs you money. Applying 76 cents to everything claims money you are not owed, and an examiner who reads your log will see the dates. The difference is small per mile and adds up fast: on 20,000 miles it is $700 between the two wrong answers.</p>

<h2>Two worked examples</h2>

<p><strong>A part-time delivery driver.</strong> 5,000 business miles from January to June, 7,000 from July to December.</p>
<table class="facts">
  <thead><tr><th>Period</th><th>Miles</th><th>Rate</th><th>Deduction</th></tr></thead>
  <tbody>
    <tr><td>1 Jan to 30 Jun 2026</td><td>5,000</td><td>72.5¢</td><td>$3,625.00</td></tr>
    <tr><td>1 Jul to 31 Dec 2026</td><td>7,000</td><td>76¢</td><td>$5,320.00</td></tr>
    <tr><td><strong>Total</strong></td><td><strong>12,000</strong></td><td>74.5¢ on average</td><td><strong>$8,945.00</strong></td></tr>
  </tbody>
</table>

<p><strong>A full-time rideshare driver.</strong> 18,000 business miles, 9,000 in each half, plus $240 of business tolls. 9,000 × $0.725 = {money(ex2_a, True)}. 9,000 × $0.76 = {money(ex2_b, True)}. With the tolls the deduction is <strong>{money(ex2, True)}</strong>. In the 12% bracket and paying self-employment tax, it is worth about <strong>{money(save2)}</strong> in federal tax: 12% income tax plus 14.13% self-employment tax (15.3% on 92.35% of profit). The calculator does that arithmetic for any bracket. It is an estimate: the qualified business income deduction and the Social Security wage cap move it a little either way.</p>

<!--cta-->

<h2>What the rate covers, and what you add on top</h2>

<p>The standard rate replaces your real car costs. Fuel, oil, repairs, tires, insurance, registration and depreciation are all inside it, so you do not deduct them as well. Two things sit outside it. Publication 463: <em>"In addition to using the standard mileage rate, you can deduct any business-related parking fees and tolls."</em> The same sentence goes on: parking at your regular place of work is commuting, and not deductible.</p>

<table class="facts">
  <thead><tr><th>Purpose of the trip</th><th>1 Jan to 30 Jun 2026</th><th>1 Jul to 31 Dec 2026</th></tr></thead>
  <tbody>
    <tr><td>Business and self-employed</td><td>72.5¢</td><td>76¢</td></tr>
    <tr><td>Medical, and military moving</td><td>20.5¢</td><td>23.5¢</td></tr>
    <tr><td>Charity</td><td>14¢</td><td>14¢</td></tr>
  </tbody>
</table>

{charts.figure("irs-mileage-rate-history-2022-2026", h2, "IRS mileage rate history 2022 to 2026: 58.5, 62.5, 65.5, 67, 70, then 72.5 and 76 cents per mile", "The business rate has risen every period since 2022. 2022 and 2026 are the two years with a midyear change.")}

<p>Whether the standard rate is your best option at all depends on one number: what your car costs for every mile you drive. <a href="/posts/standard-mileage-rate-vs-actual-expenses.html">Standard mileage rate vs actual expenses</a> runs both methods on your own costs.</p>

<h2>Who can take the deduction</h2>

<p>If you work for yourself, the deduction goes on Schedule C as car and truck expenses (line 9). That covers 1099 contractors, delivery and rideshare drivers, and sole proprietors. The <a href="/posts/schedule-c-expense-categories.html">Schedule C expense categories guide</a> shows the line and its neighbours.</p>

<p>If you are a W-2 employee, the answer is usually no. Publication 463 says unreimbursed employee travel <em>"will no longer be allowed to be claimed as an unreimbursed employee travel expense as a miscellaneous itemized deduction"</em>, a suspension that applies to tax years after 2017. The exceptions it names are Armed Forces reservists, qualified performing artists and fee-basis state or local government officials. An employer can still reimburse you at the rate, and that reimbursement is not taxable if it is paid under an accountable plan.</p>

<h2>The log that has to stand behind the number</h2>

<p>The calculator gives you a number. The IRS asks how you got it. For each business trip, your record should show the date, where you went, why, and the miles, plus the car's total miles for the year. <a href="/posts/irs-mileage-log-requirements.html">What the IRS requires in a mileage log</a> walks through each element. If you want it on paper, the <a href="/templates/mileage-log/">printable mileage log</a> has the columns; if you drive for an app, the <a href="/posts/delivery-driver-mileage-deduction.html">delivery driver mileage guide</a> covers what DoorDash, Uber Eats and Instacart send you and what they leave out.</p>

<p>Your deduction also lowers the estimated tax you owe each quarter. Take the figure from here into the <a href="/tools/quarterly-estimated-tax-calculator/">quarterly estimated tax calculator</a> as part of your expenses.</p>
"""
    faq = [
        ("How do I calculate my mileage deduction for 2026?",
         "Multiply the business miles you drove from 1 January to 30 June 2026 by 72.5 cents, multiply the miles from 1 July to 31 December by 76 cents, and add the two. Then add business parking fees and tolls, which Publication 463 allows on top of the standard rate."),
        ("What is the IRS mileage rate for 2026?",
         "72.5 cents a mile for business driving from 1 January to 30 June 2026, and 76 cents from 1 July to 31 December 2026, per the IRS standard mileage rates page (last reviewed 28 July 2026). Medical and military moving went from 20.5 to 23.5 cents; charity stayed at 14 cents."),
        ("Is the mileage deduction the same as getting that money back?",
         "No. It lowers the income you pay tax on. What it saves is the deduction times your tax rate: your income tax bracket, plus about 14.13% if you are self-employed, because the deduction also lowers self-employment tax. $10,000 of deduction in the 12% bracket saves roughly $2,600, not $10,000."),
        ("Can I deduct gas and mileage?",
         "Not both. Gas is already inside the standard mileage rate. If you want to deduct gas, you have to use the actual expense method for the car, which means every car cost multiplied by your business use percentage, instead of the rate."),
        ("Does the 76 cent rate apply to my January miles?",
         "No. The July increase is not retroactive. Miles driven before 1 July 2026 stay at 72.5 cents."),
        ("Can a W-2 employee deduct mileage in 2026?",
         "Generally not on a federal return. Publication 463 says unreimbursed employee travel cannot be claimed as a miscellaneous itemized deduction for tax years after 2017. Armed Forces reservists, qualified performing artists and fee-basis state or local government officials are the exceptions it names."),
    ]
    return {
        "out": "tools/mileage-deduction-calculator/index.html", "slug": "tool-mileage-deduction-calculator",
        "crumb": ("Tools", "/tools/"),
        "seo_title": "Mileage Deduction Calculator 2026: Both IRS Rates",
        "meta": "Mileage deduction calculator 2026: splits your miles at 72.5¢ (Jan to Jun) and 76¢ (Jul to Dec), adds parking and tolls, and shows the tax it saves.",
        "title": "Mileage deduction calculator 2026, with both IRS rates",
        "description": "A free 2026 mileage deduction calculator that applies 72.5¢ to January to June miles and 76¢ to July to December, adds parking and tolls, and estimates the tax it saves.",
        "dek": "This mileage deduction calculator for 2026 uses both IRS rates, because the rate rose on 1 July. Enter your miles for each half (or the year's total), and see the deduction and what it is worth in tax.",
        "topic": "Mileage", "date_iso": "2026-12-06", "updated": "2026-12-06", "og": "og-tool-mileage-deduction-calculator.png",
        "cta": "drivesnap", "cta_title": "Have the split before you need it.",
        "cta_text": "DriveSnap logs each drive on its own with the date and the miles, and you mark it business or personal with a swipe. The year-end report splits the miles at 30 June for you. Free to track, no drive limit, and nothing leaves your iPhone.",
        "checked": f'Rates checked against the <a href="{IRS_RATES}">IRS standard mileage rates page</a> and the parking, tolls and employee rules against <a href="{IRS_P463}">Publication 463</a> on {CHECKED}.',
        "takeaways": [
            "2026 business miles: <strong>72.5¢</strong> to 30 June, <strong>76¢</strong> from 1 July. Split by the date of each trip.",
            "Business parking and tolls go on top. Gas does not: it is inside the rate.",
            "The deduction is not cash back. It saves your tax bracket plus about 14.13% self-employment tax if you work for yourself.",
            "W-2 employees generally cannot deduct unreimbursed mileage on a federal return.",
        ],
        "faq": faq,
        "sources": [("IRS: Standard mileage rates, all years (last reviewed 28 Jul 2026)", IRS_RATES),
                    ("IRS Publication 463: Travel, Gift, and Car Expenses", IRS_P463),
                    ("IRS Topic 554: Self-employment tax", IRS_TC554),
                    ("IRS: What kind of records should I keep", IRS_RECORDS)],
        "related": ["irs-mileage-rate-2026", "standard-mileage-rate-vs-actual-expenses", "delivery-driver-mileage-deduction"],
        "body": body, "style": TOOL_CSS, "script": js,
        "ld_extra": [webapp("Mileage deduction calculator 2026", SITE + "/tools/mileage-deduction-calculator/",
                            "Calculates the 2026 IRS standard mileage deduction with the 72.5 and 76 cent rates.")],
    }


# ===========================================================================
# 2. Quarterly estimated tax calculator
# ===========================================================================
BR = {"single": [(12400, .10), (50400, .12), (105700, .22), (201775, .24), (256225, .32), (640600, .35), (1e15, .37)],
      "mfj": [(24800, .10), (100800, .12), (211400, .22), (403550, .24), (512450, .32), (768700, .35), (1e15, .37)],
      "hoh": [(17700, .10), (67450, .12), (105700, .22), (201750, .24), (256200, .32), (640600, .35), (1e15, .37)],
      "mfs": [(12400, .10), (50400, .12), (105700, .22), (201775, .24), (256225, .32), (384350, .35), (1e15, .37)]}
STD = {"single": 16100, "mfj": 32200, "hoh": 24150, "mfs": 16100}


def est_model(profit, st="single", wages=0, wh=0, prior=None, high=False):
    """Same arithmetic as the page's JavaScript (keep the two in step)."""
    n = profit * 0.9235
    se = 0 if n < 400 else n * 0.029 + min(n, max(0, 184500 - wages)) * 0.124
    agi = profit + wages - se / 2
    ti0 = max(0, agi - STD[st])
    qbi = max(0, min(0.2 * max(0, profit - se / 2), 0.2 * ti0))
    ti = ti0 - qbi
    inc, lo = 0, 0
    for hi, r in BR[st]:
        if ti > lo:
            inc += (min(ti, hi) - lo) * r
        lo = hi
    total = inc + se
    req = 0.9 * total if prior is None else min(0.9 * total, prior * (1.1 if high else 1.0))
    return dict(se=se, agi=agi, ti0=ti0, qbi=qbi, ti=ti, inc=inc, total=total, req=req, q=max(0, req - wh) / 4)


def quarterly_page():
    ex = est_model(60000)
    ex_p = est_model(60000, prior=6500)
    ex_w = est_model(30000, wages=40000, wh=3500)
    h1 = charts.timeline(
        "quarterly-estimated-tax-due-dates-2026",
        "2026 estimated tax: four due dates, four uneven periods",
        [("Apr 15, 2026", "income from\nJan 1 to Mar 31"), ("Jun 15, 2026", "Apr 1 to May 31"),
         ("Sep 15, 2026", "Jun 1 to Aug 31"), ("Jan 15, 2027", "Sep 1 to Dec 31\n(or file by Feb 1, 2027)")],
        active=3, note="Dates: 2026 Form 1040-ES. Periods: IRS Publication 505. Checked 6 Dec 2026.")
    h2 = charts.hbars(
        "quarterly-estimated-tax-example-60000-profit",
        "Single filer, $60,000 Schedule C profit, no other income (2026)",
        [("Self-employment tax", round(ex["se"])), ("Income tax", round(ex["inc"])),
         ("Total federal tax", round(ex["total"])), ("Each quarterly payment", round(ex["q"]))],
        unit_fmt=lambda v: f"${v:,.0f}", highlight=3,
        note="2026 Form 1040-ES rates: SE tax on 92.35% of profit, $16,100 standard deduction, 20% QBI deduction, 2026 brackets.")

    opts = "".join(f'<option value="{k}">{v}</option>' for k, v in
                   [("single", "Single"), ("mfj", "Married filing jointly"), ("hoh", "Head of household"), ("mfs", "Married filing separately")])
    calc = f'''
<div class="calc" id="qt-calc">
  <h3>Quarterly estimated tax calculator, 2026</h3>
  <p class="hint">Federal only. Enter what you expect for the whole of 2026. Profit is your income minus business expenses (Schedule C line 31), after mileage.</p>
  <div class="row">
    <div><label for="qt-p">Expected 2026 self-employment profit, $</label><input id="qt-p" type="number" inputmode="decimal" min="0" placeholder="e.g. 60000"></div>
    <div><label for="qt-s">Filing status</label><select id="qt-s">{opts}</select></div>
  </div>
  <div class="row">
    <div><label for="qt-w">W-2 wages in 2026 (yours, plus spouse if joint), $</label><input id="qt-w" type="number" inputmode="decimal" min="0" placeholder="0"></div>
    <div><label for="qt-h">Federal tax withheld from those wages, $</label><input id="qt-h" type="number" inputmode="decimal" min="0" placeholder="0"></div>
  </div>
  <div class="row">
    <div><label for="qt-y">Your total tax for 2025 (Form 1040 line 24), $ (optional)</label><input id="qt-y" type="number" inputmode="decimal" min="0" placeholder="for the safe harbor"></div>
    <div><label for="qt-c">Tax credits you expect (e.g. child tax credit), $</label><input id="qt-c" type="number" inputmode="decimal" min="0" placeholder="0"></div>
  </div>
  <label class="chk"><input type="checkbox" id="qt-hi"> <span>My 2025 AGI was over $150,000 ($75,000 if married filing separately), so the safe harbor is 110%</span></label>
  <div class="out"><span class="n" id="qt-out">$0.00</span><small>each quarterly payment</small></div>
  <p class="lines" id="qt-lines">Enter your expected profit to see the tax worked out.</p>
  <div class="split" id="qt-dates"></div>
  <div class="live-chart" id="qt-chart" aria-live="polite"></div>
</div>'''
    js = "<script>(function(){" + BARS_JS + r"""
  var $=function(i){return document.getElementById(i);}; if(!$('qt-calc')) return;
  var BR={single:[[12400,.10],[50400,.12],[105700,.22],[201775,.24],[256225,.32],[640600,.35],[1e15,.37]],
    mfj:[[24800,.10],[100800,.12],[211400,.22],[403550,.24],[512450,.32],[768700,.35],[1e15,.37]],
    hoh:[[17700,.10],[67450,.12],[105700,.22],[201750,.24],[256200,.32],[640600,.35],[1e15,.37]],
    mfs:[[12400,.10],[50400,.12],[105700,.22],[201775,.24],[256225,.32],[384350,.35],[1e15,.37]]};
  var STD={single:16100,mfj:32200,hoh:24150,mfs:16100};
  var DUE=[['Apr 15, 2026','2026-04-15'],['Jun 15, 2026','2026-06-15'],['Sep 15, 2026','2026-09-15'],['Jan 15, 2027','2027-01-15']];
  var f=function(n){return n.toLocaleString('en-US',{style:'currency',currency:'USD'});};
  var num=function(i){var n=parseFloat($(i).value);return isFinite(n)&&n>0?n:0;};
  function go(){
    var p=num('qt-p'), st=$('qt-s').value, w=num('qt-w'), wh=num('qt-h'), prior=$('qt-y').value===''?null:num('qt-y'), cr=num('qt-c');
    var n=p*0.9235, se=n<400?0:n*0.029+Math.min(n,Math.max(0,184500-w))*0.124;
    var agi=p+w-se/2, ti0=Math.max(0,agi-STD[st]), qbi=Math.max(0,Math.min(0.2*Math.max(0,p-se/2),0.2*ti0)), ti=ti0-qbi;
    var inc=0, lo=0; BR[st].forEach(function(b){ if(ti>lo) inc+=(Math.min(ti,b[0])-lo)*b[1]; lo=b[0]; });
    var total=Math.max(0,inc-cr)+se;
    var req=0.9*total, basis='90% of your 2026 tax';
    if(prior!==null){ var py=prior*($('qt-hi').checked?1.1:1); if(py<req){ req=py; basis=($('qt-hi').checked?'110%':'100%')+' of your 2025 tax'; } }
    var owe=total-wh, due=Math.max(0,req-wh), q=due/4;
    var dates=$('qt-dates'); while(dates.firstChild) dates.removeChild(dates.firstChild);
    if(!p){ $('qt-out').textContent='$0.00'; $('qt-lines').textContent='Enter your expected profit to see the tax worked out.'; duneBars($('qt-chart'),[]); return; }
    var under=owe<1000;
    $('qt-out').textContent=under?'$0.00':f(q);
    $('qt-lines').textContent='Self-employment tax '+f(se)+'  ·  income tax '+f(Math.max(0,inc-cr))+' (after '+f(STD[st])+' standard deduction and '+f(qbi)+' QBI deduction)  ·  total '+f(total)+', about '+Math.round(total/p*100)+'% of your profit.  '+
      (under?'You expect to owe under $1,000 after withholding, so the IRS does not require estimated payments.':'Safe harbor: pay '+f(req)+' in total ('+basis+')'+(wh?', less '+f(wh)+' withheld':'')+', in four equal parts.');
    if(!under){ var today=new Date(), nextSet=false;
      DUE.forEach(function(d){ var el=document.createElement('div'), b=document.createElement('b'), s=document.createElement('span');
        var past=new Date(d[1]+'T23:59:59')<today; b.textContent=f(q); s.textContent=d[0]+(past?' (passed: pay it now to stop the penalty growing)':'');
        if(past) el.className='past'; else if(!nextSet){ el.className='next'; nextSet=true; }
        el.appendChild(b); el.appendChild(s); dates.appendChild(el); }); }
    duneBars($('qt-chart'), [['Self-employment tax',se,f(se)],['Income tax',Math.max(0,inc-cr),f(Math.max(0,inc-cr)),'#9DB8B2'],['Each payment',under?0:q,under?'$0':f(q),'#C3F04C']]);
  }
  ['qt-p','qt-s','qt-w','qt-h','qt-y','qt-c','qt-hi'].forEach(function(i){$(i).addEventListener('input',go);$(i).addEventListener('change',go);});
})();</script>"""

    m = money
    body = f"""
<p>This <strong>quarterly estimated tax calculator for 2026</strong> works out what a 1099 worker, gig driver or freelancer owes the IRS each quarter. It runs the same steps as the worksheet in the 2026 Form 1040-ES: self-employment tax, the standard deduction, the qualified business income deduction, the 2026 brackets, then the safe harbor that keeps you clear of the penalty. Every line is shown, and nothing you type leaves your browser.</p>

<h2>Quarterly estimated tax calculator 2026</h2>
{calc}

<p>It covers federal tax only. Most states with an income tax have their own estimated payments on their own schedule. It also leaves out the 0.9% Additional Medicare Tax on high earnings and the new $400 minimum QBI deduction, so treat results above about $200,000 of income, or close to the $1,000 line, as a starting point to check.</p>

<h2>Do you have to pay estimated tax?</h2>

<p>The 2026 Form 1040-ES puts the test in two parts. You must pay if <em>"You expect to owe at least $1,000 in tax for 2026, after subtracting your withholding and refundable credits"</em>, and you expect your withholding and refundable credits to be less than the smaller of <em>"90% of the tax to be shown on your 2026 tax return, or 100% of the tax shown on your 2025 tax return."</em> No one withholds tax from 1099 income, so a driver or freelancer with a real profit almost always passes the $1,000 line.</p>

<p>There is an exit for the first year. The form also says you do not have to pay if you had no tax liability for 2025, were a U.S. citizen or resident all year, and your 2025 return covered all twelve months.</p>

<h2>The 2026 due dates and the periods they cover</h2>

{charts.figure("quarterly-estimated-tax-due-dates-2026", h1, "Quarterly estimated tax due dates 2026: April 15, June 15, September 15, 2026 and January 15, 2027, with the income period each one covers", "The periods are not equal quarters: the second covers two months, the fourth covers four. Highlighted: the next payment.")}

<table class="facts">
  <thead><tr><th>Payment</th><th>Due</th><th>Covers income earned</th></tr></thead>
  <tbody>
    <tr><td>1st</td><td>April 15, 2026</td><td>January 1 to March 31</td></tr>
    <tr><td>2nd</td><td>June 15, 2026</td><td>April 1 to May 31</td></tr>
    <tr><td>3rd</td><td>September 15, 2026</td><td>June 1 to August 31</td></tr>
    <tr><td>4th</td><td>January 15, 2027</td><td>September 1 to December 31</td></tr>
  </tbody>
</table>

<p>The fourth payment has an alternative. The form: <em>"You don't have to make the payment due January 15, 2027, if you file your 2026 tax return by February 1, 2027, and pay the entire balance due with your return."</em> If your 1099s arrive early and your records are ready, filing by 1 February replaces the January payment.</p>

<!--cta-->

<h2>Worked example: $60,000 of profit</h2>

<p>A single filer with <strong>$60,000</strong> of Schedule C profit for 2026 and no other income. These are the steps the calculator runs, with the 2026 Form 1040-ES figures.</p>

<table class="facts">
  <thead><tr><th>Step</th><th>How</th><th>Amount</th></tr></thead>
  <tbody>
    <tr><td>Self-employment tax</td><td>$60,000 × 92.35% × 15.3% (12.4% Social Security up to $184,500, 2.9% Medicare)</td><td>{m(ex['se'], True)}</td></tr>
    <tr><td>Adjusted gross income</td><td>$60,000 minus half the SE tax</td><td>{m(ex['agi'], True)}</td></tr>
    <tr><td>Taxable income before QBI</td><td>minus the $16,100 standard deduction</td><td>{m(ex['ti0'], True)}</td></tr>
    <tr><td>QBI deduction</td><td>20% of profit after half the SE tax, capped at 20% of taxable income</td><td>{m(ex['qbi'], True)}</td></tr>
    <tr><td>Income tax</td><td>2026 single brackets: 10% to $12,400, 12% to $50,400</td><td>{m(ex['inc'], True)}</td></tr>
    <tr><td><strong>Total 2026 federal tax</strong></td><td>income tax plus SE tax</td><td><strong>{m(ex['total'], True)}</strong></td></tr>
    <tr><td>Required payments (90%)</td><td>90% of the total</td><td>{m(ex['req'], True)}</td></tr>
    <tr><td><strong>Each quarterly payment</strong></td><td>divided by four</td><td><strong>{m(ex['q'], True)}</strong></td></tr>
  </tbody>
</table>

{charts.figure("quarterly-estimated-tax-example-60000-profit", h2, f"Quarterly estimated tax example for 2026: $60,000 profit gives {m(ex['se'])} self-employment tax, {m(ex['inc'])} income tax and {m(ex['q'])} per quarterly payment", "Self-employment tax is the larger part for most gig workers at this income. It applies from the first $400 of net earnings, before any deduction.")}

<p>Two variations change the answer a lot:</p>
<ul>
  <li><strong>Last year's tax was lower.</strong> If the same person owed $6,500 in total for 2025, the safe harbor is 100% of that, and each payment drops to <strong>{m(ex_p['q'], True)}</strong>. The rest is due in April 2027 with no penalty. If 2025 AGI was over $150,000 ($75,000 married filing separately), the form says to <em>"substitute 110% for 100%"</em>.</li>
  <li><strong>A day job too.</strong> $30,000 of profit on the side of a $40,000 W-2 job with $3,500 withheld: the side income is taxed at the higher bracket the wages already reached. Total tax {m(ex_w['total'])}, required payments {m(ex_w['req'])}, less the $3,500 withheld, is <strong>{m(ex_w['q'], True)}</strong> a quarter. Raising the W-4 withholding at the day job instead also works, because withholding counts as paid evenly through the year.</li>
</ul>

<h2>How much to set aside from each 1099 payment</h2>

<p>Divide your total tax by your profit and you have the share to move to a separate account each time you are paid. In the example it is about {round(ex['total'] / 60000 * 100)}%. At lower profits the share falls, because the standard deduction covers more of it; self-employment tax alone is 14.13% of profit from the first dollar. The calculator shows your own percentage.</p>

<table class="facts">
  <thead><tr><th>2026 profit, single, no other income</th><th>Total federal tax</th><th>Share of profit</th><th>Each payment</th></tr></thead>
  <tbody>
""" + "".join(
        f"    <tr><td>{m(p)}</td><td>{m(est_model(p)['total'])}</td><td>{est_model(p)['total'] / p * 100:.1f}%</td><td>{m(est_model(p)['q'])}</td></tr>\n"
        for p in (15000, 30000, 45000, 60000, 90000, 120000)) + f"""  </tbody>
</table>

<p>Profit is after expenses, so every deduction lowers the payment. For drivers the largest is usually mileage: work it out with the <a href="/tools/mileage-deduction-calculator/">mileage deduction calculator</a> and subtract it from your income before you enter profit here. The <a href="/posts/schedule-c-expense-categories.html">Schedule C expense categories</a> list the rest, and <a href="/posts/do-you-need-receipts-for-tax-deductions.html">what counts as proof</a> explains which ones need a receipt.</p>

<h2>How to pay, and what if you missed one</h2>

<p>Pay online through <a href="{IRS_DIRECTPAY}">IRS Direct Pay</a> (free, from a bank account, no enrolment), your IRS online account, or EFTPS; choose "estimated tax" and the tax year 2026. A missed payment is not a crime and not a disaster. The penalty is interest on each late installment for the days it stays unpaid, so paying the missed amount now stops it growing. Pay what you owe for the past quarters along with the next one.</p>

<p>If your income came late in the year, the annualized income installment method (Form 2210, Schedule AI) can lower the earlier payments. Publication 505 explains it. Delivery drivers who are working out their first year can start with the <a href="/posts/delivery-driver-mileage-deduction.html">delivery driver mileage deduction</a> and the <a href="/posts/irs-mileage-log-requirements.html">mileage log rules</a>, because the log is what makes the expense figure stand up.</p>
"""
    faq = [
        ("How do I calculate quarterly estimated taxes for 2026?",
         "Estimate your 2026 profit, work out self-employment tax (15.3% on 92.35% of profit), subtract half of it and the standard deduction ($16,100 single) to reach taxable income, take the 20% QBI deduction, apply the 2026 brackets, and add the two taxes. Pay the smaller of 90% of that or 100% of your 2025 tax (110% if 2025 AGI was over $150,000), minus withholding, in four parts."),
        ("When are quarterly taxes due in 2026?",
         "April 15, June 15 and September 15, 2026, and January 15, 2027, per the 2026 Form 1040-ES. You can skip the January payment if you file your 2026 return by February 1, 2027 and pay the whole balance with it."),
        ("How much should I set aside for taxes on 1099 income?",
         "Self-employment tax alone is about 14.13% of profit. With federal income tax, a single filer with $30,000 to $60,000 of profit and no other income owes roughly 16% to 20% of profit for 2026, and more with a day job or a state income tax. The calculator shows your own share."),
        ("What is the safe harbor for estimated taxes in 2026?",
         "You avoid the underpayment penalty if your withholding and timely estimated payments cover the smaller of 90% of your 2026 tax or 100% of your 2025 tax. If your 2025 AGI was more than $150,000 ($75,000 married filing separately), the 2026 Form 1040-ES says to use 110% of the 2025 tax instead."),
        ("Do I have to pay quarterly taxes if I only made a little on DoorDash?",
         "Only if you expect to owe $1,000 or more after withholding and refundable credits. Self-employment tax starts at $400 of net earnings, so a small side income can still owe tax at filing; it just may not require quarterly payments. If you also have a W-2 job, raising your withholding can cover it."),
        ("Does this calculator include state tax?",
         "No. It is federal only. Most states with an income tax set their own estimated payment rules and dates; check your state's revenue department."),
    ]
    return {
        "out": "tools/quarterly-estimated-tax-calculator/index.html", "slug": "tool-quarterly-estimated-tax-calculator",
        "crumb": ("Tools", "/tools/"),
        "seo_title": "Quarterly Estimated Tax Calculator 2026 (1099)",
        "meta": "Quarterly estimated tax calculator 2026 for 1099 and gig workers: SE tax, QBI, 2026 brackets, the 90/100/110% safe harbor and all four due dates.",
        "title": "Quarterly estimated tax calculator 2026 for 1099 and gig workers",
        "description": "A free 2026 quarterly estimated tax calculator for 1099 workers and gig drivers: self-employment tax, income tax, the safe harbor and the four due dates, with every step shown.",
        "dek": "A quarterly estimated tax calculator for 2026 in one place: what you owe, what you must pay to avoid the penalty, and when. Built on the 2026 Form 1040-ES, federal only, with every line shown.",
        "topic": "Taxes", "date_iso": "2026-12-06", "updated": "2026-12-06", "og": "og-tool-quarterly-estimated-tax-calculator.png",
        "cta": "receiptsnap", "cta_title": "Lower profit, lower payment.",
        "cta_text": "Every business expense you can prove comes off your profit. Receipt Snap reads a receipt on your iPhone in two seconds and keeps it there, with no account and nothing uploaded. Free for 15 scans a month.",
        "checked": f'Rates, dates and rules checked against the <a href="{IRS_ES}">2026 Form 1040-ES</a>, the <a href="{IRS_EST}">IRS estimated taxes page</a> (updated 23 Nov 2026) and <a href="{IRS_P505}">Publication 505</a> on {CHECKED}.',
        "takeaways": [
            "Pay estimated tax if you expect to owe <strong>$1,000 or more</strong> after withholding. 1099 income has none withheld.",
            "2026 dates: <strong>April 15, June 15, September 15, 2026 and January 15, 2027</strong>; or file and pay by February 1, 2027 instead of the January payment.",
            "Safe harbor: pay the smaller of <strong>90%</strong> of 2026 tax or <strong>100%</strong> of 2025 tax (<strong>110%</strong> if 2025 AGI was over $150,000).",
            f"$60,000 of profit, single: about {m(ex['total'])} of federal tax, {m(ex['q'])} a quarter.",
        ],
        "faq": faq,
        "sources": [("IRS: 2026 Form 1040-ES, Estimated Tax for Individuals", IRS_ES),
                    ("IRS: Estimated taxes (updated 23 Nov 2026)", IRS_EST),
                    ("IRS Publication 505 (2026): Tax Withholding and Estimated Tax", IRS_P505),
                    ("IRS Topic 554: Self-employment tax", IRS_TC554),
                    ("IRS Direct Pay", IRS_DIRECTPAY)],
        "related": ["schedule-c-expense-categories", "delivery-driver-mileage-deduction", "do-you-need-receipts-for-tax-deductions"],
        "body": body, "style": TOOL_CSS, "script": js,
        "ld_extra": [webapp("Quarterly estimated tax calculator 2026", SITE + "/tools/quarterly-estimated-tax-calculator/",
                            "Estimates 2026 federal quarterly estimated tax for self-employed and 1099 workers.")],
    }


# ===========================================================================
# 3. Invoice generator (the six country editors from gen5, one page)
# ===========================================================================
INV_ORDER = ["us", "gb", "ca", "au", "ae", "in"]
INV_NAMES = {"us": "United States", "gb": "United Kingdom", "ca": "Canada", "au": "Australia", "ae": "United Arab Emirates", "in": "India"}


def invoice_page():
    by = {c["code"]: c for c in gen5.COUNTRIES}
    live = gen5.editor(by["us"]["editor"])
    tpls = "".join(f'<template id="tpl-{c}">{gen5.editor(by[c]["editor"])}</template>' for c in INV_ORDER if c != "us")
    sel = "".join(f'<option value="{c}">{INV_NAMES[c]}</option>' for c in INV_ORDER)
    pick = (f'<div class="calc no-print" style="padding:18px 22px"><label for="inv-country">Country rules for this invoice</label>'
            f'<select id="inv-country">{sel}</select><p class="hint" style="margin:10px 0 0">Changing country starts a fresh invoice with that country\'s heading, tax number and tax lines. Each country keeps its own draft in this browser.</p></div>')
    switch_js = """<script>(function(){
  var s=document.getElementById('inv-country'); if(!s) return;
  var codes=['us'].concat([].map.call(document.querySelectorAll('template[id^=tpl-]'),function(t){return t.id.slice(4);}));
  var cache={us:document.getElementById('fill').cloneNode(true)};
  s.addEventListener('change',function(){
    var cur=document.getElementById('fill'), c=s.value, node;
    if(c==='us') node=cache.us.cloneNode(true);
    else { var t=document.getElementById('tpl-'+c); if(!t) return; node=t.content.firstElementChild.cloneNode(true); }
    cur.parentNode.replaceChild(node,cur); window.duneInvoice(node);
  });
})();</script>"""
    hflow = charts.flow(
        "free-invoice-generator-how-it-works",
        "How this free invoice generator works",
        [("1. Pick a country", "heading, tax number\nand tax lines set"), ("2. Fill it in", "totals and tax\nworked out as you type"),
         ("3. Print", "Save as PDF in\nyour print dialog"), ("4. Send", "attach the PDF\nto your email")],
        note="Everything runs in your browser. The draft is kept in this browser's local storage only, until you press Clear.")
    rows = [["United States", "Invoice", "Tax ID (optional)", "Sales tax line (rate you enter)"],
            ["United Kingdom", "VAT Invoice, or Invoice", "VAT registration no.", "VAT 20% / 5% / 0% per line"],
            ["Canada", "Invoice", "GST/HST number", "GST/HST (+PST/QST) by province"],
            ["Australia", "Tax Invoice", "ABN", "GST 10% per line"],
            ["UAE", "Tax Invoice", "TRN", "VAT 5%, shown in AED"],
            ["India", "Tax Invoice", "GSTIN, HSN/SAC", "CGST + SGST or IGST"]]
    htab = charts.table_card("free-invoice-generator-country-rules", "What changes when you pick a country",
                             ["Country", "Heading", "Tax number", "Tax lines"], rows, col_w=[160, 210, 190, 256])
    body = f"""
<p>This <strong>free invoice generator</strong> makes a real invoice in your browser and saves it as a PDF. There is no sign up, no watermark and no account. Pick a country and it uses that country's rules: the right heading, the tax number label, and the tax lines worked out as you type, for the US, UK, Canada, Australia, the UAE and India. Nothing you type is sent anywhere.</p>

<h2>Free invoice generator</h2>
{pick}
{live}
{tpls}

<p>To save the PDF, press <strong>Print or save as PDF</strong>, then choose <strong>Save as PDF</strong> as the printer (on an iPhone, pinch out on the print preview and share it). Only the invoice prints; the buttons and this page do not.</p>

{charts.figure("free-invoice-generator-how-it-works", hflow, "Free invoice generator steps: pick a country, fill it in, print to PDF, send", "Four steps, and none of them involve a server.")}

<h2>What each country's rules change</h2>

{charts.figure("free-invoice-generator-country-rules", htab, "Free invoice generator country rules: heading, tax number and tax lines for the US, UK, Canada, Australia, UAE and India", "The generator switches all three when you change country. Each country's full rules, with the law cited, are on its template page.")}

<p>Most free invoice generators give you one blank form with a "tax %" box. That is fine in the US, where no federal law sets what an invoice must show. In other countries a missing field can cost your customer their tax credit, and then they ask you to reissue it. The rules each country's editor follows, with the clause cited next to each field:</p>
<ul>
  <li><a href="/invoice-templates/us-invoice.html">US invoice template</a>: no federal format; what to include anyway, and the $2,000 1099-NEC line for 2026.</li>
  <li><a href="/invoice-templates/uk-vat-invoice.html">UK invoice template</a>: what GOV.UK requires on every invoice, and the extra VAT fields.</li>
  <li><a href="/invoice-templates/canada-gst-hst-invoice.html">Canada GST/HST invoice</a>: the CRA's three bands and every province's rate.</li>
  <li><a href="/invoice-templates/australia-tax-invoice.html">Australian tax invoice</a>: the ATO's seven details and the $1,000 rule.</li>
  <li><a href="/invoice-templates/uae-tax-invoice.html">UAE tax invoice</a>: Article 59 fields and VAT in AED.</li>
  <li><a href="/invoice-templates/india-gst-invoice.html">GST invoice format</a>: Rule 46 particulars, HSN/SAC, CGST and SGST or IGST.</li>
</ul>

<!--cta-->

<h2>Worked example: a freelance invoice in the UK</h2>

<p>A VAT-registered designer bills a client for 3 days at £400 and a £60 stock licence. Pick United Kingdom, leave "I am VAT registered" ticked, and enter two lines at 20%:</p>
<table class="facts">
  <thead><tr><th>Line</th><th>Qty × price</th><th>Net</th><th>VAT 20%</th></tr></thead>
  <tbody>
    <tr><td>Design work, days</td><td>3 × £400.00</td><td>£1,200.00</td><td>£240.00</td></tr>
    <tr><td>Stock image licence</td><td>1 × £60.00</td><td>£60.00</td><td>£12.00</td></tr>
    <tr><td><strong>Total</strong></td><td></td><td>£1,260.00</td><td><strong>£1,512.00</strong> including £252.00 VAT</td></tr>
  </tbody>
</table>
<p>The heading reads VAT Invoice. Untick VAT registered and it becomes a plain invoice, the VAT lines go, and the total is £1,260.00. That is the right invoice for a sole trader under the VAT threshold.</p>

<h2>Is a free invoice generator safe for client data?</h2>

<p>This one keeps everything on your device. The page has no form that submits anywhere, and the draft sits in your browser's local storage so a refresh does not lose it. Press <strong>Clear</strong> twice to delete it. On a shared computer, clear it when you are done. Many generators that call themselves free store your invoices on their server so they can email you later, or add their logo to the PDF; check before you put a client's address into one.</p>

<p>If you send invoices every week, a phone app saves retyping your details each time. When the invoice is paid, the record you keep for your own taxes is the matching receipt: <a href="/posts/do-you-need-receipts-for-tax-deductions.html">what counts as proof of an expense</a> covers the US rule, and <a href="/posts/how-long-to-keep-receipts.html">how long to keep receipts and invoices</a> covers five countries. Self-employed in the US? Your invoices are your income; the <a href="/tools/quarterly-estimated-tax-calculator/">quarterly estimated tax calculator</a> works out what to set aside from each one.</p>
"""
    faq = [
        ("Is this invoice generator really free with no sign up?",
         "Yes. There is no account, no email, no watermark and no limit. It runs in your browser and saves the PDF through your browser's own print dialog."),
        ("How do I make an invoice PDF for free?",
         "Fill in the invoice above, press Print or save as PDF, and choose Save as PDF as the printer. On an iPhone, open the print preview, pinch out on it and share the PDF."),
        ("What should be on an invoice?",
         "At minimum: the word Invoice, a unique number, the date, your name and contact details, the customer's name, what you supplied with quantities and prices, the total, and how to pay. VAT, GST and HST countries add your tax number, the tax rate and amount, and sometimes the customer's tax number; each country page lists its rules."),
        ("Does my invoice data get saved anywhere?",
         "Only in this browser, in local storage, so you can come back to the draft. Nothing is uploaded. Press Clear twice to delete it."),
        ("Can I use this invoice generator for a VAT or GST invoice?",
         "Yes for the UK, Canada, Australia, the UAE and India: pick the country and leave the registered box ticked. India B2B invoices above ₹5 crore turnover must also be registered on the Invoice Registration Portal, which a PDF cannot do."),
        ("Can I add my logo?",
         "Not in this browser version: the invoice uses your business name as its heading. PaidSnap, our iPhone app, does put your logo on the PDF."),
    ]
    return {
        "out": "tools/invoice-generator/index.html", "slug": "tool-invoice-generator",
        "crumb": ("Tools", "/tools/"),
        "seo_title": "Free Invoice Generator: No Sign Up, PDF, Tax Rules",
        "meta": "Free invoice generator with no sign up: fill it in, save as PDF. Uses US, UK VAT, Canada GST/HST, Australia GST, UAE VAT or India GST rules. Nothing uploaded.",
        "title": "Free invoice generator: no sign up, a real PDF, your country's tax rules",
        "description": "A free invoice generator that runs in your browser: pick the US, UK, Canada, Australia, UAE or India, fill it in with tax worked out, and save a PDF. No account, nothing uploaded.",
        "dek": "A free invoice generator with your country's rules built in. Fill it in, print to PDF, send it. No sign up, no watermark, and what you type never leaves your browser.",
        "topic": "Invoices", "date_iso": "2026-12-06", "updated": "2026-12-06", "og": "og-tool-invoice-generator.png",
        "cta": "paidsnap", "cta_title": "Invoicing every week? Do it on your iPhone.",
        "cta_text": "PaidSnap keeps your details, your clients and your invoice numbers, sets the tax lines for 16 countries, and sends a real PDF from your phone. No account; the free plan covers three documents a month.",
        "checked": f'Country rules as cited on each template page, checked 15 November 2026. Generator tested in Chrome on {CHECKED}.',
        "takeaways": [
            "No sign up, no watermark, no limit. The PDF comes from your browser's Save as PDF.",
            "Six rule sets: US, UK VAT, Canada GST/HST by province, Australia GST, UAE VAT in AED, India CGST/SGST or IGST.",
            "Nothing is uploaded. The draft stays in this browser until you clear it.",
            "Not VAT or GST registered? Untick the box and it becomes a plain invoice.",
        ],
        "faq": faq,
        "sources": [("GOV.UK: Invoices, what they must include", gen5.UK_INVOICE),
                    ("ATO: Tax invoices", gen5.AU_TAXINV),
                    ("CRA: Input tax credits, invoice information", gen5.CA_ITC),
                    ("UAE FTA: Tax invoices", gen5.UAE_FTA_INV),
                    ("IRS: What kind of records should I keep", gen5.US_RECORDS)],
        "related": ["do-you-need-receipts-for-tax-deductions", "how-long-to-keep-receipts", "schedule-c-expense-categories"],
        "body": body, "style": gen5.EDITOR_CSS + TOOL_CSS, "script": gen5.EDITOR_JS + switch_js,
        "ld_extra": [webapp("Free invoice generator", SITE + "/tools/invoice-generator/",
                            "Makes an invoice in the browser with US, UK, Canada, Australia, UAE or India tax rules and saves it as a PDF.")],
    }


TOOLS = []


def hub():
    cards = "".join(
        f'<a class="post-card reveal" href="/{t["out"][:-len("index.html")]}"><span class="topic">{t["topic"]}</span>'
        f'<h3>{html.escape(t["title"])}</h3><p>{html.escape(t["description"])}</p><span class="when">Free · runs in your browser</span></a>'
        for t in TOOLS)
    body = f'''<section class="hub-head"><div class="wrap">
  <span class="eyebrow">Free tools</span>
  <h1>Free tax calculators and an invoice generator for the self-employed</h1>
  <p>Free tax calculators for the self-employed, and an invoice generator. Three tools for people who work for themselves: what your 2026 miles are worth, what to pay the IRS each quarter, and an invoice that follows your country's rules. Each runs in your browser, shows its working, and cites the rule it follows. Nothing you type is sent anywhere.</p>
</div></section>
<section class="hub-group"><div class="wrap"><div class="grid g-3">{cards}</div></div></section>
<section class="hub-group"><div class="wrap">
  <div class="gh"><h2>Templates and guides that go with them</h2><p>The paper side of the same jobs.</p></div>
  <p><a href="/templates/mileage-log/">Printable mileage log</a> · <a href="/invoice-templates/">Invoice templates by country</a> · <a href="/posts/irs-mileage-rate-2026.html">IRS mileage rate 2026</a> · <a href="/posts/schedule-c-expense-categories.html">Schedule C expense categories</a> · <a href="/compare/drivesnap-vs-mileiq/">DriveSnap vs MileIQ</a> · <a href="/writing/">All guides</a></p>
  <p style="margin-top:14px">The same jobs as iPhone apps, each keeping your records on the phone: <a href="/drivesnap/">DriveSnap</a> for mileage, <a href="/receiptsnap/">Receipt Snap</a> for receipts, <a href="/paidsnap/">PaidSnap</a> for invoices, and <a href="/todo/">ToDo</a> for the list of what is due.</p>
</div></section>'''
    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Free tools", "url": f"{SITE}/tools/",
          "hasPart": [{"@type": "WebApplication", "name": t["title"], "url": SITE + "/" + t["out"][:-len("index.html")]} for t in TOOLS]}
    render(out="tools/index.html", title="Free Tax Calculators for the Self-Employed · Dune Apps",
           description="Free tax calculators for the self-employed: 2026 mileage deduction, quarterly estimated tax for 1099 workers, and an invoice generator. In your browser.",
           canonical=f"{SITE}/tools/", body=body, og_image="og-tools.png", priority="0.9",
           head='<script type="application/ld+json">' + json.dumps(ld) + "</script>")


def main():
    from content_posts import INDEX
    TOOLS[:] = [mileage_page(), quarterly_page(), invoice_page()]
    for t in TOOLS:
        render_article(t, INDEX)
        print("tool:", t["out"])
    hub()
    print("tools hub")


if __name__ == "__main__":
    main()
