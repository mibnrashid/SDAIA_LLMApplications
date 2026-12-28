"""Day 1, Act 2, part B (training, choosing the next token, limits). Scores and probabilities are example numbers unless a slide says otherwise."""
import math

from . import fig
from .kit import Svg, cols, panel, stack


def softmax(scores, t=1):
    up = [math.exp(x / t) for x in scores]
    return [x / sum(up) for x in up]


@fig('d1a2b-steps', wide=True)
def steps():
    return stack(panel('one question, asked after each step (our own example)', 'How can I ask my manager for a day off?', 'warn'),
                 cols(panel('after step 1', 'How can I ask for two days? What if my manager says no?', 'bad'),
                      panel('after step 2', 'Write an email and ask for the day.'),
                      panel('after step 3', 'Write a short email with the date, the reason, and who does your work that day. Shall I draft it?', 'good')))


@fig('d1a2b-pretrain')
def pretrain():
    s = Svg(520, 400, 'Guess the next token, compare it with the real one, change the parameters, repeat')
    s.box(4, 4, 512, 62, 'The student registered for ____', '', '', 21)
    s.line(130, 68, 130, 96)
    s.box(4, 102, 252, 90, '1  Predict', '"courses" gets 10%', 'dark', 21)
    s.line(260, 147, 278, 147)
    s.box(284, 102, 232, 90, '2  Compare', 'the real token: "courses"', 'amber', 21)
    s.line(400, 194, 400, 222)
    s.box(284, 228, 232, 90, '3  Change', 'all parameters, a little', 'alt', 21)
    s.path('M280,273 L130,273 L130,198', 'teal', width=3)
    s.text(142, 302, 'next text', 19, True, tone='teal')
    s.text(260, 362, 'Much later, "courses" gets 60% here.', 20, True, tone='teal')
    return s.out()


@fig('d1a2b-softmax')
def softmax_fig():
    s = Svg(520, 400, 'Scores 2, 1, 0 become 7.39, 2.72, 1.00 and then 67, 24 and 9 percent')
    s.text(4, 22, '"The student registered for ____"', 21, True, 'start')
    s.text(110, 60, 'Score', 20, True, tone='muted')
    s.text(222, 60, 'e to the score', 20, True, tone='muted')
    s.text(405, 60, 'Probability', 20, True, tone='muted')
    for i, (w, v) in enumerate((('courses', 2), ('classes', 1), ('summer', 0))):
        y = 62 + i * 94
        p = softmax([2, 1, 0])[i]
        s.text(4, y + 26, w, 21, True, 'start')
        s.box(80, y + 38, 60, 46, str(v), '', '', 21)
        s.line(144, y + 61, 168, y + 61)
        s.box(174, y + 38, 96, 46, f'{math.exp(v):.2f}', '', 'amber', 21)
        s.line(274, y + 61, 298, y + 61)
        s.fill(306, y + 38, round(214 * p), 46, 'teal' if i else 'ink', 5)
        s.text(312 + round(214 * p), y + 69, f'{p * 100:.0f}%', 22, True, 'start')
    s.text(222, 376, 'sum 11.11', 20, True)
    s.text(405, 376, 'sum 100%', 20, True)
    return s.out()


@fig('d1a2b-temps')
def temps():
    s = Svg(520, 400, 'Probabilities of the same three tokens at temperature 0.5, 1 and 2')
    for g, t in enumerate((0.5, 1, 2)):
        x = 8 + g * 174
        s.text(x + 78, 28, f'T = {t}', 22, True)
        for i, p in enumerate(softmax([2, 1, 0], t)):
            h = max(4, round(p * 300))
            s.fill(x + i * 54, 346 - h, 46, h, 'ink' if i == 0 else 'teal', 4)
            s.text(x + i * 54 + 23, 338 - h, f'{p * 100:.0f}%', 19, True)
        s.line(x - 4, 346, x + 160, 346, head=False)
    for x, c, w in ((52, 'ink', 'courses'), (212, 'teal', 'classes, then summer')):
        s.fill(x, 370, 18, 18, c, 3)
        s.text(x + 26, 386, w, 20, anchor='start')
    return s.out()


@fig('d1a2b-topk')
def topk():
    s = Svg(520, 400, 'Five tokens. Top-k with k = 2 keeps two, top-p with p = 0.80 keeps three')
    head = ('Before', 'Top-k, k = 2', 'Top-p, p = 80%')
    X = (148, 276, 428)
    for x, h in zip(X, head):
        s.text(x, 26, h, 19, True, tone='muted')
    rows = [('courses', 50), ('classes', 20), ('exams', 15), ('housing', 10), ('pizza', 5)]
    for i, (w, v) in enumerate(rows):
        y = 42 + i * 72
        s.text(4, y + 38, w, 20, True, 'start')
        s.box(X[0] - 42, y, 84, 60, f'{v}%', '', '', 21)
        for x, keep, total in ((X[1], 2, 70), (X[2], 3, 85)):
            if i < keep:
                s.box(x - 58, y, 116, 60, f'{100 * v / total:.0f}%', '', 'alt', 21)
            else:
                s.rect(x - 58, y, 116, 60, 'grey', 10, dash=True)
                s.text(x, y + 37, 'out', 19, tone='muted')
    return s.out()


@fig('d1a2b-cutoff', wide=True)
def cutoff():
    s = Svg(940, 232, 'The training data ends in March 2026, then training and tests go on, and people ask in December 2026')
    s.fill(10, 74, 470, 56, 'teal', 8)
    s.text(245, 109, 'texts that the model has read', 21, True, tone='light')
    s.rect(480, 74, 170, 56, 'grey', 0)
    s.text(565, 109, 'training, tests', 20)
    s.rect(650, 74, 280, 56, 'none', 0, dash=True)
    s.text(790, 109, 'people use the model', 20)
    s.line(480, 44, 480, 148, 'coral', head=False, width=4)
    s.text(480, 32, 'Knowledge cutoff: March 2026', 21, True, tone='coral')
    s.line(212, 132, 212, 152, 'muted', head=False, width=3, dash=True)
    s.text(212, 176, 'January 2025: for some topics', 19, tone='muted')
    s.text(212, 200, 'the data already ends here', 19, tone='muted')
    s.dot(890, 74, 9, 'amber')
    s.text(930, 52, 'today: December 2026', 20, True, 'end')
    s.path('M486,162 L924,162', 'coral', head=False, width=3)
    s.text(705, 192, 'New rules and prices from this time', 20, True, tone='coral')
    s.text(705, 218, 'are not in the model', 20, True, tone='coral')
    return s.out()


@fig('d1a2b-same-way')
def same_way():
    s = Svg(520, 400, 'A right and a wrong answer come out of the same steps')
    s.box(4, 6, 246, 96, 'The capital of\nSaudi Arabia is', '', '', 20)
    s.box(270, 6, 246, 96, 'The birthday of a\nlittle-known person is', '', '', 19)
    s.line(127, 104, 127, 136)
    s.line(393, 104, 393, 136)
    s.box(4, 142, 512, 92, 'Scores, softmax, sampling', '', 'dark', 23)
    s.line(127, 236, 127, 268)
    s.line(393, 236, 393, 268)
    s.box(4, 274, 246, 66, '"Riyadh"', '', 'alt', 22)
    s.box(270, 274, 246, 66, '"7 March"', '', 'warm', 22)
    s.tick(40, 372, 11)
    s.text(62, 379, 'in many texts', 20, True, 'start', 'teal')
    s.cross(292, 372, 9)
    s.text(314, 379, 'a likely date, made up', 19, True, 'start', 'coral')
    return s.out()


@fig('d1a2b-window')
def window():
    s = Svg(520, 400, 'The parts of a context window, and our rule book drawn to scale: a thin line in a long bar')
    s.rect(4, 4, 512, 262, 'none', 14)
    for i, (t, tone) in enumerate((('Instructions', ''), ('Earlier messages of this chat', ''), ('Documents: our rule book', 'alt'), ('The new question', ''), ('Room for the answer', 'grey'))):
        s.box(16, 14 + i * 49, 488, 44, t, '', tone, 20)
    s.text(4, 302, '1,048,576 tokens fit in', 20, True, 'start')
    s.rect(4, 314, 512, 34, 'grey', 4)
    s.fill(5, 315, 2, 32, 'amber', 0)          # 1,777 / 1,048,576 of 512 is 0.9: drawn 2 wide so that it can be seen
    s.path('M12,376 L6,352', width=2)
    s.text(20, 384, 'our rule book: 1,777 tokens, 0.17%', 20, True, 'start', 'amber')
    return s.out()
