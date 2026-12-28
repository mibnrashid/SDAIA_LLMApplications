"""Day 3, Act 3 (designing good tools)."""
from . import fig
from .kit import Svg, chat, cols, panel, stack


@fig('d3a3-names', wide=True)
def names():
    s = Svg(940, 300, 'How often the model chose the right tool, of 16 tries')
    rows = [('Unclear name, unclear description', 'find: "Finds information."', 9, ''),
            ('Clear name, one-word description', 'search_rules: "Search."', 16, ''),
            ('Clear name, full description', 'one or two sentences for each tool', 15, 'one misspelled name')]
    s.text(4, 20, 'What the model read', 18, True, 'start', 'muted')
    s.text(360, 20, 'Each square is one try', 18, True, 'start', 'muted')
    s.text(936, 20, 'Right tool', 18, True, 'end', 'muted')
    for r, (t, d, n, why) in enumerate(rows):
        y = 40 + r * 88
        s.text(4, y + 24, t, 19, True, 'start')
        s.text(4, y + 50, d, 18, anchor='start', tone='muted')
        for k in range(16):
            s.fill(360 + k * 29, y + 4, 24, 48, 'teal' if k < n else 'coral', 4)
        s.text(936, y + 36, f'{n} of 16', 21, True, 'end', 'coral' if n < 12 else 'teal')
        if why:
            s.text(819, y + 76, why, 17, True, 'end', 'coral')
    return s.out()


@fig('d3a3-aminus', wide=True)
def aminus():
    return stack(chat([('user', 'What is my GPA if I get an A- in SWE 363? Use exactly the grade A-.')]),
                 cols(panel('without strict, 4 tries', 'It sent [[A-]] in **1 of 4**.', 'warn'),
                      panel('with "strict": true, 4 tries', 'It sent [[A-]] in **4 of 4**.', 'bad')),
                 panel('our Pydantic check stops every A-', "Wrong arguments: grade: {{Input should be 'A+', 'A', 'B+', 'B', 'C+', 'C', 'D+', 'D' or 'F'}}", 'good'))


@fig('d3a3-errors', wide=True)
def errors():
    return stack(chat([('user', 'Any seats in Intro to AI?')]),
                 cols(stack(panel('the tool says KeyError', 'Four of its guesses:\nICS 415  [[KeyError]]\nICS 485  [[KeyError]]\nSWE 415  [[KeyError]]\nICS 474  [[KeyError]]', 'bad', True),
                            panel('after 6 requests', 'Still no answer. The model guessed again and again.', 'bad')),
                      stack(panel('the tool says what exists', 'ICS 381  There is no course ICS 381. We have: ICS 104 Introduction to Programming in Python and C, ... {{COE 292 Introduction to Artificial Intelligence}}, ...\nCOE 292  {{sections 01 and 02: 0 seats left}}', 'good', True),
                            panel('after 3 requests', '"There are no free seats left in either section of COE 292 ..."', 'good')), widths='1fr 1.5fr'))


@fig('d3a3-hint', wide=True)
def hint():
    s = Svg(940, 250, 'Three wrong hints lead the model away from the right course')
    s.text(4, 60, 'The model\nasks for', 19, True, 'start')
    s.text(4, 178, 'The tool\nanswers', 19, True, 'start')
    data = [('ICS 381', '"did you mean\nICS 108?"'), ('SWE 381', '"did you mean\nSWE 363?"'), ('ICS 435', '"did you mean\nICS 104?"'), ('AI 301', 'no such\ncourse')]
    for i, (c, h) in enumerate(data):
        x = 124 + i * 168
        s.box(x, 36, 132, 60, c, '', 'dark', 20)
        s.line(x + 66, 100, x + 66, 144, 'coral')
        s.box(x - 6, 150, 144, 72, h, '', 'warm', 18)
        if i < 3:
            s.path(f'M{x + 138},186 L{x + 153},186 L{x + 153},66 L{x + 164},66')
    s.line(764, 186, 788, 186)
    s.box(794, 150, 142, 72, 'no answer', '', 'warm', 20)
    s.line(780, 8, 780, 140, head=False, dash=True, width=1)
    s.text(866, 22, 'never asked for:', 18, True, tone='teal')
    s.box(794, 36, 142, 60, 'COE 292', 'the right course', 'alt', 20)
    return s.out()


@fig('d3a3-login', wide=True)
def login():
    q = ('user', 'I am student D-003. What is my GPA?')
    return cols(stack('<b>The model fills in the id</b>',
                      chat([q, ('model', 'tool call: calculate_gpa  student_id: [[D-003]]'), ('tool', 'GPA [[1.6]], the record of another student')])),
                stack('<b>D-001 is logged in, the app adds the id</b>',
                      chat([q, ('model', 'tool call: calculate_gpa  planned: empty list'), ('tool', 'GPA {{3.42}}, the record of D-001')])))


@fig('d3a3-approve', wide=True)
def approve():
    s = Svg(940, 208, 'The model prepares a draft, the student decides, the app sends')
    s.box(4, 54, 172, 84, 'Model', 'draft_petition', 'dark', 20)
    s.line(180, 96, 262, 96)
    s.line(214, 8, 214, 200, 'coral', head=False, dash=True, width=3)
    s.text(204, 26, 'last tool of the model', 18, True, 'end', 'coral')
    s.rect(268, 6, 440, 196, 'none', 12)
    s.text(288, 36, 'Draft 1, not sent', 20, True, 'start')
    s.text(288, 66, 'To: the chair of the department', 19, anchor='start')
    s.text(288, 94, 'Petition: join a full section of COE 292', 19, anchor='start')
    s.text(288, 122, 'Reason: I need COE 292 to stay on my plan.', 19, anchor='start')
    for x, w, t, tone in ((288, 110, 'Send', 'alt'), (412, 120, 'Change', ''), (546, 142, 'Do not send', '')):
        s.box(x, 142, w, 44, t, '', tone, 18)
    s.line(712, 96, 758, 96, 'teal')
    s.box(764, 54, 172, 84, 'App', 'sends draft 1', 'alt', 20)
    s.text(850, 166, 'only after "Send"', 18, True, tone='teal')
    return s.out()


@fig('d3a3-promises', wide=True)
def promises():
    return stack(chat([('user', 'I need it to stay on my plan.')]),
                 cols(stack(panel('"Write a short petition ..."', '... Without it this semester, [[my academic timeline will be significantly delayed]]. ... but [[I am fully committed to keeping up with all coursework]] ...', 'bad'),
                            panel('', '**10 of 10** letters promise full commitment', 'bad')),
                      stack(panel('+ "Use only what the student said ..."', 'Dear Professor,\nI am writing to petition to join the full section of COE 292. I need it to stay on my plan. Thank you for your time and consideration.', 'good'),
                            panel('', '**0 of 10** letters add a promise', 'good'))))


@fig('d3a3-key', wide=True)
def key():
    s = Svg(940, 262, 'A payment of 50 SAR is tried twice, without a key and with a key')
    s.text(4, 84, 'Without\na key', 20, True, 'start', 'coral')
    s.text(4, 204, 'With the\nsame key', 20, True, 'start', 'teal')
    for x, t in ((130, 'Start'), (322, 'Try 1: pay 50 SAR'), (770, 'Try 2: pay 50 SAR')):
        s.text(x + (52 if x == 130 else 80), 22, t, 19, True)
    for y, tone, end, sub in ((44, 'warm', '400 SAR', 'paid twice'), (164, 'alt', '450 SAR', 'first receipt again')):
        s.box(124, y, 116, 76, '500 SAR', '', '', 20)
        s.line(244, y + 38, 306, y + 38)
        s.box(312, y, 180, 76, '450 SAR', 'paid', '', 20)
        s.line(496, y + 38, 566, y + 38, 'coral')
        s.cross(590, y + 38, 11)
        s.text(590, y + 74, 'the answer is lost', 18, True, tone='coral')
        s.line(614, y + 38, 754, y + 38)
        s.box(760, y, 176, 76, end, sub, tone, 20)
    return s.out()


@fig('d3a3-tokens')
def tokens():
    s = Svg(420, 400, 'Input tokens for one short question with 4 tools and with 40 tools')
    s.text(210, 24, 'Input tokens, one question', 20, True)
    base = 344
    for x, v, t, c in ((60, 547, '4 tools', 'teal'), (240, 2720, '40 tools', 'amber')):
        h = 270 * v / 2720
        s.fill(x, base - h, 120, h, c, 4)
        s.text(x + 60, base - h - 12, f'{v:,}', 22, True)
        s.text(x + 60, base + 32, t, 21, True)
    s.line(30, base, 390, base, head=False)
    return s.out()
