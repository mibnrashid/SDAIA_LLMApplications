"""Day 2, Act 4 (documents and chunking)."""
from . import fig
from .kit import Svg, cols, panel, stack

RULE = 'Every undergraduate must register for at least 13 credit hours each term.'
EXCEPTION = 'A student who is expected to graduate that term and has fewer than 13 credit hours left does not have to reach the minimum.'


@fig('d2a4-parse')
def parse():
    return stack(panel('what the program downloads (example page)', '[[Home  About  Exams  Library  Contact]]\n[[We use cookies. Accept?]]\nConfirming your registration\nStudents who do not confirm by the deadline are dropped from all registered courses.\n[[Related: Exams, Calendar   Print   Privacy]]', 'bad'),
                 panel('after parsing and cleaning', '{{# Confirming your registration}}\nStudents who do not confirm by the deadline are dropped from all registered courses.', 'good'))


@fig('d2a4-table', wide=True)
def table_header():
    return cols(stack(panel('a chunk without the header row', 'SWE 363 | 12 | 40\nICS 202 | 30 | 30\nMATH 208 | 25 | 35', 'warn', True),
                      panel('three answers of the model', 'There are [[40]] seats left in SWE 363.\nThere are 28 seats left in SWE 363.\nThere are [[40]] seats left in SWE 363.', 'bad')),
                stack(panel('the same chunk with the header row', '{{course | registered | capacity}}\nSWE 363 | 12 | 40\nICS 202 | 30 | 30 ...', 'warn', True),
                      panel('three answers of the model', 'There are {{28}} seats left in SWE 363.\nThere are {{28}} seats left in SWE 363.\nThere are {{28}} seats left in SWE 363.', 'good')))


@fig('d2a4-chunk')
def chunk():
    names = ['Minimum load', 'Up to 21 credits', 'Summer', 'Probation', 'Last semester', 'Maximum load']
    s = Svg(540, 400, 'One document is cut into six chunks, and the question finds one of them')
    s.text(105, 26, 'one document', 20, True)
    s.text(415, 26, 'six chunks', 20, True, tone='teal')
    s.rect(6, 40, 198, 288, 'grey', 12)
    for i, n in enumerate(names):
        y = 40 + i * 49
        s.text(105, y + 29, n, 20)
        on = i == 2
        s.rect(306, y, 220, 41, 'alt' if on else '', 8)
        s.text(416, y + 27, n, 20, on)
    s.line(212, 184, 298, 184, width=3)
    s.text(255, 172, 'cut', 19, True, tone='muted')
    s.box(6, 346, 440, 48, '"How many credits in summer?"', '', 'amber', 20)
    s.path('M450,370 L536,370 L536,158 L530,158', 'teal', width=3)
    return s.out()


@fig('d2a4-overlap', wide=True)
def overlap():
    s = Svg(940, 250, 'A text of 1,000 characters cut into four chunks of 300 with an overlap of 50')
    k, x0 = 0.86, 40
    s.rect(x0, 8, 1000 * k, 34, 'grey', 6)
    s.text(x0 + 500 * k, 32, 'the text, 1,000 characters', 19, True)
    for i, a in enumerate((0, 250, 500, 750)):
        b, y = min(1000, a + 300), 56 + i * 43
        s.rect(x0 + a * k, y, (b - a) * k, 36, 'alt', 6)
        if i:
            s.fill(x0 + a * k + 1, y + 1, 50 * k, 34, 'coral', 4, .45)
        if i < 3:
            s.fill(x0 + (a + 250) * k, y + 1, 50 * k - 1, 34, 'coral', 4, .45)
        s.text(x0 + (a + (b - a) / 2) * k, y + 25, f'{a} to {b:,}', 19, True)
        if i < 3:
            s.text(x0 + b * k + 14, y + 25, f'chunk {i + 1}', 18, anchor='start', tone='muted')
        else:
            s.text(x0 + a * k - 14, y + 25, 'chunk 4', 18, anchor='end', tone='muted')
    s.fill(x0, 232 - 12, 22, 16, 'coral', 3, .45)
    s.text(x0 + 32, 235, 'the overlap: the same 50 characters stand in both neighbours', 18, anchor='start', tone='coral', bold=True)
    return s.out()


@fig('d2a4-exception', wide=True)
def exception():
    return stack(panel('the student', 'I graduate this term and I have 6 credit hours left. Must I register for 13?', 'warn'),
                 cols(stack(panel('only this chunk was found', RULE, ''),
                            panel('the model answers', '[[Yes]], every undergraduate must register for at least 13 credit hours each term.  [load-registrar.1]', 'bad')),
                      stack(panel('both chunks were found', RULE + '\n{{' + EXCEPTION + '}}', ''),
                            panel('the model answers', '{{No}}, you do not have to register for 13 credit hours because you are expected to graduate this term ...  [load-registrar.2]', 'good')), widths='1fr 1.35fr'))


@fig('d2a4-recursive', wide=True)
def recursive():
    s = Svg(940, 162, 'The same text of 246 characters cut with a size of 200 and with a size of 100')
    x0, k, gap = 170, 2.9, 14

    def row(y, label, sub, parts):
        s.text(4, y + 21, label, 19, True, 'start')
        s.text(4, y + 41, sub, 17, anchor='start', tone='muted')
        for a, w, t, tone in parts:
            s.rect(x0 + a, y, w, 44, tone, 8)
            s.text(x0 + a + w / 2, y + 29, t, 18, True)

    a, b, c = 78 * k, 141 * k, 23 * k + 14
    row(2, 'The text', '3 paragraphs', [(0, a, '78 characters', 'grey'), (a + gap, b, '141 characters', 'grey'), (a + b + 2 * gap, c, '23', 'grey')])
    row(58, 'Size 200', '2 chunks', [(0, a, '78', 'alt'), (a + gap, b + gap + c, '166, two paragraphs joined', 'alt')])
    p = 93 * k - 3
    row(114, 'Size 100', '4 chunks', [(0, a, '78', 'alt'), (a + gap, p, '93, cut at a space', 'warm'), (a + gap + p + 8, b - p - 8, '47', 'warm'), (a + b + 2 * gap, c, '23', 'alt')])
    return s.out()


@fig('d2a4-semantic')
def semantic():
    rows = ['Absence without an excuse', 'Absence with an excuse', 'DN in the GPA', 'Dropping a course', 'Withdrawing from one', 'Withdrawing from all',
            'Late for the final exam', 'Two exams on one day', 'Appealing a grade']
    sim = [.84, .77, .66, .75, .85, .65, .76, .57]
    s = Svg(560, 424, 'Nine rules in a row, with the similarity of each pair of neighbours. Below 0.70 there is a cut')
    g = 0
    for i, t in enumerate(rows):
        y = 2 + i * 47
        s.rect(4, y, 330, 34, 'alt' if g % 2 == 0 else 'amber', 7)
        s.text(169, y + 24, t, 19, True)
        if i < 8:
            cut = sim[i] < .7
            if cut:
                s.line(4, y + 40.5, 346, y + 40.5, 'coral', head=False, dash=True, width=3)
                g += 1
            s.text(356, y + 47, f'{sim[i]:.2f}' + ('  cut here' if cut else ''), 20, cut, 'start', 'coral' if cut else 'muted')
    return s.out()


@fig('d2a4-parent')
def parent():
    s = Svg(540, 400, 'The question finds a small child chunk, and the model receives the whole parent')
    s.box(4, 6, 250, 78, 'Question', '"Must I take 13 credits?"', 'amber', 21)
    s.rect(4, 150, 350, 244, '', 14)
    s.text(179, 384, 'Parent: the whole section', 20, True)
    s.box(20, 166, 318, 88, 'Child 1: the rule', 'at least 13 credit hours', 'alt', 20)
    s.box(20, 266, 318, 88, 'Child 2: the exception', 'graduating students', '', 20)
    s.line(129, 88, 129, 162, 'teal', width=4)
    s.text(146, 122, '1. search finds a child', 20, True, 'start', 'teal')
    s.line(358, 272, 410, 272, width=4)
    s.box(416, 222, 120, 100, 'Model', 'reads both', 'dark', 21)
    s.text(366, 366, '2. send the', 20, True, 'start')
    s.text(366, 390, 'whole parent', 20, True, 'start')
    return s.out()
