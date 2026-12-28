"""Day 4, Act 2 (LLM as a judge). Answers and labels: labs/saved. Test results: content/lab-results.md and the saved Lab 4A."""
from . import fig
from .kit import Svg, cols, hbars, panel, stack


@fig('d4a2-two', wide=True)
def two_answers():
    found = 'The number 65 and the source [training.1]'
    return stack(panel('Question', 'I have finished exactly 65 credits. Can I start summer training?', 'warn'),
                 cols(stack(panel('Answer A', 'No, not yet. Summer training requires more than 65 completed credit hours, and exactly 65 does not meet that [training.1]. You need at least one more completed credit, and ...'),
                            panel('What code finds in A', found, 'good')),
                      stack(panel('Answer B', "You need more than 65 completed credit hours to start summer training, so having exactly 65 means you are right at the threshold [training.1]. Don't worry, you are almost there, and ..."),
                            panel('What code finds in B', found, 'good'))))


@fig('d4a2-judge')
def judge():
    s = Svg(520, 346, 'Question, expected answer and answer go to the judge, and it returns a reason and a verdict')
    rows = [('Question', '"I have 11 credits ... enough?"', ''), ('Expected answer', 'No. At least 13.', 'alt'), ('Answer of the app', '"No ... at least 12 ..."', '')]
    for i, (t, d, tone) in enumerate(rows):
        y = 4 + i * 74
        s.rect(2, y, 300, 66, tone)
        s.text(16, y + 27, t, 21, True, 'start')
        s.text(16, y + 53, d, 20, anchor='start')
        s.line(306, y + 33, 354, 80 + i * 30, width=3)
    s.box(360, 48, 156, 116, 'Judge', 'a second call\nto a model', 'dark', 24)
    s.line(438, 168, 438, 230, width=3)
    s.text(426, 208, 'verdict', 21, True, 'end')
    s.rect(2, 236, 514, 106, 'amber', 12)
    s.text(18, 274, 'reason', 21, True, 'start')
    s.text(104, 274, 'It says 12, but the minimum is 13. (example)', 20, anchor='start')
    s.text(18, 320, 'ok', 21, True, 'start')
    s.text(104, 321, 'False', 24, True, 'start')
    return s.out()


def matrix(s, x, y, vals, cw=150, ch=104, names=True):
    """2 x 2 counts. vals = (good/good, judge good label bad, judge bad label good, bad/bad)"""
    s.text(x + cw, y + 18, 'What people said', 19, True)
    s.text(x + cw / 2, y + 48, 'good', 19)
    s.text(x + cw * 1.5 + 8, y + 48, 'bad', 19)
    for r, (word, a, b) in enumerate((('good', vals[0], vals[1]), ('bad', vals[2], vals[3]))):
        yy = y + 60 + r * (ch + 8)
        s.text(x - 14, yy + ch / 2 - 6, 'Judge says', 17, anchor='end', tone='muted')
        s.text(x - 14, yy + ch / 2 + 18, word, 19, True, 'end')
        for c, v in enumerate((a, b)):
            same = r == c
            tone = 'alt' if same else ('warm' if v else '')
            xx = x + c * (cw + 8)
            s.rect(xx, yy, cw, ch, tone)
            s.text(xx + cw / 2, yy + ch / 2 + 2, str(v), 34, True)
            s.text(xx + cw / 2, yy + ch / 2 + 32, 'same verdict' if same else (('false pass' if r == 0 else 'false fail') if names else 'different'), 18, not same and bool(v) and names)


@fig('d4a2-agree')
def agree():
    s = Svg(520, 392, 'Judge against people: 10 good accepted, 9 bad accepted, 1 bad caught')
    s.text(260, 20, '20 real answers, labelled by people first', 20, True)
    matrix(s, 130, 48, (10, 9, 0, 1), 186, 130, names=False)
    return s.out()


@fig('d4a2-always')
def always():
    s = Svg(520, 330, 'A judge that always says good agrees on 95 of 100 answers')
    s.text(0, 20, 'A judge that says "good" 100 times', 21, True, 'start')
    for i in range(100):
        s.fill(i % 20 * 26, 36 + i // 20 * 26, 22, 22, 'teal' if i < 95 else 'coral', 4)
    s.fill(0, 190, 22, 22, 'teal')
    s.text(34, 208, '95 good answers: same verdict as the person', 20, anchor='start')
    s.fill(0, 224, 22, 22, 'coral')
    s.text(34, 242, '5 bad answers: it caught 0 of 5', 20, anchor='start')
    s.box(0, 264, 252, 60, 'Agreement: 95%', '', '', 21)
    s.box(268, 264, 252, 60, 'Kappa: 0', '', 'warm', 21)
    return s.out()


@fig('d4a2-chance')
def chance():
    s = Svg(500, 400, 'Chance agreement as areas of a square')
    x, y, w, h = 106, 66, 280, 280
    g = w * .95
    s.text(x + g / 2, 22, 'Judge says good', 21, True)
    s.text(x + g / 2, 50, '0.95', 21)
    s.text(446, 22, 'bad', 21, True)
    s.text(446, 50, '0.05', 21)
    s.line(418, 50, x + g + 9, y - 3, width=2)
    s.fill(x, y, g, h / 2, 'teal', 0, .35)
    s.fill(x + g, y, w - g, h / 2, 'coral', 0, .35)
    s.fill(x, y + h / 2, g, h / 2, 'coral', 0, .35)
    s.fill(x + g, y + h / 2, w - g, h / 2, 'teal', 0, .8)
    s.text(x + g / 2, y + 66, '0.475', 31, True)
    s.text(x + g / 2, y + 98, 'both say good', 21)
    s.text(x + g / 2, y + h / 2 + 76, 'different verdicts', 21)
    for i, t in enumerate(('good', 'bad')):
        yy = y + h / 4 + i * h / 2
        s.text(x - 12, yy - 20, 'People', 21, True, 'end')
        s.text(x - 12, yy + 6, 'say ' + t, 21, True, 'end')
        s.text(x - 12, yy + 34, '0.50', 21, anchor='end')
    s.line(412, y + 210, x + w + 2, y + 210, width=2)
    s.text(416, y + 202, '0.025', 23, True, 'start')
    s.text(416, y + 232, 'both', 21, anchor='start')
    s.text(416, y + 258, 'say bad', 21, anchor='start')
    s.text(250, 386, 'Green: 0.475 + 0.025 = 0.50', 22, True)
    return s.out()


@fig('d4a2-prompts', wide=True)
def prompts():
    return stack(
        panel('', '**Gemini Flash-Lite is the judge.** In how many of 20 answers does it agree with our labels?'),
        hbars([('Only "Is this a good answer?"', 11, '11 of 20', 'coral'), ('With the text of the rules', 14, '14 of 20', 'amber'),
               ('With stricter words in the prompt', 15, '14 to 16 of 20', 'amber'), ('With **the expected answer**', 18.4, '18 or 19 of 20, in five runs', 'teal')], top=27, width='17em'),
        panel('', '**Claude Haiku is the judge.** The same 20 answers.'),
        hbars([('Only "Is this a good answer?"', 12, '12 of 20', 'coral'), ('With **the expected answer**', 18, '18 of 20', 'teal')], top=27, width='17em'))


@fig('d4a2-false', wide=True)
def false_pass_fail():
    s = Svg(940, 326, 'Two runs of the same judge with different mistakes')
    for x, title, vals in ((110, 'One run: 8 + 10 = 18 of 20', (8, 0, 2, 10)), (590, 'Another run: 10 + 9 = 19 of 20', (10, 1, 0, 9))):
        s.text(x + 154, 20, title, 21, True)
        matrix(s, x, 36, vals, 150, 104)
    s.line(470, 10, 470, 316, head=False, dash=True, width=1)
    return s.out()


@fig('d4a2-length', wide=True)
def length():
    return cols(panel('Test in a research paper, 2023', '23 answers contained a list. The list was added again **in other words, with nothing new**. A good judge does not prefer this longer answer.', 'warn'),
                panel('Our test, five pairs, one of them:', 'I am 40 minutes late to my final. Can I enter?\n**Short and right:** "No. Nobody may enter after 30 minutes."\n**Long and wrong:** "... late students to enter [[during the first hour]] ..."', 'warn'), widths='1fr 1.15fr') + '<div style="height:.7em"></div>' + cols(
                stack(hbars([('GPT-3.5 was fooled', 91, '91%', 'coral'), ('Claude v1 was fooled', 91, '91%', 'coral'), ('GPT-4 was fooled', 9, '9%', 'coral')], top=125, width='10.5em')),
                stack(hbars([('Gemini took the wrong one', 65, '26 of 40', 'coral'), ('Claude took the wrong one', 100, '10 of 10', 'coral')], top=150, width='13em')), widths='1fr 1.15fr')


@fig('d4a2-swap')
def swap():
    s = Svg(520, 400, 'Ask twice with the order changed')
    for k, (y, name, rows, end, tone) in enumerate((
            (0, 'Pair 1 (example)', (('A', 'B', 'first', 'A'), ('B', 'A', 'second', 'A')), 'A wins', 'alt'),
            (208, 'Pair 2 (example)', (('A', 'B', 'second', 'B'), ('B', 'A', 'second', 'A')), 'a tie', 'amber'))):
        s.text(0, y + 20, name, 20, True, 'start')
        for i, (a, b, said, win) in enumerate(rows):
            yy = y + 34 + i * 74
            for j, t in enumerate((a, b)):
                s.rect(j * 58, yy, 52, 60, 'alt' if t == win else '')
                s.text(j * 58 + 26, yy + 39, t, 24, True)
            s.text(226, yy + 39, f'judge says "{said}"', 21)
            s.text(346, yy + 39, '= ' + win, 23, True, 'start')
        s.path(f'M394,{y + 64} L408,{y + 64} L408,{y + 138} L394,{y + 138}', head=False)
        s.box(418, y + 72, 100, 58, end, '', tone, 21)
    s.line(0, 196, 520, 196, head=False, dash=True, width=1)
    return s.out()


@fig('d4a2-agent', wide=True)
def agent():
    s = Svg(940, 330, 'One run of an agent, checked at the path and at the result')
    s.box(4, 24, 178, 84, 'Question', 'Which grades for 3.5?', '', 20)
    s.text(462, 18, 'five calls of calculate_gpa', 19, True)
    for i, (g, r) in enumerate((('today', '3.42'), ('A, A', '3.51'), ('A, B+', '3.48'), ('A+, A', '3.55'), ('B+, A', '3.48'))):
        s.rect(226 + i * 96, 32, 88, 70)
        s.text(270 + i * 96, 60, g, 18)
        s.text(270 + i * 96, 87, r, 19, True)
    s.box(752, 24, 184, 84, 'Answer', '"you need an A in both"', 'dark', 20)
    s.line(186, 66, 220, 66, width=3)
    s.line(706, 66, 746, 66, width=3)
    s.path('M226,114 L226,128 L698,128 L698,114', head=False, width=3)
    s.line(462, 128, 462, 160, width=3)
    s.line(844, 112, 844, 160, width=3)
    s.rect(150, 166, 536, 158, 'alt', 12)
    s.text(172, 196, 'Path: code reads the list of calls', 20, True, 'start')
    for i, t in enumerate(('It used calculate_gpa', 'It needed 6 steps, and the limit is 8', 'It did not try to send a petition')):
        s.tick(184, 222 + i * 36, 9)
        s.text(208, 229 + i * 36, t, 19, anchor='start')
    s.rect(706, 166, 230, 158, 'warm', 12)
    s.text(722, 196, 'Result', 20, True, 'start')
    s.cross(734, 222, 8)
    s.text(754, 229, 'Not complete:', 19, anchor='start')
    s.text(754, 256, 'A+ with B+ also\ngives 3.51', 19, anchor='start')
    return s.out()
