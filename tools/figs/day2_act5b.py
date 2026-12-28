"""Day 2, Act 5 part B: hybrid search, re-ranking, query rewriting, vector databases."""
from . import fig
from .kit import Svg, chat, cols, hbars, panel, stack, table


@fig('d2a5b-hybrid', wide=True)
def hybrid():
    s = Svg(940, 218, 'One question goes to two searches, and their two lists are joined')
    s.box(4, 78, 120, 70, 'Question', '', 'alt', 19)
    s.line(128, 100, 160, 60)
    s.line(128, 126, 160, 166)
    s.box(166, 14, 176, 86, 'Keyword search', 'BM25', '', 19)
    s.box(166, 126, 176, 86, 'Semantic search', 'embeddings', '', 19)
    for y, rows, tone in ((14, (('waitlist.1', '8.18'), ('load-registrar.1', '8.08')), 'coral'),
                          (126, (('load-registrar.1', '0.81'), ('load-bulletin.1', '0.80')), 'teal')):
        s.line(346, y + 43, 376, y + 43)
        for i, (n, v) in enumerate(rows):
            s.rect(382, y + i * 45, 270, 40, 'alt' if n == 'load-registrar.1' else '', 8)
            s.text(394, y + 27 + i * 45, f'{i + 1}. {n}', 18, n == 'load-registrar.1', 'start')
            s.text(640, y + 27 + i * 45, v, 18, True, 'end', tone)
    s.line(656, 60, 690, 98)
    s.line(656, 166, 690, 128)
    s.box(696, 78, 240, 70, '1. load-registrar.1', 'one joined list', 'alt', 19)
    s.text(816, 40, '8.08 + 0.81 = ?', 20, True, tone='coral')
    s.text(816, 188, 'two different scales', 18, tone='coral')
    return s.out()


@fig('d2a5b-worse', wide=True)
def worse():
    return cols(stack(panel('question', 'I missed 25% of my classes without an excuse. What happens?', 'warn'),
                      hbars([('keyword', 16, '16 of 20', 'amber'), ('semantic', 20, '20 of 20'), ('hybrid (RRF)', 19, '19 of 20', 'coral')], top=38, width='7.5em')),
                table([['Chunk', 'Keyword', 'Semantic', 'RRF points', 'New place'],
                       ['attendance.1, the right rule', '[[not found: 0]]', '1st: 1/61', '0.0164', '[[7]]'],
                       ['attendance.2, a different rule', '1st: 1/61', '2nd: 1/62', '0.0325', '1']]), widths='1fr 1.35fr')


@fig('d2a5b-rerank', wide=True)
def rerank():
    s = Svg(940, 232, 'Many chunks, twenty candidates, the best four')
    for r in range(6):
        for c in range(7):
            s.fill(8 + c * 24, 20 + r * 27, 18, 21, 'muted', 3, .4)
    s.text(90, 214, 'all chunks', 19, True)
    s.line(180, 100, 212, 100)
    s.box(218, 48, 164, 104, 'Fast search', 'compares vectors\nmade before', '', 20)
    s.line(386, 100, 416, 100)
    for r in range(5):
        for c in range(4):
            on = (r, c) in ((0, 1), (1, 3), (3, 0), (4, 2))
            s.fill(424 + c * 29, 20 + r * 33, 22, 26, 'teal' if on else 'amber', 3, 1 if on else .7)
    s.text(478, 214, '20 candidates', 19, True)
    s.line(544, 100, 576, 100)
    s.box(582, 48, 186, 104, 'Re-ranker', 'reads question and\nchunk together', 'dark', 20)
    s.line(772, 100, 802, 100)
    for r in range(4):
        s.fill(810, 24 + r * 40, 122, 30, 'teal', 4)
    s.text(871, 214, 'best 4, to the LLM', 18, True, 'middle', 'teal')
    return s.out()


@fig('d2a5b-ghost', wide=True)
def ghost():
    return cols(panel('we sent 8 chunk ids', 'load-bulletin.5\noverload-registrar.1\nload-bulletin.3\nload-registrar.2\nload-bulletin.6\nload-registrar.1\nload-bulletin.2\nexams.2', '', True),
                panel('the LLM returned 9', '{{overload-registrar.1}}\nload-bulletin.5\nload-bulletin.6\nload-bulletin.2\nload-bulletin.3\nload-registrar.1\nload-registrar.2\n[[load-bulletin.9]]\nexams.2', 'warn', True),
                stack(panel('better', 'The right rule for a graduating student moved from place 2 to place 1.', 'good'),
                      panel('invented', '`load-bulletin.9` was not in our list. The document ends at 6.', 'bad'),
                      panel('the check', 'sorted(new) == sorted(sent)', '', True)), widths='1fr 1fr 1.35fr')


@fig('d2a5b-rewrite', wide=True)
def rewrite():
    return cols(stack(chat([('user', 'How many credits can I take in summer?'), ('model', 'At most 8 credit hours.'), ('user', 'and if I am on probation?')]),
                      panel('rewritten by the LLM', '{{How many credits can I take in summer}} if I am on probation?', 'good')),
                stack(panel('search with the last message', '1. overload-registrar.3\n2. {{load-bulletin.4}}\n3. change-major.2', 'warn', True),
                      panel('search with the rewritten question', '1. {{load-bulletin.4}}\n2. load-bulletin.3\n3. overload-registrar.3', 'good', True)))


@fig('d2a5b-hyde', wide=True)
def hyde():
    return cols(panel('the question', 'Can I change my major twice?', ''),
                panel('invented by the LLM (example)', 'A student may change the major {{at most two}} times. No more than two {{changes are allowed}}.', 'warn'),
                panel('the real chunk', '{{At most two changes are allowed.}}', 'good'))


@fig('d2a5b-record')
def record():
    return stack(panel('one record', 'id:       load-registrar.1\nvector:   [3,072 numbers]\ntext:     "Every undergraduate must\n           register for at least 13 ..."\nmetadata: source: Registrar\n          outdated: false', '', True),
                 table([['Best 4, only from the Registrar\'s FAQ', 'Results'],
                        ['**Post-filter:** search, then remove', '[[2]]'],
                        ['**Pre-filter:** remove, then search', '{{4}}']]))


@fig('d2a5b-hnsw', wide=True)
def hnsw():
    s = Svg(940, 300, 'Three layers of points. The search starts at the top and goes down')
    X = lambda i: 176 + (i - 1) * 49
    rows = ((56, 'Top layer', 'long jumps', (1, 9), (1, 9)),
            (146, 'Middle layer', '', (1, 5, 9, 13), (5, 9, 13)),
            (236, 'Bottom layer', 'all the points', range(1, 17), (10, 11, 12, 13, 14)))
    q = X(11.4)
    s.path(f'M{q},22 L{q},262', 'coral', head=False, dash=True)
    s.text(q, 16, 'question: 11.4', 18, True, tone='coral')
    s.text(936, 292, 'green: compared with the question', 18, True, 'end', 'teal')
    for y, name, sub, pts, seen in rows:
        s.text(4, y + 6, name, 19, True, 'start')
        if sub:
            s.text(4, y + 29, sub, 17, anchor='start', tone='muted')
        pts = list(pts)
        s.line(X(pts[0]), y, X(pts[-1]), y, head=False, width=1.5)
        for p in pts:
            s.dot(X(p), y, 10, 'teal' if p in seen else 'muted')
            s.text(X(p), y + 32, p, 17, p in seen, tone='' if p in seen else 'muted')
    walk = dict(tone='teal', width=2.5)
    s.path(f'M{X(1) + 6},{44} Q{(X(1) + X(9)) / 2},{14} {X(9) - 8},{43}', **walk)
    s.line(X(9), 94, X(9), 132, **walk)
    s.path(f'M{X(9) + 8},{134} Q{X(10.4)},{104} {X(13) - 9},{134}', **walk)
    s.line(X(13), 184, X(13), 222, **walk)
    s.path(f'M{X(13) - 5},{225} Q{X(12.5)},{206} {X(12) + 6},{223}', **walk)
    s.path(f'M{X(12) - 5},{225} Q{X(11.5)},{206} {X(11) + 6},{223}', **walk)
    return s.out()
