"""Audit every indexable page of duneapps.com as built: target, thin content, links in and out,
FAQ, images, title lead sharing, and whether the target search sits where it should.

    python3 -I seo/page_audit.py        -> seo/PAGE-AUDIT.csv and seo/PAGE-PLAN.md

Adapted on 6 Dec 2026 from the Blaze Infinity audit (one search, one page). Targets come from
the map table in seo/KEYWORD-MAP.md. Run it after `python3 build_all.py`.
"""
import collections, csv, html, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP_DIRS = {'.git', '_pages', '_ported', 'go', 'seo', 'downloads', 'brand', 'assets', '__pycache__', '.venv', '.github'}


def text_of(s):
    s = re.sub(r'(?s)<(script|style|nav|footer|svg|template)[^>]*>.*?</\1>', ' ', s)
    m = re.search(r'(?s)<main[^>]*>(.*?)</main>', s)
    s = m.group(1) if m else s
    return re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', ' ', s))).strip()


def url_of(rel):
    rel = rel.replace(os.sep, '/')
    return '/' + (rel[:-len('index.html')] if rel.endswith('index.html') else rel)


# Targets from the keyword map: | target | page | why |
targets = {}
kmap = os.path.join(ROOT, 'seo', 'KEYWORD-MAP.md')
if os.path.exists(kmap):
    for line in open(kmap, encoding='utf-8'):
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        if len(cells) >= 2 and cells[1].startswith('/'):
            targets[cells[1].split()[0]] = re.sub(r'\(.*?\)', '', cells[0]).strip().lower()

pages = {}
for dp, dns, fs in os.walk(ROOT):
    dns[:] = [d for d in dns if d not in SKIP_DIRS]
    for f in fs:
        if not f.endswith('.html'):
            continue
        rel = os.path.relpath(os.path.join(dp, f), ROOT)
        s = open(os.path.join(dp, f), encoding='utf-8', errors='ignore').read()
        if re.search(r"<meta name=['\"]robots['\"] content=['\"][^'\"]*noindex", s):
            continue
        url = url_of(rel)
        g = lambda p: html.unescape((re.search(p, s, re.S) or [None, ''])[1]).strip()
        body = text_of(s)
        m = re.search(r'(?s)<main[^>]*>(.*?)</main>', s)
        main = m.group(1) if m else s
        out = {l.split('#')[0] for l in re.findall(r'href="(/[^"]*)"', main)
               if not l.endswith(('.pdf', '.png', '.csv', '.xlsx', '.svg'))}
        imgs = re.findall(r'<img [^>]*>', main)
        pages[url] = dict(url=url, title=g(r'<title>(.*?)</title>'), desc=g(r'<meta name="description" content="(.*?)"'),
                          h1=re.sub('<[^>]+>', '', g(r'<h1[^>]*>(.*?)</h1>')), h2=[re.sub('<[^>]+>', '', h).lower() for h in re.findall(r'<h2[^>]*>(.*?)</h2>', main, re.S)],
                          words=len(body.split()), first=' '.join(body.split(re.sub('<[^>]+>', '', g(r'<h1[^>]*>(.*?)</h1>')).strip() or '\x00', 1)[-1].split()[:100]).lower(), out=out,
                          faq='FAQPage' in s, imgs=len(imgs), img_alt_missing=sum(1 for i in imgs if 'alt="' not in i or 'alt=""' in i),
                          h1s=len(re.findall(r'<h1[ >]', main)))

inlinks = collections.Counter()
for p in pages.values():
    for l in p['out']:
        if l in pages and l != p['url']:
            inlinks[l] += 1


def kind(u):
    if u.startswith('/posts/'): return 'guide'
    if u.startswith('/tools/') and u != '/tools/': return 'tool'
    if u.startswith('/invoice-templates/') and u != '/invoice-templates/': return 'template'
    if u.startswith('/templates/'): return 'template'
    if u.endswith('/privacy/'): return 'legal'
    if u in ('/', '/writing/', '/invoice-templates/', '/tools/'): return 'hub'
    return 'app / page'


def lead_of(title):
    return ' '.join(re.findall(r'[a-z0-9]+', title.lower().split(':')[0].split('·')[0])[:3])


lead = collections.defaultdict(list)
for p in pages.values():
    if kind(p['url']) not in ('legal',):
        lead[lead_of(p['title'])].append(p['url'])

rows = []
for p in pages.values():
    k, issues, actions = kind(p['url']), [], []
    if k == 'legal':
        continue
    t = targets.get(p['url'])
    n_in = inlinks[p['url']]
    need = {'guide': 3, 'tool': 4, 'template': 2, 'hub': 2, 'app / page': 3}[k]
    if n_in < need:
        issues.append(f'only {n_in} internal links in'); actions.append(f'add {need - n_in}+ body links from related pages')
    if len([l for l in p['out'] if l in pages and l != p['url']]) < 5 and k in ('guide', 'tool', 'template'):
        issues.append('under 5 internal links out'); actions.append('link 5+ related pages in the body')
    minw = {'guide': 1200, 'tool': 900, 'template': 700, 'hub': 250, 'app / page': 500}[k]
    if p['words'] < minw:
        issues.append(f'thin: {p["words"]} words'); actions.append('add worked example, steps, FAQ')
    if k in ('guide', 'tool', 'template', 'app / page') and not p['faq']:
        issues.append('no FAQ'); actions.append('add 4 to 6 real questions with FAQPage schema')
    if k in ('guide', 'tool', 'template') and p['imgs'] == 0:
        issues.append('no images'); actions.append('add an SVG chart/diagram or a real app screenshot')
    if p['img_alt_missing']:
        issues.append(f'{p["img_alt_missing"]} images without alt'); actions.append('write alt text')
    if p['h1s'] != 1:
        issues.append(f'{p["h1s"]} h1 tags'); actions.append('exactly one h1')
    if not t:
        issues.append('no target in KEYWORD-MAP'); actions.append('choose one search for this page')
    else:
        words = [w for w in re.findall(r'[a-z0-9]+', t) if w not in ('the', 'a', 'for', 'and', 'of', 'to', 'in', 'vs')]
        has = lambda s: all(w in s for w in words)
        if not lead_of(p['title']) or not has(p['title'].lower()):
            issues.append('target not in title'); actions.append(f'title should lead with "{t}"')
        elif not re.sub(r'[^a-z0-9 ]', '', p['title'].lower()).startswith(re.sub(r'[^a-z0-9 ]', '', t)[:12]):
            issues.append('title does not lead with target'); actions.append(f'start the title with "{t}"')
        if not has(p['h1'].lower()):
            issues.append('target not in h1'); actions.append('put the target words in the h1')
        if not has(p['first']):
            issues.append('target not in first 100 words'); actions.append('say the target phrase in the opening paragraph')
        if k in ('guide', 'tool') and not any(has(h) for h in p['h2']):
            issues.append('target not in any h2'); actions.append('one h2 should carry the target phrase')
    if k != 'legal' and len(lead[lead_of(p['title'])]) > 1:
        issues.append('title lead shared with ' + ', '.join(u for u in lead[lead_of(p['title'])] if u != p['url'])[:120])
        actions.append('give each page its own target (seo/KEYWORD-MAP.md)')
    if len(p['title']) > 62: issues.append(f'title {len(p["title"])} chars'); actions.append('shorten title to ~60')
    if not (110 <= len(p['desc']) <= 165): issues.append(f'description {len(p["desc"])} chars'); actions.append('description 120 to 160 chars, target words first')
    rows.append(dict(url=p['url'], kind=k, target=t or '', title=p['title'], words=p['words'], links_in=n_in,
                     links_out=len(p['out']), images=p['imgs'], faq=p['faq'], issues='; '.join(issues),
                     actions='; '.join(dict.fromkeys(actions))))

order = ['hub', 'tool', 'app / page', 'guide', 'template']
rows.sort(key=lambda r: (order.index(r['kind']), r['url']))
with open(os.path.join(ROOT, 'seo', 'PAGE-AUDIT.csv'), 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)

cnt = collections.Counter()
for r in rows:
    for i in r['issues'].split('; '):
        if i: cnt[re.sub(r'\d+', 'N', i.split(' with ')[0])] += 1
with open(os.path.join(ROOT, 'seo', 'PAGE-PLAN.md'), 'w') as f:
    f.write(f'# Page-by-page plan ({len(rows)} indexable pages, as built)\n\nFull table: seo/PAGE-AUDIT.csv.\n\n## Issues across the site\n')
    for i, n in cnt.most_common(): f.write(f'- {n} pages: {i}\n')
    f.write('\n## Every page\n| Page | Target | Words | In | Img | Issues |\n|---|---|---|---|---|---|\n')
    for r in rows:
        f.write(f"| {r['url']} | {r['target']} | {r['words']} | {r['links_in']} | {r['images']} | {r['issues']} |\n")
print(len(rows), 'pages')
for i, n in cnt.most_common(30): print(f'  {n:3d}  {i}')
