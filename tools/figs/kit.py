"""Small drawing kit shared by every figure, so all of them look like one hand drew them.

HTML pieces are for real text (prompts, replies, JSON). SVG pieces are for shapes.
Colours: teal = the thing we teach or the right path, coral = trouble, amber = a warning
or something half right, ink = the model, grey = background.
"""
import html
import itertools

_ids = itertools.count(1)


def e(s):
    return html.escape(str(s), quote=False)


def arabic(s):
    """Mark an Arabic text, or the Arabic half of a label in two languages."""
    import re
    return re.sub(r'(^|  /  )([\u0600-\u06ff][^<>/]*[\u0600-\u06ff؟])$', r'\1<span lang="ar" dir="rtl">\2</span>', s)


def rich(s):
    """**bold**, [[coral mark]], {{teal mark}} and `code` inside escaped text."""
    import re
    s = e(s).replace('```', '&#96;&#96;&#96;').replace('\\*', '&#42;')
    s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s)
    s = re.sub(r'\[\[(.+?)\]\]', r'<mark class="bad">\1</mark>', s, flags=re.S)
    s = re.sub(r'\{\{(.+?)\}\}', r'<mark class="good">\1</mark>', s, flags=re.S)
    s = arabic(s)
    return re.sub(r'`([^`]+)`', r'<code>\1</code>', s)


# ------------------------------------------------------------------ HTML

def panel(label, text, tone='', mono=False, rtl=False):
    """One real thing on a card: a prompt, a reply, a file."""
    cls = f'fx-panel {("fx-" + tone) if tone else ""} {"fx-mono" if mono else ""}'
    d = ' lang="ar" dir="rtl"' if rtl else ''
    lab = f'<span class="fx-label">{arabic(e(label))}</span>' if label else ''
    return f'<div class="{cls.strip()}">{lab}<div class="fx-text"{d}>{rich(text)}</div></div>'


def cols(*cells, widths=None, gap=None):
    w = widths or ' '.join(['1fr'] * len(cells))
    st = f'grid-template-columns:{w}' + (f';gap:{gap}' if gap else '')
    return f'<div class="fx-cols" style="{st}">{"".join(cells)}</div>'


def stack(*cells):
    return f'<div class="fx-stack">{"".join(cells)}</div>'


def arrow(text='', down=False):
    return f'<div class="fx-arrow{" fx-arrow--down" if down else ""}"><span>{e(text)}</span></div>'


def tokens(parts, rtl=False, label='', note=''):
    d = ' lang="ar" dir="rtl"' if rtl else ''
    chips = ''.join(f'<span class="fx-tok t{i % 4}">{e(p).replace(" ", "&nbsp;")}</span>' for i, p in enumerate(parts))
    lab = f'<span class="fx-label">{e(label)}</span>' if label else ''
    n = f'<span class="fx-count">{e(note)}</span>' if note else ''
    return f'<div class="fx-tokrow">{lab}<div class="fx-toks"{d}>{chips}</div>{n}</div>'


def hbars(rows, unit='', top=None, width='11em'):
    """rows: (label, value, shown text, tone)"""
    m = top or max(r[1] for r in rows) or 1
    out = ''
    for label, v, shown, *tone in rows:
        t = tone[0] if tone else 'teal'
        out += (f'<div class="fx-bar" style="grid-template-columns:{width} 1fr"><span class="fx-bar__l">{rich(label)}</span>'
                f'<span class="fx-bar__t"><i class="b-{t}" style="width:{max(0.6, 100 * v / m):.1f}%"></i><b>{e(shown)}</b></span></div>')
    return f'<div class="fx-bars">{out}</div>'


def table(rows, head=True, marks=None):
    """rows of text; cells may use rich marks. marks: {(r, c): tone}"""
    marks = marks or {}
    out = ''
    for r, row in enumerate(rows):
        tag = 'th' if head and r == 0 else 'td'
        out += '<tr>' + ''.join(f'<{tag} class="{("c-" + marks[(r, c)]) if (r, c) in marks else ""}">{rich(x)}</{tag}>'
                                for c, x in enumerate(row)) + '</tr>'
    return f'<table class="fx-table">{out}</table>'


def chat(turns):
    """turns: (who, text[, tone]) who = user | model | system | tool | app"""
    out = ''
    names = dict(user='student', model='model', system='system', tool='tool', app='your code')
    for who, text, *tone in turns:
        t = f' fx-{tone[0]}' if tone else ''
        rtl = ' lang="ar" dir="rtl"' if any('\u0600' <= ch <= '\u06ff' for ch in text[:6]) else ''
        out += f'<div class="fx-turn w-{who}{t}"><span class="fx-who">{names[who]}</span><div class="fx-say"{rtl}>{rich(text)}</div></div>'
    return f'<div class="fx-chat">{out}</div>'


def grid(cells, cols_n=10):
    """Small squares, one per test case. tone: ok | bad | half | off"""
    return (f'<div class="fx-grid" style="grid-template-columns:repeat({cols_n},1fr)">'
            + ''.join(f'<i class="g-{t}"><span>{e(x)}</span></i>' for x, t in cells) + '</div>')


# ------------------------------------------------------------------ SVG

class Svg:
    def __init__(self, w=940, h=360, label='Diagram'):
        self.w, self.h, self.label, self.o = w, h, label, []
        self.mid = f'k{next(_ids)}'

    def add(self, s):
        self.o.append(s)
        return self

    def rect(self, x, y, w, h, tone='', r=10, dash=False):
        c = {'': 'dg-box', 'alt': 'dg-box dg-box--alt', 'dark': 'dg-box dg-box--dark', 'warm': 'dg-box dg-box--warm',
             'amber': 'dg-box dg-box--amber', 'grey': 'dg-box dg-box--grey', 'none': 'dg-box dg-box--none'}[tone]
        return self.add(f'<rect class="{c}" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}"'
                        + (' stroke-dasharray="7 5"' if dash else '') + '/>')

    def fill(self, x, y, w, h, colour='teal', r=4, op=1):
        return self.add(f'<rect class="dg-fill-{colour}" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" opacity="{op}"/>')

    def text(self, x, y, s, size=18, bold=False, anchor='middle', tone='', rtl=False):
        c = {'': '', 'muted': ' k-muted', 'light': ' k-light', 'teal': ' k-teal', 'coral': ' k-coral', 'amber': ' k-amber'}[tone]
        lines = str(s).split('\n')
        d = ' direction="rtl" lang="ar"' if rtl else ''
        sp = ''.join(f'<tspan x="{x}" dy="{0 if i == 0 else round(size * 1.3, 1)}">{e(l)}</tspan>' for i, l in enumerate(lines))
        return self.add(f'<text class="k-t{c}" x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}"'
                        f'{" font-weight=" + chr(34) + "700" + chr(34) if bold else ""}{d}>{sp}</text>')

    def box(self, x, y, w, h, title, sub='', tone='', size=18):
        """A box with a bold line and an optional small line, both centred."""
        self.rect(x, y, w, h, tone)
        lt = 'light' if tone == 'dark' else ''
        n1, n2 = title.count('\n') + 1, (sub.count('\n') + 1 if sub else 0)
        tall = n1 * size * 1.3 + n2 * 16 * 1.3
        y0 = y + (h - tall) / 2 + size
        self.text(x + w / 2, y0, title, size, True, tone=lt)
        if sub:
            self.text(x + w / 2, y0 + n1 * size * 1.3 - 1, sub, 16, tone=lt or 'muted')
        return self

    def line(self, x1, y1, x2, y2, tone='', head=True, dash=False, width=2):
        c = 'dg-line' + (f' dg-line--{tone}' if tone else '') + (' dg-line--dash' if dash else '')
        m = f' marker-end="url(#{self.mid})"' if head else ''
        return self.add(f'<line class="{c}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" style="stroke-width:{width}"{m}/>')

    def path(self, d, tone='', head=True, dash=False, width=2):
        c = 'dg-line' + (f' dg-line--{tone}' if tone else '') + (' dg-line--dash' if dash else '')
        m = f' marker-end="url(#{self.mid})"' if head else ''
        return self.add(f'<path class="{c}" d="{d}" style="stroke-width:{width}"{m}/>')

    def dot(self, x, y, r=7, colour='teal'):
        return self.add(f'<circle class="dg-fill-{colour}" cx="{x}" cy="{y}" r="{r}"/>')

    def cross(self, x, y, s=10):
        return self.add(f'<path d="M{x - s},{y - s} L{x + s},{y + s} M{x + s},{y - s} L{x - s},{y + s}" stroke="var(--coral)" stroke-width="5" stroke-linecap="round" fill="none"/>')

    def tick(self, x, y, s=10):
        return self.add(f'<path d="M{x - s},{y} L{x - s / 4},{y + s * .8} L{x + s},{y - s * .8}" stroke="var(--teal-bright)" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>')

    def out(self):
        return (f'<svg viewBox="0 0 {self.w} {self.h}" role="img" aria-label="{e(self.label)}"><defs><marker id="{self.mid}" viewBox="0 0 10 10" '
                f'refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-arrowhead" d="M0,0 L10,5 L0,10 z"/>'
                f'</marker></defs>{"".join(self.o)}</svg>')
