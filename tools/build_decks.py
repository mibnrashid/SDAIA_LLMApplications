"""build_decks.py — render content/slides-dayN.md into slides/dayN.html.

    python tools/build_decks.py          # all three days
    python tools/build_decks.py 2        # one day
    python tools/build_decks.py day2-act3    # a draft, content/draft/day2-act3.md, into slides/_day2-act3.html

One `###` heading = one <section class="slide">. The Type line picks the
layout; Screen is the visible text (split on " · " and " | "); Notes go to
the presenter-notes panel. [STRETCH] and (cut first) are stripped from
anything visible and kept in the notes. The output is plain static HTML on
the shared deck engine (assets/deck.js + deck.css + course-deck.css).
"""
import html
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from diagrams import CUSTOM, flow_svg  # noqa: E402
from figs import load as load_figs  # noqa: E402

FIGS = load_figs()

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TITLES = {1: 'Talk to the model',
          2: 'Give it knowledge',
          3: 'Give it tools',
          4: 'Prove it, protect it, ship it',
          5: 'Show it'}
DATES = {1: 'Sunday 27 December 2026', 2: 'Monday 28 December 2026', 3: 'Tuesday 29 December 2026',
         4: 'Wednesday 30 December 2026', 5: 'Thursday 31 December 2026'}

# the box that shows the answers of a quiz. It stands here and not in assets/, so a new deck never needs a new style file
QUIZ_CSS = '''  <style>
    .qa { position: absolute; opacity: 0; }
    .qa-l { justify-self: end; align-self: start; width: max-content; margin: 0.5em 0 0 auto; display: block; font-size: 0.66em; font-weight: 600; color: var(--teal-dark); border: 1px solid var(--border); border-radius: 999px; padding: 0.25em 0.9em; cursor: pointer; background: var(--card); }
    .qa:focus-visible ~ .qa-l { outline: 2px solid var(--teal); }
    .quiz .ans { display: none; font-style: normal; font-weight: 600; font-size: 0.86em; color: var(--teal-dark); }
    .qa:checked ~ .quiz .ans { display: block; }
    .qa:checked ~ .quiz { gap: 0.3em; font-size: 0.84em; }
    .qa:checked ~ .quiz li { padding-block: 0.32em; }
    @media print { .qa-l { display: none; } .qa ~ .quiz .ans { display: block; } .qa ~ .quiz { gap: 0.3em; font-size: 0.84em; } .qa ~ .quiz li { padding-block: 0.32em; } }
  </style>
'''

ACTIVITY_LINKS = {
    'Introductions': (None, 'Icebreaker'),
    'pre-test': ('../assessment/pretest.html', 'Pre-test'),
    'Post-test': ('../assessment/posttest.html', 'Post-test'),
    'Theory exam': ('../assessment/exam.html', 'Theory exam'),
    **{f'Lab {d}{x}': (f'../notebooks/index.html#day{d}', 'Lab') for d in (1, 2, 3, 4) for x in 'AB'},
    'project': ('../project/index.html', 'Project'),
    **{f'Review {n}': (f'../notebooks/index.html#day{n + 1}', 'Review lab') for n in (1, 2, 3)},
}

LABEL_RE = re.compile(r'^(Act|Day|Stage|Step|Lab|Layer|Position|Route) \d+$')


# ---------------------------------------------------------------- parsing

def parse(day, path=None):
    text = open(path or os.path.join(ROOT, 'content', f'slides-day{day}.md'), encoding='utf-8').read()
    slides, section = [], ''
    cur = None
    for line in text.splitlines():
        if line.startswith('## '):
            section = line[3:].strip()
            cur = None
        elif line.startswith('### '):
            m = re.match(r'### (\d+\.\d+[a-z]?) · (.+)', line)   # 1.99a: an added slide keeps later numbers stable
            cur = {'id': m.group(1), 'title': m.group(2).strip(), 'section': section}
            slides.append(cur)
        elif cur is not None:
            for k in ('Type', 'Screen', 'Answers', 'Demo', 'Notes'):       # "Demo: yes" puts the disclaimer in the footer
                if line.startswith(k + ':'):
                    cur[k.lower()] = line[len(k) + 1:].strip()
    return slides


def visible(s):
    """Strip presenter-only tags from anything that appears on screen."""
    s = s.replace('[STRETCH]', '').replace('(cut first)', '')
    return re.sub(r'\s{2,}', ' ', s).strip()


ARABIC = re.compile(r'[\u0600-\u06ff][\u0600-\u06ff\u060c\u061f\s\d؟،.]*(?:[A-Z]{2,4} \d{3}[\u0600-\u06ff\s؟،.]*)?[\u0600-\u06ff؟]')


def esc(s):
    """Escape. Arabic examples get their language and direction."""
    return ARABIC.sub(lambda m: f'<span lang="ar" dir="rtl">{m.group(0)}</span>', html.escape(s, quote=False))


def fmt(s):
    """Escape, then turn `code` into <code> and **word** into bold (never inside code)."""
    s = re.split(r'(`[^`]+`)', esc(visible(s)))
    return ''.join(f'<code>{x[1:-1]}</code>' if x.startswith('`') and x.endswith('`') and len(x) > 1
                   else re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', x) for x in s)


def num(m):
    """Colour a number, but not the digits of a course code (SWE 363) or of an id (D-001)."""
    before, n = m.string[:m.start()], m.group(1)
    if re.search(r'[A-Z]-$', before) or (re.fullmatch(r'\d{3}', n) and re.search(r'\b[A-Z]{2,4} $', before)):
        return n
    return f'<b class="num">{n}</b>'


NUM_RE = re.compile(r'(?<![\w.₀-₉/@])(\d+/\d+|[−-]?\d+(?:,\d{3})*(?:\.\d+)?%?)(?![\w])')


def emph_numbers(s):
    out, pos = [], 0
    # do not touch numbers inside <code>…</code>
    for m in re.finditer(r'<code>.*?</code>', s):
        out.append(NUM_RE.sub(num, s[pos:m.start()]))
        out.append(m.group(0))
        pos = m.end()
    out.append(NUM_RE.sub(num, s[pos:]))
    return ''.join(out)


def dots(s):
    return [p.strip() for p in s.split(' · ') if p.strip()]


def bars(s):
    return [p.strip() for p in s.split(' | ') if p.strip()]


def starts_soft(s):
    return bool(s) and (s[0].islower() or s[0] in '"“(`[√⌊')


def group(segs):
    """Pair short heads with the lowercase descriptions that follow them."""
    items, i = [], 0
    while i < len(segs):
        s = segs[i]
        if (re.fullmatch(r'\d{1,2}', s) or LABEL_RE.match(s)) and i + 1 < len(segs):
            items.append({'num': s, 'head': segs[i + 1], 'body': []})
            i += 2
            continue
        if items:
            prev = items[-1]
            short = len(prev['head'].split()) <= 4 and not prev['head'].endswith('.')
            if starts_soft(s) and (short or prev['body']):
                prev['body'].append(s)
                i += 1
                continue
            if s[0].isdigit() and not prev['body'] and short and not re.fullmatch(r'[\d.,%]+', prev['head']) \
                    and prev['num'] is None:
                prev['body'].append(s)
                i += 1
                continue
        items.append({'num': None, 'head': s, 'body': []})
        i += 1
    for it in items:
        if not it['body'] and ' — ' in it['head']:
            h, b = it['head'].split(' — ', 1)
            it['head'], it['body'], it['dash'] = h, [b], True
    return items


def blist(segs, cls='blist'):
    return f'<ul class="{cls}">' + ''.join(f'<li>{fmt(s)}</li>' for s in segs) + '</ul>'


def joined(it):
    """Rebuild the original text of an item (head + body)."""
    return (' — ' if it.get('dash') else ' · ').join([it['head']] + it['body'])


def item_html(it):
    body = ' · '.join(it['body'])
    if body:
        return f'<b>{fmt(it["head"])}</b> — {fmt(body)}'
    return fmt(it['head'])


# ---------------------------------------------------------------- layouts

def head_block(s, eyebrow=None):
    eb = eyebrow if eyebrow is not None else visible(s['section_label'])
    return f'<p class="slide__eyebrow">{esc(eb)}</p><h2>{fmt(s["title"])}</h2>'


AUTHOR = 'Musa Ibn Rashid'
DEMO = 'Course demo. Not an official KFUPM service. Check every rule with the registrar.'


def presenter(label='Designed and presented by'):
    return (f'<div class="presenter"><span class="presenter__label">{label}</span>'
            f'<span class="presenter__name">{AUTHOR}</span></div>')


def lay_title(s, day):
    segs = dots(s['screen'])
    # "Instructor: Musa Ibn Rashid" (or the bare name) becomes the presenter block
    who = [x for x in segs if x.startswith('Instructor:') or x.strip() == AUTHOR]
    segs = [x for x in segs if x not in who]
    if who:
        return _title_core(segs, s) + presenter()
    return _title_core(segs, s)


def lay_about(s, day):
    """1.02 About me: the name large on the left, credentials on the right."""
    segs = dots(s['screen'])
    name, creds = segs[0], segs[1:]
    lis = ''.join(f'<li>{fmt(c)}</li>' for c in creds)
    return (f'<p class="slide__eyebrow">{esc(visible(s["section_label"]))} · Your instructor</p>'
            f'<div class="about"><div class="about__who"><span class="presenter__name about__name">{fmt(name)}</span>'
            f'<span class="about__role">Course designer and instructor</span></div>'
            f'<ul class="about__creds">{lis}</ul></div>')


def _title_core(segs, s):
    if segs[0].isupper():
        eyebrow, rest = segs[0].title().replace('Sdaia', 'SDAIA'), segs[1:]
    else:
        eyebrow = s['title'] if s['title'] != segs[0] else visible(s['section_label'])
        rest = segs
    h2, kick = rest[0], rest[1:]
    out = f'<p class="slide__eyebrow">{esc(visible(eyebrow))}</p><h2>{fmt(h2)}</h2>'
    if kick:
        out += f'<p class="slide__kicker">{" · ".join(fmt(k) for k in kick)}</p>'
    return out


def act_strip(s):
    """The acts of the day in one row, with this one marked."""
    acts = s.get('acts') or []
    if len(acts) < 2:
        return ''
    out = ''
    for n, name in acts:
        now = f'Act {n} ' in s['section'] + ' '
        out += f'<li{" class=now aria-current=step" if now else ""}><b>{n}</b><span>{fmt(name)}</span></li>'
    return f'<ol class="actmap">{out}</ol>'


def lay_section(s, day):
    segs = dots(s['screen'])
    badge = ''
    segs2 = []
    for x in segs:
        if x.lower().startswith('badge:'):
            badge = f'<span class="badge-home">{esc(x.split(":", 1)[1].strip())}</span>'
        else:
            segs2.append(x)
    out = ''
    if re.fullmatch(r'\d{1,2}', segs2[0]):
        out += f'<p class="sec-num">{segs2[0]}</p>'
        segs2 = segs2[1:]
    out += f'<h2>{fmt(segs2[0])}</h2>'
    if segs2[1:]:
        out += f'<p class="slide__kicker">{" · ".join(fmt(k) for k in segs2[1:])}</p>'
    return out + badge + act_strip(s)


def figure(name):
    """(html, is it a wide one)"""
    fn = FIGS[name]
    return fn(), fn.wide


def lay_concept(s, day):
    """Definition. | fig:name | point · point · point"""
    parts = bars(s['screen'])
    out = head_block(s) + f'<div class="defbox defbox--c">{fmt(parts[0])}</div>'
    fig = next((p for p in parts[1:] if p.startswith('fig:')), None)
    points = [x for p in parts[1:] if not p.startswith('fig:') for x in dots(p)]
    lst = f'<ul class="blist points">{"".join(f"<li>{fmt(x)}</li>" for x in points)}</ul>' if points else ''
    if fig:
        svg, wide = figure(fig[4:].strip())
        out += f'<div class="cpt cpt--{"wide" if wide else "side"}"><div class="cpt__fig">{svg}</div>{lst}</div>'
    else:
        out += lst
    return out


def lay_steps(s, day):
    """[fig:name |] Head · explanation | Head · explanation | [Note: last line]"""
    parts = bars(s['screen'])
    out, fig, note = head_block(s), '', ''
    if parts[0].startswith('fig:'):
        fig = f'<div class="steps__fig">{figure(parts.pop(0)[4:].strip())[0]}</div>'
    if parts[-1].startswith('Note:'):
        note = f'<p class="callout">{fmt(parts.pop()[5:].strip())}</p>'
    across = len(parts) <= 4
    items = ''
    for i, p in enumerate(parts, 1):
        head, *rest = dots(p)
        items += (f'<li><span class="stp__n">{i}</span><div><b>{fmt(head)}</b>'
                  + (f'<span>{" ".join(fmt(x) for x in rest)}</span>' if rest else '') + '</div></li>')
    cls = f'stp stp--across stp--{len(parts)}' if across else 'stp stp--down'
    return out + fig + f'<ol class="{cls}">{items}</ol>' + note


def lay_compare_rows(s, parts):
    """Option A · Option B | Row · a · b | ... | Choose: last line"""
    last = parts.pop() if parts[-1].startswith(('Choose:', 'Note:')) else ''
    choose = ('<b>When to choose which:</b> ' if last.startswith('Choose:') else '') + fmt(last.split(':', 1)[1].strip()) if last else ''
    names = dots(parts[0])
    out = head_block(s) + f'<table class="cmprows cmprows--{len(names)}"><thead><tr><td></td>' + ''.join(f'<th>{fmt(n)}</th>' for n in names) + '</tr></thead><tbody>'
    for p in parts[1:]:
        cells = dots(p)
        assert len(cells) == len(names) + 1, f"{s['id']}: row '{cells[0]}' has {len(cells) - 1} cells for {len(names)} options"
        out += f'<tr><th>{fmt(cells[0])}</th>' + ''.join(f'<td>{fmt(c)}</td>' for c in cells[1:]) + '</tr>'
    out += '</tbody></table>'
    return out + (f'<p class="callout">{choose}</p>' if choose else '')


def lay_definition(s, day):
    segs = dots(s['screen'])
    first = fmt(segs[0])
    if ' — ' in first:
        t, d = first.split(' — ', 1)
        first = f'<strong>{t}</strong> — {d}'
    out = head_block(s) + f'<div class="defbox">{first}</div>'
    if segs[1:]:
        items = group(segs[1:])
        out += '<ul class="blist">' + ''.join(f'<li>{item_html(it)}</li>' for it in items) + '</ul>'
    return out


def lay_compare(s, day):
    cols = bars(s['screen'])
    if cols[-1].startswith(('Choose:', 'Note:')) or (len(cols) > 2 and len(dots(cols[1])) == len(dots(cols[0])) + 1):
        return lay_compare_rows(s, cols)
    callout = []
    if len(cols) == 1:
        segs = dots(cols[0])
        cols_segs = [[segs[0]], [segs[1]]]
        callout = segs[2:]
    else:
        cols_segs = [dots(c) for c in cols]
        last = cols_segs[-1]
        seen_soft, cut = False, None
        for j, x in enumerate(last[1:], 1):
            if starts_soft(x) or x[0].isdigit() or x[0] in '(=':
                seen_soft = True
            elif seen_soft or j >= 2:
                cut = j
                break
        if cut:
            callout = last[cut:]
            cols_segs[-1] = last[:cut]
    n = len(cols_segs)
    out = head_block(s) + f'<div class="cmp cmp--{min(n, 3)}">'
    for c in cols_segs:
        out += f'<div class="cmp__col"><h3>{fmt(c[0])}</h3>'
        if c[1:]:
            out += blist(c[1:])
        out += '</div>'
    out += '</div>'
    if callout:
        out += f'<p class="callout">{" · ".join(fmt(x) for x in callout)}</p>'
    return out


def lay_cards(s, day):
    items = group(dots(s['screen']))
    n = len(items)
    avg = sum(len(it['head']) + len(' '.join(it['body'])) for it in items) / max(n, 1)
    if n <= 3:
        cols = n
    elif n == 4:
        cols = 4 if avg < 45 else 2
    elif n in (5, 6):
        cols = 3
    else:
        cols = 4
    out = head_block(s) + f'<div class="cards cards--{cols}">'
    for k, it in enumerate(items, 1):
        num = it['num'] or f'{k:02d}'
        out += (f'<div class="card-n"><span class="card-n__num">{esc(num)}</span>'
                f'<span class="card-n__head">{fmt(it["head"])}</span>')
        if it['body']:
            out += f'<span class="card-n__body">{" · ".join(fmt(b) for b in it["body"])}</span>'
        out += '</div>'
    return out + '</div>'


def lay_rule(s, day):
    segs = dots(s['screen'])
    out = f'<p class="slide__eyebrow">{esc(visible(s["section_label"]))} · {fmt(s["title"])}</p>'
    out += f'<p class="rule-text">{fmt(segs[0])}</p>'
    if segs[1:]:
        out += f'<p class="rule-sub">{" · ".join(fmt(x) for x in segs[1:])}</p>'
    return out


def lay_worked(s, day):
    segs = []
    given = answer = fig = ''
    if re.search(r'(^| · |\| )(Given|Answer):', s['screen']):          # the new form: Given, steps, Answer
        items = [x for b in bars(s['screen']) for x in dots(b)]
        steps = []
        for x in items:
            if x.startswith('Given:'):
                given = f'<div class="wk wk--given"><b>Given</b><span>{emph_numbers(fmt(x[6:].strip()))}</span></div>'
            elif x.startswith('Answer:'):
                answer = f'<div class="wk wk--answer"><b>Answer</b><span>{emph_numbers(fmt(x[7:].strip()))}</span></div>'
            elif x.startswith('fig:'):
                fig = f'<div class="cpt__fig">{figure(x[4:].strip())[0]}</div>'
            else:
                steps.append(f'<li><span>{emph_numbers(fmt(x))}</span></li>')
        body = given + f'<ol class="steps-w steps-w--plain">{"".join(steps)}</ol>' + answer
        return head_block(s) + (f'<div class="cpt cpt--side"><div class="wkcol">{body}</div>{fig}</div>' if fig else body)
    for x in dots(s['screen']):
        # very short pieces ("B 0.90", "dog 1.0") belong on the line before them
        # but a short fact of its own ("0 = black") keeps its own line
        if segs and len(x) <= 10 and '=' not in x and not segs[-1].endswith(('.', ':')):
            segs[-1] += ' · ' + x
        else:
            segs.append(x)
    out = head_block(s, 'Worked example') + '<ol class="steps-w">'
    out += ''.join(f'<li><span>{emph_numbers(fmt(x))}</span></li>' for x in segs)
    return out + '</ol>'


def parse_flow(screen):
    """Split a Screen line with arrows into flow nodes and loose notes."""
    if ' · → ' in screen:                     # one root, several branches
        parts = screen.split(' · → ')
        first = [p.strip() for p in parts[0].split(' → ')]
        branches = [first[1:]] + [[q.strip() for q in p.split(' → ')] for p in parts[1:]]
        return {'kind': 'branch', 'root': first[0], 'branches': branches}, []
    chunks = [dots(c) for c in screen.split(' → ')]
    nodes, notes = [], []
    pattern2 = all(len(c) == 2 for c in chunks[:-1]) and len(chunks) > 2
    for k, c in enumerate(chunks):
        last = k == len(chunks) - 1
        if last:
            take = 2 if (pattern2 and len(c) >= 2) else 1
            node, notes = c[:take], c[take:]
        else:
            node = c
        if len(node) == 2 and starts_soft(node[1]):
            nodes.append({'title': node[0], 'sub': node[1]})
        elif len(node) == 1:
            nodes.append({'title': node[0], 'sub': ''})
        else:
            items = group(node)
            nodes.append({'stack': [(it['head'], ' · '.join(it['body'])) for it in items]})
    return {'kind': 'flow', 'nodes': nodes}, notes


def lay_diagram(s, day):
    segs = dots(s['screen'])
    if segs[0].startswith('fig:'):
        fn = FIGS[segs[0][4:]]
        mode = 'dgm--wide' if fn.wide else 'dgm--side'
        return head_block(s) + f'<div class="dgm {mode}">{fn()}{blist(segs[1:]) if segs[1:] else ""}</div>'
    if s['id'] in CUSTOM:
        svg = CUSTOM[s['id']](s['id'])
        segs = [re.sub(r'^→\s*', '', x) for x in segs]
        return head_block(s) + f'<div class="dgm dgm--side">{svg}{blist(segs)}</div>'
    spec, notes = parse_flow(s['screen'])
    svg = flow_svg(spec, s['id'], fmt_plain=lambda x: esc(visible(x)))
    out = head_block(s) + f'<div class="dgm">{svg}'
    if notes:
        out += blist(notes)
    return out + '</div>'


def lay_table(s, day):
    rows = [dots(r) for r in bars(s['screen'])]
    out = head_block(s)
    if all(len(r) == 1 for r in rows) or (all(' vs ' in r[0] for r in rows)):
        out += '<div class="vs-grid">'
        for r in rows:
            if ' vs ' in r[0]:
                a, b = r[0].split(' vs ', 1)
                extra = f'<small>{fmt(" · ".join(r[1:]))}</small>' if r[1:] else ''
                out += (f'<div class="vs-row"><span>{fmt(a)}</span><span class="vs">vs</span>'
                        f'<span class="r">{fmt(b)}</span>{extra}</div>')
            else:
                out += f'<div class="vs-row"><span>{fmt(" · ".join(r))}</span></div>'
        return out + '</div>'
    width = max(len(r) for r in rows)
    if re.match(r'\[(CORE|DEEPER)\]', s.get('notes', '')):          # the first row names the columns
        out += '<table class="tbl"><thead><tr>' + ''.join(f'<th>{fmt(c)}</th>' for c in rows[0]) + '</tr></thead><tbody>'
        rows = rows[1:]
    else:
        out += '<table><tbody>'
    for r in rows:
        cells = r + [''] * (width - len(r))
        out += '<tr>' + ''.join(f'<td>{fmt(c)}</td>' for c in cells) + '</tr>'
    return out + '</tbody></table>'


PY_KW = r'\b(for|in|if|else|return|def|import|from|as|with|not|and|or|None|True|False|while|lambda|elif|except|try|async|await|class)\b'


def highlight(code):
    code = esc(code)
    toks = []

    def keep(m, cls):
        toks.append(f'<span class="{cls}">{m.group(0)}</span>')
        return f'\x00{len(toks) - 1}\x00'
    # one pass, so a # inside a string stays a string
    code = re.sub(r'(&quot;|"|\')[^"\']*\1|#.*$',
                  lambda m: keep(m, 'c' if m.group(0)[0] == '#' else 's'), code)
    code = re.sub(PY_KW, lambda m: keep(m, 'k'), code)
    code = re.sub(r'\b[a-zA-Z_][\w.]*(?=\()', lambda m: keep(m, 'f'), code)
    code = re.sub(r'(?<![\w\x00])\d+(?:\.\d+)?', lambda m: keep(m, 'n'), code)
    return re.sub(r'\x00(\d+)\x00', lambda m: toks[int(m.group(1))], code)


def lay_code(s, day):
    segs = dots(s['screen'])
    lines, caption = [], []
    for x in segs:
        m = re.match(r'^`([^`]+)`\s*(.*)$', x.strip())      # before visible(): it would squeeze the indentation
        if m:
            tail = visible(m.group(2)).strip()
            tail = re.sub(r'^[—-]\s*', '', tail)
            lines.append((m.group(1), tail))
        else:
            caption.append(visible(x))
    width = max(len(c) for c, _ in lines) if lines else 0
    inside, done = False, []                    # a text between three quotes can run over several lines
    for c, _ in lines:
        if c.count('"""') % 2:
            k = c.index('"""')
            done.append(highlight(c[:k]) + f'<span class="s">{esc(c[k:])}</span>' if not inside
                        else f'<span class="s">{esc(c[:k + 3])}</span>' + highlight(c[k + 3:]))
            inside = not inside
        else:
            done.append(f'<span class="s">{esc(c)}</span>' if inside else highlight(c))
    if any(t for _, t in lines):                 # the explanations stand beside the code, with a number
        k, rows, why = 0, [], ''
        for (c, t), h in zip(lines, done):
            if t:
                k += 1
                why += f'<li><b>{k}</b><span>{fmt(t[0].upper() + t[1:])}</span></li>'
                h += f'  <i class="cn">{k}</i>'
            rows.append(h)
        out = head_block(s) + f'<div class="codex"><pre><code>{chr(10).join(rows)}</code></pre><ol class="codex__why">{why}</ol></div>'
    else:
        code = '\n'.join(done)
        out = head_block(s) + f'<pre><code>{code}</code></pre>'
    if caption:
        out += f'<p class="callout">{" · ".join(fmt(c) for c in caption)}</p>'
    return out


def lay_list(s, day):
    items = group(dots(s['screen']))
    cls = 'olist olist--cols' if len(items) > 7 else 'olist'
    out = head_block(s) + f'<ul class="{cls}">'
    for it in items:
        if it['num']:
            out += f'<li><b>{esc(it["num"])}</b><span>{fmt(joined(it))}</span></li>'
        elif it['body']:
            out += f'<li><b>{fmt(it["head"])}</b><span>{fmt(" · ".join(it["body"]))}</span></li>'
        else:
            out += f'<li><span></span><span>{fmt(it["head"])}</span></li>'
    return out + '</ul>'


def lay_activity(s, day):
    segs = dots(s['screen'])
    name, label = None, 'Activity'
    # match the title first, so "Post-test" is not caught by "compare with your pre-test" in its text
    for field in ('title', 'screen'):
        for key in ACTIVITY_LINKS:
            if name is None and key in s[field]:
                name = key
    href, label = ACTIVITY_LINKS.get(name, ('../activities/index.html', 'Activity'))
    rest = [x for x in segs if x not in ('Activity', name)]
    out = f'<p class="slide__eyebrow">{esc(visible(s["section_label"]))}</p><h2>{fmt(s["title"])}</h2>'
    out += f'<div class="act-card"><span class="act-label">{esc(label)}</span>'
    if name and name in segs:
        out += f'<h3>{esc(name[0].upper() + name[1:])}</h3>'
    out += blist(rest, 'act-list') if rest else ''
    if href:
        out += f'<a class="act-go" href="{href}">Open {esc(name or "the page")} →</a>'
    out += '</div>'
    return out


def lay_quiz(s, day):
    """Questions. A line "Answers: a · b · c" puts a short answer under each one: hidden behind a box to tick, always shown in print."""
    items, ans = group(dots(s['screen'])), dots(s['answers']) if s.get('answers') else []
    assert not ans or len(ans) == len(items), f"{s['id']}: {len(items)} questions, {len(ans)} answers"
    out = head_block(s, 'Quick check')
    if ans:
        i = 'ans-' + s['id'].replace('.', '-')
        out += f'<input type="checkbox" class="qa" id="{i}" onchange="this.blur()">'
    out += '<ol class="quiz">'
    out += ''.join(f'<li><span>{fmt(joined(it))}' + (f'<em class="ans">{fmt(ans[n])}</em>' if ans else '') + '</span></li>' for n, it in enumerate(items))
    return out + '</ol>' + (f'<label class="qa-l" for="{i}">Show the answers</label>' if ans else '')


def lay_live(s, day):
    """A moving visual inside the slide.
    Screen: visuals/<file>.html · one-line caption · (optional second line)
    The page is loaded with ?embed so it hides its own header. In print the
    frame is replaced by visuals/still/<file>.svg|png when that file exists.
    """
    segs = dots(s['screen'])
    src, cap = segs[0].strip('`'), segs[1:]
    assert re.fullmatch(r'visuals/[a-z0-9-]+\.html', src), f"{s['id']}: live slide needs visuals/<file>.html first"
    stem = src.split('/')[1][:-5]
    still = next((f'visuals/still/{stem}.{e}' for e in ('svg', 'png')
                  if os.path.exists(os.path.join(ROOT, 'visuals', 'still', f'{stem}.{e}'))), None)
    out = head_block(s) + f'<div class="live"><iframe class="live__frame" src="../{src}?embed" title="{esc(s["title"])}" loading="lazy"></iframe>'
    if still:
        out += f'<img class="live__still" src="../{still}" alt="{esc(s["title"])}">'
    out += '</div>'
    if cap:
        out += f'<p class="live__cap">{" · ".join(fmt(c) for c in cap)}</p>'
    return out


LAYOUTS = {
    'title': lay_title, 'section': lay_section, 'definition': lay_definition,
    'compare': lay_compare, 'cards': lay_cards, 'rule': lay_rule, 'worked': lay_worked,
    'diagram': lay_diagram, 'table': lay_table, 'code': lay_code, 'list': lay_list,
    'activity': lay_activity, 'quiz': lay_quiz, 'live': lay_live, 'concept': lay_concept, 'steps': lay_steps,
}
CLASS = {'title': 'slide--title', 'section': 'slide--section', 'rule': 'slide--rule'}


# ---------------------------------------------------------------- page

def section_label(sec):
    sec = visible(sec)
    return sec


def notes_html(s):
    meta = f'<p class="notes__meta">{esc(s["id"])} · {esc(s["type"])}</p>'
    return meta + f'<p>{esc(s.get("notes", ""))}</p>'


def build(day, draft=None):
    """draft: 'day2-act3' builds content/draft/day2-act3.md into slides/_day2-act3.html (git ignores it)."""
    slides = parse(day, draft and os.path.join(ROOT, 'content', 'draft', draft + '.md'))
    total = len(slides)
    parts = []
    acts = []
    for s in slides:
        m = re.match(r'Act (\d+) · (.+)', visible(s['section']))
        if m and (m.group(1), m.group(2)) not in acts:
            acts.append((m.group(1), m.group(2)))
    for n, s in enumerate(slides, 1):
        s['section_label'] = section_label(s['section'])
        s['acts'] = acts
        about = s['title'] == 'About me'
        body = lay_about(s, day) if about else LAYOUTS[s['type']](s, day)
        if n == 1 and 'class="presenter"' not in body:
            body += presenter()
        if '(Read at home)' in s['section'] and s['type'] != 'section':
            body = '<span class="badge-home">Read at home</span>' + body
        left = f'<span class="demo-line">{DEMO}</span>' if s.get('demo') else f'<span>Building Applications on Large Language Models · {AUTHOR}</span>'
        footer = (f'<div class="slide__footer">{left}'
                  f'<span>{esc(s["section_label"])} · Day {day} · {n:02d} / {total}</span></div>')
        cls = ' '.join(filter(None, ['slide', 'slide--title slide--about' if about else CLASS.get(s['type']),
                                     f'slide--t-{s["type"]}']))
        parts.append(
            f'  <!-- {s["id"]} · {esc(s["title"])} -->\n'
            f'  <section class="{cls}" data-id="{s["id"]}">\n'
            f'    <div class="slide__body">{body}</div>\n'
            f'    {footer}\n'
            f'    <aside class="notes">{notes_html(s)}</aside>\n'
            f'  </section>\n')
    title = f'Day {day} — {TITLES[day]}'
    page = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(title)} · Building Applications on Large Language Models</title>
  <link rel="icon" href="../assets/favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="../assets/theme.css">
  <link rel="stylesheet" href="../assets/site.css">
  <link rel="stylesheet" href="../assets/deck.css">
  <link rel="stylesheet" href="../assets/course-deck.css">
{QUIZ_CSS}</head>
<body>
<!-- Generated by tools/build_decks.py from content/slides-day{day}.md — edit the markdown, then rebuild. -->
<div class="deck" data-title="{esc(title)}" data-total="{total}">
{''.join(parts)}</div>
<script src="../assets/deck.js"></script>
<script src="../assets/live.js"></script>
</body>
</html>
'''
    os.makedirs(os.path.join(ROOT, 'slides'), exist_ok=True)
    out = os.path.join(ROOT, 'slides', f'_{draft}.html' if draft else f'day{day}.html')
    open(out, 'w', encoding='utf-8', newline='\n').write(page)
    print(f'{os.path.relpath(out, ROOT)}: {total} slides')
    return total


if __name__ == '__main__':
    for a in [a for a in sys.argv[1:] if not a.isdigit()]:
        build(int(re.match(r'day(\d)', a).group(1)), a)
    days = [int(a) for a in sys.argv[1:] if a.isdigit()] or [] if len(sys.argv) > 1 else [d for d in range(1, 6) if os.path.exists(os.path.join(ROOT, 'content', f'slides-day{d}.md'))]
    for d in days:
        build(d)
