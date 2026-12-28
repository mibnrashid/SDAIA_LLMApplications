"""Day 2, opening and Act 1 (conversation memory)."""
from . import fig
from .kit import Svg, cols, panel, stack


@fig('d2-map', wide=True)
def d2_map():
    s = Svg(940, 330, 'The app of this morning, with a hole where our own knowledge should be')
    s.box(10, 118, 150, 90, 'Message', 'from the user', '', 20)
    s.line(164, 163, 196, 163)
    s.rect(202, 20, 330, 290, 'alt', 14)
    s.text(367, 50, 'Context window', 20, True, tone='teal')
    s.box(222, 66, 290, 52, 'System message', '', '', 18)
    s.box(222, 126, 290, 52, 'Conversation so far', '', '', 18)
    s.rect(222, 186, 290, 60, 'warm', 10, dash=True)
    s.text(367, 211, 'Our own documents', 18, True, tone='coral')
    s.text(367, 233, 'missing this morning', 16, tone='coral')
    s.box(222, 254, 290, 44, 'The question', '', '', 18)
    s.line(536, 163, 568, 163)
    s.box(574, 118, 130, 90, 'Model', 'writes', 'dark', 20)
    s.line(708, 163, 740, 163)
    s.box(746, 118, 184, 90, 'Answer', 'with its source', 'alt', 20)
    s.text(545, 76, 'Act 2', 17, True, 'start', 'teal')
    s.text(545, 97, 'the whole window', 16, anchor='start', tone='muted')
    s.text(545, 262, 'Acts 3 to 6', 17, True, 'start', 'coral')
    s.text(545, 283, 'find the right piece of text', 16, anchor='start', tone='muted')
    s.text(746, 232, 'Act 7', 17, True, 'start', 'teal')
    s.text(746, 253, 'grounded answers', 16, anchor='start', tone='muted')
    s.text(10, 232, 'Act 1', 17, True, 'start', 'teal')
    s.text(10, 253, 'the conversation', 16, anchor='start', tone='muted')
    s.text(10, 273, 'and its memory', 16, anchor='start', tone='muted')
    return s.out()


@fig('d2-window')
def d2_window():
    s = Svg(520, 400, 'One request: everything the model can see')
    s.rect(4, 6, 318, 388, 'alt', 14)
    rows = [('System message', 'your instructions', 60, ''), ('Conversation so far', 'old messages, both sides', 88, ''),
            ('Documents', 'text you add', 72, ''), ('The new question', '', 44, 'warm'), ('Room for the answer', '', 52, 'amber')]
    y = 20
    for t, d, h, tone in rows:
        s.box(18, y, 290, h, t, d, tone, 20)
        y += h + 11
    s.line(328, 190, 366, 190)
    s.box(372, 140, 144, 100, 'Model', 'sees only this', 'dark', 21)
    return s.out()


@fig('d2-sliding')
def d2_sliding():
    s = Svg(560, 390, 'Only the system message and the last two turns are sent')
    turns = ['Turn 1: "I want SWE 363"', 'Turn 2', 'Turn 3', 'Turn 4: "I work on Thursday"', 'Turn 5', 'Turn 6']
    s.rect(2, 250, 336, 136, 'alt', 12)
    for i, t in enumerate(turns):
        y = 4 + i * 60 if i < 4 else 260 + (i - 4) * 60
        old = i < 4
        s.rect(12, y, 316, 52, 'grey' if old else '', 8, dash=old)
        s.text(170, y + 33, t, 20, not old or i in (0, 3), tone='muted' if old else '')
        if old:
            s.text(344, y + 33, 'not sent', 19, True, 'start', 'coral')
    s.line(344, 318, 386, 318)
    s.box(392, 270, 164, 96, 'Model', 'plus the system\nmessage', 'dark', 21)
    return s.out()


@fig('d2-summary', wide=True)
def d2_summary():
    s = Svg(940, 190, 'Old turns become a summary, the last two turns stay as they are')
    for i in range(6):
        s.box(10 + i * 74, 20, 66, 56, f'Turn {i + 1}', '', 'grey' if i < 4 else '', 16)
    s.path('M10,88 L10,100 L298,100 L298,88', 'coral', head=False)
    s.line(154, 102, 154, 126, 'coral')
    s.box(40, 132, 228, 48, 'Summary, 60 tokens', '', 'warm', 18)
    s.text(278, 162, 'written by a model', 16, anchor='start', tone='muted')
    s.line(462, 78, 520, 78)
    s.rect(530, 8, 400, 174, 'alt', 12)
    s.text(730, 34, 'What is sent next time', 17, True, tone='teal')
    s.box(546, 48, 368, 36, 'System message', '', '', 17)
    s.box(546, 92, 368, 36, 'Summary of turns 1 to 4', '', 'warm', 17)
    s.box(546, 136, 368, 36, 'Turn 5 and turn 6, word for word', '', '', 17)
    return s.out()


@fig('d2-sessions', wide=True)
def d2_sessions():
    s = Svg(940, 270, 'The login opens one record')
    s.box(10, 14, 210, 84, 'Login', 'student D-001', 'alt', 21)
    s.box(10, 164, 210, 84, 'Chat', '"hi, I am Sara"', 'warm', 21)
    s.line(225, 56, 400, 56, 'teal', width=4)
    s.text(312, 42, 'opens', 19, True, tone='teal')
    s.line(225, 200, 330, 150, 'coral', head=False, dash=True)
    s.cross(346, 142, 12)
    s.text(232, 236, 'opens nothing', 19, True, tone='coral', anchor='start')
    for i, (n, d) in enumerate((('D-001', 'GPA 3.4, works on Thursday'), ('D-002', 'closed'), ('D-003', 'closed'))):
        s.box(410, 14 + i * 82, 260, 70, n, d, 'amber' if not i else 'grey', 20)
    s.line(676, 52, 716, 52)
    s.box(722, 10, 208, 84, 'Model', 'sees one record', 'dark', 21)
    return s.out()


@fig('d2-facts')
def d2_facts():
    return stack(panel('the student writes', 'My GPA is 3.4. I want SWE 363, but not ICS 353, and I work on Thursdays.', 'warn'),
                 panel('your code keeps', '{"gpa": 3.4,\n "wants": ["SWE 363"],\n "not_wanted": ["ICS 353"],\n "busy": ["Thursday"]}', 'good', True),
                 panel('sent with every question, 30 to 40 tokens', 'Known about this student: {"gpa": 3.4, ...}', ''))
