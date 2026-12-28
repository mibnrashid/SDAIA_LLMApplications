"""Day 1, Act 6 (choosing a model) and the close."""
from . import fig
from .kit import Svg


@fig('d1a6-tradeoff', wide=True)
def tradeoff():
    s = Svg(940, 226, 'A small and a large model compared on quality, speed and price. Privacy depends on where the model runs')
    s.text(6, 92, 'Small model', 21, True, 'start')
    s.text(6, 156, 'Large model', 21, True, 'start')
    for i, (h, small, large) in enumerate([('Quality on\nhard questions', 2, 5), ('Speed', 5, 2), ('Low price', 5, 1)]):
        x = 176 + i * 174
        two = '\n' in h
        s.text(x + 70, 20 if two else 32, h, 19, True)
        for v, y in ((small, 68), (large, 132)):
            for k in range(5):
                s.fill(x + k * 29, y, 25, 34, 'ink' if k < v else 'muted', 4, 1 if k < v else .45)
    s.text(416, 208, 'More dark squares are better. This is a sketch, no measurement.', 18, tone='muted')
    s.rect(708, 8, 226, 200, 'amber')
    s.text(821, 48, 'Privacy', 21, True)
    s.text(821, 92, 'The size does not\nmatter. Ask where\nthe model runs, and\nwho gets the text.', 19)
    return s.out()


@fig('d1a6-reasoning', wide=True)
def reasoning():
    s = Svg(940, 236, 'The same question with little and with much hidden thinking')
    s.text(4, 26, 'Our test: "What is 48,271 × 3,964?", asked five times with each effort', 20, True, 'start')
    s.text(4, 86, 'Effort minimal', 20, True, 'start')
    s.box(164, 56, 104, 46, 'answer', '', 'dark', 19)
    s.text(290, 86, '9 tokens, 1.1 seconds', 19, anchor='start')
    s.text(934, 86, 'right: 0 of 5', 21, True, 'end', 'coral')
    s.line(4, 122, 936, 122, head=False, width=1)
    s.text(4, 172, 'Effort high', 20, True, 'start')
    s.rect(164, 142, 460, 46, 'amber')
    s.text(394, 171, 'hidden thinking tokens', 19, True)
    s.box(634, 142, 104, 46, 'answer', '', 'dark', 19)
    s.text(934, 172, 'right: 5 of 5', 21, True, 'end', 'teal')
    s.text(164, 218, '1,339 tokens, 3.3 seconds', 19, anchor='start')
    return s.out()


@fig('d1a6-shortlist', wide=True)
def shortlist():
    s = Svg(940, 146, 'From hundreds of models to one: a ranking, your limits, your own test, one choice')
    s.add('<path d="M6,4 L206,34 L206,110 L6,140 z" class="dg-box"/>')
    s.text(102, 66, 'hundreds of\nmodels', 20, True)
    s.line(212, 72, 244, 72)
    for i in range(3):
        s.box(252, 4 + i * 47, 118, 42, 'model ' + 'ABC'[i], '', 'warm' if i == 2 else '', 19)
    s.cross(388, 119, 9)
    s.text(406, 108, 'your limits: it may\nnot see our data', 18, anchor='start', tone='coral')
    s.line(376, 48, 552, 48)
    s.rect(560, 4, 184, 92, 'amber')
    s.text(652, 34, 'Your own test', 21, True)
    s.text(652, 60, '20 to 50 inputs\nwith right answers', 18)
    s.line(750, 48, 780, 48)
    s.box(788, 10, 148, 78, 'model B', '', 'alt', 21)
    return s.out()


@fig('d1a6-tomorrow', wide=True)
def tomorrow():
    s = Svg(940, 300, 'Today the model answers alone. Tomorrow the rule is looked up first')
    s.text(4, 24, 'Today: the model answers from its training', 20, True, 'start')
    s.box(4, 40, 200, 76, 'What is the\nminimum load?', '', '', 19)
    s.line(208, 78, 548, 78)
    s.box(556, 40, 120, 76, 'Model', '', 'dark', 21)
    s.line(680, 78, 722, 78)
    s.box(730, 40, 204, 76, '12 credit hours', '', 'warm', 20)
    s.text(4, 168, 'Tomorrow: our code looks up the rule first', 20, True, 'start', 'teal')
    s.box(4, 186, 200, 76, 'What is the\nminimum load?', '', '', 19)
    s.line(208, 224, 242, 224)
    s.rect(250, 186, 260, 76, 'amber')
    s.text(380, 217, 'Our rule files:\n"at least 13 credit hours"', 19)
    s.line(514, 224, 548, 224)
    s.box(556, 186, 120, 76, 'Model', '', 'dark', 21)
    s.line(680, 224, 722, 224)
    s.rect(730, 186, 204, 76, 'alt')
    s.text(832, 217, '13 credit hours', 20, True)
    s.text(832, 245, 'with its source', 18)
    s.text(380, 290, 'the question and the rule go into one prompt', 18, tone='muted')
    return s.out()
