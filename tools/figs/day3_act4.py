"""Day 3, Act 4 (workflows). One visual language for all patterns:
dark box = one call to a model, white box = normal code, amber = a question that decides, green = the result."""
from . import fig
from .kit import Svg, e


def diamond(s, x, y, r=22, sign='?', size=22):
    s.add(f'<path class="dg-box dg-box--amber" d="M{x - r},{y} L{x},{y - r} L{x + r},{y} L{x},{y + r} Z"/>')
    if sign:
        s.text(x, y + size * .36, sign, size, True, tone='amber')


def legend(s, x, y, gate=True):
    """What the shapes of this act mean."""
    items = [('dark', 'a call to a model', 192), ('', 'normal code', 146)] + ([('gate', 'a gate, a check in code', 240)] if gate else [])
    for tone, t, w in items:
        if tone == 'gate':
            diamond(s, x + 11, y - 6, 11, '')
        else:
            s.rect(x, y - 15, 22, 18, tone, 4)
        s.text(x + 30, y, t, 17, anchor='start', tone='muted')
        x += w


@fig('d3a4-who')
def who():
    s = Svg(540, 350, 'In a workflow the code decides the order, in an agent the model decides')
    s.text(118, 20, 'Workflow', 23, True, tone='teal')
    s.text(396, 20, 'Agent', 23, True, tone='teal')
    s.text(118, 46, 'always the same order', 19, tone='muted')
    s.text(396, 46, 'a new choice each time', 19, tone='muted')
    for i, (t, tone) in enumerate((('Look up the seats', ''), ('Find the rule', ''), ('Write the text', 'dark'), ('Answer', 'alt'))):
        y = 62 + i * 76
        s.box(8, y, 220, 52, t, '', tone, 21)
        if i < 3:
            s.line(118, y + 54, 118, y + 73)
    s.line(252, 4, 252, 346, head=False, dash=True, width=1)
    s.box(272, 62, 236, 66, 'What do I need next?', '', 'dark', 21)
    for i, t in enumerate(('Seats', 'Rules', 'Draft')):
        x = 272 + i * 80
        s.box(x, 184, 76, 56, t, '', '', 20)
        s.line(x + 26, 131, x + 26, 181)
        s.line(x + 50, 181, x + 50, 131)
    s.path('M510,95 L528,95 L528,316 L506,316')
    s.box(280, 290, 220, 52, 'Answer', '', 'alt', 21)
    return s.out()


@fig('d3a4-chain', wide=True)
def chain():
    s = Svg(940, 262, 'Prompt chaining: four steps with a gate between each pair')
    parts = [('Take notes', 'which course,\nwhich wish', 'dark'), ('Find the rule', 'search', ''), ('Write', 'three sentences', 'dark'), ('Translate', 'into Arabic', 'dark')]
    gates = [('Is there\na course?', 'no: ask the student'), ('Is a rule\nclose enough?', 'no: say "not found"'), ('Is the rule id\nin the text?', 'no: write again')]
    for i, (t, d, tone) in enumerate(parts):
        s.box(4 + i * 258, 10, 158, 92, t, d, tone, 20)
    for i, (q, no) in enumerate(gates):
        x = 212 + i * 258
        s.line(x - 48, 56, x - 26, 56, head=False)
        s.line(x + 26, 56, x + 47, 56)
        diamond(s, x, 56, 24)
        s.line(x, 82, x, 114, 'amber', head=False, dash=True)
        s.text(x, 136, q, 19, True)
        s.text(x, 192, no, 18, tone='coral')
    legend(s, 4, 248)
    return s.out()


@fig('d3a4-route', wide=True)
def route():
    s = Svg(940, 272, 'Routing: a form decides which path each message takes')
    rows = [('"Is there any seat left in SWE 363?"', 'check_seats', 'Show the free seats', '', '1'),
            ('"hi, can i take 21 credits next term?"', 'ask_rule', 'Search, then answer', 'dark', '2'),
            ('"please write my petition for COE 292"', 'write_petition', 'Write the petition', 'dark', '2'),
            ('"thanks a lot!"', 'other', 'One fixed sentence', '', '1')]
    s.text(168, 20, 'Message', 18, True, tone='muted')
    s.text(610, 20, 'intent', 18, True, tone='muted')
    s.text(772, 20, 'Path', 18, True, tone='muted')
    s.text(908, 20, 'Calls', 18, True, tone='muted')
    s.box(388, 82, 116, 104, 'The form', 'Lab 1B', 'dark', 20)
    for i, (m, intent, end, tone, n) in enumerate(rows):
        y = 32 + i * 53
        s.box(4, y, 330, 44, m, '', '', 17)
        s.line(338, y + 22, 384, 104 + i * 20, head=False)
        s.line(508, 104 + i * 20, 540, y + 22)
        s.text(543, y + 28, intent, 17, True, 'start', 'amber')
        s.box(682, y, 194, 44, end, '', tone, 18)
        s.text(908, y + 30, n, 22, True)
    legend(s, 4, 266, gate=False)
    return s.out()


@fig('d3a4-parallel', wide=True)
def parallel():
    s = Svg(940, 286, 'Parallelization: sectioning and voting')

    def side(x, title, start, sub, jobs, end, esub, last, etone='alt'):
        s.text(x + 222, 22, title, 21, True, tone='teal')
        s.box(x, 88, 98, 76, start, sub, '', 17)
        for i, j in enumerate(jobs):
            y = 40 + i * 62
            s.box(x + 134, y, 178, 50, j, '', 'dark', 18)
            s.line(x + 100, 126, x + 131, y + 25)
            s.line(x + 314, y + 25, x + 331, 126, head=False)
        s.line(x + 331, 126, x + 347, 126)
        s.box(x + 350, 88, 98, 76, end, esub, etone, 18)
        for i, (t, tone) in enumerate(last):
            s.text(x + 222, 252 + i * 27, t, 18, i == 0, tone=tone)
    side(2, 'Sectioning: different questions', 'Letter', '', ('Polite?', 'Right course?', 'A promise?'), 'Report', 'by code',
         (('one after the other 1.22 s, together 0.49 s', ''), ('our test, average of 7 runs', 'muted')))
    s.line(470, 8, 470, 278, head=False, dash=True, width=1)
    side(490, 'Voting: the same question', 'Comment', '', ('Insulting? Yes', 'Insulting? No', 'Insulting? Yes'), '2 of 3', 'so: yes',
         (('three calls, so three times the price', ''), ('example', 'muted')))
    return s.out()


@fig('d3a4-orchestrator', wide=True)
def orchestrator():
    s = Svg(940, 282, 'Orchestrator-workers: a model writes the list of parts')
    s.box(4, 4, 932, 44, '"I failed MATH 102. Should I repeat it now, in summer, or take another course first?"', '', '', 19)
    s.line(97, 50, 97, 98)
    s.box(4, 102, 186, 92, 'Orchestrator', 'writes the list\nof parts', 'dark', 20)
    s.line(192, 148, 226, 148, head=False)
    diamond(s, 252, 148, 24)
    s.text(252, 204, 'At most\n5 parts?', 18, True)
    jobs = ['Rules about repeating', 'Credits in summer', 'Courses that need it']
    for i, t in enumerate(jobs):
        y = 62 + i * 62
        s.box(368, y, 254, 50, t, '', 'dark', 19)
        s.line(278, 148, 364, y + 25)
        s.line(624, y + 25, 676, 148, head=False)
    s.line(676, 148, 700, 148)
    s.rect(368, 248, 254, 28, 'none', 8, dash=True)
    s.text(495, 268, 'maybe more, maybe fewer', 17, tone='muted')
    s.text(636, 78, 'Workers', 19, True, 'start', 'teal')
    s.box(704, 102, 110, 92, 'Join', 'one text', 'dark', 20)
    s.line(816, 148, 836, 148)
    s.box(840, 102, 96, 92, 'Answer', '', 'alt', 20)
    legend(s, 4, 270, gate=False)
    return s.out()


@fig('d3a4-evaluator', wide=True)
def evaluator():
    s = Svg(940, 290, 'Evaluator-optimizer: write, check, repair, with a limit')
    s.box(4, 56, 150, 86, 'One sentence', 'from the student', '', 19)
    s.line(156, 99, 200, 99)
    s.box(206, 56, 160, 86, 'Write', 'the optimizer', 'dark', 21)
    s.line(368, 99, 420, 99)
    s.box(426, 56, 160, 86, 'Check', 'the evaluator', 'dark', 21)
    s.line(588, 99, 622, 99, head=False)
    diamond(s, 648, 99, 24)
    s.text(690, 16, 'Did it find something that\nthe student did not say?', 18, True)
    s.line(674, 99, 774, 99, 'teal')
    s.text(722, 90, 'no', 19, True, tone='teal')
    s.box(780, 56, 156, 86, 'Show it', 'to the student', 'alt', 20)
    s.path('M636,113 L636,182 L286,182 L286,146', 'coral')
    s.text(461, 172, 'yes: the letter and the problem go back', 18, True, tone='coral')
    s.path('M660,113 L660,213 L774,213', '', dash=True)
    s.text(712, 234, 'after two\nrepairs', 17, tone='muted')
    s.box(780, 178, 156, 70, 'A person', 'decides', 'amber', 19)
    s.text(4, 246, 'Our test, 5 letters:', 18, True, 'start')
    for i in range(5):
        x = 178 + i * 82
        s.box(x, 222, 74, 34, '2 calls' if not i else '4 calls', '', 'alt' if not i else '', 17)
    s.text(215, 280, 'passed at once', 17, tone='teal')
    s.text(419, 280, 'passed after one repair', 17, tone='muted')
    return s.out()


# ------------------------------------------------ the table with the small pictures

def mini(kind):
    s = Svg(170, 56, f'Small picture of {kind}')
    b = lambda x, y, w=30, h=22, tone='dark': s.rect(x, y, w, h, tone, 4)
    l = lambda *a, **k: s.line(*a, head=False, **k)
    if kind == 'chain':
        for i in range(3):
            b(4 + i * 66, 17)
        for i in range(2):
            l(36 + i * 66, 28, 68 + i * 66, 28)
            diamond(s, 52 + i * 66, 28, 9, '')
    elif kind == 'route':
        b(4, 17)
        for i, tone in enumerate(('', 'dark', '')):
            l(36, 28, 104, 11 + i * 17)
            b(106, 4 + i * 17, 54, 13, tone)
    elif kind == 'parallel':
        b(4, 17, tone='')
        for i in range(3):
            l(36, 28, 62, 10 + i * 18)
            l(102, 10 + i * 18, 128, 28)
            b(62, 3 + i * 18, 40, 14)
        b(130, 17, tone='alt')
    elif kind == 'orchestrator':
        b(4, 17)
        for i in range(3):
            l(36, 28, 62, 10 + i * 18, dash=True)
            l(102, 10 + i * 18, 128, 28, dash=True)
            b(62, 3 + i * 18, 40, 14)
        b(130, 17)
    else:
        b(4, 8)
        l(36, 19, 62, 19)
        b(62, 8)
        l(94, 19, 134, 19)
        diamond(s, 112, 19, 9, '')
        b(134, 8, tone='alt')
        s.path('M112,30 L112,48 L19,48 L19,34', 'coral')
    return s.out()


@fig('d3a4-table', wide=True)
def compared():
    rows = [('chain', 'Prompt chaining', 'the steps are always the same', 'a report: outline, text, translation', 'one for each step that uses a model'),
            ('route', 'Routing', 'the messages are of different kinds', 'the inbox of a bank', '1 + the path'),
            ('parallel', 'Parallelization', 'the parts do not need each other, or you want votes', 'five risks in one contract', 'one for each part or vote'),
            ('orchestrator', 'Orchestrator-workers', 'the parts are different for each task', 'one question to many sources', '1 + the parts + 1'),
            ('evaluator', 'Evaluator-optimizer', 'you can say exactly what is wrong in a text', 'letters that go out with your name', '2, 4 or 6')]
    out = '<tr><th style="width:206px"></th><th>Pattern</th><th>Use it when</th><th>Example</th><th>Model calls</th></tr>'
    for k, name, when, ex, calls in rows:
        out += (f'<tr><td style="padding:3px 10px"><div style="width:184px">{mini(k)}</div></td><td><b>{e(name)}</b></td><td>{e(when)}</td>'
                f'<td>{e(ex)}</td><td>{e(calls)}</td></tr>')
    return f'<table class="fx-table">{out}</table>'


@fig('d3a4-desk', wide=True)
def desk():
    s = Svg(940, 266, 'The petition desk as a workflow and as an agent, with our measurements')
    s.box(4, 2, 932, 44, '"I need COE 292 to stay on my plan. Is there a seat? If it is full, tell me the rule and prepare the petition."', '', '', 17)
    s.text(4, 78, 'Workflow', 21, True, 'start', 'teal')
    xs = [(4, 'Form', 'dark'), (106, 'Seats', ''), (268, 'Rule', ''), (370, 'Draft', ''), (472, 'Text', 'dark')]
    for i, (x, t, tone) in enumerate(xs):
        s.box(x, 90, 78, 48, t, '', tone, 18)
        if i and i != 2:
            s.line(x - 22, 114, x - 3, 114)
    s.line(186, 114, 198, 114, head=False)
    diamond(s, 218, 114, 19, '?', 18)
    s.line(239, 114, 265, 114)
    s.text(218, 158, 'full?', 17, True)
    s.text(4, 200, 'Agent', 21, True, 'start', 'teal')
    s.text(70, 200, 'a run with four calls', 17, anchor='start', tone='muted')
    ys = [('Model', 'dark'), ('Seats', ''), ('Model', 'dark'), ('Rule', ''), ('Model', 'dark'), ('Draft', ''), ('Model', 'dark')]
    for i, (t, tone) in enumerate(ys):
        x = 4 + i * 80
        s.box(x, 212, 64, 48, t, '', tone, 17)
        if i:
            s.line(x - 15, 236, x - 2, 236)
    for x, t in ((636, 'Model\ncalls'), (752, 'Tokens\nin / out'), (882, 'Price of\n1,000 tasks')):
        s.text(x, 67, t, 17, True, tone='muted')
    for y, tone, v in ((122, 'teal', ('2', '209 / 90', '$0.29')), (244, '', ('3 to 4', '3,785 / 151', '$1.51'))):
        for x, t in zip((636, 752, 882), v):
            s.text(x, y, t, 22, True, tone=tone)
    s.line(584, 176, 936, 176, head=False, width=1)
    return s.out()


@fig('d3a4-price')
def price():
    s = Svg(420, 330, 'Price of 1,000 tasks, split into tokens in and tokens out')
    s.text(210, 20, 'Price of 1,000 tasks', 20, True)
    base, k = 262, 132
    for x, a, b, t, n in ((52, 1.1355, .3775, '$1.51', 'Agent'), (248, .0627, .225, '$0.29', 'Workflow')):
        ha, hb = a * k, b * k
        s.fill(x, base - ha, 120, ha, 'teal', 0)
        s.fill(x, base - ha - hb, 120, hb, 'amber', 0)
        s.text(x + 60, base - ha - hb - 8, t, 22, True)
        s.text(x + 60, base + 26, n, 20, True)
    s.line(24, base, 396, base, head=False)
    s.fill(66, 308, 18, 18, 'amber', 3)
    s.text(92, 324, 'tokens out', 20, anchor='start')
    s.fill(236, 308, 18, 18, 'teal', 3)
    s.text(262, 324, 'tokens in', 20, anchor='start')
    return s.out()
