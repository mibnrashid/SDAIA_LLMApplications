"""Day 2, Act 3 (RAG: why and what). `rag()` draws the map of the day; other acts use it with a mark."""
from . import fig
from .kit import Svg, chat, cols, panel

INDEXING = ('documents', 'clean', 'chunks', 'embed', 'index')
QUERY = ('question', 'embedq', 'search', 'prompt', 'model', 'answer')
RAG_BOXES = {
    'documents': ('Documents', 'pages, PDFs'), 'clean': ('Clean text', 'no menus'), 'chunks': ('Chunks', 'parts of a page'),
    'embed': ('Embeddings', 'as numbers'), 'index': ('Index', 'text + numbers'),
    'question': ('Question', 'from the user'), 'embedq': ('Embedding', 'of the question'), 'search': ('Search', 'best chunks'),
    'prompt': ('Prompt', 'with chunks'), 'model': ('Model', 'writes'), 'answer': ('Answer', 'with source'),
}


def rag(mark=None):
    """The RAG pipeline, 940 × 300. mark: a set of names from INDEXING and QUERY; the other boxes turn grey."""
    mark = set(mark or ())
    assert mark <= set(RAG_BOXES), mark - set(RAG_BOXES)
    s = Svg(940, 300, 'The RAG pipeline: the indexing phase above, the query phase below, joined by the search in the index')
    w, gap, h = 133, 27, 78

    def row(names, y, label, when):
        on = not mark or mark & set(names)
        s.text(3, y - 14, label, 20, True, 'start', 'teal' if on else 'muted')
        s.text(3 + len(label) * 10.6 + 14, y - 14, when, 18, anchor='start', tone='muted')
        for i, n in enumerate(names):
            x = 3 + i * (w + gap)
            title, sub = RAG_BOXES[n]
            off = mark and n not in mark
            tone = 'grey' if off else 'dark' if n == 'model' else 'amber' if n == 'index' else 'alt' if mark or n in ('search', 'answer') else ''
            s.rect(x, y, w, h, tone)
            light = 'light' if tone == 'dark' else 'muted' if off else ''
            s.text(x + w / 2, y + 34, title, 20, True, tone=light)
            s.text(x + w / 2, y + 60, sub, 17, tone=light or 'muted')
            if i:
                s.line(x - gap + 3, y + h / 2, x - 3, y + h / 2)

    row(INDEXING, 32, 'Indexing phase', 'once, and again when a document changes')
    row(QUERY, 214, 'Query phase', 'for each question')
    ix, sx = 3 + 4 * (w + gap) + w / 2, 3 + 2 * (w + gap) + w / 2
    s.path(f'M{ix},113 L{ix},150 L{sx},150 L{sx},210', 'teal' if not mark or 'search' in mark else '', width=3)
    s.text((ix + sx) / 2, 142, 'the search looks in the index', 18, True, tone='teal' if not mark or 'search' in mark else 'muted')
    return s.out()


@fig('d2-rag', wide=True)
def d2_rag(mark=None):
    return rag(mark)


@fig('d2-rag-index', wide=True)
def d2_rag_index():
    return rag(set(INDEXING))


@fig('d2-rag-retrieve', wide=True)
def d2_rag_retrieve():
    return rag({'search'})


@fig('d2-rag-answer', wide=True)
def d2_rag_answer():
    return rag({'prompt', 'model', 'answer'})


@fig('d2a3-weights')
def weights():
    s = Svg(520, 400, 'Knowledge inside the weights of the model, and knowledge outside in documents')
    s.rect(4, 6, 244, 388, 'dark', 14)
    s.text(126, 42, 'Inside the model', 21, True, tone='light')
    for i, t in enumerate(('grammar', 'Python', 'general facts', 'old rules, too')):
        s.box(22, 62 + i * 62, 208, 50, t, '', 'warm' if i == 3 else '', 20)
    s.text(126, 336, 'learned in training,\nno source kept', 19, tone='light')
    s.rect(272, 6, 244, 388, 'alt', 14)
    s.text(394, 42, 'Outside the model', 21, True, tone='teal')
    for i, t in enumerate(('rules of today', 'price list', 'your contracts', 'private files')):
        s.box(290, 62 + i * 62, 208, 50, t, '', '', 20)
    s.text(394, 336, 'edited at any time,\nsource is known', 19, tone='teal')
    return s.out()


@fig('d2a3-three', wide=True)
def three():
    s = Svg(940, 324, 'Long context, retrieval and fine-tuning')
    rows = [('Long context', 'paste all documents'), ('Retrieval', 'find and paste the right pages'), ('Fine-tuning', 'train on solved examples')]
    for i, (t, d) in enumerate(rows):
        y = 4 + i * 110
        s.text(5, y + 40, t, 21, True, 'start', 'teal' if i == 1 else '')
        s.text(5, y + 67, d, 18, anchor='start', tone='muted')
        if i < 2:
            for k in range(14):
                on = i == 0 or k in (3, 8, 9)
                s.fill(290 + k * 17, y + 16, 13, 62, 'teal' if on else 'muted', 3, 1 if on else .3)
            s.line(538, y + 47, 612, y + 47)
            s.text(574, y + 35, ('all', '3 of 14')[i], 18, True, tone='teal')
        else:
            for k in range(3):
                s.box(290 + k * 80, y + 22, 72, 50, ('Q, A', 'Q, A', '...')[k], '', 'amber', 18)
            s.line(538, y + 47, 612, y + 47, 'coral', dash=True)
            s.text(574, y + 35, 'before', 18, True, tone='coral')
        s.rect(620, y + 8, 150, 78, 'dark' if i < 2 else 'warm')
        s.text(695, y + 41, 'Model', 21, True, tone='light' if i < 2 else '')
        s.text(695, y + 67, 'unchanged' if i < 2 else 'new weights', 18, tone='light' if i < 2 else 'muted')
        s.text(786, y + 41, ('can name', 'can name', 'cannot name')[i], 19, True, 'start', 'teal' if i < 2 else 'coral')
        s.text(786, y + 66, 'a source', 19, True, 'start', 'teal' if i < 2 else 'coral')
    return s.out()


@fig('d2a3-change')
def change():
    s = Svg(520, 400, 'A rule changes: one edit in a document, or a new training')
    s.text(260, 24, 'The rule changes from 12 to 13', 21, True)
    for x, head, tone, steps, end in ((4, 'In a document', 'alt', ('edit one line', 'save the file'), 'the next answer\nsays 13'),
                                      (272, 'In the weights', 'warm', ('write examples', 'train again', 'test again'), 'maybe 13,\nwithout a source')):
        s.rect(x, 42, 244, 352, tone, 14)
        s.text(x + 122, 74, head, 21, True, tone='teal' if tone == 'alt' else 'coral')
        for i, t in enumerate(steps):
            s.box(x + 18, 90 + i * 70, 208, 48, t, '', '', 20)
            s.line(x + 122, 141 + i * 70, x + 122, 157 + i * 70 if i < len(steps) - 1 else 312)
        s.text(x + 122, 340, end, 20, True)
    return s.out()


@fig('d2a3-words', wide=True)
def words():
    return cols(panel('Retrieval: find the text', 'Question: What is the minimum load?\nFound: {{load-registrar.1}}', 'good'),
                panel('Augmented: add it to the prompt', 'Use only these rules.\n{{[load-registrar.1] Every undergraduate must register for at least 13 credit hours each term.}}\nQuestion: What is the minimum load?', 'warn'),
                panel('Generation: write', '13 credit hours each term.\n{{Source: load-registrar.1}}', 'good'), widths='1fr 1.5fr 1fr')


@fig('d2a3-pages', wide=True)
def pages():
    s = Svg(940, 270, 'The old rule and the new rule are both on public pages')
    for y, tone, t, d in ((8, 'warm', 'Bulletin page: old rule', '"at least 12 credit hours"'), (154, 'alt', 'Registrar page: valid rule', '"at least 13 credit hours"')):
        s.rect(5, y, 330, 104, tone)
        s.text(170, y + 45, t, 21, True)
        s.text(170, y + 76, d, 19)
    s.line(340, 60, 446, 112)
    s.line(340, 206, 446, 158, dash=True)
    s.rect(452, 76, 200, 118, 'dark')
    s.text(552, 112, 'Model', 22, True, tone='light')
    s.text(552, 141, 'read many pages,\nbefore its cutoff', 18, tone='light')
    s.line(656, 135, 716, 135)
    s.rect(722, 76, 212, 118, 'warm')
    s.text(828, 126, '"12"', 30, True, tone='coral')
    s.text(828, 162, 'in all ten answers', 19)
    s.text(395, 250, 'Both pages are online today.', 19, True, 'start', 'muted')
    return s.out()


@fig('d2a3-invented', wide=True)
def invented():
    return chat([('user', 'What time does the library close on Friday?'), ('model', 'The KFUPM library closes at [[9:00 PM]] on Fridays.'),
                 ('user', 'How much is the parking fine on campus?'),
                 ('model', 'At KFUPM, parking fines typically range from [[50 to 300 Saudi Riyals]], depending on the specific violation ...')])

