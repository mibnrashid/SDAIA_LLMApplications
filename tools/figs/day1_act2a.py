"""Day 1, Act 2, part A (tokens and the transformer). Token cuts and ids: o200k tokenizer, counted with tiktoken."""
from . import fig
from .kit import Svg, table

SPACE = '\u2423'
STAGES = ['Tokens', 'Vectors', 'Attention', 'Small network', 'Scores']


def chip(s, x, y, w, text, sub='', tone='', h=44, size=20):
    """One token, with an optional number under it."""
    s.rect(x, y, w, h, tone, 8)
    s.text(x + w / 2, y + h / 2 + size * .35, text, size, True)
    if sub:
        s.text(x + w / 2, y + h + 24, sub, 18, tone='muted')


def small_map(s, now):
    """The map of the machine as a strip at the top. now = the numbers of the marked stages."""
    xs, ws = [150, 294, 444, 606, 802], [108, 114, 126, 160, 108]
    s.text(4, 32, 'You are here', 19, True, 'start', 'amber')
    s.rect(433, 1, 344, 48, 'none', 10, dash=True)
    for i, (x, w, t) in enumerate(zip(xs, ws, STAGES)):
        on = i in now
        s.rect(x, 8, w, 34, 'amber' if on else 'grey', 8)
        s.text(x + w / 2, 31, t, 19, on, tone='' if on else 'muted')
        if i < 4:
            s.line(x + w + 4, 25, xs[i + 1] - 4, 25)


@fig('d1a2a-loop', wide=True)
def loop():
    s = Svg(940, 262, 'The text goes into the LLM, every possible next token gets a score, one is chosen and added to the text')
    s.rect(4, 50, 214, 110)
    s.text(111, 86, 'Text so far', 21, True)
    s.text(111, 118, '"The student\nregistered for"', 19, tone='muted')
    s.line(222, 105, 262, 105)
    s.box(268, 50, 120, 110, 'LLM', '', 'dark', 26)
    s.line(392, 105, 432, 105)
    s.rect(438, 12, 270, 186)
    s.text(573, 40, 'A score for every token', 20, True)
    for i, (w, n, l) in enumerate([('courses', '2', 80), ('classes', '1', 40), ('summer', '0', 0)]):
        y = 56 + i * 34
        s.text(530, y + 19, w, 19, i == 0, 'end')
        if l:
            s.fill(542, y + 2, l, 23, 'teal' if i == 0 else 'muted')
        s.text(552 + l, y + 20, n, 19, i == 0, 'start')
    s.text(573, 182, 'all others (example scores)', 18, tone='muted')
    s.line(712, 105, 752, 105)
    s.rect(758, 50, 178, 110, 'alt')
    s.text(847, 86, 'Choose one', 21, True)
    s.text(847, 124, '"courses"', 21, True, tone='teal')
    s.path('M847,164 L847,226 L111,226 L111,166', 'teal', width=3)
    s.text(300, 254, 'add it to the text and run the model again', 20, True, tone='teal')
    return s.out()


@fig('d1a2a-runs', wide=True)
def runs():
    s = Svg(940, 292, 'Four runs of the model. Each run reads all tokens so far and writes one more')
    words, wd = ['The', 'student', 'registered', 'for', 'courses', '.', 'end'], [62, 104, 132, 58, 108, 40, 60]
    s.text(100, 24, 'What the model reads', 20, True, 'start')
    s.text(936, 24, 'What it writes', 20, True, 'end', 'teal')
    for r in range(4):
        y, x = 42 + r * 64, 100
        s.text(4, y + 30, f'Run {r + 1}', 20, True, 'start')
        for i in range(3 + r):
            chip(s, x, y, wd[i], words[i], tone='' if i < 3 else 'alt', size=20)
            x += wd[i] + 8
        s.line(x + 2, y + 22, 800, y + 22, 'teal')
        n = 3 + r
        w = 130
        chip(s, 806, y, w, words[n] if r < 3 else 'end token', tone='alt' if r < 3 else 'amber', size=20)
    return s.out()


@fig('d1a2a-tokens', wide=True)
def tokens_ids():
    s = Svg(940, 268, 'My GPA is 3.42 becomes seven tokens with seven numbers. strawberry is three tokens at the start of a text and one token inside a sentence')
    s.text(4, 32, 'Text', 20, True, 'start')
    s.text(150, 32, 'My GPA is 3.42', 22, False, 'start')
    s.text(4, 78, 'Tokens', 20, True, 'start')
    s.text(4, 118, 'Token ids', 20, True, 'start')
    x = 150
    for t, i in [('My', 5444), (SPACE + 'GPA', 68130), (SPACE + 'is', 382), (SPACE, 220), ('3', 18), ('.', 13), ('42', 4689)]:
        chip(s, x, 50, 86, t, i, 'alt')
        x += 94
    s.text(936, 78, '7 tokens', 20, True, 'end', 'teal')
    s.line(4, 142, 936, 142, head=False)
    s.text(4, 172, 'At the start of a text', 20, True, 'start')
    x = 4
    for t in ('st', 'raw', 'berry'):
        chip(s, x, 184, 78, t, '', 'amber')
        x += 86
    s.text(276, 213, '3 tokens', 20, True, 'start', 'amber')
    s.text(480, 172, 'Inside a sentence', 20, True, 'start')
    chip(s, 480, 184, 150, SPACE + 'strawberry', '', 'alt')
    s.text(646, 213, '1 token', 20, True, 'start', 'teal')
    s.text(4, 260, f'{SPACE} is a space. It usually belongs to the word after it.', 19, anchor='start', tone='muted')
    return s.out()


@fig('d1a2a-bpe')
def bpe():
    s = Svg(520, 338, 'Three joins: o and w, then l and ow, then s and low. The new word snow is cut into s, n, ow')
    cols = [(150, 'low'), (268, 'slow'), (414, 'now')]
    for (x, w), n in zip(cols, (5, 3, 2)):
        s.text(x, 22, w, 21, True, 'start')
        s.text(x + 14 * len(w) + 6, 22, f'{n} ×', 19, anchor='start', tone='muted')
    rows = [('Start', '', [['l', 'o', 'w'], ['s', 'l', 'o', 'w'], ['n', 'o', 'w']], ''),
            ('Join 1', '10 times', [['l', 'ow'], ['s', 'l', 'ow'], ['n', 'ow']], 'ow'),
            ('Join 2', '8 times', [['low'], ['s', 'low'], ['n', 'ow']], 'low'),
            ('Join 3', '3 times', [['low'], ['slow'], ['n', 'ow']], 'slow')]

    def word(x, y, parts, tone):
        for p in parts:
            w = 14 + 14 * len(p)
            chip(s, x, y, w, p, tone=tone(p), h=42, size=21)
            x += w + 5
        return x
    for r, (name, times, words, new) in enumerate(rows):
        y = 36 + r * 58
        s.text(2, y + (28 if not times else 18), name, 20, True, 'start')
        if times:
            s.text(2, y + 41, times, 19, anchor='start', tone='teal')
        for (x, _), parts in zip(cols, words):
            word(x, y, parts, lambda p: 'alt' if p == new else 'grey')
    s.line(2, 276, 518, 276, head=False)
    s.text(2, 318, 'New word: snow', 20, True, 'start')
    s.line(166, 311, 258, 311)
    x = word(268, 290, ('s', 'n', 'ow'), lambda p: 'amber')
    s.text(x + 12, 318, '3 tokens', 20, True, 'start')
    return s.out()


@fig('d1a2a-count')
def count():
    s = Svg(520, 330, 'The same rule: 14 tokens in English, 22 tokens in Arabic')
    s.text(2, 24, 'The same rule in two languages', 20, True, 'start')
    for j, (name, n, tone) in enumerate([('English: 14 tokens', 14, 'teal'), ('Arabic: 22 tokens', 22, 'teal')]):
        y = 64 + j * 122
        s.text(2, y, name, 21, True, 'start')
        for i in range(n):
            s.fill(2 + (i % 14) * 37, y + 14 + (i // 14) * 37, 31, 31, 'teal' if i < 14 else 'amber', 5)
    s.text(312, 266, '8 tokens more', 20, True, 'start', 'amber')
    s.text(2, 316, 'One square is one token.', 19, anchor='start', tone='muted')
    return s.out()


@fig('d1a2a-letters', wide=True)
def letters():
    s = Svg(940, 226, 'The eight words as token numbers, and the letters s that the numbers hide: 2, 1, 4, 2, 2, 2, 0, 4, together 17')
    for y, t in ((36, 'You see'), (106, 'The model\nreceives'), (190, 'Letters s\ninside')):
        s.text(4, y if '\n' not in t else y - 8, t, 19, True, 'start')
    x = 112
    for t, i, n in [('students', 4501, 2), ('must', 2804, 1), ('possess', 21349, 4), ('permission', 14158, 2), ('slips', 116174, 2), ('across', 5251, 2), ('all', 722, 0), ('sessions', 19791, 4)]:
        w = {'permission': 112, 'all': 64, 'must': 70}.get(t, 92)
        chip(s, x, 8, w, t, '', '', size=19)
        s.line(x + w / 2, 55, x + w / 2, 77)
        s.rect(x, 82, w, 46, 'dark', 8)
        s.text(x + w / 2, 112, i, 20, True, tone='light')
        s.text(x + w / 2, 198, n, 23, True, tone='amber')
        x += w + 7
    s.line(112, 154, x - 7, 154, 'amber', head=False, dash=True)
    s.text(938, 198, '= 17', 23, True, 'end', 'amber')
    return s.out()


@fig('d1a2a-machine', wide=True)
def machine():
    s = Svg(940, 276, 'The map of the transformer: tokens, vectors, attention, small network, scores. Attention and small network are one layer and repeat')
    xs, ws = [4, 172, 356, 556, 764], [126, 142, 148, 158, 172]
    s.rect(340, 28, 390, 246, 'none', 14, dash=True)
    s.text(535, 20, 'one layer, repeated many times', 19, True, tone='teal')
    for i, (x, w, t) in enumerate(zip(xs, ws, STAGES)):
        s.rect(x, 40, w, 42, 'dark', 8)
        s.text(x + w / 2, 68, f'{i + 1} {t}', 19, True, tone='light')
    ys = [98, 142, 186, 230]
    for r, (y, t) in enumerate(zip(ys, ['The', 'student', 'registered', 'for'])):
        m = y + 18
        chip(s, 4, y, 126, t, h=36, size=19)
        s.line(134, m, 168, m)
        for c in range(5):
            s.fill(172 + c * 29, y + 4, 26, 28, 'teal', 4, int(['24917', '95263', '61829', '38194'][r][c]) / 10 + .08)
        s.line(320, m, 362, m)
        s.line(382, m, 556, m)
        s.rect(562, y, 146, 36, 'alt', 8)
        s.text(635, y + 25, 'each one alone', 18, tone='muted')
    for r, w, bow in ((0, 2, 128), (1, 6, 88), (2, 4, 46)):       # the last token looks back at the others
        a, b = ys[3] + 18, ys[r] + 18
        s.path(f'M376,{a} C{372 + bow},{a - 8} {372 + bow},{b + 8} 376,{b}', 'teal', head=False, width=w)
    for y in ys:
        s.dot(372, y + 18, 8, 'ink')
    s.line(712, 248, 758, 248)
    s.rect(764, 98, 172, 168)
    for i, (w, n) in enumerate([('courses', 2), ('classes', 1), ('summer', 0)]):
        y = 112 + i * 36
        s.text(842, y + 19, w, 19, i == 0, 'end')
        if n:
            s.fill(850, y + 3, n * 27, 22, 'teal' if i == 0 else 'muted')
        s.text(858 + n * 27, y + 20, n, 19, i == 0, 'start')
    s.text(850, 248, 'and all others', 18, tone='muted')
    return s.out()


@fig('d1a2a-vectors', wide=True)
def vectors():
    s = Svg(940, 256, 'Each token becomes a list of numbers, and gets the number of its position')
    small_map(s, [1])
    for y, t in ((92, 'Token'), (156, 'Place'), (222, 'Vector')):
        s.text(4, y, t, 20, True, 'start')
    data = [('The', '0.1 \u22120.8 0.3 0.0'), ('student', '0.9 0.4 \u22120.2 0.7'), ('registered', '\u22120.3 0.6 0.8 0.1'), ('for', '0.0 \u22120.5 0.2 \u22120.9')]
    for i, (t, v) in enumerate(data):
        x = 100 + i * 212
        chip(s, x, 64, 200, t, size=21, h=42)
        s.line(x + 100, 110, x + 100, 132)
        s.text(x + 100, 157, f'+ place {i + 1}', 20, True, tone='teal')
        s.line(x + 100, 166, x + 100, 188)
        for c, n in enumerate(v.split()):
            s.rect(x + c * 50, 194, 50, 42, 'amber', 3)
            s.text(x + c * 50 + 25, 222, n, 19)
    return s.out()


@fig('d1a2a-attention', wide=True)
def attention():
    s = Svg(940, 272, 'The token it looks back at the earlier tokens. The thickest line goes to petition')
    small_map(s, [2])
    words, wd = ['The', 'student', 'wrote', 'a', 'petition', 'and', 'sent', 'it'], [76, 122, 98, 50, 128, 76, 88, 66]
    x, mids = 86, []
    for t, w in zip(words, wd):
        tone = {'petition': 'alt', 'it': 'amber'}.get(t, '')
        chip(s, x, 206, w, t, size=22, h=48, tone=tone)
        mids.append(x + w / 2)
        x += w + 10
    end = mids[7]
    for i, wdt, tone in ((0, 1.5, ''), (2, 1.5, ''), (3, 1.5, ''), (5, 1.5, ''), (1, 2.5, ''), (6, 5, ''), (4, 13, 'teal')):
        top = 200 - min(118, (end - mids[i]) * .32 + 18)
        s.path(f'M{end},204 C{end - 14},{top} {mids[i] + 14},{top} {mids[i]},202', tone, head=False, width=wdt)
    s.text(4, 84, 'Thick line: this token matters much for "it"', 20, True, 'start', 'teal')
    return s.out()


@fig('d1a2a-calc', wide=True)
def calc():
    return table([['Example numbers', 'thing', 'person', 'action', 'just mentioned', 'Match', '÷ 2', 'eˣ', 'Share'],
                  ['**Query** of "it": what it looks for', '2', '0', '0', '1', '', '', '', ''],
                  ['**Key** of "student": what it offers', '0', '2', '0', '0', '0', '0', '1.00', '4.2%'],
                  ['**Key** of "petition"', '3', '0', '0', '0', '6', '3', '20.09', '84.4%'],
                  ['**Key** of "sent"', '0', '0', '2', '2', '2', '1', '2.72', '11.4%']],
                 marks={**{(1, c): 'warn' for c in range(9)}, **{(3, c): 'good' for c in range(9)}})


@fig('d1a2a-layers', wide=True)
def layers():
    s = Svg(940, 296, 'Left: two heads look at the same sentence in different ways. Right: many layers one after the other')
    small_map(s, [2, 3])
    words, wd = ['student', 'wrote', 'petition', 'sent', 'it'], [92, 74, 96, 62, 44]
    for h, (name, a, b) in enumerate([('Head 1: what is "it"?', 4, 2), ('Head 2: who sent?', 3, 0)]):
        y, x, mids = 126 + h * 116, 4, []
        s.text(4, y - 42, name, 19, True, 'start')
        for i, (t, w) in enumerate(zip(words, wd)):
            chip(s, x, y, w, t, size=19, h=40, tone='amber' if i == a else 'alt' if i == b else '')
            mids.append(x + w / 2)
            x += w + 8
        s.path(f'M{mids[a]},{y - 2} C{mids[a] - 10},{y - 36} {mids[b] + 10},{y - 36} {mids[b]},{y - 3}', 'teal', width=5, head=False)
    x = 424
    for t in ('Layer 1', 'Layer 2', 'Layer 60'):
        if t == 'Layer 60':
            s.text(x + 10, 190, '...', 26, True)
            s.line(x + 28, 184, x + 50, 184)
            x += 54
        s.rect(x, 78, 108, 212, 'none', 12)
        s.text(x + 54, 104, t, 19, True)
        s.rect(x + 5, 118, 98, 74, 'alt', 8)
        s.text(x + 54, 150, 'Attention', 18, True)
        s.text(x + 54, 176, 'many heads', 17, tone='muted')
        s.rect(x + 5, 204, 98, 74, '', 8)
        s.text(x + 54, 236, 'Small\nnetwork', 18, True)
        if t != 'Layer 60':
            s.line(x + 111, 184, x + 131, 184)
        x += 135
    s.line(x - 24, 184, x - 6, 184)
    s.text(x - 2, 190, 'Scores', 19, True, 'start')
    return s.out()
