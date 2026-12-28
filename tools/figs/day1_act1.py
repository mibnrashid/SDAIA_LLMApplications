"""Day 1, opening and Act 1 (LLM applications)."""
from . import fig
from .kit import Svg, chat, cols, panel, stack


@fig('d1a1-names')
def names():
    s = Svg(520, 400, 'Artificial intelligence, machine learning, deep learning, generative AI and LLM, each inside the other')
    rows = [('Artificial intelligence', 'a rule: refuse payments above the limit', 'grey'), ('Machine learning', 'score the risk of a loan', ''),
            ('Deep learning', 'read a cheque from a photo', 'alt'), ('Generative AI', 'make a picture from a sentence', 'amber')]
    for i, (t, d, tone) in enumerate(rows):
        x, y = 4 + i * 16, 4 + i * 74
        s.rect(x, y, 512 - i * 32, 392 - i * 82, tone, 14)
        s.text(260, y + 30, t, 21, True)
        s.text(260, y + 55, d, 18, tone='muted')
    s.box(92, 306, 336, 62, 'LLM', 'draft a reply to a complaint', 'dark', 21)
    return s.out()


@fig('d1a1-llm')
def llm():
    s = Svg(520, 330, 'A text goes in, one next piece comes out, and it goes back to the start')
    s.box(4, 60, 200, 110, 'Text so far', '"The capital of\\nSaudi Arabia is"'.replace('\\n', '\n'), '', 20)
    s.line(208, 115, 236, 115)
    s.box(242, 50, 130, 130, 'LLM', 'billions of\nnumbers', 'dark', 24)
    s.line(376, 115, 404, 115)
    s.box(410, 60, 106, 110, 'Next', '"Riyadh"', 'alt', 20)
    s.path('M463,174 L463,246 L104,246 L104,176', 'teal', width=3)
    s.text(284, 278, 'add it to the text and start again', 20, True, tone='teal')
    return s.out()


@fig('d1a1-demo', wide=True)
def demo():
    return cols(chat([('user', 'What is the minimum number of credit hours I must register for?'),
                      ('model', 'The minimum number of credit hours a KFUPM undergraduate must register for in a regular semester is [[12]] credit hours.')]),
                stack(panel("The registrar's page today", 'At least {{13}} credit hours each term.', 'good'),
                      panel('What the demo did not show', 'Is it right? What do 1,000 students cost? What if somebody tricks it? What if the rules change?', 'warn')), widths='1.1fr 1fr')
