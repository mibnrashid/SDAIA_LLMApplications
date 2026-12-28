"""Day 4, Act 5 (cost and speed). Times and tokens: content/lab-results.md, 27 December 2026. Prices checked on 28 December."""
import heapq
import random

from . import fig
from .kit import Svg, hbars, panel, stack


@fig('d4a5-latency', wide=True)
def latency():
    s = Svg(940, 226, 'One request over time: search 0.48 s, first token 0.59 s, writing 0.22 s')
    x0, k = 20, 900 / 1.29
    a, b, c = x0 + .48 * k, x0 + 1.07 * k, x0 + 1.29 * k
    s.text(x0, 50, 'question sent', 19, True, anchor='start')
    s.text(b, 24, 'first token of the answer', 19, True)
    s.text(c, 50, 'last token', 19, True, anchor='end')
    s.line(x0 + 2, 58, x0 + 2, 74, head=False), s.line(b, 32, b, 74, head=False), s.line(c - 2, 58, c - 2, 74, head=False)
    s.fill(x0, 76, a - x0 - 3, 66, 'amber', 8)
    s.rect(a, 76, b - a - 3, 66, 'dark', 8)
    s.fill(b, 76, c - b, 66, 'teal', 8)
    s.text((x0 + a) / 2, 104, 'Search', 21, True), s.text((x0 + a) / 2, 130, '0.48 s', 20)
    s.text((a + b) / 2, 104, 'Time to first token (TTFT)', 21, True, tone='light'), s.text((a + b) / 2, 130, '0.59 s', 20, tone='light')
    s.text((b + c) / 2, 104, 'Writing', 21, True, tone='light'), s.text((b + c) / 2, 130, '0.22 s', 20, tone='light')
    s.path(f'M{x0},156 L{x0},172 L{c},172 L{c},156', head=False)
    s.text((x0 + c) / 2, 204, 'Latency: 0.48 + 0.59 + 0.22 = 1.29 s', 21, True)
    return s.out()


@fig('d4a5-effort', wide=True)
def effort():
    rows = []
    for name, low, high in [('One sentence', .60, 1.72), ('Four sentences', .59, 2.06), ('A page', .59, 4.31)]:
        rows += [(f'{name}, effort not set', low, f'{low:.2f} s', 'teal'), (f'{name}, effort **high**', high, f'{high:.2f} s', 'amber')]
    return hbars(rows, top=4.9, width='14em')


@fig('d4a5-price', wide=True)
def price():
    s = Svg(940, 262, 'Three quarters of the price of one question is the input')
    a, b = 1823 * .30 / 1e6, 76 * 2.5 / 1e6
    W = 900
    w = W * a / (a + b)
    s.text(20, 26, 'What we pay for one question: $0.00074', 20, True, anchor='start')
    s.fill(20, 40, round(w - 3, 1), 72, 'amber', 8), s.rect(round(20 + w, 1), 40, round(W - w, 1), 72, 'dark', 8)
    s.text(20 + w / 2, 70, '1,823 tokens in: $0.00055', 21, True), s.text(20 + w / 2, 98, '74%', 20)
    s.text(20 + w + (W - w) / 2, 70, '76 out: $0.00019', 20, True, tone='light'), s.text(20 + w + (W - w) / 2, 98, '26%', 20, tone='light')
    s.line(20, 114, 20, 174, 'amber', head=False, dash=True), s.line(17 + w, 114, 917, 174, 'amber', head=False, dash=True)
    s.text(20 + W / 2 - 60, 158, 'What is in the 1,823 tokens, about', 20, True)
    x = 20
    for n, t, d in [(1350, 'Instructions and four tool schemas', 'the same text again in each request'), (473, 'Question,\ntool call, rules', '')]:
        ww = W * n / 1823
        s.box(round(x, 1), 178, round(ww - 3, 1), 78, t, d, 'amber' if n > 500 else '', 20)
        x += ww
    return s.out()


@fig('d4a5-semantic', wide=True)
def semantic():
    s = Svg(940, 250, 'A new question becomes a vector, the nearest saved question is found, and the threshold decides')
    s.box(6, 74, 216, 100, 'New question', '"How many hours must\nI take at least?"', '', 20)
    s.box(262, 74, 216, 100, 'Nearest saved one', '"What is the\nminimum load?"', 'alt', 20)
    s.box(518, 74, 176, 100, 'Similar enough?', 'compare with\nthe threshold', 'amber', 20)
    s.line(224, 124, 258, 124, width=4), s.line(480, 124, 514, 124, width=4)
    s.text(240, 58, 'as a vector', 18, tone='muted')
    s.line(698, 104, 742, 62, 'teal', width=4), s.line(698, 146, 742, 184, width=4)
    s.text(690, 62, 'yes', 20, True, tone='teal'), s.text(700, 196, 'no', 20, True)
    s.box(746, 8, 188, 92, 'Saved answer', 'a hit: no model call', 'alt', 20)
    s.box(746, 148, 188, 92, 'Ask the model', 'then save question,\nvector and answer', 'dark', 20)
    s.path('M742,226 L370,226 L370,180', dash=True, width=3)
    s.text(560, 216, 'next time it is there', 18, tone='muted')
    return s.out()


@fig('d4a5-threshold', wide=True)
def threshold():
    s = Svg(940, 268, 'Four pairs of sentences on a scale of similarity, with two thresholds')
    X = lambda v: 330 + (v - .74) / .24 * 440
    for v in (.80, .90):
        s.line(X(v), 34, X(v), 258, 'amber', head=False, dash=True, width=4)
        s.text(X(v), 24, f'{v:.2f}', 20, True)
    s.text(X(.80) - 34, 24, 'Threshold', 20, True, anchor='end')
    rows = [('minimum load is 12 hours', 'minimum load is 13 hours', .95, 'another number', 'coral'),
            ('You may enter the exam', 'You may not enter the exam', .88, 'the opposite', 'coral'),
            ('I want to drop a course', 'Withdrawing from a course', .82, 'the same wish', 'teal'),
            ('I want to drop a course', 'I want to add a course', .76, 'the opposite', 'coral')]
    for i, (a, b, v, d, c) in enumerate(rows):
        y = 64 + i * 58
        s.text(6, y - 4, a, 19, anchor='start'), s.text(6, y + 20, b, 19, anchor='start')
        s.line(250, y + 4, 770, y + 4, head=False, width=1)
        s.dot(X(v), y + 4, 11, c)
        s.text(X(v) + 18, y - 4, f'{v:.2f}', 20, True, anchor='start') if v == .82 else s.text(X(v) - 18, y - 4, f'{v:.2f}', 20, True, anchor='end')
        s.text(786, y + 10, d, 18, True, anchor='start', tone=c)
    return s.out()


@fig('d4a5-caches', wide=True)
def caches():
    s = Svg(940, 262, 'What each of the three caches still has to do')
    for x, w, t in [(230, 200, 'Search'), (440, 290, 'The model reads'), (740, 194, 'The model writes')]:
        s.text(x + w / 2, 22, t, 20, True)
    rows = [('Exact caching', ['', '', '']), ('Semantic caching', ['the vector', '', '']), ('Prompt caching', ['search', 'part', 'a new answer'])]
    for i, (name, cells) in enumerate(rows):
        y = 38 + i * 76
        s.text(6, y + 38, name, 20, True, anchor='start')
        for (x, w), t in zip([(230, 200), (440, 290), (740, 194)], cells):
            if t == 'part':
                s.rect(x, y, 176, 62, 'none', 8, True), s.text(x + 88, y + 27, 'the beginning:', 18, tone='teal'), s.text(x + 88, y + 49, 'reused', 18, True, tone='teal')
                s.box(x + 182, y, 108, 62, 'the rest', '', 'dark', 19)
            elif t:
                s.box(x, y, w, 62, t, '', 'dark', 19)
            else:
                s.rect(x, y, w, 62, 'none', 8, True), s.text(x + w / 2, y + 38, 'skipped', 19, True, tone='teal')
    return s.out()


@fig('d4a5-cascade', wide=True)
def cascade():
    s = Svg(940, 262, 'A small model answers, a check decides, and a big model helps when the check fails')
    s.box(6, 84, 150, 92, 'Question', '', '', 21)
    s.box(212, 84, 180, 92, 'Small model', 'cheap, always first', 'dark', 21)
    s.box(448, 84, 180, 92, 'Check', 'code reads the answer', 'amber', 21)
    s.box(754, 10, 180, 84, 'Answer', 'to the user', 'alt', 21)
    s.box(754, 170, 180, 84, 'Big model', 'eight times the price', 'dark', 21)
    s.line(160, 130, 206, 130, width=4), s.line(396, 130, 442, 130, width=4)
    s.line(632, 112, 748, 58, 'teal', width=4), s.line(632, 148, 748, 206, 'coral', width=4), s.line(844, 166, 844, 102, width=4)
    s.text(676, 60, 'passed', 20, True, tone='teal')
    s.text(600, 208, 'failed: no source,\nor no valid form', 19, True, tone='coral')
    return s.out()


@fig('d4a5-timeout', wide=True)
def timeout():
    s = Svg(940, 268, 'With timeout 20 the library tries three times, so the error comes after about 62 seconds')
    X = lambda t: 296 + t * 6.9
    for t in range(0, 91, 20):
        s.line(X(t), 28, X(t), 40, head=False), s.text(X(t), 20, f'{t} s', 18, tone='muted')
    s.text(6, 62, 'Our request that hung', 20, True, anchor='start'), s.text(6, 86, 'our own limit was 90 s', 18, anchor='start', tone='muted')
    s.fill(X(0), 44, X(90) - X(0), 48, 'coral', 6, .75), s.text(X(45), 75, 'no answer and no error', 20, True)
    s.text(6, 138, 'timeout=20', 20, True, anchor='start'), s.text(6, 162, 'the library adds two more tries', 18, anchor='start', tone='muted')
    for t0, t in [(0, '1st try'), (20.5, '2nd try'), (41.5, '3rd try')]:
        s.fill(X(t0), 120, X(20) - X(0), 48, 'amber', 6), s.text(X(t0 + 10), 151, t, 20, True)
    s.text(X(63), 142, 'error after 20 + 0.5', 18, True, anchor='start', tone='coral'), s.text(X(63), 165, '+ 20 + 1 + 20 = 61.5 s', 18, True, anchor='start', tone='coral')
    s.text(6, 214, 'timeout=20, max_retries=0', 20, True, anchor='start'), s.text(6, 238, 'one try', 18, anchor='start', tone='muted')
    s.fill(X(0), 196, X(20) - X(0), 48, 'teal', 6), s.text(X(10), 227, '1st try', 20, True, tone='light')
    s.text(X(22), 227, 'error after 20 s, and your code decides what comes next', 18, True, anchor='start')
    return s.out()


def simulate(jitter, seed=8, users=100, per_second=10):
    """All users fail at second 0. After that the service answers 10 requests in each second, and the others wait again."""
    r, waits = random.Random(seed), (2, 4, 8, 16, 20)
    wait = lambda n: r.uniform(0, waits[min(n, 4)]) if jitter else waits[min(n, 4)]
    queue, tries, seen, done, last = [(wait(0), i) for i in range(users)], [1] * users, {}, {}, 0
    heapq.heapify(queue)
    while queue:
        t, i = heapq.heappop(queue)
        sec = int(t)
        seen[sec] = seen.get(sec, 0) + 1
        if done.get(sec, 0) < per_second:
            done[sec], last = done.get(sec, 0) + 1, t
        else:
            heapq.heappush(queue, (t + wait(tries[i]), i))
            tries[i] += 1
    return seen, users + sum(seen.values()), last


@fig('d4a5-jitter', wide=True)
def jitter():
    s = Svg(940, 300, 'Without jitter 100 users come back in waves until second 150, with jitter all are served after about 20 seconds')
    X = lambda t: 196 + t * 4.55
    for k, (j, tone, name) in enumerate([(False, 'coral', 'The same waits\nfor everybody'), (True, 'teal', 'Random waits\n(jitter)')]):
        seen, total, last = simulate(j)
        base = 128 + k * 136
        s.text(6, base - 60, name, 20, True, anchor='start')
        s.line(X(0), base, X(156), base, head=False)
        for sec, n in seen.items():
            s.fill(round(X(sec), 1), round(base - n * .84, 1), 5 if not j else 4, round(n * .84, 1), tone, 1)
        if not j:
            s.text(X(17), base - 76, '100, then 90, then 80 at the same second', 19, True, anchor='start', tone=tone)
            s.text(934, base - 24, 'last user: 150 s', 19, True, anchor='end', tone=tone)
            s.text(934, base - 76, f'{total} requests in all', 19, True, anchor='end')
        else:
            s.text(X(24), base - 14, f'last user: about {last:.0f} s', 19, True, anchor='start', tone=tone)
            s.text(934, base - 60, f'about {round(total, -1)} requests in all', 19, True, anchor='end')
    for t in range(0, 151, 30):
        s.text(X(t), 290, f'{t} s', 18, tone='muted')
    return s.out()


@fig('d4a5-fallback', wide=True)
def fallback():
    s = Svg(940, 190, 'Four steps when the service fails')
    steps = [('First provider', 'timeout 20 s', 'dark'), ('Retry', 'random waits that\ngrow, then stop', 'amber'), ('Second provider', 'another company,\nanother model', 'dark'), ('Honest message', 'and one line\nin the log', 'alt')]
    for i, (t, d, tone) in enumerate(steps):
        x = 6 + i * 244
        s.text(x + 98, 24, str(i + 1), 21, True)
        s.box(x, 36, 196, 112, t, d, tone, 21)
        if i < 3:
            s.line(x + 200, 92, x + 238, 92, 'coral', width=4)
            s.text(x + 219, 76, 'fails', 18, True, tone='coral')
    return stack(s.out(), panel('What the user reads at step 4', 'The adviser cannot answer right now. Please try again in ten minutes, or ask the registrar.', 'good'))
