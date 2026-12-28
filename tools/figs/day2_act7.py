"""Day 2, Act 7 (grounded answers) and the close."""
from . import fig
from .kit import Svg, chat, cols, panel, stack, table


@fig('d2a7-prompt')
def prompt():
    return stack(panel('system message', '{{Use only the sections below.}} Do not use anything else you know. {{If the sections do not contain the answer}}, set found to false and say so in one sentence.', 'warn'),
                 panel('user message', '{{[repeat-c.1]}} Not allowed: If a student registers again for a course already passed with C or better, the course is dropped.\n{{[repeat.2]}} ...\n\nQuestion: I got a C in MATH 102. Can I take it again?', ''),
                 panel('reply, as a form', 'found = True, citations = ["{{repeat-c.1}}"]', 'good', True))


@fig('d2a7-claim', wide=True)
def claim():
    s = Svg(940, 236, 'Three checks for a citation')
    s.box(10, 72, 220, 92, 'load-bulletin.9', '', 'dark', 21)
    s.text(120, 190, 'an id from the model', 18, tone='muted')
    rows = [('Is there a citation at all?', 'code checks', 'alt'), ('Is it one of the chunks we sent?', 'code checks', 'alt'),
            ('Does the chunk support the sentence?', 'a person or a second model', 'amber')]
    for i, (q, who, tone) in enumerate(rows):
        y = 6 + i * 78
        s.path(f'M234,118 L266,118 L266,{y + 32} L296,{y + 32}')
        s.box(302, y, 370, 64, q, '', tone, 19)
        s.text(690, y + 39, who, 19, True, 'start', 'teal' if i < 2 else 'amber')
    return s.out()


@fig('d2a7-support', wide=True)
def support():
    return cols(stack(panel('the student', 'I graduate this term and only have 6 credits left. Do I have to register for 13?', 'warn'),
                      panel('the answer', '[[Yes]], every undergraduate must register for at least 13 credit hours each term.  [load-registrar.1]', 'bad'),
                      panel('load-registrar.2, a chunk the model did not get', 'A student who is expected to graduate that term and has fewer than 13 credit hours left {{does not have to reach the minimum}}.', '')),
                table([['Check', 'Result'], ['There is a citation', '{{yes}}'], ['We sent this chunk', '{{yes}}'], ['The chunk says 13', '{{yes}}'], ['It answers this student', '[[no]]']]), widths='1.35fr 1fr')


@fig('d2a7-gates', wide=True)
def gates():
    s = Svg(940, 290, 'Two gates on the way to an answer')
    s.text(385, 24, 'Gate 1: threshold', 19, True, tone='amber')
    s.text(385, 48, 'score 0.63 or more?', 18, tone='muted')
    s.text(655, 24, 'Gate 2: the model', 19, True, tone='amber')
    s.text(655, 48, 'found = true?', 18, tone='muted')
    s.line(385, 60, 385, 284, 'amber', head=False, width=3)
    s.line(655, 60, 655, 284, 'amber', head=False, width=3)
    rows = [('How much is the parking fine?', 1, 'stop: score 0.60'), ('Can I bring a cat to the dorm\nif my GPA is 3.9?', 2, 'stop: not in the text'), ('Can I change my major twice?', 3, '')]
    for i, (q, stop, why) in enumerate(rows):
        y = 100 + i * 74
        s.text(6, y + (-3 if '\n' in q else 6), q, 18, True, 'start')
        end = {1: 360, 2: 630, 3: 752}[stop]
        s.line(286, y, end, y, 'teal' if stop == 3 else 'coral', head=stop == 3, width=4)
        if stop < 3:
            s.cross(end + 25, y, 11)
            s.text(end + 46, y + 6, why, 18, True, 'start', 'coral')
        else:
            s.box(758, y - 30, 174, 60, 'Answer', '', 'alt', 20)
    return s.out()


@fig('d2a7-old', wide=True)
def old():
    return cols(stack(chat([('user', 'What is the minimum load?'), ('model', 'A student in good standing registers for at least [[12]] credit hours in a regular semester.')]),
                      panel('citation: load-bulletin.1, the old page', '... registers for at least {{12}} credit hours in a regular semester.', 'warn'),
                      panel('load-registrar.1, the rule today', 'Every undergraduate must register for at least {{13}} credit hours each term.', 'good')),
                table([['Our checks', ''], ['The search found a rule', '{{yes}}'], ['The score is over the threshold', '{{yes}}'], ['We sent the cited chunk', '{{yes}}'], ['The chunk says 12', '{{yes}}'], ['Not checked: is it still valid?', '[[no]]']]), widths='1.25fr 1fr')


@fig('d2a7-three-six', wide=True)
def three_six():
    s = Svg(940, 290, 'Three requests with the same question')
    data = [('3 chunks', [('old rule: 12', 'warm'), ('another rule', 'grey'), ('another rule', 'grey')], 'Answer: 12', 'coral'),
            ('6 chunks', [('old rule: 12', 'warm'), ('2 rules, then new: 13', 'alt'), ('2 other rules', 'grey')], 'Answer: 12, and also 13', 'coral'),
            ('Old rules removed first', [('another rule', 'grey'), ('another rule', 'grey'), ('new rule: 13', 'alt')], 'Answer: 13', 'teal')]
    for i, (head, chunks, ans, tone) in enumerate(data):
        x = 6 + i * 314
        s.text(x + 150, 24, head, 20, True)
        for j, (c, t) in enumerate(chunks):
            s.box(x + 20, 40 + j * 52, 260, 44, c, '', t, 19)
        s.line(x + 150, 198, x + 150, 226, tone)
        s.rect(x, 232, 300, 52, 'alt' if tone == 'teal' else 'warm')
        s.text(x + 150, 265, ans, 20, True, tone=tone)
    return s.out()


@fig('d2a7-conflict', wide=True)
def conflict():
    return stack(chat([('user', 'My cumulative GPA is 3.1, but over the last 28 credits it is 2.7. Can I take 21 credits?')]),
                 cols(panel('load-bulletin.2, valid today', 'Up to 21 credits if the GPA {{over the last 28 credit hours}} is 3.00 or higher, and the chair approves.', 'warn'),
                      panel('overload-registrar.2, valid today', 'Up to 21 credits if the {{cumulative}} GPA is above 3.00, with an e-petition approved by the chair.', 'warn')),
                 cols(panel('our first prompt: only one rule', 'Yes, you can take up to 21 credit hours because your [[cumulative GPA is above 3.00]], provided you submit an e-petition ...', 'bad'),
                      panel('prompt that says "name both"', '{{Sections load-bulletin.2 and overload-registrar.2 give different conditions}}, so please consult the registrar.', 'good')))


@fig('d2a7-triad')
def triad():
    s = Svg(520, 400, 'Question, chunks and answer, with one score on each side')
    s.box(170, 10, 180, 66, 'Question', '', 'warm', 21)
    s.box(6, 300, 170, 66, 'Chunks', '', 'amber', 21)
    s.box(344, 300, 170, 66, 'Answer', '', 'alt', 21)
    s.line(212, 80, 98, 294, head=False, width=3)
    s.line(308, 80, 422, 294, head=False, width=3)
    s.line(180, 333, 340, 333, head=False, width=3)
    s.text(140, 170, 'context\nrelevance', 20, True, 'end', 'teal')
    s.text(382, 170, 'answer\nrelevance', 20, True, 'start', 'teal')
    s.text(260, 318, 'faithfulness', 20, True, tone='teal')
    return s.out()


@fig('d2a7-pipeline', wide=True)
def pipeline():
    s = Svg(940, 318, 'The whole path of one question')
    b = [('Rewrite', ['one complete', 'question'], ''), ('Search', ['old rules out,', '4 chunks'], 'alt'), ('Near\nenough?', ['threshold'], 'amber'),
         ('Model', ['answers from', 'the chunks'], 'dark'), ('Citation\nchecked?', ['by code'], 'amber'), ('Answer', ['with its', 'source'], 'alt')]
    for i, (t, d, tone) in enumerate(b):
        x = 4 + i * 158
        s.rect(x, 40, 138, 132, tone)
        lt = 'light' if tone == 'dark' else ''
        two = '\n' in t
        s.text(x + 69, 74 if two else 82, t, 20, True, tone=lt)
        s.text(x + 69, 134 if two else 116, '\n'.join(d), 18, tone=lt or 'muted')
        if i < 5:
            s.line(x + 140, 106, x + 156, 106)
    s.text(4, 24, 'uses the conversation', 18, True, 'start', 'teal')
    s.box(256, 256, 404, 56, '"I cannot find this in the rules I have."', '', 'warm', 19)
    s.path('M389,176 L389,250', 'coral')
    s.path('M547,176 L547,250', 'coral')
    s.path('M705,176 L705,284 L666,284', 'coral')
    s.text(378, 218, 'no', 19, True, 'end', 'coral')
    s.text(536, 218, 'found = false', 19, True, 'end', 'coral')
    s.text(694, 218, 'no', 19, True, 'end', 'coral')
    return s.out()


def agentic():
    s = Svg(600, 300, 'Simple RAG searches once, agentic RAG lets the model decide')
    s.text(4, 24, 'Simple RAG: our code always searches once', 20, True, 'start')
    s.box(4, 38, 120, 70, 'Question', '', 'warm', 20)
    s.box(164, 38, 110, 70, 'Search', '', '', 20)
    s.box(314, 38, 110, 70, 'Model', '', 'dark', 20)
    s.box(464, 38, 120, 70, 'Answer', '', 'alt', 20)
    for x in (127, 277, 427):
        s.line(x, 73, x + 34, 73)
    s.text(4, 158, 'Agentic RAG: the model decides', 20, True, 'start', 'teal')
    s.box(4, 172, 120, 60, 'Question', '', 'warm', 20)
    s.line(127, 202, 230, 202)
    s.box(236, 172, 126, 60, 'Model', '', 'dark', 20)
    s.line(365, 202, 458, 202)
    s.box(464, 172, 120, 60, 'Answer', '', 'alt', 20)
    s.box(236, 262, 126, 36, 'Search', '', '', 20)
    s.line(284, 235, 284, 259, 'teal')
    s.line(314, 260, 314, 236, 'teal')
    s.text(376, 287, '0, 1 or more times', 19, True, 'start', 'teal')
    return s.out()


@fig('d2a7-tomorrow', wide=True)
def tomorrow():
    return cols(agentic(),
                chat([('user', 'Please register me in SWE 363, section 2.'), ('model', '[[I have successfully registered you]] in SWE 363, section 2. Please check your student portal for your updated schedule and fee details.')]), widths='1.35fr 1fr')
