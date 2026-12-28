"""Day 4, opening and Act 1 (evaluation). The answers are real: labs/saved/test_runs.json, 27 December 2026."""
import math

from . import fig
from .kit import Svg, cols, grid, hbars, panel, stack, table


@fig('d4a1-eval')
def evaluation():
    s = Svg(520, 400, 'The same cases go to two versions, the same checks give two scores')
    s.box(110, 6, 300, 70, 'The same questions', 'our test cases', 'alt', 21)
    for x, name, sub, score in [(20, 'Version A', 'before the change', '160 of 168'), (280, 'Version B', 'after the change', '164 of 168')]:
        c = x + 110
        s.line(260 + (c - 260) * .5, 80, c, 114, width=3)
        s.box(x, 118, 220, 76, name, sub, 'dark', 21)
        s.line(c, 198, c, 230, width=3)
        s.line(c, 298, c, 330, width=3)
        s.box(x + 20, 334, 180, 58, score, '', 'amber', 21)
    s.box(20, 234, 480, 62, 'The same checks for every answer', '', 'alt', 21)
    return s.out()


@fig('d4a1-case', wide=True)
def test_case():
    return cols(stack(panel('Question', 'My cumulative GPA is 2.7. Can I take 20 credits?', 'warn'),
                      panel('Expected answer, for people', 'No. At most 19. More than 19 needs a GPA of at least 3.00.', 'good')),
                table([['Must be true', 'What the program looks for'],
                       ['It says no', '{{no}} or {{not}} or {{cannot}} or {{can\'t}}'],
                       ['It knows the limit', '{{19}} or {{3.0}} or {{3.00}}'],
                       ['It names the source', '{{load-bulletin.6}} or {{overload-registrar.2}}'],
                       ['It looked it up', 'the tool {{search_rules}} was used']]), widths='1fr 1.45fr')


@fig('d4a1-easy', wide=True)
def easy():
    return cols(stack(panel('First test set, 31 cases', 'What is the minimum number of credits I must register?\nHow many points is a B+ worth?', 'warn'),
                      grid([('', 'ok')] * 31, 11), panel('', '**31 of 31 passed.** A worse version would pass too.', 'bad')),
                stack(panel('With 25 harder cases, 56 in all', 'I have finished **exactly 65** credits. Can I start training?\nCan I take my final a week early **because I travel**?', 'warn'),
                      grid([('', 'ok')] * 51 + [('', 'bad')] * 5, 14), panel('', '**51, 56 and 53 of 56** in three runs. Now versions can differ.', 'good')))


@fig('d4a1-testerr', wide=True)
def test_errors():
    return stack(cols(panel('A bad answer passed', 'لا، لا يمكنك الانسحاب من مادة واحدة في الأسبوع الخامس', 'bad', rtl=True),
                      panel('A bad answer passed', '"The monthly student allowance for KFUPM students is typically [[990 SAR]] ... [none]."', 'bad'),
                      panel('A right limit, and it failed', '"With a 2.7 GPA, your maximum regular course load is {{19 credit hours}} [load-bulletin.6]."', 'good')),
                 cols(panel('The check looked for', 'the grade W'), panel('The check looked for', 'the sign [none]'), panel('The check looked for', 'no, not, cannot or can\'t')),
                 cols(panel('What went wrong', 'It looked for the letter anywhere, and found the w in [drop-[[w]]ithdraw.2], the name of the rule.', 'warn'),
                      panel('What went wrong', 'The sign is there, and so is an amount that stands in none of our rules.', 'warn'),
                      panel('What went wrong', 'The fact is right, but none of these words is in the answer.', 'warn')))


def wilson(k, n, z=1.96):
    p = k / n
    c = (p + z * z / 2 / n) / (1 + z * z / n)
    h = z * math.sqrt(p * (1 - p) / n + z * z / 4 / n / n) / (1 + z * z / n)
    return c - h, c + h


@fig('d4a1-range', wide=True)
def sample_range():
    s = Svg(940, 300, 'The range around a score of 95 percent for 20, 56, 200 and 500 cases')
    x = lambda p: 250 + (p - .7) / .3 * 560
    for p in (.7, .8, .9, 1):
        s.line(x(p), 22, x(p), 262, head=False, dash=True, width=1)
        s.text(x(p), 288, f'{p:.0%}', 18, tone='muted')
    for i, (k, n) in enumerate([(19, 20), (53, 56), (190, 200), (475, 500)]):
        a, b = wilson(k, n)
        y = 48 + i * 58
        s.text(20, y + 6, f'{k} of {n}', 20, True, anchor='start')
        s.fill(x(a), y - 13, x(b) - x(a), 26, 'amber', 8, .75)
        s.dot(x(k / n), y, 9, 'teal')
        s.text(822, y + 6, f'{a:.0%} to {b:.0%}', 19, True, anchor='start')
    return s.out()


@fig('d4a1-versions', wide=True)
def versions():
    return stack(cols(panel('First version: the prompt', 'You are the friendly adviser of KFUPM students. Use the tools. Write the id of each rule you used in square brackets. If the rules do not answer the question, say so and write [none] ...', 'warn'),
                      panel('Clear version: the prompt', '... {{Rules come from search_rules, seats from check_seats, every GPA number from calculate_gpa.}} Never answer these from memory. ... {{You cannot register anybody and you cannot send a petition.}} ... {{If a tool reports a problem, tell the student what it is}} ...', 'good'), widths='1fr 1.5fr'),
                 cols(panel('The search returns', '1 rule for each question', 'warn'), panel('The search returns', '3 rules for each question', 'good'), widths='1fr 1.5fr'),
                 cols(panel('Score', '160 of 168', ''), panel('Score', '164 of 168', ''), widths='1fr 1.5fr'))


@fig('d4a1-errors', wide=True)
def errors():
    good = lambda x: panel('', f'**{x}**', 'good')
    return stack(cols(panel('1 · The test is wrong', '"The monthly student allowance ... is typically [[990 SAR]] ... [none]."', 'warn'),
                      panel('2 · The data is hard to read', 'In Arabic: no, you cannot withdraw from one course in [[week 5]].', 'warn'),
                      panel('3 · The app is wrong', '"... repeating courses is part of your academic plan [[without tuition charges]]."', 'warn')),
                 cols(panel('Cause', 'The check looked only for [none], so an amount without any rule passed.'),
                      panel('Cause', 'The rule says "in the four weeks after the drop period". The model has to count.'),
                      panel('Cause', 'No rule says this. In other words it came in 6 of 9 answers.')),
                 cols(good('Repair the check'), good('Repair the text that the model reads'), good('Repair the prompt, the search or the tool')))


@fig('d4a1-week5', wide=True)
def week5():
    s = Svg(940, 96, 'Weeks 1 and 2 are the drop period, weeks 3 to 6 are for withdrawing')
    s.text(8, 56, 'Week', 19, True, anchor='start')
    for w in range(1, 9):
        x = 80 + (w - 1) * 106
        s.rect(x, 24, 98, 50, 'amber' if w < 3 else ('alt' if w < 7 else ''), 8)
        s.text(x + 49, 57, str(w), 22, w == 5)
    s.text(184, 16, 'drop period', 17, tone='muted')
    s.text(502, 16, 'the four weeks after it: one course, with the grade W', 17, tone='muted')
    return s.out() + cols(
        stack(panel('What the search returned', 'In the four weeks after the drop period, a student may withdraw from a course with the grade W.', 'warn'),
              hbars([('English', 9, '9 of 10', 'teal'), ('Arabic', 4, '4 of 10', 'coral')], top=13, width='4.5em')),
        stack(panel('What it returns now', 'In weeks {{3 to 6}} of a regular semester, a student may withdraw from one course with the grade W.', 'good'),
              hbars([('English', 10, '10 of 10', 'teal'), ('Arabic', 10, '10 of 10', 'teal')], top=13, width='4.5em')))


@fig('d4a1-yesno', wide=True)
def yes_no():
    return table([['Product', 'A wrong yes means', 'A wrong no means'],
                  ['University adviser', '[[the student misses a term]]', 'the student asks the registrar'],
                  ['Online shop', 'one refund too many', '[[the customer goes away]]'],
                  ['Medicine for children', '[[somebody is hurt]]', 'the parent calls a doctor'],
                  ['Recipe assistant', 'the soup is salty', 'the user closes the app']])


@fig('d4a1-loop')
def loop():
    s = Svg(520, 400, 'A wrong answer becomes a case and stays in the test')
    for i, (t, d, tone) in enumerate([('A wrong answer', 'from a user, or from a log', 'warm'), ('Write the case', 'run it, and see it fail', ''),
                                      ('Repair', 'data, prompt, search or tool', ''), ('Run all cases', 'the new one and all old ones', 'alt')]):
        s.box(20, 6 + i * 100, 300, 78, t, d, tone, 21)
        if i:
            s.line(170, 86 + (i - 1) * 100, 170, 104 + (i - 1) * 100, width=3)
    s.path('M324,345 C400,345 400,245 330,245', 'coral', width=3)
    s.text(394, 290, 'something\nelse broke', 19, True, anchor='start', tone='coral')
    return s.out()
