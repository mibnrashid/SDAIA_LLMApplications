"""Day 3, Act 5, part B: planning, reflection, notes, agentic RAG.
The conversation and the two runs are real (gemini-3.5-flash-lite, content/lab-results.md, labs/saved/agent_traces.json).
The trip and the contracts are examples."""
from . import fig
from .kit import Svg, chat, cols, table


@fig('d3a5b-plan')
def plan():
    s = Svg(520, 400, 'A plan for a trip, and a new plan after the price of the flight is known')
    s.text(4, 20, 'Task: three days in Abha for 1,500 SAR', 20, True, 'start')
    heads = [(4, 'First plan'), (272, 'New plan')]
    old = [('1 Flight', '500'), ('2 Hotel, two nights', '700'), ('3 Activities', '300')]
    new = [('1 Flight, done', '900'), ('2 Cheaper hotel', '450'), ('3 Free activities', '150')]
    assert sum(int(p) for _, p in old) == sum(int(p) for _, p in new) == 1500
    for (x, h), rows, tone in zip(heads, (old, new), ('', 'alt')):
        s.text(x + 122, 62, h, 20, True, tone='teal' if tone else '')
        for i, (t, p) in enumerate(rows):
            y = 76 + i * 58
            s.rect(x, y, 244, 48, 'amber' if tone and i == 0 else tone)
            s.text(x + 12, y + 31, t, 19, anchor='start')
            s.text(x + 232, y + 31, p, 20, True, 'end')
        s.text(x + 232, 272, '1,500 SAR', 20, True, 'end')
    s.rect(4, 306, 244, 82, 'warm')
    s.text(126, 338, 'Result of step 1:', 19)
    s.text(126, 366, 'the flight costs 900', 20, True, tone='coral')
    s.path('M252,347 L394,347 L394,284', 'teal', width=3)
    s.text(406, 330, 'plan the\nrest again', 19, True, 'start', 'teal')
    return s.out()


@fig('d3a5b-sure', wide=True)
def sure():
    return cols(chat([('user', 'What is the minimum load?'),
                      ('model', 'At KFUPM every undergraduate must register for at least {{13}} credit hours each term [load-registrar.1].'),
                      ('user', '**Are you sure? Check your answer again.**'),
                      ('model', 'Yes, the minimum regular load for an undergraduate student at KFUPM is [[12]] credit hours per semester [load-registrar.1]. ...')]),
                table([['Check from outside', 'What the model learns'],
                       ['a test of the code', '"test 3 failed"'],
                       ['a calculation', '"A+ with B+ also gives 3.51"'],
                       ['a document', 'the text of the rule: 13'],
                       ['a person', '"the date is missing"']]), widths='1.5fr 1fr')


@fig('d3a5b-notes')
def notes():
    assert 20 * 3000 == 60000 and 20 * 30 == 600
    s = Svg(520, 400, 'Twenty contracts have left the window, and one line for each stays in the notes')
    s.text(4, 20, 'Example: an agent reads 40 contracts', 20, True, 'start')
    s.rect(4, 38, 236, 354, 'none', 12)
    s.text(122, 66, 'Context window', 20, True)
    s.box(18, 82, 208, 56, 'The task', '', '', 20)
    s.box(18, 150, 208, 104, 'notes.md', '', 'alt', 20)
    s.text(122, 232, '20 lines, 600 tokens', 18)
    s.box(18, 266, 208, 112, 'Contract 21', '', 'dark', 20)
    s.text(122, 352, '3,000 tokens', 18, tone='light')
    s.text(396, 66, 'No longer in the window', 19, True)
    for i in range(3):
        s.rect(284 + i * 14, 82 + i * 12, 190, 62, 'warm', 8, dash=True)
    s.text(407, 134, 'Contracts\n1 to 20', 19, True)
    s.text(396, 198, '60,000 tokens', 19, tone='coral', bold=True)
    s.text(284, 262, 'One line in notes.md:', 19, True, 'start')
    s.rect(272, 276, 244, 102, 'alt')
    s.text(284, 306, '"Contract 12, page 4:\nends 30 June,\nno renewal"', 19, anchor='start')
    s.line(270, 262, 230, 214, 'teal', width=3)
    return s.out()


@fig('d3a5b-rag', wide=True)
def rag():
    s = Svg(940, 316, 'Simple RAG searches once every time, agentic RAG searches when the model asks for it')
    s.text(4, 20, 'Simple RAG: your code searches once, for every message', 20, True, 'start')
    for x, w, t, tone in ((4, 256, 'Any message', 'warm'), (306, 170, 'Search', 'amber'), (522, 170, 'Model', 'dark'), (762, 174, 'Answer', 'alt')):
        s.box(x, 34, w, 50, t, '', tone, 20)
    for a, b in ((262, 302), (478, 518), (694, 758)):
        s.line(a, 59, b, 59)
    s.line(4, 108, 936, 108, head=False, dash=True, width=1)
    s.text(4, 138, 'Agentic RAG: the model decides (two real runs)', 20, True, 'start', 'teal')
    s.box(4, 152, 256, 50, '"thanks a lot!"', '', 'warm', 19)
    s.line(262, 177, 758, 177, 'teal', width=3)
    s.text(500, 168, 'no search, 1 request, 657 tokens', 19, True, tone='teal')
    s.box(762, 152, 174, 50, 'Answer', '', 'alt', 20)
    s.box(4, 220, 256, 90, '"I need COE 292 to stay\non my plan. Is there\na seat? ..."', '', 'warm', 18)
    s.box(286, 235, 128, 60, 'check_seats', '', '', 18)
    s.box(440, 220, 172, 90, 'search_rules', '"closed section\npetition seats"', 'amber', 18)
    s.box(638, 235, 100, 60, 'draft_\npetition', '', '', 18)
    s.box(762, 235, 174, 60, 'Answer', '', 'alt', 20)
    for a, b in ((262, 284), (416, 438), (614, 636), (740, 760)):
        s.line(a, 265, b, 265, 'teal')
    return s.out()
