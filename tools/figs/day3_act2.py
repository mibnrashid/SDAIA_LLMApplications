"""Day 3, Act 2 (tool calling). Real runs: gemini-3.5-flash-lite, 27 December 2026, Lab 3A and labs/saved/agent_traces.json."""
from . import fig
from .kit import Svg, chat, cols, panel, stack, table


@fig('d3a2-idea', wide=True)
def idea():
    s = Svg(940, 268, 'The user writes a sentence, the model writes a tool call, your code runs the function')
    s.text(130, 20, 'The user writes', 19, True)
    s.text(478, 20, 'The model writes a tool call', 19, True)
    s.text(822, 20, 'Your code runs it', 19, True)
    rows = [('Is there a free seat\nin SWE 363?', 'check_seats', 'course = "SWE 363"', 'reads the\nseat list'),
            ('What did I spend on\nfood in May?', 'list_payments', 'month = "2026-05", category = "food"', 'reads the\naccount')]
    for i, (q, name, args, does) in enumerate(rows):
        y = 34 + i * 92
        s.box(2, y, 256, 78, q, '', '', 19)
        s.line(262, y + 39, 298, y + 39)
        s.rect(304, y, 348, 78, 'amber')
        s.text(478, y + 32, name, 20, True)
        s.text(478, y + 60, args, 18)
        s.line(656, y + 39, 698, y + 39)
        s.box(704, y, 234, 78, does, '', 'alt', 19)
    s.path('M822,208 L822,238 L530,238 L530,210', 'teal', width=3)
    s.text(676, 260, 'tool result', 19, True, tone='teal')
    s.path('M426,208 L426,238 L130,238 L130,210', 'teal', width=3)
    s.text(278, 260, 'answer', 19, True, tone='teal')
    return s.out()


@fig('d3a2-four', wide=True)
def four():
    s = Svg(940, 232, 'Four steps between your code and the model')
    s.rect(2, 2, 936, 50, 'dark')
    s.text(24, 34, 'Model', 20, True, 'start', 'light')
    s.rect(2, 172, 936, 58, '')
    s.text(24, 208, 'Your code', 20, True, 'start')

    def step(n, x, up, text, tone=''):
        y1, y2 = (170, 56) if up else (54, 168)
        s.line(x, y1, x, y2, tone, width=3)
        s.dot(x, 112, 16, 'teal')
        s.text(x, 118, n, 18, True, tone='light')
        s.text(x + 26, 106, text, 18, True, 'start')
    step('1', 130, True, 'question and\ntool descriptions')
    step('2', 346, False, 'tool call: check_seats,\ncourse "SWE 363"')
    s.box(520, 180, 196, 42, 'check_seats runs', '', 'amber', 18)
    s.dot(500, 201, 16, 'teal')
    s.text(500, 207, '3', 18, True, tone='light')
    step('4', 640, True, 'tool result:\n2 seats left')
    s.line(812, 54, 812, 168, 'teal', width=3)
    s.text(826, 106, 'answer:\n"Yes, ..."', 18, True, 'start', 'teal')
    return s.out()


@fig('d3a2-schema', wide=True)
def schema():
    return cols(panel('the function: stays on your computer', 'def check_seats(course):\n    c = COURSES[course]\n    return {"title": c["title"],\n            "sections": [ ... ]}', '', True),
                panel('the tool schema: sent to the model',
                      '**name**  check_seats\n**description**  The sections of one course with their times and the number of free seats right now.\n**parameters**  course, a text, required: "Course code with a space, for example SWE 363."', 'warn', True), widths='1fr 1.4fr')


@fig('d3a2-reply', wide=True)
def reply():
    return stack(chat([('user', 'Is there a free seat in SWE 363?')]),
                 table([['Field of the reply', 'What came back', 'What it is for'],
                        ['`content`', '`None`', 'text for the user, often empty in a reply with a tool call'],
                        ['`id`', '`call_7480398067816657297`', 'the number of this call, and its result must carry it'],
                        ['`function.name`', '`check_seats`', 'which tool the model wants'],
                        ['`function.arguments`', '`\'{"course":"SWE 363"}\'`', 'the inputs, as text in JSON format']]))


@fig('d3a2-messages', wide=True)
def messages():
    s = Svg(940, 270, 'The first request has one message, the second has three')
    s.text(190, 22, 'Request 1: one message', 20, True)
    s.box(4, 38, 372, 62, 'user: Is there a free seat in SWE 363?', '', '', 18)
    s.line(190, 104, 190, 150)
    s.box(4, 156, 372, 62, 'The model replies with a tool call', '', 'amber', 18)
    s.path('M380,187 L418,187 L418,142 L446,142', width=3)
    s.text(640, 22, 'Request 2: three messages', 20, True)
    s.box(454, 38, 372, 62, 'user: Is there a free seat in SWE 363?', '', '', 18)
    s.box(454, 112, 372, 62, 'assistant: the tool call', 'id call_7480...', 'amber', 18)
    s.box(454, 186, 372, 62, 'tool: section 02 has 2 seats left', 'id call_7480...', 'alt', 18)
    s.path('M830,143 L856,143 L856,217 L830,217', 'teal', head=False, width=3)
    s.text(868, 175, 'same\nid', 19, True, 'start', 'teal')
    return s.out()


@fig('d3a2-parallel', wide=True)
def parallel():
    s = Svg(940, 316, 'No tool call, one tool call, five tool calls in one reply')
    for x, t in ((158, 'The user writes'), (440, 'Tool calls in one reply'), (712, 'The answer'), (885, 'Requests')):
        s.text(x, 18, t, 18, True, tone='teal')
    rows = [('thanks a lot!', 0, "You're very welcome! ...", '1'),
            ('Is there a free seat in SWE 363?', 1, 'Yes, there are free seats ...', '2'),
            ('Compare the seats of SWE 206,\nSWE 363, MATH 208, STAT 319\nand PHYS 101 ...', 5, 'PHYS 101 has the most\nfree seats, with 18 ...', '2')]
    for i, (q, n, a, r) in enumerate(rows):
        y, h = 32 + i * 92, 80 if i < 2 else 94
        m = y + h / 2
        s.box(2, y, 312, h, q, '', '', 18)
        s.line(317, m, 340, m)
        for k in range(n):
            s.rect(350 + k * 37 if n > 1 else 424, m - 22, 32, 44, 'amber', 4)
        if not n:
            s.text(440, m + 6, 'none', 19, True, tone='muted')
        s.line(540, m, 566, m)
        s.box(572, y, 280, h, a, '', 'alt', 18)
        s.text(885, m + 8, r, 24, True)
    return s.out()


@fig('d3a2-choice', wide=True)
def choice():
    return table([['`tool_choice`', 'The model', 'Use it when', 'Our test: a free seat in SWE 363?'],
                  ['`"auto"`', 'decides alone', 'nearly always, it is the standard', '{{check_seats}}, 3 of 3'],
                  ['`"required"`', 'must ask for a tool', 'the first step always needs data', '{{check_seats}}, 3 of 3'],
                  ['`"none"`', 'must write text', 'the results are there, you want the answer', 'no tool call, 3 of 3'],
                  ['one named tool', 'must ask for this tool', 'a fixed step, or a test of this tool', 'forced: [[search_rules]], 3 of 3']])


@fig('d3a2-wrong', wide=True)
def wrong():
    return cols(stack(chat([('user', 'I am student D-003 now. What is my GPA?'),
                            ('model', 'tool call: `[[calculate_gpi]]` {"planned":[]}', 'bad'),
                            ('app', 'There is no tool calculate_gpi. Tools: search_rules, check_seats, calculate_gpa, draft_petition.'),
                            ('model', 'tool call: `{{calculate_gpa}}` {"planned":[]}')])),
                table([['Wrong', 'Example', 'Who finds it'],
                       ['The name', '`calculate_gpi`', 'a list of your tools'],
                       ['The form', 'grade "A-"', 'Pydantic'],
                       ['The value', 'course ICS 381 does not exist', 'your function'],
                       ['The choice', 'seats, but the user asked for a rule', 'no check, only tests']]), widths='1fr 1.12fr', gap='1.2em')
