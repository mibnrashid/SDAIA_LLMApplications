"""Day 3, Act 7 (larger systems) and the close.
The framework figure is a real run of labs/saved/agent_traces.json (petition, 4 requests, 4,157 tokens in)."""
from . import fig
from .day3_act5a import GRADES, RUNS
from .kit import Svg, cols, grid, panel, stack


@fig('d3a7-team', wide=True)
def team():
    assert 30 * 500 == 15000 and 3 * 200 == 600
    s = Svg(940, 270, 'A main agent and three helpers, each with its own window')
    s.box(330, 4, 280, 78, 'Main agent', 'reads 3 short answers: 600 tokens', 'dark', 21)
    for i in range(3):
        x = 20 + i * 312
        s.rect(x, 138, 276, 94, 'none', 12, dash=True)
        s.box(x + 12, 150, 116, 70, f'Report {i + 1}', '30 pages', 'warm', 18)
        s.box(x + 140, 150, 124, 70, f'Helper {i + 1}', '15,000 tokens', '', 19)
        s.text(x + 138, 258, 'its own context window', 18, tone='muted')
    for x1, x2, x3, x4 in ((380, 170, 432, 236), (456, 456, 486, 486), (508, 702, 560, 768)):
        s.line(x1, 86, x2, 134)
        s.line(x4, 134, x3, 86, 'teal', width=3)
    s.text(180, 100, 'one question', 18, True)
    s.text(776, 100, 'an answer of 200 tokens', 18, True, tone='teal')
    return s.out()


@fig('d3a7-handoff', wide=True)
def handoff():
    s = Svg(940, 300, 'Supervisor: the user speaks with one agent. Handoff: the user is passed to another agent')

    def both(x1, y1, x2, y2, tone='', off=7):
        dx, dy = (0, off) if y1 == y2 else (off, 0)
        s.line(x1 - dx, y1 - dy, x2 - dx, y2 - dy, tone)
        s.line(x2 + dx, y2 + dy, x1 + dx, y1 + dy, tone)
    s.text(226, 22, 'Supervisor', 22, True, tone='teal')
    s.box(4, 60, 104, 66, 'User', '', '', 20)
    both(114, 93, 160, 93)
    s.box(166, 50, 280, 86, 'Supervisor', 'compare three suppliers', 'dark', 20)
    for i, t in enumerate(('Supplier A', 'Supplier B', 'Supplier C')):
        x = 166 + i * 96
        s.box(x, 196, 88, 58, t.replace(' ', '\n'), '', 'alt', 17)
        both(x + 44, 142, x + 44, 190)
    s.text(306, 284, 'each helper sees only its question', 18, tone='muted')
    s.line(468, 6, 468, 292, head=False, dash=True, width=1)
    s.text(706, 22, 'Handoff', 22, True, tone='teal')
    s.box(490, 128, 104, 66, 'User', '', '', 20)
    s.box(706, 50, 230, 74, 'Account agent', '"I will connect you"', 'grey', 20)
    s.box(706, 190, 230, 74, 'Card agent', 'talks to the user now', 'dark', 20)
    s.line(598, 146, 700, 92, dash=True)
    s.text(626, 100, 'before', 18, tone='muted')
    s.line(820, 128, 820, 184, 'coral', width=3)
    s.text(834, 162, 'handoff', 18, True, 'start', 'coral')
    s.line(598, 172, 700, 218, 'teal', width=3)
    s.line(700, 236, 598, 190, 'teal', width=3)
    s.text(612, 232, 'from now on', 18, True, tone='teal')
    s.text(800, 290, 'it usually reads the whole conversation', 18, tone='muted')
    return s.out()


@fig('d3a7-factor')
def factor():
    s = Svg(520, 400, 'Tokens compared with a chat: 1, 4 and 15 times')
    s.text(4, 24, 'Tokens, compared with a chat', 21, True, 'start')
    for i, (t, n, d) in enumerate((('Chat', 1, 0.0012), ('One agent', 4, 0.0048), ('Several agents', 15, 0.018))):
        assert abs(n * .0012 - d) < 1e-9
        y = 56 + i * 116
        s.text(4, y + 18, t, 20, True, 'start')
        for k in range(n):
            s.fill(4 + k * 29, y + 32, 25, 40, 'ink', 4)
        s.text(14 + n * 29, y + 60, f'{n}×', 24, True, 'start')
    return s.out()


@fig('d3a7-skill', wide=True)
def skill():
    return cols(stack(panel('Level 1, always in the window', '**name:** write-petition\n**description:** Writes a petition to the registrar. {{Use when a student asks for a petition.}}', 'good'),
                      panel('19 more skills, one entry each', '**name:** read-transcript\n**description:** ...', '')),
                panel('Level 2, opened when the task fits: SKILL.md', 'Use only what the student said.\nAt most three sentences.\nName the course and the rule.\nNever promise anything.\n\nFor an overload, read overload.md.', 'warn'),
                panel('Level 3, opened when the text points to it', '**overload.md**\nthe form for more than the normal load\n\n**examples.md**\nthree good petitions', 'warn'), widths='1.25fr 1.15fr 1fr')


@fig('d3a7-skilltokens')
def skill_tokens():
    s = Svg(520, 400, '30,000 tokens against 5,500')
    k = 500 / 30000
    s.text(4, 24, 'All 20 skills in the system message', 20, True, 'start')
    for i in range(20):
        s.fill(4 + i * 25, 38, 22, 62, 'coral', 3)
    s.text(4, 130, '30,000 tokens', 22, True, 'start', 'coral')
    s.text(4, 196, 'Names first, then one skill', 20, True, 'start')
    s.fill(4, 210, 2000 * k, 54, 'ink', 3)
    s.text(16 + 2000 * k, 244, 'request 1: 2,000', 20, anchor='start')
    s.fill(4, 276, 2000 * k, 54, 'ink', 3)
    s.fill(6 + 2000 * k, 276, 1500 * k, 54, 'teal', 3)
    s.text(18 + 3500 * k, 310, 'request 2: 3,500', 20, anchor='start')
    s.text(4, 364, '5,500 tokens', 22, True, 'start', 'teal')
    return s.out()


@fig('d3a7-framework', wide=True)
def framework():
    run = next(r for r in RUNS if r['name'] == 'petition' and r['tokens_in'] == 4157)
    a, b, c, d = run['tokens_in_each_step']
    assert a + b + c + d == 4157 and len(run['steps']) == 3
    return cols(stack(panel('What you write', 'run_agent(llm, question, tools)', '', mono=True),
                      panel('What you see', '"All sections of COE 292 are currently full. ... I have prepared a draft petition for you to review and send."', '')),
                panel('What really happens, a real run', f'request 1    {a:,} tokens   the question, 4 tools\nrequest 2    {b:,} tokens   + the seats\nrequest 3  {c:,} tokens   + three rules\nrequest 4  {d:,} tokens   + the draft\n\n**4 requests, 4,157 tokens in, 3 tools ran**', 'warn', mono=True), widths='1fr 1.45fr')


@fig('d3a7-tomorrow', wide=True)
def tomorrow():
    kind = ['missing' if '**A+**' not in r['answer'] else 'notes' if len(r['answer']) > 700 else 'clean' for r in GRADES]
    assert (kind.count('clean'), kind.count('notes'), kind.count('missing')) == (2, 2, 4)
    show = dict(clean=('good', 'ok'), notes=('messy', 'half'), missing=('incomplete', 'bad'))
    order = sorted(kind, key=['clean', 'notes', 'missing'].index)
    return cols(stack(panel('Today: eight tries of one question', '2 good, 2 with working notes, 4 incomplete', ''), grid([show[k] for k in order], 4)),
                stack(panel('Tonight: one line changed, one try', 'It is good. And the other seven?', ''), grid([('good', 'ok')] + [('?', 'off')] * 7, 4)))
