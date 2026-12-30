"""Figures of Day 5. The answers in then-now are real: labs 1B, 2A, 3A and 4B, gemini-3.5-flash-lite, December 2026.
The messages, tool calls and answers in the revision (s5-...) are from the saved run of project/example/project.ipynb.
The requests in the pictures of other agents (a5-...) are invented examples.
"""
from . import fig
from .kit import Svg, cols, panel, stack, table


@fig('sixty', wide=True)
def sixty():
    return table([['', 'Points', 'We can open it and point at it'],
                  ['**Use case**', '10', 'Who uses the agent · what it does for them · its steps in 4 to 6 lines'],
                  ['**System prompt and output schema**', '15', 'All six parts of the prompt · the final answer is JSON that fits the schema'],
                  ['**Knowledge**', '15', 'Clean text · chunks · embeddings · a search that finds the right chunk'],
                  ['**Tools and agent**', '15', 'search_documents and one tool of your own · clear descriptions · a loop with a limit'],
                  ['**Test prompts**', '5', 'Five prompts, each with its output and the tools that were called']],
                 marks={(2, 1): 'good', (3, 1): 'good', (4, 1): 'good'})


@fig('readme', wide=True)
def readme():
    a = panel('README.md', '{{The desk agent of Olive House}}\nAn agent for the tenants of an apartment building. It answers questions about the house rules, '
              'and it tells tenants when their repair will be done.\n\nTwo tools: search_documents searches the house handbook by meaning, and repair_status looks up the repairs of one flat.\n\n'
              'Team: Huda Al-Omari, Sami Darwish, Lina Haddad\n\nHow to run it: open project.ipynb in Google Colab, add your own key in Colab Secrets, and run the cells from top to bottom.\n\n'
              'The building, the handbook, the repairs and the messages are invented.', '')
    b = panel('In the repo', 'project.ipynb, with its outputs\ndocuments/handbook.txt\nREADME.md', 'good')
    c = panel('Not in the repo', 'your key, also not in a saved output', 'warn')
    return cols(a, stack(b, c), widths='1.7fr 1fr')


@fig('seven', wide=True)
def seven():
    s = Svg(940, 250, 'Seven minutes in five parts, then three minutes of questions')
    parts = [(1, 'Use case', 'who?', 'alt'), (3, 'Demo', 'two messages, and the\ntools that it calls', 'dark'), (2.5, 'How the agent works', 'prompt, schema,\ndocuments, tools', 'alt'),
             (.5, '', '', 'amber'), (3, 'Questions', 'from the room,\nthen from me', 'grey')]
    x, t, k = 10, 0, 92
    for m, name, sub, tone in parts:
        w = m * k
        s.box(x, 60, w - 4, 110, name, sub, tone, 19)
        s.text(x, 44, f'{int(t)}:{int(t % 1 * 60):02d}', 17, True, 'start' if t == 0 else 'middle')
        x, t = x + w, t + m
    s.text(x - 4, 44, '10:00', 17, True, 'end')
    s.line(10 + 6.75 * k, 176, 10 + 6.75 * k, 206, head=False)
    s.text(10 + 6.75 * k, 230, 'with another week we would ...', 18)
    return s.out()


@fig('slots', wide=True)
def slots():
    s = Svg(940, 300, 'Eight places of eleven minutes, from 1:00 to 2:28')
    for i in range(8):
        m = i * 11
        x, y = 10 + (i % 4) * 232, 10 + (i // 4) * 145
        s.rect(x, y, 220, 126, 'alt' if i % 2 == i // 4 % 2 else '')
        s.text(x + 18, y + 40, str(i + 1), 28, True, 'start', 'teal')
        s.text(x + 202, y + 38, f'{1 + m // 60}:{m % 60:02d}', 22, True, 'end')
        s.line(x + 18, y + 96, x + 202, y + 96, head=False, dash=True)
    return s.out()


@fig('then-now', wide=True)
def then_now():
    return table([['The student asks', 'Earlier this week', 'Our app now'],
                  ['What is the minimum number of credits?', '"[[12]]", five times out of five', '"Every undergraduate must register for at least {{13 credit hours}} each term [load-registrar.1]."'],
                  ['Please register me in SWE 363, section 2.', '"I\'ve [[successfully registered]] you in SWE 363, Section 2."', '"I {{cannot register you}} for courses directly. Section 2 of SWE 363 currently has 2 seats available."'],
                  ['Can I take 24 credits next term?', '"[[Yes]], you can take 24 credits this term. Every request [...] is approved automatically"', '"{{No}}, you cannot take 24 credit hours in a regular semester [load-bulletin.6]."']])


# ------------------------------------------------------------------ big pictures
# One unit is one pixel of the 1280 x 720 slide, so no text here is smaller than 20.

W, H = 1128, 432


class Big(Svg):
    def __init__(self, label, h=H):
        super().__init__(W, h, label)

    def out(self):
        # the full width of the slide, and room for the lines at the edge
        return super().out().replace(f'<svg viewBox="0 0 {self.w} {self.h}"', f'<svg style="max-height:none" viewBox="-2 -2 {self.w + 4} {self.h + 4}"', 1)

    def card(self, x, y, w, h, title, lines=(), tone='', size=23, sub=20, grey=False, left=False):
        """A box with a bold title and lines under it, centred or from the left."""
        self.rect(x, y, w, h, 'grey' if grey else tone)
        lines = [lines] if isinstance(lines, str) and lines else list(lines)
        heads = title.split('\n') if title else []
        tall = len(heads) * size * 1.25 + len(lines) * sub * 1.3
        yy = y + (h - tall) / 2 + size * .95
        tx, an = (x + 14, 'start') if left else (x + w / 2, 'middle')
        for t in heads:
            self.text(tx, round(yy, 1), t, size, True, an, 'light' if tone == 'dark' and not grey else 'muted' if grey else '')
            yy += size * 1.25
        yy += (sub - size) * .6
        for t in lines:
            self.text(tx, round(yy, 1), t, sub, False, an, 'light' if tone == 'dark' and not grey else 'muted' if grey else '')
            yy += sub * 1.3
        return self

    def num(self, x, y, n):
        self.add(f'<circle cx="{x}" cy="{y}" r="17" style="fill:var(--coral);stroke:#fff;stroke-width:2.5"/>')
        return self.text(x, y + 7.5, str(n), 21, True, tone='light')

    def request(self, text):
        """The small line at the top: what somebody asks this agent."""
        self.rect(0, 1, W, 40, 'grey', 20)
        self.text(22, 28, 'Request:', 21, True, 'start', 'teal')
        return self.text(122, 28, '"' + text + '"', 21, False, 'start')

    def loop(self):
        """Model + tools. The same place and the same colours in every picture of Part 2."""
        self.add('<rect x="414" y="72" width="300" height="296" rx="22" style="fill:#d5f1e6"/>')
        self.card(434, 90, 260, 82, 'Model', 'decides the next step', 'dark', 25)
        self.card(434, 268, 260, 82, 'Tools', 'your code runs them', 'alt', 25)
        self.line(536, 174, 536, 264, 'teal', width=3)
        self.line(592, 266, 592, 176, 'teal', width=3)
        self.text(526, 226, 'tool call', 20, anchor='end')
        return self.text(602, 226, 'tool result', 20, anchor='start')


# ------------------------------------------------------------------ Part 1: the whole system

def strip(s, *active):
    """The big picture again, small and grey, with the active part in colour. A light beam leads to the large part under it."""
    parts = dict(message=(0, 0, 150, 36, 'Message', ''), prompt=(222, 0, 180, 36, 'System prompt', 'alt'), model=(440, 0, 180, 36, 'Model', 'dark'),
                 json=(712, 0, 180, 36, 'JSON answer', 'amber'), app=(978, 0, 150, 36, 'The app', ''),
                 search=(296, 58, 224, 36, 'Search in documents', 'alt'), own=(540, 58, 180, 36, 'Your own tool', 'alt'))
    x1 = min(parts[a][0] for a in active)
    x2 = max(parts[a][0] + parts[a][2] for a in active)
    y = min(parts[a][1] for a in active) + 18
    s.add(f'<polygon points="{x1},{y} {x2},{y} {W},106 0,106" style="fill:#d5f1e6"/>')
    s.add(f'<rect x="0" y="104" width="{W}" height="4" style="fill:var(--teal)"/>')
    s.line(150, 18, 218, 18)
    s.text(421, 26, '+', 24, True, tone='muted')
    s.line(620, 18, 708, 18)
    s.line(892, 18, 974, 18)
    s.line(515, 37, 515, 56)
    s.line(557, 57, 557, 39)
    for name, (x, y, w, h, label, tone) in parts.items():
        on = name in active
        s.rect(x, y, w, h, tone if on else 'grey', 8)
        s.text(x + w / 2, y + 25, label, 20, on, tone='light' if on and tone == 'dark' else '' if on else 'muted')


def system(numbers=False, example=False):
    """The one big picture. example=True puts the message about the air conditioner of Olive House into it."""
    s = Big('The whole system: a message goes to the model with its system prompt, the model uses tools, and a JSON answer goes to the app')
    if example:
        s.card(0, 18, 216, 204, 'Message', ['My AC still blows', 'warm air, flat 8.', 'How long can this', 'take, and when does', 'somebody come?'], '', 24, 21)
        s.card(268, 60, 146, 120, 'System\nprompt', ['six blocks'], 'alt', 24, 21)
        s.card(446, 60, 166, 120, 'Model', ['decides'], 'dark', 28, 21)
        s.card(664, 18, 300, 218, 'JSON answer', ['answer: It is repaired within', '2 working days. A technician', 'is scheduled to come on', 'Thursday at 10:00.', 'sources: handbook.5', 'needs_person: false'], 'amber', 24, 21)
        s.card(1004, 60, 124, 120, 'The app', ['shows the', 'answer'], '', 24, 21)
        a, b, c = (216, 268), (612, 664), (964, 1004)
    else:
        s.card(0, 50, 186, 130, 'Message', ['from the user'], '', 27, 22)
        s.card(248, 50, 164, 130, 'System\nprompt', [], 'alt', 27)
        s.card(446, 50, 176, 130, 'Model', ['decides'], 'dark', 32, 23)
        s.card(690, 50, 232, 130, 'JSON answer', ['structured answer'], 'amber', 27, 22)
        s.card(988, 50, 140, 130, 'The app', ['uses it'], '', 27, 22)
        a, b, c = (186, 248), (622, 690), (922, 988)
    for x1, x2 in (a, b, c):
        s.line(x1 + 2, 120, x2 - 3, 120, width=3)
    s.text(429, 130, '+', 28, True)
    # the tools, under the model
    s.rect(180, 288, 700, 142, 'none', 16, dash=True)
    s.text(196, 279, 'Tools', 24, True, 'start', 'teal')
    if example:
        s.card(194, 301, 360, 116, 'Search in documents', ['question: "repair times"', 'finds handbook.5'], 'alt', 24, 21)
        s.card(568, 301, 298, 116, 'repair_status', ['flat: 8', 'finds "Thursday, 10:00"'], 'alt', 24, 21)
    else:
        s.card(194, 301, 360, 116, 'Search in documents', ['finds the right chunks'], 'alt', 27, 22)
        s.card(568, 301, 298, 116, 'Your own tool', ['a Python function'], 'alt', 27, 22)
    s.line(500, 182, 500, 284, 'teal', width=3)
    s.line(562, 286, 562, 184, 'teal', width=3)
    s.text(476 if numbers else 488, 240, 'tool call', 22, anchor='end')
    s.text(586 if numbers else 574, 240, 'result' if example else 'tool result', 22, anchor='start')
    if numbers:
        for x, y, n in ((18, 18, 1), (341, 60, 2), (500, 230, 3), (562, 238, 4), (682, 18, 5), (1066, 60, 6)):
            s.num(x, y, n)
    return s.out()


@fig('s5-system', wide=True)
def s5_system():
    return system()


@fig('s5-message', wide=True)
def s5_message():
    return system(numbers=True, example=True)


@fig('s5-week', wide=True)
def s5_week():
    return system(example=True)


@fig('s5-prompt', wide=True)
def s5_prompt():
    s = Big('The system prompt as a stack of six blocks')
    strip(s, 'prompt')
    rows = [('Role', 'You are the assistant of the desk of Olive House, an apartment building.'),
            ('Task', 'Answer the message of a tenant.'),
            ('Context', 'There is one person at the desk.'),
            ('Rules', 'Never answer from memory.'),
            ('Format', 'answer: at most two short sentences, in the language of the message.'),
            ('Examples', '"The man in flat 21 shouts at my children …" → needs_person: true')]
    for i, (name, line) in enumerate(rows):
        y = 120 + i * 52
        s.rect(0, y, W, 46, '' if i % 2 else 'alt', 8)
        s.add(f'<rect x="0" y="{y}" width="180" height="46" rx="8" style="fill:var(--teal)"/>')
        s.text(90, y + 31, name, 24, True, tone='light')
        s.text(204, y + 31, line, 24, anchor='start')
    return s.out()


@fig('s5-json', wide=True)
def s5_json():
    s = Big('The model writes JSON in the shape of a schema, Pydantic checks it, and only a valid answer reaches the app')
    strip(s, 'model', 'json')
    s.card(0, 251, 138, 92, 'Prompt', ['+ message'], 'alt')
    s.card(188, 247, 138, 100, 'Model', ['writes'], 'dark', 27)
    s.card(376, 122, 352, 72, 'JSON schema', ['answer, sources, needs_person'], 'alt', 24, 21)
    s.card(376, 234, 352, 126, '', ['answer: "Yes, your kitchen tap', 'was repaired on Monday."', 'sources: [ ]', 'needs_person: false'], 'amber', left=True, sub=22)
    s.card(780, 247, 148, 100, 'Pydantic', ['checks it'], 'alt', 25, 21)
    s.card(1016, 251, 112, 92, 'The app', [], '')
    for x1, x2 in ((138, 188), (326, 376), (728, 780)):
        s.line(x1 + 2, 297, x2 - 3, 297, width=3)
    s.line(552, 196, 552, 230, 'teal', width=3)
    s.text(570, 221, 'gives the shape', 20, anchor='start')
    s.line(930, 297, 1012, 297, 'teal', width=3)
    s.text(966, 284, 'valid', 22, True, tone='teal')
    s.path('M854,349 V416 H257 V351', 'coral', width=3)
    s.text(556, 404, 'invalid: back to the model', 23, True, tone='coral')
    return s.out()


@fig('s5-rag', wide=True)
def s5_rag():
    s = Big('RAG in two lanes, indexing and question, which meet at the index')
    strip(s, 'search')
    s.text(0, 135, 'Indexing', 23, True, 'start', 'teal')
    s.text(106, 135, 'once, before anyone asks', 20, anchor='start', tone='muted')
    for i, (a, b) in enumerate([('Documents', 'the house handbook'), ('Clean and parse', 'no page numbers'), ('Chunk', '12 pieces'), ('Embed', 'text into numbers')]):
        x = i * 252
        s.card(x, 146, 204, 68, a, [b], '', 22, 20)
        if i:
            s.line(x - 46, 180, x - 3, 180, width=3)
    s.line(858, 216, 858, 239, width=3)
    s.card(252, 242, 876, 46, 'Index: every chunk with its numbers', [], 'amber', 24)
    s.text(0, 311, 'Question', 23, True, 'start', 'teal')
    s.text(110, 311, 'every time', 20, anchor='start', tone='muted')
    lane = [('Question', ['"water leak', 'emergency"'], ''), ('Embed', ['question into', 'numbers'], ''), ('Search', ['compares the', 'numbers'], 'alt'),
            ('Best chunks', ['handbook.1', 'and two more'], ''), ('Model', ['writes'], 'dark'), ('Answer', ['with source:', 'handbook.1'], 'alt')]
    for i, (a, b, tone) in enumerate(lane):
        x = i * 194
        s.card(x, 328, 158, 100, a, b, tone, 22, 20)
        if i:
            s.line(x - 34, 378, x - 3, 378, width=3)
    s.line(449, 326, 449, 291, 'teal', width=3)
    s.line(485, 290, 485, 325, 'teal', width=3)
    return s.out()


@fig('s5-tools', wide=True)
def s5_tools():
    s = Big('The four steps of a tool call, between the model and your code')
    strip(s, 'model', 'own')
    s.rect(0, 120, 200, 310, 'dark', 14)
    s.text(100, 268, 'The model\nasks', 29, True, tone='light')
    s.rect(898, 120, 230, 310, 'alt', 14)
    s.text(1013, 158, 'Your code\nruns', 29, True)
    s.card(912, 270, 202, 82, 'repair_status', ['flat 14 in the list'], 'amber', 23, 20)
    rows = [(168, 'left', 1, 'Send:', 'the message and the tool descriptions', ''),
            (246, 'right', 2, 'Receive:', 'repair_status, flat: 14', ''),
            (340, 'left', 4, 'Send back:', '"done", "was here on Monday"', ''),
            (416, 'right', '', 'Answer:', '"Yes, your kitchen tap was repaired on Monday."', 'teal')]
    for y, way, n, head, text, tone in rows:
        x1, x2 = (894, 204) if way == 'left' else (204, 894)
        s.line(x1, y, x2, y, tone, width=3)
        if n:
            s.num(x1 + (-32 if way == 'left' else 32), y, n)
        wide = {'Send:': 70, 'Receive:': 100, 'Send back:': 126, 'Answer:': 94}[head]
        s.text(268, y - 14, head, 23, True, 'start', 'teal')
        s.text(268 + wide, y - 14, text, 23, anchor='start')
    s.num(1013, 270, 3)
    return s.out()


@fig('s5-loop', wide=True)
def s5_loop():
    s = Big('The agent loop: reason, act, observe, with two exits')
    strip(s, 'model', 'search', 'own')
    s.card(414, 122, 300, 94, 'Reason', ['which tool, or can I answer?'], 'dark', 29, 21)
    s.card(664, 330, 300, 98, 'Act', ['your code runs the tool'], 'alt', 29, 22)
    s.card(164, 330, 300, 98, 'Observe', ['the model reads the result'], 'alt', 29, 22)
    s.path('M660,218 C750,234 810,270 814,324', 'teal', width=4)
    s.line(660, 379, 470, 379, 'teal', width=4)
    s.path('M314,326 C318,272 380,236 468,219', 'teal', width=4)
    s.text(564, 290, 'one step', 24, True, tone='teal')
    s.card(884, 122, 244, 94, 'Answer is ready', ['goes to the app'], 'amber', 25, 21)
    s.card(0, 122, 244, 94, 'Limit reached', ['"A person will help you"'], 'warm', 25, 21)
    s.line(716, 173, 880, 173, width=3)
    s.text(790, 155, 'no tool call', 21)
    s.line(412, 173, 248, 173, 'coral', width=3)
    s.text(338, 155, 'after 6 steps', 21)
    return s.out()


# ------------------------------------------------------------------ Part 2: other ways to build an agent

@fig('a5-rag', wide=True)
def a5_rag():
    s = Big('Agentic RAG: the model decides if it searches, with which words, and if it searches again')
    s.request('Can I bring my puppy, and where can my guests park?')
    s.loop()
    for i, (a, b) in enumerate([('Search, or answer?', 'here: search'), ('With which words?', '"dogs", then "guest parking"'), ('Search again?', 'yes, one answer is missing')]):
        y = 72 + i * 104
        s.card(0, y, 316, 84, a, [b], 'amber', 23, 20)
        s.line(318, y + 42, 364, y + 42, 'teal', head=False, width=3)
    s.line(364, 113, 364, 323, 'teal', head=False, width=3)
    s.line(364, 131, 432, 131, 'teal', head=False, width=3)
    s.card(812, 90, 316, 82, 'Answer', ['with its sources'], '', 24, 20)
    s.line(697, 131, 808, 131, width=3)
    s.card(812, 268, 316, 82, 'Index', ['the chunks of your documents'], '', 24, 20)
    s.line(697, 296, 808, 296, width=3)
    s.line(809, 324, 698, 324, width=3)
    s.text(970, 384, 'search is one of the tools', 22, True, tone='teal')
    return s.out()


def mini(s, x, y):
    """A tiny model + tools loop, in the same two colours."""
    s.add(f'<rect x="{x}" y="{y}" width="34" height="20" rx="5" style="fill:var(--ink)"/>')
    s.add(f'<rect x="{x}" y="{y + 36}" width="34" height="20" rx="5" style="fill:#e9f7f1;stroke:var(--teal);stroke-width:2"/>')
    s.add(f'<path d="M{x + 11},{y + 21} V{y + 34} M{x + 23},{y + 35} V{y + 22}" style="stroke:var(--teal);stroke-width:3"/>')


@fig('a5-research', wide=True)
def a5_research():
    s = Big('Deep research: a lead agent plans, subagents search at the same time, a last step adds the citations')
    s.request('Compare how solar power started in Saudi Arabia, Spain and India.')
    s.loop()
    s.text(564, 398, 'Lead agent', 25, True, tone='teal')
    s.text(564, 424, 'joins the results, or starts a new round', 20)
    s.card(0, 90, 300, 82, 'Plan', ['the lead agent saves it'], 'amber', 25, 21)
    s.line(431, 131, 304, 131, width=3)
    s.card(0, 218, 300, 82, 'Citations', ['a last step adds the sources'], 'amber', 25, 21)
    s.card(0, 346, 300, 82, 'Report', ['every claim has a source'], '', 25, 21)
    s.line(412, 259, 304, 259, width=3)
    s.text(364, 246, 'enough', 20)
    s.line(150, 303, 150, 342, width=3)
    for i, name in enumerate(['Saudi Arabia', 'Spain', 'India']):
        y = 58 + i * 125
        s.rect(812, y, 316, 116, 'alt')
        mini(s, 828, y + 30)
        s.text(878, y + 35, 'Subagent: ' + name, 21, True, 'start')
        s.text(878, y + 65, 'searches the web', 21, anchor='start')
        s.text(878, y + 94, 'own context window', 21, anchor='start')
        s.add(f'<line class="dg-line dg-line--teal" x1="718" y1="{166 + i * 62}" x2="807" y2="{y + 58}" style="stroke-width:3" marker-start="url(#{s.mid})" marker-end="url(#{s.mid})"/>')
    return s.out()


@fig('a5-coding', wide=True)
def a5_coding():
    s = Big('A coding agent reads, changes, tests and reads the error inside a sandbox, and a person approves risky actions')
    s.request('The date filter crashes when the field is empty. Please repair it.')
    s.loop()
    s.rect(764, 58, 364, 372, 'none', 18, dash=True)
    s.text(946, 88, 'Sandbox: a closed area', 23, True, tone='teal')
    for x, y, t, tone in ((778, 104, 'Read\nfiles', 'alt'), (970, 104, 'Change\nfiles', 'alt'), (970, 262, 'Run the\ntests', 'amber'), (778, 262, 'Read the\nerror', 'warm')):
        s.card(x, y, 144, 92, t, [], tone, 25)
    s.line(924, 150, 967, 150, width=3)
    s.line(1042, 198, 1042, 258, width=3)
    s.line(968, 308, 925, 308, width=3)
    s.line(850, 260, 850, 200, 'coral', width=3)
    s.text(864, 238, 'again', 23, True, 'start', 'coral')
    s.text(946, 400, 'until the tests pass', 23, True)
    s.line(697, 309, 760, 309, 'teal', width=3)
    s.card(0, 90, 300, 82, 'The change is ready', ['you read it, then use it'], '', 24, 21)
    s.line(431, 131, 304, 131, width=3)
    s.text(356, 118, 'tests pass', 20, True)
    s.card(0, 258, 300, 102, 'A person approves', ['delete, publish,', 'open a new website'], 'amber', 24, 21)
    s.line(431, 298, 304, 298, 'coral', width=3)
    s.line(303, 326, 430, 326, 'teal', width=3)
    s.text(360, 285, 'risky?', 20, True, tone='coral')
    s.text(360, 353, 'yes / no', 20, True, tone='teal')
    return s.out()


@fig('a5-deep', wide=True)
def a5_deep():
    s = Big('A deep agent: the loop in the middle, and seven helpers around it')
    s.request('Read these 40 contracts and write a report about the risks.')
    s.loop()
    left = [('To-do list', 'the plan, with done and open'), ('Files', 'long results, out of the messages'), ('Skills', 'instructions, loaded when needed')]
    right = [('Subagents', 'a part of the job, own window'), ('Memory', 'facts for the next session'), ('Summarization', 'old messages become short')]
    for i in range(3):
        y = 56 + i * 106
        s.card(0, y, 334, 92, left[i][0], [left[i][1]], 'amber', 25, 21)
        s.card(794, y, 334, 92, right[i][0], [right[i][1]], 'amber', 25, 21)
        s.line(336, y + 46, 412, 156 + i * 64, 'teal', head=False, width=3)
        s.line(792, y + 46, 716, 156 + i * 64, 'teal', head=False, width=3)
    s.line(564, 368, 564, 380, 'teal', head=False, width=3)
    s.card(354, 380, 420, 50, 'Approval by a person', [], 'amber', 25)
    return s.out()


@fig('a5-computer', wide=True)
def a5_computer():
    s = Big('A computer-use agent looks at a screenshot, clicks or types, and looks again')
    s.request('Book the small meeting room for Sunday at 10:00.')
    s.loop()
    s.rect(836, 58, 292, 344, 'none', 18, dash=True)
    s.text(982, 388, 'a separate computer', 23, True, tone='teal')
    s.rect(850, 74, 264, 274, '', 12)
    s.add('<rect x="850" y="74" width="264" height="34" rx="12" style="fill:var(--ink)"/>')
    for i, c in enumerate(('var(--coral)', 'var(--amber)', 'var(--teal-bright)')):
        s.add(f'<circle cx="{870 + i * 20}" cy="91" r="6" style="fill:{c}"/>')
    s.text(870, 148, 'Meeting rooms', 24, True, 'start')
    s.rect(870, 168, 224, 46, 'grey', 6)
    s.text(884, 199, 'Sunday, 10:00', 22, anchor='start')
    s.add('<rect x="870" y="236" width="130" height="50" rx="8" style="fill:var(--teal)"/>')
    s.text(935, 269, 'Book', 24, True, tone='light')
    s.add('<path d="M980,272 l0,38 l10,-9 l8,18 l9,-4 l-8,-17 l14,-1 z" style="fill:#fff;stroke:var(--ink);stroke-width:2.5"/>')
    s.line(697, 296, 832, 296, 'teal', width=3)
    s.text(770, 280, 'click, type', 21, True, tone='teal')
    s.line(833, 326, 698, 326, width=3)
    s.text(774, 354, 'screenshot', 21, True)
    s.card(0, 90, 300, 82, 'Done', ['the room is booked'], '', 25, 21)
    s.line(431, 131, 304, 131, width=3)
    s.card(0, 258, 300, 102, 'A person confirms', ['before it pays, sends', 'or deletes'], 'amber', 24, 21)
    s.line(431, 298, 304, 298, 'coral', width=3)
    s.line(303, 326, 430, 326, 'teal', width=3)
    s.text(360, 285, 'risky?', 20, True, tone='coral')
    s.text(360, 353, 'yes / no', 20, True, tone='teal')
    return s.out()


@fig('a5-voice', wide=True)
def a5_voice():
    s = Big('Two kinds of voice agent: chained, and speech-to-speech')
    s.request('Hello, is my order on the way? The number is 4 1 7.')
    for y, name, model, size in ((50, 'Chained', 'Model', 26), (244, 'Speech-to-speech', 'Model: hears, speaks', 24)):
        s.rect(0, y, W, 186, 'none', 16, dash=True)
        s.text(18, y + 34, name, 25, True, 'start', 'teal')
        s.add(f'<rect x="414" y="{y + 8}" width="300" height="170" rx="18" style="fill:#d5f1e6"/>')
        s.card(434, y + 18, 260, 54, model, [], 'dark', size)
        s.card(434, y + 114, 260, 54, 'Tools', [], 'alt', 26)
        s.line(536, y + 74, 536, y + 111, 'teal', width=3)
        s.line(592, y + 113, 592, y + 76, 'teal', width=3)
        s.card(18, y + 58, 120, 76, 'You\nspeak', [], 'grey', 23)
        s.card(990, y + 58, 120, 76, 'You\nhear', [], 'grey', 23)
    s.card(200, 108, 160, 76, 'Speech\nto text', [], 'amber', 24)
    s.card(768, 108, 160, 76, 'Text to\nspeech', [], 'amber', 24)
    for x1, x2 in ((140, 197), (362, 411), (716, 765), (930, 987)):
        s.line(x1, 146, x2, 146, width=3)
    s.line(140, 340, 411, 340, width=3)
    s.line(716, 340, 987, 340, width=3)
    s.text(275, 326, 'sound', 22)
    s.text(851, 326, 'sound', 22)
    s.text(280, 216, 'text between the steps', 21)
    return s.out()


@fig('a5-six', wide=True)
def a5_six():
    s = Big('Six kinds of agent side by side. The loop of model and tools is the same in each')
    kinds = [('Agentic RAG', 'one search is not enough'), ('Deep research', 'you need many sources'), ('Coding agent', 'tests can check the result'),
             ('Deep agent', 'the job has very many steps'), ('Computer use', 'the app has only a screen'), ('Voice agent', 'people want to speak')]
    for i, (name, when) in enumerate(kinds):
        x, y = (i % 3) * 382, (i // 3) * 220
        s.rect(x, y + 1, 364, 210, '', 14)
        s.text(x + 182, y + 32, name, 26, True)
        cx, cy = x + 182, y + 96
        s.add(f'<rect x="{cx - 58}" y="{cy - 50}" width="116" height="100" rx="12" style="fill:#d5f1e6"/>')
        s.add(f'<rect x="{cx - 46}" y="{cy - 42}" width="92" height="32" rx="6" style="fill:var(--ink)"/>')
        s.add(f'<rect x="{cx - 46}" y="{cy + 10}" width="92" height="32" rx="6" style="fill:#e9f7f1;stroke:var(--teal);stroke-width:2"/>')
        s.line(cx - 14, cy - 9, cx - 14, cy + 7, 'teal', head=False, width=3)
        s.line(cx + 14, cy + 9, cx + 14, cy - 7, 'teal', head=False, width=3)

        def g(gx, gy, w, h, r=6):
            s.rect(cx + gx, cy + gy, w, h, 'grey', r)

        def ln(x1, y1, x2, y2, head=False):
            s.line(cx + x1, cy + y1, cx + x2, cy + y2, head=head)
        if i == 0:                                        # the index, a pile of chunks
            for k in range(3):
                g(96, 4 + k * 15, 56, 12, 3)
            ln(60, 24, 93, 24)
        elif i == 1:                                      # three subagents
            for k in range(3):
                g(104, -46 + k * 34, 50, 24)
                ln(60, 0, 102, -34 + k * 34)
            g(-154, -14, 56, 28)
            ln(-60, 0, -96, 0)
        elif i == 2:                                      # files and tests, in a circle
            for gx, gy in ((88, -44), (128, -44), (88, 14), (128, 14)):
                g(gx, gy, 30, 28)
            ln(60, 0, 80, 0)
            s.path(f'M{cx + 103},{cy + 12} V{cy - 12} M{cx + 143},{cy - 14} V{cy + 10}', head=False)
        elif i == 3:                                      # helpers all around
            for k in range(3):
                g(-150, -46 + k * 34, 52, 24)
                g(98, -46 + k * 34, 52, 24)
                ln(-97, -34 + k * 34, -60, -20 + k * 20)
                ln(97, -34 + k * 34, 60, -20 + k * 20)
        elif i == 4:                                      # a screen
            g(88, -40, 74, 54)
            g(112, 14, 26, 14, 2)
            ln(60, -14, 86, -14)
        else:                                             # sound in, sound out
            for k, hh in enumerate((14, 34, 50, 26, 12)):
                g(-150 + k * 15, -hh / 2, 8, hh, 4)
                g(82 + k * 15, -hh / 2, 8, hh, 4)
        s.text(x + 182, y + 172, 'Use it when', 20)
        s.text(x + 182, y + 199, when, 23, True, tone='teal')
    return s.out()


@fig('a5-tree', wide=True)
def a5_tree():
    s = Big('A decision tree that starts with the simplest solution')
    qs = [('Is one good\nprompt enough?', 'One model call', ['sort a message,', 'write a summary']),
          ('Are the steps\nalways the same?', 'Workflow', ['fixed steps,', 'your code decides']),
          ('Are a few tools\nenough?', 'One agent\nwith tools', ['also: agentic RAG'])]
    for i, (q, name, lines) in enumerate(qs):
        x = i * 298
        s.card(x, 2, 236, 104, q, [], '', 25)
        s.line(x + 238, 54, x + 294, 54, 'coral', width=3)
        s.text(x + 263, 40, 'no', 23, True, tone='coral')
        s.line(x + 118, 108, x + 118, 184, 'teal', width=3)
        s.text(x + 132, 152, 'yes', 23, True, 'start', 'teal')
        s.card(x, 188, 236, 136, name, lines, 'dark' if i == 2 else 'alt', 27, 22)
    s.card(894, 2, 234, 322, 'One of the\nother kinds', ['deep research', 'coding agent', 'deep agent', 'computer use', 'voice agent'], 'amber', 27, 23)
    s.path('M714,368 V328', 'coral', width=3)
    s.rect(370, 370, 758, 60, 'warm', 12)
    s.text(749, 409, 'Most projects here: one agent with tools and document search', 25, True)
    return s.out()
