"""Day 2, Act 6 (evaluating retrieval). One small example, four questions about a clinic handbook,
carries hit@k, precision@k, recall@k and MRR, so that the same lists stand on all three slides."""
from . import fig
from .kit import Svg, cols, hbars, panel, stack

K = 3
CLINIC = [('Q1', 'A', 'ABCDE'), ('Q2', 'BE', 'CBDEA'), ('Q3', 'D', 'ACBDE'), ('Q4', 'AC', 'CABDE')]


def found(right, ranked, k):
    return sum(c in right for c in ranked[:k])


METRICS = {
    'hit@1': (lambda r, l: min(1, found(r, l, 1))),
    'hit@3': (lambda r, l: min(1, found(r, l, K))),
    'precision\n@3': (lambda r, l: found(r, l, K) / K),
    'recall\n@3': (lambda r, l: found(r, l, K) / len(r)),
    '1 ÷\nplace': (lambda r, l: 1 / (1 + min(l.index(c) for c in r))),
}


def show(v):
    return f'{v:.3f}'.rstrip('0').rstrip('.') if round(v * 1000) == 625 else f'{v:.2f}'.rstrip('0').rstrip('.')


def ranked_lists(names, new, foot='average'):
    """The four ranked lists on the left, one column for each metric on the right. new: the columns taught now."""
    w, x0, step, top, rh = 540, 98, 33, 62, 64
    s = Svg(w, 382, 'Four questions, the ranked list of the search for each, and the metrics')
    mx, mw = 268, (w - 268) / len(names)
    for i, n in enumerate(names):
        if n in new:
            s.rect(mx + i * mw + 2, 2, mw - 4, 378, 'alt', 10)
    s.text(x0 + 1.5 * step, 24, 'sent (k = 3)', 18, True, tone='teal')
    s.text(68, 50, 'needs', 18, tone='muted')
    for i in range(5):
        s.text(x0 + i * step + step / 2, 50, i + 1, 18, tone='muted')
    for r, (q, right, ranked) in enumerate(CLINIC):
        y = top + r * rh
        s.text(4, y + 36, q, 21, True, 'start')
        s.text(68, y + 36, ', '.join(right), 20, tone='teal')
        for i, c in enumerate(ranked):
            s.rect(x0 + i * step + 1, y + 6, step - 3, 46, 'dark' if c in right else '' if i < K else 'grey', 6)
            s.text(x0 + i * step + step / 2 - .5, y + 36, c, 21, c in right, tone='light' if c in right else 'muted')
    s.line(x0 + K * step, 34, x0 + K * step, top + 4 * rh - 8, 'coral', head=False, dash=True, width=3)
    s.line(4, 322, w - 4, 322, head=False)
    s.text(4, 356, foot, 20, True, 'start')
    for i, n in enumerate(names):
        cx, on = mx + i * mw + mw / 2, n in new
        vals = [METRICS[n](r, l) for _, r, l in CLINIC]
        s.text(cx, 24 if '\n' in n else 36, n, 17, True, tone='teal' if on else 'muted')
        for r, v in enumerate(vals):
            s.text(cx, top + r * rh + 37, show(v), 22, on, tone='' if on else 'muted')
        s.text(cx, 356, show(sum(vals) / 4), 23, True, tone='teal' if on else 'muted')
    return s.out()


@fig('d2a6-hit')
def d2a6_hit():
    return ranked_lists(['hit@1', 'hit@3'], ['hit@1', 'hit@3'])


@fig('d2a6-precision-recall')
def d2a6_precision_recall():
    return ranked_lists(['hit@3', 'precision\n@3', 'recall\n@3'], ['precision\n@3', 'recall\n@3'])


@fig('d2a6-mrr')
def d2a6_mrr():
    return ranked_lists(['hit@3', 'precision\n@3', 'recall\n@3', '1 ÷\nplace'], ['1 ÷\nplace'])


@fig('d2a6-two-fails', wide=True)
def d2a6_two_fails():
    s = Svg(940, 310, 'Retrieval and generation, the failure and the test of each')
    s.box(4, 20, 130, 74, 'Question', '', '', 20)
    s.line(138, 57, 170, 57)
    s.box(176, 20, 200, 74, 'Retrieval', '', 'alt', 22)
    s.line(380, 57, 412, 57)
    s.box(418, 20, 120, 74, 'k chunks', '', 'amber', 20)
    s.line(542, 57, 574, 57)
    s.box(580, 20, 200, 74, 'Generation', '', 'dark', 22)
    s.line(784, 57, 816, 57)
    s.box(822, 20, 114, 74, 'Answer', '', '', 20)
    for x, a, b, t1, t2 in ((60, 'The right chunk is not', 'among the k chunks', 'Test: compare the ids of the chunks', 'This act'),
                            (500, 'The right chunk is there, and', 'the answer adds or leaves out something', 'Test: compare the answer with the chunks', 'Act 7 and Day 4')):
        cx = x + 200
        s.line(276 if x == 60 else 680, 98, 276 if x == 60 else 680, 126, 'coral')
        s.rect(x, 132, 400, 78, 'warm', 10)
        s.text(cx, 164, a, 19, True)
        s.text(cx, 191, b, 19, True)
        s.rect(x, 222, 400, 78, 'alt', 10)
        s.text(cx, 254, t1, 19)
        s.text(cx, 281, t2, 18, True, tone='teal')
    return s.out()


@fig('d2a6-results', wide=True)
def d2a6_results():
    names = ['Counting shared words', 'Keyword search (BM25)', 'Hybrid search (RRF)', 'Semantic search']
    hit, mrr, tone = (13, 16, 19, 20), (.58, .59, .87, .95), ('grey', 'amber', 'amber', 'teal')
    return cols(stack('<b>hit@3: a right chunk in the first three</b>',
                      hbars([(n, v, f'{v} of 20', t) for n, v, t in zip(names, hit, tone)], top=30, width='12em')),
                stack('<b>MRR: the average of 1 ÷ place</b>',
                      hbars([('', v, f'{v:.2f}', t) for v, t in zip(mrr, tone)], top=1.25, width='0')), widths='1.7fr 1fr')


@fig('d2a6-blind', wide=True)
def d2a6_blind():
    return cols(stack(panel('question', 'Can I change my major twice?', ''),
                      panel('what the test checks', 'Is the chunk with the id `change-major.2` in the first three? {{Yes, a hit}}', 'good')),
                stack(panel('the chunk that counts as the hit', '[[ncil]] may cancel the DN if it accepts the excuse. (...)\n[change-major.2] How many times. [[At]]', 'bad'),
                      panel('the next chunk begins with the answer', 'most two changes are allowed. (...)', '')), widths='1fr 1.35fr')
