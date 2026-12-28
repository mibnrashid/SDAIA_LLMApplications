"""Day 1, Act 5 (structured output). Replies are real unless a slide says example."""
import math

from . import fig
from .kit import Svg, cols, e, panel, stack, table


def mono(s, x, y, text, size=19, bold=False, cls=''):
    """One line of code or JSON inside a drawing."""
    return s.add(f'<text class="k-t {cls}" x="{x}" y="{y}" font-size="{size}" xml:space="preserve" '
                 f'style="font-family:var(--font-mono);white-space:pre"{" font-weight=" + chr(34) + "700" + chr(34) if bold else ""}>{e(text)}</text>')


def card(s, x, y, w, h, title, lines, tone='', size=20, small=18):
    """A box with a bold title and one or more lines that are never under 18."""
    s.rect(x, y, w, h, tone)
    n = lines.count('\n') + 1
    top = y + (h - size * 1.3 - n * small * 1.3) / 2 + size
    s.text(x + w / 2, top, title, size, True, tone='light' if tone == 'dark' else '')
    return s.text(x + w / 2, top + size * 1.35, lines, small, tone='light' if tone == 'dark' else '')


@fig('d1a5-three', wide=True)
def three():
    return stack(cols(panel('reply 1', 'The student wants two things: [[1]]. **Permission/Approval:** ... 21 credit hours ...'),
                      panel('reply 2', 'They want to know if they can take an overload of {{21}} credits next semester.'),
                      panel('reply 3', 'This student wants to take an overload of credits ({{21}} credits) ...')),
                 cols(panel('the first number in it', '1', 'bad', True), panel('the first number in it', '21', 'good', True), panel('the first number in it', '21', 'good', True)))


@fig('d1a5-json')
def json_fig():
    s = Svg(520, 400, 'Two JSON objects, with the type of each value')
    s.text(4, 22, '"Is there any seat left in SWE 363?"', 20, True, 'start')
    s.rect(4, 36, 512, 176, 'alt')
    for i, (a, b) in enumerate((('{', ''), ('  "intent":   "check_seats",', 'text'), ('  "course":   "SWE 363",', 'text'), ('  "credits":  null,', 'nothing here'), ('  "language": "en"', 'text'), ('}', ''))):
        mono(s, 16, 63 + i * 27, a)
        if b:
            s.text(504, 63 + i * 27, b, 19, True, 'end', 'teal')
    s.text(4, 246, 'An order in a shop', 20, True, 'start')
    s.rect(4, 258, 512, 138, '')
    for i, (a, b) in enumerate((('{"item":  "notebook",', 'text'), (' "count": 2,', 'number'), (' "gift":  true,', 'true or false'), (' "sizes": ["A4", "A5"]}', 'list'))):
        mono(s, 16, 288 + i * 30, a)
        s.text(504, 288 + i * 30, b, 19, True, 'end', 'teal')
    return s.out()


@fig('d1a5-form')
def form():
    s = Svg(520, 400, 'The form StudentRequest with four fields and the rule of each one')
    s.rect(4, 4, 512, 392, '', 14)
    s.text(260, 38, 'StudentRequest', 23, True)
    s.text(22, 78, 'intent', 20, True, 'start')
    s.text(498, 78, 'exactly one of these', 19, anchor='end', tone='muted')
    for i, n in enumerate(('ask_rule', 'calculate_gpa', 'check_seats', 'write_petition', 'other')):
        x, y = 22 + (i % 2) * 240, 92 + (i // 2) * 36
        s.rect(x, y, 25, 25, 'alt' if n == 'check_seats' else '', 3)
        if n == 'check_seats':
            s.tick(x + 12, y + 12, 8)
        s.text(x + 36, y + 19, n, 19, n == 'check_seats', 'start')
    for i, (n, rule, v) in enumerate((('course', 'like SWE 363,\nor empty', 'SWE 363'), ('credits', 'whole number, 0 to 25,\nor empty', ''), ('language', 'en, ar or arabizi', 'en'))):
        y = 210 + i * 62
        s.text(22, y + 31, n, 20, True, 'start')
        s.rect(122, y, 150, 48, 'alt' if v else 'none', 6, dash=not v)
        s.text(197, y + 31, v or 'empty', 20, bool(v), tone='' if v else 'muted')
        s.text(290, y + (20 if '\n' in rule else 31), rule, 19, anchor='start', tone='muted')
    return s.out()


@fig('d1a5-crossed')
def crossed():
    s = Svg(520, 400, 'Five next tokens. Two are crossed out, and the other three share 100 percent')
    mono(s, 4, 24, '{"intent": "____', 21, True)
    rows = [('check_availability', 3.0, 0), ('Sure', 2.5, 0), ('check_seats', 2.0, 1), ('ask_rule', 1.0, 1), ('other', 0.0, 1)]
    up = [math.exp(r[1]) for r in rows]
    free, kept = sum(up), sum(u for u, r in zip(up, rows) if r[2])
    for x, h in ((232, 'Score'), (336, 'Without\nthe schema'), (456, 'With\nthe schema')):
        s.text(x, 58 if '\n' in h else 82, h, 18, True, tone='muted')
    for i, ((w, v, ok), u) in enumerate(zip(rows, up)):
        y = 96 + i * 61
        s.rect(2, y, 516, 54, 'alt' if ok else 'warm', 8)
        s.text(12, y + 34, w, 20, True, 'start', '' if ok else 'coral')
        s.text(232, y + 34, f'{v:.1f}', 20)
        s.text(336, y + 34, f'{100 * u / free:.0f}%', 20)
        if ok:
            s.text(456, y + 35, f'{100 * u / kept:.0f}%', 23, True, tone='teal')
        else:
            s.line(8, y + 28, {'Sure': 58}.get(w, 188), y + 28, 'coral', head=False, width=2)
            s.cross(456, y + 27, 10)
    return s.out()


@fig('d1a5-who', wide=True)
def who():
    s = Svg(940, 268, 'Our file llm.py sends a part of the schema, the provider enforces it, Pydantic checks every rule')
    X, W = (4, 248, 492, 736), 200
    for x, (t, d, tone) in zip(X, (('Our file llm.py', 'sends fields and types,\nno pattern, no limits', ''), ('The provider', 'enforces what\nit was sent', 'dark'),
                                   ('Pydantic', 'checks all rules, also\npattern and 0 to 25', 'amber'), ('Your code', 'uses the data', ''))):
        card(s, x, 4, W, 118, t, d, tone, 21, 18)
    for x in X[:3]:
        s.line(x + W + 5, 63, x + W + 39, 63)
    s.text(4, 172, 'Example:', 20, True, 'start')
    mono(s, 4, 202, '"course":', 20, True)
    mono(s, 4, 230, '"math 101"', 20, True)
    for x in X[1:]:
        s.line(x + W / 2, 126, x + W / 2, 156)
    s.rect(X[1], 162, W, 96, 'alt')
    s.tick(X[1] + W / 2, 184, 10)
    s.text(X[1] + W / 2, 220, 'it is text, as the\nschema wants', 18)
    s.rect(X[2], 162, W, 96, 'warm')
    s.cross(X[2] + W / 2, 184, 9)
    s.text(X[2] + W / 2, 220, 'refused: it does not\nlook like MATH 101', 18)
    s.rect(X[3], 162, W, 96, 'none', dash=True)
    s.text(X[3] + W / 2, 205, 'never sees\nthis reply', 18, tone='muted')
    return s.out()


@fig('d1a5-repair', wide=True)
def repair():
    s = Svg(940, 196, 'The model writes math 101, Pydantic refuses it, the error goes back, the model writes MATH 101 and the program uses it')
    s.rect(4, 4, 270, 116, 'dark')
    s.text(139, 34, 'The model writes', 20, True, tone='light')
    s.rect(16, 46, 246, 30, 'warm', 6)
    mono(s, 26, 67, '1. "course": "math 101"', 17, True)
    s.rect(16, 82, 246, 30, 'alt', 6)
    mono(s, 26, 103, '2. "course": "MATH 101"', 17, True)
    card(s, 336, 4, 300, 116, 'Pydantic checks', "1. refused: should match\nthe pattern of a course\n2. valid", 'amber', 20, 18)
    s.line(279, 48, 330, 48)
    s.line(641, 48, 692, 48, 'teal')
    s.box(698, 4, 238, 66, 'The program uses it', '', 'alt', 20)
    s.path('M486,124 L486,166 L139,166 L139,126', 'coral', width=3)
    s.text(312, 190, 'reply and exact error go back, at most two times', 19, True, tone='coral')
    s.line(641, 104, 692, 122, 'coral')
    s.box(698, 96, 238, 66, 'After two: a person', '', 'warm', 20)
    return s.out()


@fig('d1a5-valid', wide=True)
def valid():
    return cols(stack(panel('the student writes', 'I have 15 credits and want to add one more 4 credit course, is {{19}} allowed'),
                      panel('the field', '`credits`: a whole number from 0 to 25, or empty')),
                table([['The model wrote', 'Valid?', 'Correct?'], ['15', 'yes', 'no, that is what the student has now'], ['4', 'yes', 'no, that is the new course'], ['19', 'yes', 'yes']],
                      marks={(1, 1): 'good', (2, 1): 'good', (3, 1): 'good', (1, 2): 'bad', (2, 2): 'bad', (3, 2): 'good'}), widths='1fr 1.25fr')


@fig('d1a5-exit', wide=True)
def exit_value():
    return stack(panel('the student writes', 'what is the weather in dhahran tomorrow'),
                 cols(panel('a form without an exit value', '{"intent":  [["ask_rule"]],\n "course":  [[""]],\n "credits": [[0]]}', 'bad', True),
                      panel('our form, with "other" and null', '{"intent":  {{"other"}},\n "course":  {{null}},\n "credits": {{null}}}', 'good', True)))


@fig('d1a5-count')
def count():
    s = Svg(520, 400, '30 of 30 are valid, 27 of 30 are correct in all fields, 117 of 120 fields are correct')

    def squares(y, bad):
        for i in range(30):
            x, yy = 4 + (i % 15) * 34.3, y + (i // 15) * 35
            s.fill(x, yy, 30, 30, 'coral' if i + 1 in bad else 'teal', 4)
            if i + 1 in bad:
                s.cross(x + 15, yy + 15, 7)
    s.text(4, 24, 'Valid: 30 of 30', 21, True, 'start')
    s.text(516, 24, 'one square is one message', 19, anchor='end', tone='muted')
    squares(36, ())
    s.text(4, 138, 'Correct in all four fields: 27 of 30', 21, True, 'start')
    squares(150, (21, 25, 30))
    s.o = [o.replace('stroke="var(--coral)"', 'stroke="#fff"') for o in s.o]
    s.text(4, 256, 'Correct, field by field: 117 of 120', 21, True, 'start')
    for i, (n, v) in enumerate((('intent', 28), ('course', 30), ('credits', 29), ('language', 30))):
        card(s, 4 + i * 130, 270, 122, 84, str(v), n, 'alt' if v == 30 else 'warm', 24, 19)
    return s.out()


@fig('d1a5-cost')
def cost():
    s = Svg(520, 400, 'Four products, from a cheap mistake to a dangerous one')
    s.text(48, 24, 'What does one wrong field cost?', 21, True, 'start')
    for i, (t, d, tone) in enumerate((('Tags for holiday photos', 'almost nothing: let the model guess', 'alt'), ('Course and seats', 'the student sees it: show the course first', 'alt'),
                                      ('Total of an invoice', 'found months later: check some by hand', 'amber'), ('Dose on a prescription', 'it can hurt someone: a nurse reads it', 'warm'))):
        card(s, 48, 40 + i * 91, 468, 82, t, d, tone, 21, 19)
    s.line(20, 44, 20, 392, 'coral', width=4)
    return s.out()
