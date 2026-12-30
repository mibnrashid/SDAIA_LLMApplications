"""Figures of Day 5. The answers in then-now are real: labs 1B, 2A, 3A and 4B, gemini-3.5-flash-lite, December 2026."""
from . import fig
from .kit import Svg, cols, panel, stack, table


@fig('sixty', wide=True)
def sixty():
    return table([['', 'Points', 'We can open it and point at it'],
                  ['**Use case**', '10', 'Who uses the agent · what it does for them · its steps in 4 to 6 lines'],
                  ['**System prompt and output schema**', '15', 'All six parts of the prompt · the final answer is JSON that fits the schema'],
                  ['**Knowledge**', '15', 'Clean text · chunks · embeddings · a search that finds the right chunk'],
                  ['**Tools and agent**', '15', 'search_documents and one tool of your own · clear descriptions · a loop with a limit'],
                  ['**Test prompts**', '5', 'Five prompts, each with its output and the tools that were called']],
                 marks={(2, 1): 'good', (3, 1): 'good', (4, 1): 'good'})


@fig('readme', wide=True)
def readme():
    a = panel('README.md', '{{The desk agent of Olive House}}\nAn agent for the tenants of an apartment building. It answers questions about the house rules, '
              'and it tells tenants when their repair will be done.\n\nTwo tools: search_documents searches the house handbook by meaning, and repair_status looks up the repairs of one flat.\n\n'
              'Team: Huda Al-Omari, Sami Darwish, Lina Haddad\n\nHow to run it: open project.ipynb in Google Colab, add your own key in Colab Secrets, and run the cells from top to bottom.\n\n'
              'The building, the handbook, the repairs and the messages are invented.', '')
    b = panel('In the repo', 'project.ipynb, with its outputs\ndocuments/handbook.txt\nREADME.md', 'good')
    c = panel('Not in the repo', 'your key, also not in a saved output', 'warn')
    return cols(a, stack(b, c), widths='1.7fr 1fr')


@fig('seven', wide=True)
def seven():
    s = Svg(940, 250, 'Seven minutes in five parts, then three minutes of questions')
    parts = [(1, 'Use case', 'who?', 'alt'), (3, 'Demo', 'two messages, and the\ntools that it calls', 'dark'), (2.5, 'How the agent works', 'prompt, schema,\ndocuments, tools', 'alt'),
             (.5, '', '', 'amber'), (3, 'Questions', 'from the room,\nthen from me', 'grey')]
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
