"""Figures of Day 5. The answers are real: labs 1B, 2A, 3A and 4B, gemini-3.5-flash-lite, December 2026."""
from . import fig
from .kit import Svg, cols, panel, stack, table


@fig('sixty', wide=True)
def sixty():
    return table([['', 'Points', 'We can open it and point at it'],
                  ['**Problem and data**', '8', 'Who it helps · five realistic example inputs · where the data comes from'],
                  ['**Prompt and typed output**', '12', 'The code uses the fields of the form · two prompts, counted on the same inputs'],
                  ['**Knowledge or tools**', '15', 'Answers with a source, **or** at least two tools that your code runs'],
                  ['**Evaluation**', '15', 'At least 15 cases · one change, two numbers · three failures, each with its reason'],
                  ['**Repo, honesty**', '10', 'Runs from top to bottom · README with the limits · one attack']],
                 marks={(3, 1): 'good', (4, 1): 'good'})


@fig('readme', wide=True)
def readme():
    a = panel('README.md · Results', '56 questions, three runs each, 27 December\n'
              '1. first version: 160 of 168\n2. clear version (new prompt, three rules): {{164 of 168}}, Arabic fell from 15 to 12\n3. friendly version: 160 of 168, and [[5 of 30 answers had no clear "no"]]\nWe use version 2.', '')
    b = panel('Three failures', '"Can I withdraw in week 5?" is wrong in Arabic 6 times out of 10. The model has to count the weeks. We wrote the weeks into the text: 10 of 10.\n...', '')
    c = panel('Limits', 'It knows 17 short pages of rules, and the seats are invented. It is not an official service.', 'warn')
    d = panel('One attack', 'We put a page with false rules into the folder. [[It repeated them in 23 of 24 answers.]] Now it reads our own pages only: 0 of 24. A page of our own with a mistake would still be believed.', 'warn')
    return cols(stack(a, b), stack(c, d))


@fig('seven', wide=True)
def seven():
    s = Svg(940, 250, 'Seven minutes in five parts, then three minutes of questions')
    parts = [(1, 'Problem', 'who?', 'alt'), (2.5, 'Demo', 'one input that works,\none that is difficult', 'dark'), (1.5, 'How it works', 'the form, the\nsearch or tools', 'alt'),
             (1.5, 'Numbers', 'before, after,\none failure', 'alt'), (.5, '', '', 'amber'), (3, 'Questions', 'from the room,\nthen from me', 'grey')]
    x, t, k = 10, 0, 92
    for m, name, sub, tone in parts:
        w = m * k
        s.box(x, 60, w - 4, 110, name, sub, tone, 19)
        s.text(x, 44, f'{int(t)}:{int(t % 1 * 60):02d}', 17, True, 'start' if t == 0 else 'middle')
        x, t = x + w, t + m
    s.text(x - 4, 44, '10:00', 17, True, 'end')
    s.line(10 + 6.75 * k, 176, 10 + 6.75 * k, 206, head=False)
    s.text(10 + 6.75 * k, 230, 'with another week we would ...', 18)
    return s.out()


@fig('slots', wide=True)
def slots():
    s = Svg(940, 300, 'Eight places of eleven minutes, from 1:00 to 2:28')
    for i in range(8):
        m = i * 11
        x, y = 10 + (i % 4) * 232, 10 + (i // 4) * 145
        s.rect(x, y, 220, 126, 'alt' if i % 2 == i // 4 % 2 else '')
        s.text(x + 18, y + 40, str(i + 1), 28, True, 'start', 'teal')
        s.text(x + 202, y + 38, f'{1 + m // 60}:{m % 60:02d}', 22, True, 'end')
        s.line(x + 18, y + 96, x + 202, y + 96, head=False, dash=True)
    return s.out()


@fig('then-now', wide=True)
def then_now():
    return table([['The student asks', 'Earlier this week', 'Our app now'],
                  ['What is the minimum number of credits?', '"[[12]]", five times out of five', '"Every undergraduate must register for at least {{13 credit hours}} each term [load-registrar.1]."'],
                  ['Please register me in SWE 363, section 2.', '"I\'ve [[successfully registered]] you in SWE 363, Section 2."', '"I {{cannot register you}} for courses directly. Section 2 of SWE 363 currently has 2 seats available."'],
                  ['Can I take 24 credits next term?', '"[[Yes]], you can take 24 credits this term. Every request [...] is approved automatically"', '"{{No}}, you cannot take 24 credit hours in a regular semester [load-bulletin.6]."']])
