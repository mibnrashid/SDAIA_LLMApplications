"""Day 3, Act 5, part A: the agent loop, limits, traces.
The runs are real: labs/saved/agent_traces.json, gemini-3.5-flash-lite, 27 December 2026."""
import json
import os

from . import fig
from .kit import Svg, chat, cols, panel, stack, table

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RUNS = json.load(open(os.path.join(ROOT, 'labs', 'saved', 'agent_traces.json'), encoding='utf-8'))['runs']
GRADES = [r for r in RUNS if r['name'] == 'grades']
WRONG = GRADES[1]                                   # the run on the token slide and on the trace slide
POINTS = {'A+': 4.0, 'A': 3.75, 'B+': 3.5, 'B': 3.0, 'C+': 2.5, 'C': 2.0, 'D+': 1.5, 'D': 1.0, 'F': 0.0}


def pair(step):
    p = {x['course']: x['grade'] for x in step['arguments']['planned']}
    return (p['SWE 363'], p['STAT 319']) if p else None


@fig('d3a5a-parcel', wide=True)
def parcel():
    s = Svg(940, 236, 'The result of each tool decides the next step of the agent')
    s.text(118, 24, 'the customer writes', 18, tone='muted')
    s.box(6, 36, 224, 66, '"My parcel did\nnot arrive."', '', 'warm', 19)
    s.text(367, 24, 'first tool call', 18, tone='muted')
    s.box(276, 36, 182, 66, 'check_order', '', '', 20)
    s.text(613, 24, 'second tool call', 18, tone='muted')
    s.box(522, 36, 182, 66, 'track_parcel', '', '', 20)
    s.text(848, 24, 'last step', 18, tone='muted')
    s.box(764, 36, 170, 66, 'Ask for the\nright address', '', 'alt', 19)
    s.line(234, 69, 270, 69, 'teal', width=3)
    s.line(462, 69, 516, 69, 'teal', width=3)
    s.line(708, 69, 758, 69, 'teal', width=3)
    for x, good, other, last in ((367, '"sent on Monday"', '"not paid yet"', 'Send the\npayment link'), (613, '"address not found"', '"arrives today"', 'Tell the\ncustomer')):
        s.text(x, 128, good, 19, True, tone='teal')
        s.text(x - 14, 168, other, 18, anchor='end' if x > 400 else 'end', tone='muted')
        s.line(x, 138, x, 174, dash=True)
        s.rect(x - 91, 180, 182, 54, 'none', 10, dash=True)
        s.text(x, 202, last, 18)
    return s.out()


@fig('d3a5a-react', wide=True)
def react():
    s = Svg(330, 208, 'Reason, act, observe, and again')
    s.box(85, 4, 160, 54, 'Reason', '', 'dark', 21)
    s.box(196, 124, 130, 54, 'Act', '', '', 21)
    s.box(4, 124, 130, 54, 'Observe', '', '', 21)
    s.path('M249,36 C290,48 296,80 282,118', width=3)
    s.line(192, 151, 140, 151, width=3)
    s.path('M50,120 C36,80 44,48 80,36', width=3)
    s.text(165, 86, 'until there is\nno tool call', 18, tone='muted')
    s.text(261, 200, 'your code', 18, tone='muted')
    s.text(69, 200, 'tool result', 18, tone='muted')
    rows = table([['Step', 'Act (tool call)', 'Observe (tool result)'],
                  ['1', 'check_seats("ICS 381")', '[[There is no course ICS 381.]] We have: ...'],
                  ['2', 'check_seats("COE 292")', 'section 01: 0 left, section 02: 0 left'],
                  ['3', 'no tool call', 'answer: both sections are full']])
    return cols(s.out(), stack('<b>The student: "Any seats in Intro to AI?"</b>', rows), widths='1fr 2.3fr', gap='1.2em')


@fig('d3a5a-tokens')
def tokens():
    tok = WRONG['tokens_in_each_step']
    assert sum(tok) == 7792
    s = Svg(520, 400, 'Tokens in each of the six requests')
    s.fill(60, 8, 22, 22, 'amber', 4)
    s.text(92, 26, 'sent again', 20, True, 'start')
    s.fill(250, 8, 22, 22, 'teal', 4)
    s.text(282, 26, 'new in this step', 20, True, 'start')
    base, k = 350, .145
    s.line(20, base, 510, base, head=False)
    for i, t in enumerate(tok):
        x, old = 26 + i * 82, tok[i - 1] if i else 0
        s.fill(x, base - t * k, 66, (t - old) * k, 'teal', 3)
        if old:
            s.fill(x, base - old * k + 2, 66, old * k - 2, 'amber', 3)
        s.text(x + 33, base - t * k - 9, f'{t:,}', 19, True)
        s.text(x + 33, base + 26, i + 1, 19)
    s.text(265, 398, 'request to the model', 19, tone='muted')
    return s.out()


@fig('d3a5a-stops', wide=True)
def stops():
    return table([['Rule', 'Test in the code', 'What the user hears', 'In our agent.py'],
                  ['**1 Finished**', 'the reply has no tool call', 'the answer', '{{yes}}'],
                  ['**2 Step limit**', '`for step in range(max_steps)`', '"I could not finish this."', '{{yes}}'],
                  ['**3 Token or money limit**', 'add up the tokens after each request', '"This question is too big for me."', '[[no]]'],
                  ['**4 Repeated tool call**', 'same tool with the same arguments', '"I am going in circles, so I stopped."', '{{yes}}']])


@fig('d3a5a-repeat', wide=True)
def repeat():
    return cols(chat([('user', 'Is there a seat in SWE 363? I really need it.'), ('model', 'check_seats("SWE 363")'), ('tool', '{"status": "loading"}'),
                      ('model', '[[check_seats("SWE 363")]]'), ('app', '"I am going in circles, so I stopped."')]),
                panel('the check, before the tool runs',
                      'f = call.function\nsame = (f.name, f.arguments)\n{{if same in seen:}}\n    return "I am going in circles,"\n           " so I stopped."\nseen.add(same)\nresult = use_tool(*same)', '', True), widths='1fr 1.12fr')


@fig('d3a5a-decay')
def decay():
    s = Svg(520, 400, 'Chance that the whole run is right, for 1 to 10 steps')
    X, Y = lambda n: 62 + n * 34, lambda p: 340 - p * 290
    s.text(8, 22, 'chance that the whole run is right', 19, True, 'start')
    s.line(62, 340, 418, 340, head=False), s.line(62, 340, 62, 42, head=False)
    for p in (0, .5, 1):
        s.text(54, Y(p) + 6, f'{p:.0%}', 18, anchor='end')
        if p:
            s.line(62, Y(p), 402, Y(p), head=False, dash=True, width=1)
    for q, c in ((.99, 'teal-bright'), (.95, 'amber'), (.90, 'coral')):
        pts = [(X(n), Y(q ** n)) for n in range(11)]
        s.add('<path d="M' + ' L'.join(f'{x:.0f},{y:.1f}' for x, y in pts) + f'" fill="none" stroke="var(--{c})" stroke-width="5" stroke-linecap="round"/>')
        s.dot(*pts[-1], 8, c.split('-')[0])
        s.text(418, pts[-1][1] - 4, f'{q ** 10:.2f}', 21, True, 'start')
        s.text(418, pts[-1][1] + 18, f'at {q:.0%}', 18, anchor='start', tone='muted')
    s.dot(X(5), Y(.95 ** 5), 7, 'amber')
    s.text(X(5), Y(.95 ** 5) + 32, f'{.95 ** 5:.2f}', 20, True)
    for n in (0, 5, 10):
        s.text(X(n), 366, n, 19)
    s.text(232, 394, 'number of steps', 19, tone='muted')
    return s.out()


@fig('d3a5a-fewer')
def fewer():
    s = Svg(520, 400, 'Three ways to change ten steps and the chance of a right run')
    rows = [('10 steps', 10, 0, .95, 'coral'), ('6 steps: code does 4', 6, 4, .95, 'teal'), ('5 steps: one better tool', 5, 5, .95, 'teal'), ('10 steps, each right 99%', 10, 0, .99, 'teal')]
    for i, (lab, n, gone, p, tone) in enumerate(rows):
        y = 8 + i * 98
        s.text(6, y + 20, lab, 20, True, 'start')
        for k in range(10):
            if k < gone:
                s.add(f'<rect x="{6 + k * 39}" y="{y + 34}" width="32" height="34" rx="5" fill="none" stroke="#b8c3d0" stroke-width="2" stroke-dasharray="5 4"/>')
            else:
                s.fill(6 + k * 39, y + 34, 32, 34, 'ink', 5)
        s.text(410, y + 62, f'{p ** n:.2f}', 30, True, 'start', tone)
    return s.out()


@fig('d3a5a-trace', wide=True)
def trace():
    rows = [['Step', 'SWE 363, STAT 319', 'The tool said', 'Tokens in']]
    marks = {}
    for i, (st, t) in enumerate(zip(WRONG['steps'], WRONG['tokens_in_each_step']), 1):
        p, g = pair(st), st['result']['gpa']
        rows.append([str(i), f'{p[0]} and {p[1]}' if p else 'no grades: the GPA today', f'**{g}**', f'{t:,}'])
        if g >= 3.5:
            marks[(i, 2)] = 'good'
    rows.append(['6', 'no tool call: the answer', '', f"{WRONG['tokens_in_each_step'][5]:,}"])
    assert 'you need an **A** in both SWE 363 and STAT 319' in WRONG['answer']
    return stack(chat([('user', WRONG['question'])]),
                 cols(table(rows, marks=marks),
                      panel('the answer to the student', 'To reach a GPA of 3.5, you [[need]] an A in both SWE 363 and STAT 319. With an A in both courses, your cumulative GPA will be 3.51. If you get an A in one and a B+ in the other, your GPA will be 3.48.', 'bad'), widths='1.35fr 1fr'))


@fig('d3a5a-pairs')
def pairs():
    tried = {pair(st) for st in WRONG['steps'] if pair(st)}
    ok = {(a, b) for a in POINTS for b in POINTS if round((51.25 + 3 * POINTS[a] + 3 * POINTS[b]) / 21, 2) >= 3.5}
    assert len(tried) == 4 and len(ok) == 6 and len(tried & ok) == 2
    s = Svg(540, 440, 'All 81 pairs of grades')
    s.text(310, 20, 'grade in STAT 319', 19, True)
    s.text(4, 236, 'grade in\nSWE 363', 19, True, 'start')
    for r, a in enumerate(POINTS):
        s.text(112, 78 + r * 42, a, 19, True)
        s.text(156 + r * 43, 46, a, 19, True)
        for c, b in enumerate(POINTS):
            x, y = 137 + c * 43, 54 + r * 42
            if (a, b) in ok:
                s.fill(x, y, 38, 36, 'teal', 5)
            else:
                s.add(f'<rect x="{x}" y="{y}" width="38" height="36" rx="5" fill="#eef2f6"/>')
            if (a, b) in tried:
                s.add(f'<rect x="{x - 1}" y="{y - 1}" width="40" height="38" rx="7" fill="none" stroke="var(--amber)" stroke-width="6"/>')
    return s.out()


@fig('d3a5a-eight', wide=True)
def eight():
    s = Svg(940, 296, 'Requests, tokens and the answer of eight runs')
    s.text(48, 20, 'requests', 18, True, 'start'), s.text(236, 20, 'tokens in', 18, True, 'start'), s.text(572, 20, 'the answer names', 18, True, 'start')
    count = dict(clean=0, notes=0, missing=0)
    for i, r in enumerate(sorted(GRADES, key=lambda r: r['tokens_in'])):
        y, a = 26 + i * 33.5, r['answer']
        kind = 'missing' if '**A+**' not in a else 'notes' if len(a) > 700 else 'clean'
        count[kind] += 1
        s.text(12, y + 23, i + 1, 18, tone='muted')
        for k in range(r['calls']):
            s.fill(48 + k * 27, y + 4, 22, 24, 'ink', 4)
        s.fill(236, y + 4, r['tokens_in'] * .027, 24, 'ink', 4)
        s.text(246 + r['tokens_in'] * .027, y + 23, f"{r['tokens_in']:,}", 18, True, 'start')
        if kind == 'missing':
            s.cross(584, y + 16, 7)
        else:
            s.tick(584, y + 16, 8)
        say = dict(clean='both cheapest ways', notes='both, with working notes', missing='only A with A')[kind]
        s.text(606, y + 23, say, 19, True, 'start', dict(clean='teal', notes='amber', missing='coral')[kind])
    assert count == dict(clean=2, notes=2, missing=4), count
    return s.out()
