"""Day 2, Act 2 (context engineering). The five points of `d2a2-middle` are Table 6 of Liu et al., 2024."""
from . import fig
from .kit import Svg, panel, stack


@fig('d2a2-choose')
def d2a2_choose():
    s = Svg(520, 400, 'Much text is available, and only a small choice goes into the context window')
    s.text(98, 24, 'What we have', 20, True, tone='muted')
    s.text(385, 24, 'Context window', 20, True, tone='teal')
    s.rect(254, 38, 262, 356, 'alt', 14)
    rows = [('', 'Instructions', ''), ('43 rules', '4 rules', 'warm'), ('40 old messages', 'Last 2 turns', 'warm'),
            ('Student record', 'GPA 3.4', 'warm'), ('', 'The question', '')]
    for i, (a, b, tone) in enumerate(rows):
        y = 52 + i * 67
        s.box(268, y, 234, 56, b, '', tone, 20)
        if a:
            s.box(2, y, 192, 56, a, '', 'grey', 20)
            s.line(198, y + 28, 262, y + 28, 'teal')
    return s.out()


@fig('d2a2-parts', wide=True)
def d2a2_parts():
    s = Svg(940, 230, 'One real request, drawn to size: the question is the smallest part')
    parts = [('Instructions', 266, 'amber'), ('Four rules with their ids', 580, 'alt'), ('', 38, 'warm')]
    total, x = 884, 10
    for t, n, tone in parts:
        w = 920 * n / total
        s.rect(x, 62, w - 4, 96, tone, 8)
        if t:
            s.text(x + w / 2, 117, t, 22, True)
            s.text(x + w / 2, 188, f'{n} characters, {100 * n / total:.0f}%', 19, tone='muted')
        else:
            s.path(f'M{x + w / 2 - 2},58 L{x + w / 2 - 2},40', 'coral', head=False)
            s.text(x + w - 4, 28, 'The question: "How many credits can I take in summer?"', 20, True, 'end', 'coral')
            s.text(x + w - 4, 188, '38, 4%', 19, anchor='end', tone='muted')
        x += w
    s.text(470, 222, 'Together 236 tokens', 20, True)
    return s.out()


@fig('d2a2-middle')
def d2a2_middle():
    s = Svg(520, 400, 'Right answers by place of the document: 75.8, 57.2, 53.8, 55.4 and 63.2 percent. Without documents 56.1 percent')
    px = lambda p: 92 + (p - 1) * 21.3
    py = lambda v: 326 - (v - 50) * 8.6
    s.text(4, 24, 'Right answers', 19, True, 'start')
    for v in (50, 60, 70, 80):
        s.text(58, py(v) + 7, f'{v}%', 19, anchor='end', tone='muted')
        s.add(f'<line class="dg-line" x1="68" y1="{py(v):.0f}" x2="516" y2="{py(v):.0f}" style="stroke-width:1" opacity="{1 if v == 50 else .25}"/>')
    s.line(68, py(56.1), 516, py(56.1), 'coral', head=False, dash=True, width=3)
    s.line(214, 92, 252, 92, 'coral', head=False, dash=True, width=3)
    s.text(260, 98, 'no documents: 56.1%', 19, True, 'start', 'coral')
    pts = [(1, 75.8), (5, 57.2), (10, 53.8), (15, 55.4), (20, 63.2)]
    s.path('M' + ' L'.join(f'{px(p):.0f},{py(v):.0f}' for p, v in pts), 'teal', head=False, width=5)
    for (p, v), dx, dy in zip(pts, (14, 38, 0, 6, -8), (-4, -14, 25, 28, -16)):
        s.dot(round(px(p)), round(py(v)), 8)
        s.text(round(px(p)) + dx, round(py(v)) + dy, f'{v}%', 20, True, 'start' if p == 1 else 'middle', 'teal')
        s.text(round(px(p)), 354, p, 19)
    s.text(292, 386, 'Place of the right document among 20', 19, True)
    return s.out()


@fig('d2a2-similar')
def d2a2_similar():
    return stack(panel('easy: the other text is about other things',
                       'opening hours of the gym ... {{at least 13 credit hours}} ... menu of the cafeteria', 'good'),
                 panel('hard: the other text is similar',
                       '[[at least 12 credit hours]] ... [[at most 15 credit hours]] ... {{at least 13 credit hours}} ... '
                       '[[up to 21 credit hours]] ... [[at most 19 credit hours]]', 'bad'))


@fig('d2a2-moves', wide=True)
def d2a2_moves():
    s = Svg(940, 190, 'Write, select, compress, isolate')
    for i in range(4):
        s.rect(6 + i * 236, 4, 220, 182, 'none', 14)
    s.box(22, 40, 78, 110, 'Chat', '', 'dark', 19)                       # write
    s.line(104, 95, 128, 95, 'teal')
    s.box(134, 50, 80, 90, 'GPA\n3.4', '', 'amber', 20)
    for r in range(4):                                                    # select
        for c in range(6):
            on = (r, c) in ((0, 2), (1, 4), (2, 1), (3, 3))
            s.fill(270 + c * 32, 26 + r * 36, 25, 28, 'teal' if on else 'muted', 4, 1 if on else .3)
    for r in range(8):                                                    # compress
        s.fill(496, 28 + r * 18, 82, 10, 'muted', 3, .45)
    s.line(586, 95, 614, 95, 'teal')
    for r in range(3):
        s.fill(622, 72 + r * 18, 66, 10, 'teal', 3)
    s.box(730, 20, 80, 150, 'Chat', '', 'dark', 19)                      # isolate
    s.box(840, 20, 82, 90, '30\npages', '', 'grey', 19)
    s.path('M881,114 L881,146 L816,146', 'teal')
    s.text(858, 172, '2 lines', 18, True, tone='teal')
    return s.out()


@fig('d2a2-isolate', wide=True)
def d2a2_isolate():
    s = Svg(940, 300, 'A separate call reads the long document and sends back a short answer')
    s.rect(6, 6, 400, 288, 'none', 14)
    s.text(206, 38, 'The conversation', 21, True)
    s.box(24, 56, 364, 54, '12 earlier messages', '', 'grey', 19)
    s.box(24, 122, 364, 62, 'What does the contract say\nabout late delivery?', '', 'amber', 19)
    s.box(24, 220, 364, 62, '2% per week after 30 days.\nPage 14.', '', 'alt', 19)
    s.rect(560, 6, 374, 288, 'none', 14)
    s.text(747, 38, 'A separate call', 21, True)
    s.box(578, 56, 338, 128, 'The contract', '', 'grey', 21)
    s.text(747, 150, '30 pages, 15,000 tokens', 19, tone='muted')
    s.box(578, 220, 338, 62, 'One complete question', '', 'amber', 19)
    s.path('M392,153 L470,153 L470,238 L572,238')
    s.path('M572,264 L394,264', 'teal')
    s.text(484, 140, 'ask', 19, True)
    s.text(484, 290, '100 tokens', 19, True, tone='teal')
    return s.out()


@fig('d2a2-prefix', wide=True)
def d2a2_prefix():
    s = Svg(940, 226, 'Two requests with the same beginning')
    s.text(356, 24, 'Same tokens from the start: reused', 20, True, tone='teal')
    s.text(774, 24, 'Different: read normally', 20, True, tone='coral')
    for r in range(2):
        y = 40 + r * 84
        s.text(4, y + 41, f'Request {r + 1}', 19, True, 'start')
        s.box(112, y, 200, 66, 'Instructions', '', 'alt', 20)
        s.box(318, y, 286, 66, 'Documents', '', 'alt', 20)
        s.box(618, y, 150, 66, 'Chat ' + 'AB'[r], '', 'warm', 20)
        s.box(774, y, 160, 66, 'Question ' + 'AB'[r], '', 'warm', 20)
    s.line(611, 6, 611, 200, 'coral', head=False, dash=True, width=3)
    s.text(611, 221, 'the first difference', 18, True, tone='coral')
    return s.out()


@fig('d2a2-clock')
def d2a2_clock():
    return stack(panel('example prices for one million tokens', 'read normally: **$1.00**\nstored the first time: **$1.25**\nreused: **$0.10**'),
                 panel('clock first: nothing is reused',
                       'system = [[f"{now} "]] + RULES\nuser = question', 'bad', True),
                 panel('clock at the end: the rules are reused',
                       'system = {{RULES}}\nuser = f"{now} " + question', 'good', True))
