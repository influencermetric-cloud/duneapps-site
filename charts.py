"""Hand-built SVG charts and diagrams for guides and tools (added 6 Dec 2026).

Every chart is drawn from numbers passed in by the page that uses it, written to
assets/charts/<name>.svg, and placed with figure(): a plain <img> with width,
height and alt, so Google can index it as an image and it scales at any width.

House palette only: teal #1A4B44, lime #C3F04C, ink #0E1315, body #59666A,
ground #F1F3F5, card #FFFFFF. No stock art, no generated art.
"""
import html
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent
OUT = ROOT / "assets" / "charts"
TEAL, LIME, INK, BODY, GROUND, CARD, LINE, SAND = "#1A4B44", "#C3F04C", "#0E1315", "#59666A", "#F1F3F5", "#FFFFFF", "#DDE2E5", "#9DB8B2"
FONT = "Inter, -apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"
W = 880  # every chart is 880 wide; heights vary


def esc(s):
    return html.escape(str(s), quote=True)


def _svg(name, h, inner, title):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h}" width="{W}" height="{h}" '
           f'font-family="{FONT}" role="img"><title>{esc(title)}</title>'
           f'<rect width="{W}" height="{h}" rx="18" fill="{CARD}"/>{inner}</svg>\n')
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"{name}.svg").write_text(svg)
    return h


def figure(name, h, alt, caption):
    """The <figure> for a chart already written with one of the functions below."""
    return (f'<figure class="chart"><img src="/assets/charts/{name}.svg" width="{W}" height="{h}" '
            f'alt="{esc(alt)}" loading="lazy" decoding="async"><figcaption>{caption}</figcaption></figure>')


def text(x, y, s, size=16, fill=BODY, weight=400, anchor="start"):
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" font-weight="{weight}" '
            f'text-anchor="{anchor}">{esc(s)}</text>')


def hbars(name, title, rows, *, unit_fmt=lambda v: f"{v:,.0f}", note=None, highlight=None):
    """Horizontal bars. rows: [(label, value)]. highlight: index of the bar drawn in teal (others sand)."""
    top, rowh, left, right = 70, 52, 250, 120
    h = top + rowh * len(rows) + (54 if note else 24)
    vmax = max(v for _, v in rows) or 1
    inner = text(32, 42, title, 19, INK, 600)
    for i, (lab, v) in enumerate(rows):
        y = top + i * rowh
        bw = (W - left - right) * v / vmax
        col = TEAL if (highlight is None or i == highlight) else SAND
        inner += text(32, y + 24, lab, 15, INK, 500)
        inner += f'<rect x="{left}" y="{y + 6}" width="{max(bw, 2):.1f}" height="28" rx="6" fill="{col}"/>'
        inner += text(left + bw + 10, y + 26, unit_fmt(v), 15, INK, 600)
    if note:
        inner += text(32, h - 22, note, 13, BODY)
    return _svg(name, h, inner, title)


def columns(name, title, groups, series, *, unit_fmt=lambda v: f"{v:,.0f}", note=None, height=360):
    """Grouped columns. groups: [label]; series: [(series_label, colour, [values per group])]."""
    top, bottom, left, right = 112, 64, 70, 30
    h = height + (24 if note else 0)
    vmax = max(max(vals) for _, _, vals in series) or 1
    plot_h = height - top - bottom
    gw = (W - left - right) / len(groups)
    bw = min(64, (gw - 30) / len(series))
    inner = text(32, 42, title, 19, INK, 600)
    lx = 32
    for lab, col, _ in series:
        inner += f'<rect x="{lx}" y="58" width="14" height="14" rx="3" fill="{col}"/>' + text(lx + 22, 70, lab, 14, BODY)
        lx += 34 + len(lab) * 7.6
    base = top + plot_h
    inner += f'<line x1="{left}" y1="{base}" x2="{W - right}" y2="{base}" stroke="{LINE}" stroke-width="2"/>'
    for gi, g in enumerate(groups):
        gx = left + gi * gw + (gw - bw * len(series)) / 2
        for si, (_, col, vals) in enumerate(series):
            v = vals[gi]
            bh = plot_h * v / vmax
            x = gx + si * bw
            inner += f'<rect x="{x + 3:.1f}" y="{base - bh:.1f}" width="{bw - 6:.1f}" height="{max(bh, 1):.1f}" rx="5" fill="{col}"/>'
            inner += text(x + bw / 2, base - bh - 8, unit_fmt(v), 13, INK, 600, "middle")
        inner += text(left + gi * gw + gw / 2, base + 26, g, 14, INK, 500, "middle")
    if note:
        inner += text(32, h - 18, note, 13, BODY)
    return _svg(name, h, inner, title)


def timeline(name, title, points, *, note=None, active=None):
    """A horizontal timeline. points: [(date_label, caption)]. active: index drawn in lime with a ring."""
    h = 210 + (24 if note else 0)
    left, right, y = 80, 80, 120
    inner = text(32, 42, title, 19, INK, 600)
    inner += f'<line x1="{left}" y1="{y}" x2="{W - right}" y2="{y}" stroke="{TEAL}" stroke-width="4" stroke-linecap="round"/>'
    n = len(points)
    for i, (d, cap) in enumerate(points):
        x = left + (W - left - right) * (i / (n - 1) if n > 1 else 0.5)
        on = i == active
        inner += f'<circle cx="{x:.1f}" cy="{y}" r="{13 if on else 10}" fill="{LIME if on else CARD}" stroke="{TEAL}" stroke-width="4"/>'
        inner += text(x, y - 28, d, 16, INK, 700, "middle")
        for j, line in enumerate(cap.split("\n")):
            inner += text(x, y + 40 + j * 19, line, 14, BODY, 400, "middle")
    if note:
        inner += text(32, h - 18, note, 13, BODY)
    return _svg(name, h, inner, title)


def flow(name, title, steps, *, note=None):
    """Boxes left to right joined by arrows. steps: [(heading, 'line1\\nline2')]. Last box is lime."""
    n = len(steps)
    gap, left = 34, 32
    bw = (W - 2 * left - gap * (n - 1)) / n
    lines = max(len(s[1].split("\n")) for s in steps)
    bh = 70 + 19 * lines
    h = 80 + bh + (46 if note else 22)
    inner = text(32, 42, title, 19, INK, 600)
    for i, (head, body) in enumerate(steps):
        x = left + i * (bw + gap)
        last = i == n - 1
        inner += f'<rect x="{x:.1f}" y="64" width="{bw:.1f}" height="{bh}" rx="14" fill="{LIME if last else GROUND}" stroke="{TEAL if last else LINE}" stroke-width="2"/>'
        inner += text(x + 16, 96, head, 16, INK, 700)
        for j, line in enumerate(body.split("\n")):
            inner += text(x + 16, 124 + j * 19, line, 14, INK if last else BODY)
        if not last:
            ax = x + bw + 6
            inner += f'<path d="M{ax:.1f} {64 + bh / 2} h{gap - 14} m-8 -7 l8 7 l-8 7" fill="none" stroke="{TEAL}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'
    if note:
        inner += text(32, h - 18, note, 13, BODY)
    return _svg(name, h, inner, title)


def table_card(name, title, head, rows, *, col_w=None, note=None, bold_first=True):
    """A small table drawn as an image (for share-able reference cards). rows: [[cells]]."""
    n = len(head)
    col_w = col_w or [(W - 64) / n] * n
    rowh = 40
    h = 96 + rowh * len(rows) + (40 if note else 16)
    inner = text(32, 42, title, 19, INK, 600)
    x = 32
    inner += f'<rect x="24" y="58" width="{W - 48}" height="{rowh}" rx="8" fill="{TEAL}"/>'
    for c, w in zip(head, col_w):
        inner += text(x + 8, 84, c, 14, CARD, 600)
        x += w
    for r, row in enumerate(rows):
        y = 58 + rowh * (r + 1)
        if r % 2:
            inner += f'<rect x="24" y="{y}" width="{W - 48}" height="{rowh}" fill="{GROUND}"/>'
        x = 32
        for ci, (c, w) in enumerate(zip(row, col_w)):
            inner += text(x + 8, y + 26, c, 14, INK, 600 if (bold_first and ci == 0) else 400)
            x += w
    if note:
        inner += text(32, h - 16, note, 13, BODY)
    return _svg(name, h, inner, title)
