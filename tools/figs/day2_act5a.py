"""Day 2, Act 5, part A (keyword search, embeddings)."""
import math

from . import fig
from .kit import Svg, chat, cols, grid, hbars, panel, stack, table


@fig('d2a5-shared', wide=True)
def d2a5_shared():
    return stack(panel('the question', 'What is the minimum number of credits I must register?', 'warn'),
                 cols(panel('waitlist.1: 6 shared words, wins',
                            'How it works. A full lecture section may have a waitlist with a limited [[number]] [[of]] places. When a seat opens, [[the]] next student gets an email and [[must]] [[register]] within the time stated in it. After that the place [[is]] lost.', 'bad'),
                      panel('the right rule: 3 shared words',
                            '{{Minimum}} credit hours. Every undergraduate {{must}} {{register}} for at least 13 credit hours each term.', 'good'), widths='1.25fr 1fr'))


@fig('d2a5-index', wide=True)
def d2a5_index():
    rules = table([['', 'Four rules, shortened'], ['R1', 'register for at least 13 credit hours each term'], ['R2', 'at most 8 credit hours in the summer term'],
                   ['R3', 'at most 19 credit hours in a regular semester'], ['R4', 'at most two changes are allowed']])
    index = table([['Word', 'Found in'], ['{{summer}}', 'R2'], ['{{credit}}', 'R1, R2, R3'], ['{{hours}}', 'R1, R2, R3'], ['changes', 'R4']])
    return cols(rules, index, widths='1.45fr 1fr', gap='1.6em')


@fig('d2a5-bm25', wide=True)
def d2a5_bm25():
    return table([['Question: late fee', 'Words', 'Hits, with repetitions', 'BM25'],
                  ['D1: {{late}} {{fee}} is 20 riyals daily', '6', '2', '**0.71** first'],
                  ['D2: [[late late late late]] arrivals must wait', '7', '4, first', '**0.25** last'],
                  ['D3: the clinic opens at nine and a {{late}} {{fee}} applies after two missed visits', '14', '2', '**0.48** second']])


@fig('d2a5-embedding', wide=True)
def d2a5_embedding():
    s = Svg(940, 216, 'Three sentences become three lists of numbers, and the lists are places on a map')
    s.box(0, 6, 258, 58, 'Can I drop out of a class?', '', 'warm', 18)
    s.box(0, 78, 258, 58, 'Withdrawing from a course', '', '', 18)
    s.box(0, 150, 258, 58, 'The library closes at ten', '', 'grey', 18)
    for y in (35, 107, 179):
        s.line(262, y, 286, 107 + (y - 107) * .45)
    s.box(292, 46, 122, 122, 'Embedding\nmodel', '', 'dark', 19)
    s.line(418, 107, 440, 107)
    s.rect(446, 12, 184, 190, 'alt', 12)
    s.text(538, 42, 'Vector', 20, True, tone='teal')
    s.text(538, 78, '[0.009, −0.002,\n−0.003, −0.034,\n0.021, ... ]', 20)
    s.text(538, 184, '3,072 numbers', 19, True, tone='muted')
    s.line(634, 107, 654, 107)
    s.rect(660, 4, 278, 206, 'none', 14)
    s.line(698, 46, 744, 78, 'teal', head=False, width=3)
    s.line(692, 48, 708, 172, head=False, dash=True)
    s.dot(690, 40, 10, 'coral')
    s.dot(752, 84, 10, 'teal')
    s.dot(710, 180, 10, 'muted')
    s.text(710, 38, 'drop out of a class', 19, True, 'start', 'coral')
    s.text(768, 90, 'withdrawing: near', 18, True, 'start', 'teal')
    s.text(728, 186, 'library: far away', 19, True, 'start', 'muted')
    return s.out()


@fig('d2a5-contrastive', wide=True)
def d2a5_contrastive():
    s = Svg(940, 214, 'Before the training the wrong text is nearest, after it the right one')
    r, cy = 96, 108

    def tip(cx, a):
        return cx + r * math.cos(math.radians(a)), cy - r * math.sin(math.radians(a))

    for cx, a, tone in ((104, 20, 'coral'), (104, 75, 'teal'), (104, 50, ''), (620, -26, 'coral'), (620, -32, 'teal'), (620, 150, '')):
        x, y = tip(cx, a)
        s.line(cx, cy, round(x, 1), round(y, 1), tone, width=4)
    for cx in (104, 620):
        s.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#d5dde7" stroke-width="2"/>')
    s.text(104, 160, 'before', 20, True)
    s.text(620, 184, 'after', 20, True)
    s.text(140, 16, 'withdraw from a course', 19, True, 'start', 'teal')
    s.text(176, 42, 'library hours', 19, True, 'start', 'muted')
    s.text(206, 78, 'drop a class', 19, True, 'start', 'coral')
    s.text(214, 122, 'The library is nearest\nto "drop a class".\nThat is wrong.', 18, anchor='start', tone='muted')
    s.line(414, 128, 506, 128, width=4)
    s.text(458, 110, 'training', 18, True, tone='teal')
    s.text(526, 48, 'library hours', 19, True, 'end', 'muted')
    s.text(724, 60, 'The pair points\nthe same way.', 18, anchor='start', tone='muted')
    s.text(712, 144, 'drop a class', 19, True, 'start', 'coral')
    s.text(712, 170, 'withdraw from a course', 19, True, 'start', 'teal')
    s.text(712, 205, 'invented positions', 17, anchor='start', tone='muted')
    return s.out()


@fig('d2a5-cosine')
def d2a5_cosine():
    s = Svg(480, 400, 'The vectors 3, 4 and 4, 3 with a small angle between them')
    ox, oy, u = 50, 352, 74
    s.line(ox, oy, ox + 5 * u + 14, oy)
    s.line(ox, oy, ox, oy - 4 * u - 40)
    for k in range(1, 6):
        s.text(ox + k * u, oy + 27, k, 19, tone='muted')
        if k < 5:
            s.text(ox - 20, oy - k * u + 7, k, 19, tone='muted')
    s.line(ox, oy, ox + 3 * u, oy - 4 * u, 'coral', width=4)
    s.line(ox, oy, ox + 4 * u, oy - 3 * u, 'teal', width=4)
    s.text(ox + 3 * u + 8, oy - 4 * u - 8, 'a = [3, 4]', 21, True, tone='coral')
    s.text(ox + 4 * u + 10, oy - 3 * u - 6, 'b = [4, 3]', 21, True, 'start', 'teal')
    a1, a2 = math.atan2(4, 3), math.atan2(3, 4)
    R = 150
    s.path(f'M{ox + R * math.cos(a1):.1f},{oy - R * math.sin(a1):.1f} A{R},{R} 0 0 1 {ox + R * math.cos(a2):.1f},{oy - R * math.sin(a2):.1f}', head=False, width=3)
    s.text(ox + 196, oy - 100, 'angle 16°, cosine 0.96', 20, True, 'start')
    s.line(ox + 190, oy - 107, ox + 118, oy - 110, head=False, dash=True)
    return s.out()


@fig('d2a5-scores', wide=True)
def d2a5_scores():
    return hbars([('minimum load is {{12}} hours  /  minimum load is {{13}} hours', .95, '0.95  another number', 'coral'),
                  ('You may enter the exam  /  You may {{not}} enter the exam', .88, '0.88  the opposite', 'coral'),
                  ('I want to drop a course  /  Withdrawing from a course', .82, '0.82  a similar wish'),
                  ('I want to drop a course  /  I want to add a course', .76, '0.76  the opposite', 'coral'),
                  ('I want to drop a course  /  The library closes at ten tonight', .51, '0.51  nothing in common', 'grey')], top=1.9, width='26em')


@fig('d2a5-arabic', wide=True)
def d2a5_arabic():
    return stack(chat([('user', 'متى آخر موعد أعترض على درجتي؟')]),
                 hbars([('**exams.3** A grade appeal must be submitted by the end of the fourth week of the next semester.', .75, '0.75  the right rule'),
                        ('**incomplete.2**, the second nearest', .64, '0.64', 'grey')], top=1.2, width='25em'),
                 panel('the same question in keyword search', 'All 43 rules get [[0 points]]: Arabic and English share no words.', 'bad'))


@fig('d2a5-test', wide=True)
def d2a5_test():
    miss = {7, 15, 17, 18}
    a = grid([(f'Q{i:02d}', 'bad' if i in miss else 'ok') for i in range(1, 21)], 10)
    b = grid([(f'Q{i:02d}', 'ok') for i in range(1, 21)], 10)
    return cols(stack('<b>Keyword search (BM25)</b>', a, '<span class="fx-count">16 of 20</span>'),
                stack('<b>Semantic search (embeddings)</b>', b, '<span class="fx-count">20 of 20</span>'), gap='2em')


@fig('d2a5-orders', wide=True)
def d2a5_orders():
    return stack(panel('a customer writes', 'where is my order {{48668}}', 'warn'),
                 table([['Place', 'Semantic search', 'Score', 'Keyword search'],
                        ['1', 'Order [[48667]]: a kettle, on the way', '0.800', 'Order {{48668}}: a lamp, cancelled'],
                        ['2', 'Order [[48660]]: a lamp, on the way', '0.799', 'no other order contains 48668'],
                        ['3', 'Order [[48688]]: a kettle, on the way', '0.791', '']]))
