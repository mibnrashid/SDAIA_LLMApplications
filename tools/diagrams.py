"""diagrams.py — inline SVG for the `diagram` slides.

flow_svg() lays out boxes and arrows from a Screen line that contains
arrows. CUSTOM holds hand-drawn diagrams for slides where a flow chart
would not explain the idea (coordinates, curves, matrices, the U shape…).
No images, no network: every diagram is inline SVG styled by course-deck.css.
"""
import html
import math


def esc(s):
    return html.escape(s, quote=False)


def wrap(text, width):
    words, lines, cur = text.split(), [], ''
    for w in words:
        if cur and len(cur) + 1 + len(w) > width:
            lines.append(cur)
            cur = w
        else:
            cur = (cur + ' ' + w).strip()
    if cur:
        lines.append(cur)
    return lines or ['']


def marker(mid):
    return (f'<defs><marker id="{mid}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" '
            f'markerHeight="7" orient="auto-start-reverse"><path class="dg-arrowhead" d="M0,0 L10,5 L0,10 z"/>'
            f'</marker></defs>')


def text_block(x, y, lines, cls, lh, anchor='middle'):
    out = f'<text class="{cls}" x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}">'
    for k, l in enumerate(lines):
        out += f'<tspan x="{x:.1f}" dy="{0 if k == 0 else lh}">{esc(l)}</tspan>'
    return out + '</text>'


# ---------------------------------------------------------------- flow

W = 940
GAP = 46
T_FS, S_FS = 17, 14


def node_lines(node, bw, fmt):
    tw = max(6, int(bw / (T_FS * 0.56)))
    sw = max(6, int(bw / (S_FS * 0.52)))
    if 'stack' in node:
        parts = []
        for h, b in node['stack']:
            parts.append((wrap(fmt(h), tw), wrap(fmt(b), sw) if b else []))
        return parts
    return [(wrap(fmt(node['title']), tw), wrap(fmt(node['sub']), sw) if node.get('sub') else [])]


def part_h(tl, sl):
    return 16 + len(tl) * 21 + (len(sl) * 18 + 4 if sl else 0) + 10


def draw_node(x, y, bw, parts, dark=False, h=None):
    out = ''
    if len(parts) == 1:
        tl, sl = parts[0]
        hh = h or part_h(tl, sl)
        cls = 'dg-box dg-box--dark' if dark else 'dg-box'
        out += f'<rect class="{cls}" x="{x:.1f}" y="{y:.1f}" width="{bw:.1f}" height="{hh:.1f}" rx="10"/>'
        inner = len(tl) * 21 + (len(sl) * 18 + 4 if sl else 0)
        ty = y + (hh - inner) / 2 + 16
        out += text_block(x + bw / 2, ty, tl, 'dg-t dg-t--light' if dark else 'dg-t', 21)
        if sl:
            out += text_block(x + bw / 2, ty + len(tl) * 21 + 2, sl, 'dg-s dg-s--light' if dark else 'dg-s', 18)
        return out, hh
    yy = y
    for k, (tl, sl) in enumerate(parts):
        ph = part_h(tl, sl)
        cls = 'dg-box' + (' dg-box--alt' if k % 2 else '')
        out += f'<rect class="{cls}" x="{x:.1f}" y="{yy:.1f}" width="{bw:.1f}" height="{ph:.1f}" rx="8"/>'
        out += text_block(x + bw / 2, yy + 24, tl, 'dg-t', 21)
        if sl:
            out += text_block(x + bw / 2, yy + 24 + len(tl) * 21 + 2, sl, 'dg-s', 18)
        yy += ph + 8
    return out, yy - y - 8


def parts_h(parts):
    if len(parts) == 1:
        return part_h(*parts[0])
    return sum(part_h(*p) for p in parts) + 8 * (len(parts) - 1)


def flow_svg(spec, sid, fmt_plain=lambda x: x):
    mid = 'ah-' + sid.replace('.', '-')
    if spec['kind'] == 'branch':
        return branch_svg(spec, mid, fmt_plain)
    nodes = spec['nodes']
    n = len(nodes)
    longest = max(len(nd.get('title', '') + nd.get('sub', '')) if 'stack' not in nd else 60 for nd in nodes)
    per = 5 if longest < 34 else 4
    if n > per:
        rows_n = math.ceil(n / per)
        per = math.ceil(n / rows_n)
    rows = [nodes[i:i + per] for i in range(0, n, per)]
    cols = max(len(r) for r in rows)
    bw = (W - (cols - 1) * GAP) / cols
    out, y, prev_last = '', 0, None
    row_gap = 58
    for r_i, row in enumerate(rows):
        plist = [node_lines(nd, bw, fmt_plain) for nd in row]
        rh = max(parts_h(p) for p in plist)
        row_w = len(row) * bw + (len(row) - 1) * GAP
        x0 = (W - row_w) / 2
        for k, p in enumerate(plist):
            x = x0 + k * (bw + GAP)
            h = parts_h(p)
            dark = (r_i == 0 and k == 0) or (r_i == len(rows) - 1 and k == len(row) - 1)
            svg, _ = draw_node(x, y + (rh - h) / 2, bw, p, dark=dark and len(p) == 1, h=None)
            out += svg
            if k > 0:
                ax = x - GAP + 4
                out += (f'<line class="dg-line" x1="{ax:.1f}" y1="{y + rh / 2:.1f}" x2="{x - 4:.1f}" '
                        f'y2="{y + rh / 2:.1f}" marker-end="url(#{mid})"/>')
        if prev_last is not None:
            px, py = prev_last
            fx = x0 + bw / 2
            my = py + row_gap / 2
            out += (f'<path class="dg-line" d="M{px:.1f},{py + 2:.1f} L{px:.1f},{my:.1f} L{fx:.1f},{my:.1f} '
                    f'L{fx:.1f},{y - 4:.1f}" marker-end="url(#{mid})"/>')
        last_x = x0 + (len(row) - 1) * (bw + GAP) + bw / 2
        prev_last = (last_x, y + rh / 2 + parts_h(plist[-1]) / 2)
        y += rh + row_gap
    H = y - row_gap + 4
    return (f'<svg viewBox="-2 -2 {W + 4} {H + 4}" role="img" aria-label="Diagram">'
            f'{marker(mid)}{out}</svg>')


def branch_svg(spec, mid, fmt):
    branches = spec['branches']
    cols = max(len(b) for b in branches)
    rw = 230
    bw = (W - rw - GAP * (cols + 0.5)) / cols
    rowh, gap = 64, 18
    H = len(branches) * rowh + (len(branches) - 1) * gap
    out = ''
    rlines = wrap(fmt(spec['root']), 18)
    rh = 30 + len(rlines) * 21
    ry = (H - rh) / 2
    out += f'<rect class="dg-box dg-box--dark" x="0" y="{ry:.1f}" width="{rw}" height="{rh:.1f}" rx="10"/>'
    out += text_block(rw / 2, ry + 26, rlines, 'dg-t dg-t--light', 21)
    for b_i, br in enumerate(branches):
        y = b_i * (rowh + gap)
        cy = y + rowh / 2
        x = rw + GAP * 1.5
        out += (f'<path class="dg-line" d="M{rw:.1f},{H / 2:.1f} C{rw + 40:.1f},{H / 2:.1f} {x - 40:.1f},{cy:.1f} '
                f'{x - 4:.1f},{cy:.1f}" marker-end="url(#{mid})"/>')
        for k, nd in enumerate(br):
            xx = x + k * (bw + GAP)
            last = k == len(br) - 1
            cls = 'dg-box dg-box--alt' if last else 'dg-box'
            out += f'<rect class="{cls}" x="{xx:.1f}" y="{y:.1f}" width="{bw:.1f}" height="{rowh}" rx="10"/>'
            lines = wrap(fmt(nd), int(bw / 9.5))
            out += text_block(xx + bw / 2, cy - (len(lines) - 1) * 10.5 + 6, lines, 'dg-t', 21)
            if k > 0:
                out += (f'<line class="dg-line" x1="{xx - GAP + 4:.1f}" y1="{cy:.1f}" x2="{xx - 4:.1f}" '
                        f'y2="{cy:.1f}" marker-end="url(#{mid})"/>')
    return f'<svg viewBox="-2 -2 {W + 4} {H + 4}" role="img" aria-label="Diagram">{marker(mid)}{out}</svg>'


# ---------------------------------------------------------------- custom

def svg(sid, body, vb='0 0 640 400', label='Diagram'):
    mid = 'ah-' + sid.replace('.', '-')
    return f'<svg viewBox="{vb}" role="img" aria-label="{esc(label)}">{marker(mid)}{body.replace("#AH", "#" + mid)}</svg>'


def t(x, y, s, cls='dg-t', anchor='middle'):
    return f'<text class="{cls}" x="{x}" y="{y}" text-anchor="{anchor}">{esc(s)}</text>'


# Reusable examples from the CV course. Redraw or delete as needed; ids below are free.

def d_cosine(sid):  # 3.36a: vectors a, b, c
    X0, Y0, u = 200, 260, 55
    b = f'<line class="dg-line" x1="{X0 - 3 * u}" y1="{Y0}" x2="{X0 + 5 * u}" y2="{Y0}" marker-end="url(#AH)"/>'
    b += f'<line class="dg-line" x1="{X0}" y1="{Y0 + 2 * u}" x2="{X0}" y2="{Y0 - 4.3 * u}" marker-end="url(#AH)"/>'
    for (vx, vy, name, cls, dx, dy) in [(2, 4, 'b = (2, 4)', 'dg-line--teal', 12, 0), (1, 2, 'a = (1, 2)', 'dg-line--coral', 14, 18),
                                        (2, -1, 'c = (2, −1)', 'dg-line', 10, 20)]:
        b += (f'<line class="dg-line {cls}" x1="{X0}" y1="{Y0}" x2="{X0 + vx * u}" y2="{Y0 - vy * u}" '
              f'stroke-width="{6 if name[0] == "b" else 4}" marker-end="url(#AH)"/>')
        b += t(X0 + vx * u + dx, Y0 - vy * u + dy, name, 'dg-t', 'start')
    b += f'<path class="dg-line" fill="none" d="M{X0 + 0.45 * u},{Y0 - 0.9 * u} A {u} {u} 0 0 1 {X0 + 0.9 * u},{Y0 + 0.45 * u}"/>'
    b += t(X0 + 1.05 * u, Y0 - 0.05 * u, '90°', 'dg-s', 'start')
    return svg(sid, b, vb='0 0 640 380', label='Cosine similarity compares direction, not length')


def d_space(sid):  # 3.45
    b = '<rect class="dg-box" x="10" y="10" width="620" height="380" rx="14"/>'
    pairs = [(120, 110, 'dog photo', '"a photo of a dog"'), (420, 120, 'palm photo', '"a palm tree in the desert"'),
             (260, 290, 'car photo', '"a red car on a street"')]
    for x, y, img, txt in pairs:
        b += f'<rect class="dg-box dg-box--dark" x="{x - 50}" y="{y - 30}" width="100" height="60" rx="6"/>'
        b += t(x, y + 6, img, 'dg-s dg-s--light')
        b += f'<rect class="dg-box dg-box--amber" x="{x - 30}" y="{y + 44}" width="{len(txt) * 7.6 + 20}" height="34" rx="17"/>'
        b += t(x - 20, y + 66, txt, 'dg-s', 'start')
        b += f'<line class="dg-line dg-line--teal dg-line--dash" x1="{x}" y1="{y + 30}" x2="{x}" y2="{y + 44}"/>'
    b += t(320, 380, 'close together = good match', 'dg-s')
    return svg(sid, b)


# slide id -> drawing function, e.g. '1.21': d_tokens
CUSTOM = {}
