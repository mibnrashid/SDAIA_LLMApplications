"""Day 2 figures. Replies are real: gemini-3.5-flash-lite, 26 and 27 Dec 2026. Scores: gemini-embedding-001 on our 43 rules."""
from . import fig
from .kit import (Svg, chat, cols, grid, hbars, panel, stack, table)

RULE13 = 'Every undergraduate must register for at least **13** credit hours each term.'
RULE12 = 'A student in good standing registers for at least **12** credit hours in a regular semester.'


@fig('sofar', wide=True)
def sofar():
    s = Svg(940, 250, 'Yesterday the ends, today the middle')
    s.box(5, 60, 210, 120, 'A messy message', 'becomes a form\nwith fields', 'alt', 20)
    s.box(725, 60, 210, 120, 'A reply', 'in one or two\nsentences', 'alt', 20)
    s.rect(275, 40, 390, 160, 'warm', 14, dash=True)
    s.text(470, 92, 'the right rule', 24, True, tone='coral')
    s.text(470, 124, 'found, current, and named\nin the answer', 18)
    s.line(219, 120, 270, 120)
    s.line(669, 120, 720, 120)
    s.text(110, 214, 'Sunday, Lab 1B', 17, tone='muted')
    s.text(830, 214, 'Sunday, Lab 1A', 17, tone='muted')
    s.text(470, 232, 'today', 19, True, tone='coral')
    return s.out()


@fig('twelve', wide=True)
def twelve():
    return stack(chat([('user', 'What is the minimum number of credits per semester at KFUPM? Answer with a number.')]),
                 cols(panel('Gemini 3.5 Flash-Lite, five times', '[[12]]   [[12]]   [[12]]   [[12]]   [[12]]', 'bad'),
                      panel('Claude Haiku 5.5, five times', '[[12]]   [[12]]   [[12]]   [[12]]   [[12]]', 'bad')),
                 panel('the registrar\'s page today', RULE13.replace('**13**', '{{13}}'), 'good'))


@fig('old-rule', wide=True)
def old_rule():
    s = Svg(940, 290, 'The old rule and the new rule are both on public pages')
    s.box(20, 20, 330, 96, 'Bulletin page', '"at least 12 credit hours"', 'warm', 20)
    s.box(20, 170, 330, 96, 'Registrar page', '"at least 13 credit hours"', 'alt', 20)
    s.line(355, 68, 470, 118)
    s.line(355, 218, 470, 168, dash=True)
    s.box(476, 88, 180, 110, 'Model', 'read the web\nonce, long ago', 'dark', 20)
    s.line(660, 143, 724, 143)
    s.box(730, 88, 200, 110, '"12"', 'every time, and\nwithout a doubt', 'warm', 24)
    s.text(415, 262, 'both pages are online today', 18, True, tone='muted', anchor='start')
    return s.out()


@fig('invented', wide=True)
def invented():
    return stack(chat([('user', 'What time does the library close on Friday?'), ('model', 'The KFUPM library closes at [[9:00 PM]] on Fridays.'),
                       ('user', 'How much is the parking fine on campus?'), ('model', 'At KFUPM, parking fines typically range from [[50 to 300 Saudi Riyals]], depending on the specific violation (such as parking in a reserved faculty spot, a disabled zone, or without a valid permit).'),
                       ('user', 'How much is the monthly student allowance?'), ('model', 'At KFUPM, the monthly student allowance is [[1,000 SAR]] for Saudi students and varies ...')]))


@fig('three-ways', wide=True)
def three_ways():
    s = Svg(940, 330, 'Paste everything, search first, or train the model')
    rows = [('Paste everything', 'the whole book, every time'), ('Search first (RAG)', 'only the right pages'), ('Fine-tune', 'train on examples, before')]
    for i, (t, d) in enumerate(rows):
        y = 8 + i * 110
        s.text(5, y + 40, t, 20, True, 'start')
        s.text(5, y + 66, d, 17, anchor='start', tone='muted')
        n = 14 if i == 0 else 3 if i == 1 else 0
        for k in range(14):
            if i < 2:
                s.fill(300 + k * 17, y + 18, 13, 62, 'teal' if (i == 0 or k in (3, 8, 9)) else 'muted', 3, 1 if (i == 0 or k in (3, 8, 9)) else .3)
        if i < 2:
            s.line(545, y + 49, 612, y + 49)
            s.text(578, y + 38, ['all', '3'][i], 17, True, tone='teal')
        else:
            s.text(420, y + 44, 'thousands of solved examples', 17, True)
            s.path(f'M420,{y + 54} L420,{y + 78} L700,{y + 78} L700,{y + 88}', 'coral', head=False, dash=True)
        s.box(620, y + 10, 160, 78, 'Model', 'unchanged' if i < 2 else 'changed', 'dark' if i < 2 else 'warm', 20)
        s.line(784, y + 49, 820, y + 49)
        s.text(826, y + 44, ['can name', 'names'][i] if i < 2 else 'no source', 17, True, 'start', 'teal' if i < 2 else 'coral')
        if i < 2:
            s.text(826, y + 66, 'its source', 17, True, 'start', 'teal')
    return s.out()


# ------------------------------------------------------------------ Act 2

@fig('only-context', wide=True)
def only_context():
    q = 'I graduate this term and only have 6 credits left. Do I have to register for 13?'
    return stack(chat([('user', q)]),
                 cols(stack(panel('in the window: one rule', '[load-registrar.1] ' + RULE13, 'warn'), panel('answer, 3 of 3 tries', '[[Yes]], every undergraduate must register for at least 13 credit hours each term.', 'bad')),
                      stack(panel('in the window: the same rule and the next one', '[load-registrar.1] ' + RULE13 + '\n[load-registrar.2] {{A student who is expected to graduate that term and has fewer than 13 credit hours left does not have to reach the minimum.}}', 'warn'),
                            panel('answer, 3 of 3 tries', '{{No}}, you do not have to register for 13 credit hours because students expected to graduate ... are exempt from the minimum.', 'good'))))


@fig('fills', wide=True)
def fills():
    s = Svg(940, 250, 'One real request, drawn to size')
    parts = [('instructions', 266, 'amber'), ('four rules, with their ids', 580, 'alt'), ('?', 38, 'warm')]
    total, x = sum(p[1] for p in parts), 10
    for t, n, tone in parts:
        w = 920 * n / total
        s.rect(x, 70, w - 4, 90, tone, 8)
        if n > 100:
            s.text(x + w / 2, 122, t, 20, True)
            s.text(x + w / 2, 190, f'{n} characters', 17, tone='muted')
        else:
            s.path(f'M{x + w / 2},66 L{x + w / 2},46', 'coral', head=False)
            s.text(x + w - 4, 36, 'the question: "How many credits can I take in summer?"', 18, True, 'end', 'coral')
            s.text(x + w - 4, 190, '38', 17, anchor='end', tone='muted')
        x += w
    s.text(470, 232, '236 tokens in, and about 10 of them were written by the student', 19, True)
    return s.out()


@fig('middle')
def middle():
    s = Svg(640, 400, 'Accuracy is high when the answer is in the first or last document, low in the middle')
    s.line(70, 330, 620, 330, head=False)
    s.line(70, 330, 70, 30, head=False)
    s.path('M95,70 C210,190 270,290 365,290 C450,290 530,230 600,130', 'teal', head=False, width=6)
    s.line(70, 252, 620, 252, 'coral', head=False, dash=True, width=3)
    s.text(84, 244, 'no documents\nat all: 56%', 17, True, 'start', 'coral')
    s.text(122, 72, 'found', 20, True, 'start', 'teal')
    s.text(365, 318, 'below the line', 18, True, tone='coral')
    s.text(95, 358, 'first', 18)
    s.text(345, 358, 'place of the document with the answer', 18)
    s.text(600, 358, 'last', 18)
    s.text(30, 180, 'right\nanswers', 17, tone='muted')
    return s.out()


@fig('three-six', wide=True)
def three_six():
    return stack(chat([('user', 'What is the minimum load?')]),
                 cols(stack(panel('3 sections', '{{load-bulletin.1}}\nload-bulletin.6\nload-registrar.2', 'warn', True), panel('answer', 'A student in good standing registers for at least [[12]] credit hours in a regular semester.\nSource: load-bulletin.1', 'bad')),
                      stack(panel('6 sections', '{{load-bulletin.1}}   load-bulletin.6\nload-registrar.2   {{load-registrar.1}}\nload-bulletin.5   change-major.2', 'warn', True), panel('answer', 'A student in good standing registers for at least [[12]] credit hours in a regular semester, while undergraduate registrars must register for at least [[13]] credit hours each term.', 'bad'))))


@fig('four-moves', wide=True)
def four_moves():
    s = Svg(940, 320, 'Write, select, compress, isolate')
    names = [('Write it down', 'keep facts outside'), ('Select', 'bring 4, not 400'), ('Compress', '40 lines into 8'), ('Isolate', 'a second call reads')]
    for i, (t, d) in enumerate(names):
        x = 10 + i * 235
        s.rect(x, 10, 215, 300, 'none', 14)
        s.text(x + 108, 254, t, 21, True)
        s.text(x + 108, 282, d, 17, tone='muted')
        if i == 0:
            s.rect(x + 20, 40, 70, 160, 'dark', 8)
            s.line(x + 94, 90, x + 122, 90)
            s.line(x + 122, 150, x + 96, 150, 'teal')
            s.rect(x + 126, 60, 74, 120, 'amber', 8)
            s.text(x + 163, 108, 'gpa\n3.4', 18, True)
        elif i == 1:
            for r in range(5):
                for c in range(6):
                    on = (r, c) in ((0, 2), (2, 4), (3, 1), (4, 3))
                    s.fill(x + 26 + c * 28, 44 + r * 33, 22, 26, 'teal' if on else 'muted', 4, 1 if on else .3)
        elif i == 2:
            for r in range(9):
                s.fill(x + 24, 44 + r * 18, 76, 10, 'muted', 3, .45)
            s.line(x + 106, 122, x + 128, 122)
            for r in range(3):
                s.fill(x + 134, 100 + r * 18, 62, 10, 'teal', 3)
        else:
            s.rect(x + 18, 44, 84, 156, 'dark', 8)
            s.rect(x + 122, 44, 78, 100, 'grey', 8, dash=True)
            s.text(x + 161, 88, '30\npages', 17, True)
            s.path(f'M{x + 161},148 L{x + 161},182 L{x + 108},182', 'teal')
            s.text(x + 150, 204, '2 lines', 17, True, tone='teal')
    return s.out()


@fig('isolate', wide=True)
def isolate():
    s = Svg(940, 290, 'A second call reads the long document')
    s.rect(10, 20, 400, 250, 'none', 14, dash=True)
    s.text(210, 48, 'the conversation', 19, True)
    s.box(30, 66, 360, 50, '... 12 earlier messages ...', '', 'grey', 17)
    s.box(30, 126, 360, 50, '"What does the contract say about delays?"', '', 'amber', 17)
    s.box(30, 206, 360, 50, '"30 days, then 2% a week. Page 14."', '', 'alt', 17)
    s.rect(560, 20, 370, 250, 'none', 14, dash=True)
    s.text(745, 48, 'a separate call, its own window', 19, True)
    s.box(580, 66, 330, 120, '30 pages', 'the whole contract', 'grey', 20)
    s.box(580, 196, 330, 60, 'one complete question', '', 'amber', 17)
    s.path('M394,151 L480,151 L480,214 L574,214')
    s.path('M574,240 L396,240', 'teal')
    s.text(484, 134, 'ask', 17, True)
    s.text(484, 264, 'two lines back', 17, True, tone='teal')
    return s.out()


@fig('order', wide=True)
def order():
    s = Svg(940, 250, 'Two requests that share their beginning')
    parts = [('instructions', 210, 'alt'), ('rules', 270, 'alt'), ('this conversation', 190, 'grey'), ('question', 150, 'warm')]
    for r in range(2):
        x, y = 110, 40 + r * 96
        s.text(55, y + 42, f'request {r + 1}', 18, True)
        for t, w, tone in parts:
            s.box(x, y, w - 6, 70, t, '', tone, 18)
            x += w
    s.path('M112,222 L112,234 L584,234 L584,222', 'teal', head=False, width=3)
    s.text(348, 28, 'the same from the first token on: can be reused', 18, True, tone='teal')
    s.text(760, 28, 'new every time', 18, True, tone='coral')
    s.line(588, 14, 588, 240, 'coral', head=False, dash=True)
    return s.out()


# ------------------------------------------------------------------ Act 3

@fig('carries', wide=True)
def carries():
    s = Svg(940, 290, 'Each request repeats the whole conversation')
    for r in range(4):
        y = 14 + r * 68
        s.text(70, y + 34, f'message {r + 1}', 18, True)
        for k in range(r + 1):
            new = k == r
            s.rect(140 + k * 180, y, 172, 54, 'alt' if new else 'grey', 8)
            s.text(226 + k * 180, y + 33, 'new' if new else f'sent {r - k + 1} times', 17, new, tone='' if new else 'muted')
    s.text(800, 40, 'the student types\none short line', 17, tone='teal', bold=True)
    s.text(872, 252, '...', 24, True, tone='muted')
    return s.out()


FULL = [49, 135, 194, 251, 309, 367, 421, 481, 545, 611]
LAST2 = [49, 131, 193, 141, 145, 147, 137, 130, 132, 153]


@fig('growth', wide=True)
def growth():
    s = Svg(940, 330, 'Input tokens of ten turns, with the full history and with the last two turns')
    s.line(40, 280, 930, 280, head=False)
    for i, (a, b) in enumerate(zip(FULL, LAST2)):
        x = 52 + i * 88
        ha, hb = a * .38, b * .38
        s.fill(x, 280 - ha, 36, ha, 'teal', 4)
        s.fill(x + 38, 280 - hb, 36, hb, 'amber', 4)
        s.text(x + 18, 272 - ha, a, 17, True)
        if i > 2:
            s.text(x + 58, 272 - hb, b, 16, tone='muted')
        s.text(x + 37, 304, i + 1, 17)
    s.fill(60, 22, 20, 20, 'teal', 4)
    s.text(90, 39, 'everything again: 3,363 tokens together', 18, True, 'start')
    s.fill(60, 54, 20, 20, 'amber', 4)
    s.text(90, 71, 'only the last two turns: 1,358', 18, True, 'start')
    s.text(490, 326, 'turn', 17, tone='muted')
    return s.out()


@fig('forgot', wide=True)
def forgot():
    q = 'OK, last question: which course did I say I want to take, and on which day do I work?'
    return stack(chat([('user', q)]),
                 cols(panel('everything was sent', 'You said you want to take {{SWE 363}}, and you work on {{Thursdays}}. Good luck with your preparation and your upcoming term!', 'good'),
                      panel('only the last two turns were sent', "[[You haven't mentioned]] which course you want to take or which day you work yet! Let me know, and we can factor that into your schedule.", 'bad')))


@fig('summaries', wide=True)
def summaries():
    return stack(panel('the student wrote', 'I want SWE 363, and I {{do not want}} ICS 353 this term.', 'warn'),
                 cols(panel('summary 1', '... wants SWE 363, {{does not want}} ICS 353, and is inquiring about taking 21 credits via e-petition.', 'good'),
                      panel('summary 3', '... wants SWE 363, [[must avoid]] ICS 353 and Thursday classes, and is inquiring about taking 21 credits.', 'bad'),
                      panel('summary 5', '... wants SWE 363, [[must avoid]] ICS 353 and Thursday classes due to work, and is inquiring ...', 'bad')))


@fig('sessions', wide=True)
def sessions():
    s = Svg(940, 304, 'The login opens one drawer')
    s.box(10, 30, 210, 90, 'Login', 'student D-001', 'alt', 20)
    s.box(10, 180, 210, 90, 'Chat', '"hi, I am Sara"', 'warm', 20)
    s.line(225, 75, 400, 75, 'teal', width=4)
    s.text(312, 60, 'opens', 18, True, tone='teal')
    s.line(225, 225, 330, 165, 'coral', head=False, dash=True)
    s.cross(346, 156, 12)
    s.text(232, 292, 'a sentence is not a key', 18, True, tone='coral', anchor='start')
    for i, (n, d) in enumerate((('D-001', 'gpa 3.4, works Thursday'), ('D-002', 'closed'), ('D-003', 'closed'))):
        s.box(410, 34 + i * 82, 250, 68, n, d, 'amber' if not i else 'grey', 19)
    s.line(666, 68, 716, 68)
    s.box(722, 24, 208, 90, 'Model', 'sees one drawer', 'dark', 20)
    return s.out()


# ------------------------------------------------------------------ Act 4

@fig('rag', wide=True)
def rag():
    s = Svg(940, 330, 'Prepare the documents once, answer many times')
    top = [('Page', 'as published'), ('Clean text', 'no menus'), ('Pieces', 'one rule each'), ('Position', 'of each piece')]
    for i, (t, d) in enumerate(top):
        s.box(130 + i * 150, 14, 126, 82, t, d, 'grey', 18)
        if i:
            s.line(130 + i * 150 - 22, 55, 130 + i * 150 - 3, 55)
    s.box(745, 60, 185, 210, 'The store', '43 pieces with\nid, source, date\nand position', 'amber', 20)
    s.line(710, 55, 740, 90)
    s.text(60, 48, 'once', 20, True, tone='muted')
    s.text(60, 72, 'per document', 16, tone='muted')
    bot = [('Question', 'from a student', 'warm'), ('Its position', 'on the same map', ''), ('4 nearest', 'pieces', ''), ('Model', 'writes from them', 'dark'), ('Answer', 'with a source', 'alt')]
    xs = [10, 160, 310, 460, 605]
    for (t, d, tone), x in zip(bot, xs):
        s.box(x, 220, 126, 86, t, d, tone, 18)
    for x in (138, 288, 438, 588):
        s.line(x, 263, x + 19, 263)
    s.path('M740,200 L373,200 L373,216', 'teal', width=3)
    s.text(560, 188, 'which pieces are near?', 17, True, tone='teal')
    s.text(10, 200, 'for every question', 18, True, 'start', 'coral')
    return s.out()


@fig('webpage', wide=True)
def webpage():
    return cols(panel('the page, as a program sees it', 'Home  About  Admissions  Exams  Library  Contact\nWe use cookies to improve your experience. [Accept]\nYou are here: Home > Students > Registration\n{{Confirming your registration. Students who do not confirm by the deadline are dropped from all registered courses.}}\nRelated links: Exams | Calendar | Forms | News\nShare this page   Print   Was this page helpful?\n© 2026   Privacy   Sitemap   Exams archive', 'bad'),
                stack(panel('what belongs in the search', '**Confirming your registration**\nStudents who do not confirm by the deadline are dropped from all registered courses.', 'good'),
                      panel('a search for "exam"', 'finds this page three times, and it says nothing about exams', 'warn')), widths='1.35fr 1fr')


@fig('table-head', wide=True)
def table_head():
    return cols(stack(panel('the piece, cut after the first line of the table', 'SWE 363 | 12 | 40\nICS 202 | 30 | 30\nMATH 208 | 25 | 35', 'warn', True),
                      panel('three replies', 'There are [[40]] seats left in SWE 363.\nThere are 28 seats left in SWE 363.\nThere are [[40]] seats left in SWE 363.', 'bad')),
                stack(panel('the same piece with its head', '{{course | registered | capacity}}\nSWE 363 | 12 | 40\nICS 202 | 30 | 30 ...', 'warn', True),
                      panel('three replies', 'There are {{28}} seats left in SWE 363.\nThere are {{28}} seats left in SWE 363.\nThere are {{28}} seats left in SWE 363.', 'good')))


@fig('whole-or-piece', wide=True)
def whole_or_piece():
    rules = [('Minimum load', '12'), ('Taking up to 21 credits', '21'), ('Summer', '8'), ('Warning or probation', '15 and 7'), ('Last semester', '20 and 9'), ('Maximum load', '19')]
    s = Svg(940, 330, 'One file with six rules, stored whole or in six pieces')
    s.text(150, 30, 'one piece', 20, True, tone='coral')
    s.rect(20, 46, 260, 270, 'warm', 12)
    s.text(790, 30, 'six pieces', 20, True, tone='teal')
    for i, (t, n) in enumerate(rules):
        s.text(150, 82 + i * 42, f'{t}: {n}', 17)
        on = i == 2
        s.rect(650, 46 + i * 46, 280, 38, 'alt' if on else 'grey', 8)
        s.text(790, 71 + i * 46, f'{t}: {n}', 17, on)
    s.box(365, 130, 210, 80, '"How many credits\nin summer?"', '', 'amber', 18)
    s.line(362, 170, 286, 170, 'coral')
    s.line(578, 162, 645, 158, 'teal', width=3)
    s.text(470, 246, 'left: six answers arrive', 17, True, tone='coral')
    s.text(470, 272, 'right: one', 17, True, tone='teal')
    return s.out()


@fig('exception', wide=True)
def exception():
    return cols(stack(panel('piece 1', RULE13, 'warn'), panel('piece 2, not found', 'A student who is expected to graduate that term and has fewer than 13 credit hours left does not have to reach the minimum.', ''),
                      panel('the model reads piece 1', '[[Yes]], every undergraduate must register for at least 13 credit hours each term.  [load-registrar.1]', 'bad')),
                stack(panel('both arrive', RULE13 + '\nA student who is expected to graduate that term and has fewer than 13 credit hours left does not have to reach the minimum.', 'warn'),
                      panel('the model reads both', '{{No}}, you do not have to register for 13 credit hours because you are expected to graduate this term and have fewer than 13 credit hours left.  [load-registrar.2]', 'good')))


# ------------------------------------------------------------------ Act 5

@fig('shared', wide=True)
def shared():
    return stack(panel('the question', 'What is the minimum number of credits I must register?', 'warn'),
                 cols(panel('waitlist.1: 6 shared words, first place', 'How it works. A full lecture section may have a waitlist with a limited [[number]] [[of]] places. When a seat opens, [[the]] next student gets an email and [[must]] [[register]] within the time stated in it. After that the place [[is]] lost.', 'bad'),
                      panel('load-registrar.1: 3 shared words', '{{Minimum}} credit hours. Every undergraduate {{must}} {{register}} for at least 13 credit hours each term.', 'good'), widths='1.25fr 1fr'))


@fig('positions')
def positions():
    s = Svg(640, 420, 'Sentences as positions on a map')
    s.rect(5, 5, 630, 410, 'none', 16)
    pts = [(130, 110, 'Can I drop out of a class?', 'coral', 'start'), (250, 190, 'Withdrawing from a course', 'teal', 'start'), (120, 60, 'أريد أن أحذف مادة', 'teal', 'start'),
           (400, 275, 'Changing your major', 'muted', 'start'), (110, 375, 'The library closes at ten tonight', 'muted', 'start')]
    for x, y, t, c, a in pts:
        s.dot(x, y, 9, c)
        if a == 'middle':
            s.text(x, y - 18, t, 18)
        else:
            rtl = '\u0600' < t[0] < '\u06ff'
            s.text(x + 18 + (0 if not rtl else 0), y + 6, t, 18, c == 'coral', 'end' if rtl else 'start', rtl=rtl)
    s.line(141, 118, 240, 183, 'teal', head=False, width=3)
    s.line(129, 124, 111, 360, head=False, dash=True)
    s.text(172, 172, '0.79', 18, True, tone='teal')
    s.text(86, 262, '0.52', 18, True, tone='muted')
    return s.out()


@fig('pairs', wide=True)
def pairs():
    a = 'I want to drop a course'
    return hbars([(f'{a}  /  Withdrawing from a course', .82, '0.82'), (f'{a}  /  أريد أن أحذف مادة', .71, '0.71  two languages'),
                  ('The bank of the river  /  The bank closed my account', .63, '0.63  one word, two meanings', 'amber'),
                  (f'{a}  /  The library closes at ten tonight', .51, '0.51  nothing shared', 'coral')], top=1.75, width='25em')


@fig('opposites', wide=True)
def opposites():
    return table([['One text', 'The other text', 'Similarity'], ['You may enter the exam', 'You may {{not}} enter the exam', '[[0.88]]'],
                  ['The minimum load is {{12}} credit hours', 'The minimum load is {{13}} credit hours', '[[0.94]]'],
                  ['{{minimum}} load', '{{maximum}} load', '[[0.82]]'], ['I want to {{drop}} a course', 'I want to {{add}} a course', '[[0.76]]']])


@fig('arabic', wide=True)
def arabic():
    return stack(chat([('user', 'متى آخر موعد أعترض على درجتي؟')]),
                 hbars([('exams.3: a grade objection must be sent by the end of week four', .75, '0.75  the right rule'), ('incomplete.2', .64, '0.64', 'grey'), ('incomplete.1', .64, '0.64', 'grey')], top=1.2, width='24em'),
                 panel('the same question in word search', 'every one of the 43 rules gets [[0 points]]', 'bad'))


@fig('sixteen-twenty', wide=True)
def sixteen_twenty():
    miss = {7, 15, 17, 18}
    a = grid([(f'Q{i:02d}', 'bad' if i in miss else 'ok') for i in range(1, 21)], 10)
    b = grid([(f'Q{i:02d}', 'ok') for i in range(1, 21)], 10)
    return cols(stack('<b>By words</b>', a, '<span class="fx-count">16 of 20</span>'), stack('<b>By meaning</b>', b, '<span class="fx-count">20 of 20</span>'), gap='2em')


@fig('orders', wide=True)
def orders():
    return stack(chat([('user', 'where is my order 48650')]),
                 table([['Place', 'By meaning', 'By words'], ['1', 'Order [[48654]]: a lamp, on the way', 'Order {{48650}}'], ['2', 'Order 48650', 'nothing else contains 48650']]))


@fig('hybrid', wide=True)
def hybrid():
    s = Svg(940, 300, 'Two ranked lists with scores on different scales')
    for x, h, rows, tone in ((10, 'by words', [('waitlist.1', '8.18'), ('load-registrar.1', '8.08'), ('attendance.3', '4.76')], 'coral'),
                             (640, 'by meaning', [('load-registrar.1', '0.81'), ('load-bulletin.1', '0.80'), ('load-bulletin.3', '0.72')], 'teal')):
        s.text(x + 145, 30, h, 20, True)
        for i, (n, v) in enumerate(rows):
            on = n == 'load-registrar.1'
            s.rect(x, 50 + i * 74, 290, 60, 'alt' if on else '', 8)
            s.text(x + 16, 86 + i * 74, f'{i + 1}.  {n}', 18, on, 'start')
            s.text(x + 274, 86 + i * 74, v, 18, True, 'end', tone)
    s.text(470, 120, '8.18 + 0.81 = ?', 24, True, tone='coral')
    s.text(470, 160, 'different scales,\nso adding them\nmeans nothing', 18)
    s.text(470, 268, 'the places 1, 2, 3 can be compared', 18, True, tone='teal')
    return s.out()


@fig('merge-worse', wide=True)
def merge_worse():
    return cols(stack(panel('question', 'I missed 25% of my classes without an excuse. What happens?', 'warn'),
                      hbars([('by meaning', 20, '20 of 20'), ('by words', 16, '16 of 20', 'amber'), ('merged', 19, '19 of 20', 'coral')], top=27, width='7em')),
                table([['', 'by meaning', 'by words', 'merged'], ['place of the right rule', '{{1}}', '[[not in the first 20]]', '[[7]]'], ['average (MRR)', '0.95', '0.59', '0.87']]), widths='1fr 1.1fr')


@fig('rerank', wide=True)
def rerank():
    s = Svg(940, 300, 'Many rules, twenty candidates, four pieces')
    for r in range(8):
        for c in range(8):
            s.fill(14 + c * 27, 34 + r * 29, 20, 22, 'muted', 3, .4)
    s.text(118, 290, 'everything', 18, True)
    s.box(268, 90, 150, 96, 'Fast search', 'positions, made\nin advance', '', 18)
    s.line(236, 138, 264, 138)
    s.line(422, 138, 448, 138)
    for r in range(5):
        for c in range(4):
            on = (r, c) in ((0, 1), (1, 3), (3, 0), (4, 2))
            s.fill(456 + c * 30, 58 + r * 33, 23, 26, 'teal' if on else 'amber', 3, 1 if on else .7)
    s.text(514, 290, '20 candidates', 18, True)
    s.line(582, 138, 608, 138)
    s.box(614, 90, 160, 96, 'Careful look', 'question and rule\nread together', 'dark', 18)
    s.line(778, 138, 804, 138)
    for r in range(4):
        s.fill(812, 62 + r * 40, 110, 30, 'teal', 4)
    s.text(867, 290, 'the best 4', 18, True, tone='teal')
    return s.out()


@fig('ghost', wide=True)
def ghost():
    return cols(panel('eight ids went in', 'load-bulletin.5\noverload-registrar.1\nload-bulletin.3\nload-registrar.2\nload-bulletin.6\nload-registrar.1\nload-bulletin.2\nexams.2', '', True),
                panel('nine came back', '{{overload-registrar.1}}\nload-bulletin.5\nload-bulletin.6\nload-bulletin.2\nload-bulletin.3\nload-registrar.1\nload-registrar.2\n[[load-bulletin.9]]\nexams.2', 'warn', True),
                stack(panel('good', 'the rule for graduating students moved from place 2 to place 1', 'good'), panel('bad', 'load-bulletin.9 was not in the list, and it is in no file', 'bad')), widths='1fr 1fr 1.2fr')


@fig('rewrite', wide=True)
def rewrite():
    return cols(stack(chat([('user', 'How many credits can I take in summer?'), ('model', 'At most 8 credit hours.'), ('user', 'and if I am on probation?')])),
                stack(panel('search with the message as it is', '1. overload-registrar.3\n2. {{load-bulletin.4}}\n3. change-major.2', 'bad', True),
                      panel('rewritten by the model', 'How many credits can I take in summer {{if I am on probation}}?', 'warn'),
                      panel('search again', '1. {{load-bulletin.4}}\n2. load-bulletin.3\n3. overload-registrar.3', 'good', True)))


# ------------------------------------------------------------------ Act 6

@fig('two-fails', wide=True)
def two_fails():
    return table([['', 'The model wrote it well', 'The model wrote it badly'],
                  ['**The right rule was found**', 'a good answer', 'work on the {{prompt}}: it had the rule and added, or left out, something'],
                  ['**It was not found**', 'an honest "I cannot find this": work on the {{search}}', 'a confident wrong answer: [[the box that hurts people]]']],
                 marks={(1, 1): 'good', (1, 2): 'warn', (2, 1): 'warn', (2, 2): 'bad'})


@fig('perfect-cut', wide=True)
def perfect_cut():
    return cols(stack('<b>The number</b>', grid([(f'Q{i:02d}', 'ok') for i in range(1, 21)], 5), '<span class="fx-count">hit@3: 20 of 20</span>'),
                stack(panel('the piece it found', '... A student who attends less than two thirds of the sessions also receives DN, even with excuses. The college [[cou]]', 'bad'),
                      panel('the next piece, not sent', '[[ncil]] may cancel the DN if it accepts the excuse. DN counts as 0.00 grade points.', '')), widths='1fr 1.5fr')


# ------------------------------------------------------------------ Act 7

@fig('grounded', wide=True)
def grounded():
    return cols(panel('system', 'You answer questions from university students.\n{{Use only the sections below.}} Do not use anything else you know.\n{{If the sections do not contain the answer}}, set found to false and say so in one sentence.\nAnswer in the language of the question, in at most two sentences.', 'warn'),
                stack(panel('user', '<sections>\n{{[repeat-c.1]}} Not allowed: If a student registers again for a course already passed with C or better, the course is dropped.\n{{[repeat.2]}} ...\n</sections>\n\nQuestion: I got a C in MATH 102. Can I take it again?', ''),
                      panel('reply', 'found = True, citations = ["{{repeat-c.1}}"]', 'good', True)))


@fig('claim', wide=True)
def claim():
    s = Svg(940, 300, 'Three questions about a citation')
    s.box(10, 90, 240, 110, 'load-bulletin.9', 'written by the model,\ntoken by token', 'dark', 21)
    rows = [('Does this id exist?', 'code', 'alt'), ('Was it in the window?', 'code', 'alt'), ('Does it say what the answer says?', 'a reader', 'amber')]
    for i, (q, who, tone) in enumerate(rows):
        y = 14 + i * 98
        s.path(f'M254,145 L300,145 L300,{y + 38} L346,{y + 38}')
        s.box(352, y, 380, 76, q, '', tone, 19)
        s.line(736, y + 38, 776, y + 38)
        s.text(856, y + 44, who, 20, True, tone='teal' if i < 2 else 'amber')
    return s.out()


@fig('half-support', wide=True)
def half_support():
    return cols(stack(panel('the student', 'I graduate this term and only have 6 credits left. Do I have to register for 13?', 'warn'),
                      panel('the answer', '[[Yes]], every undergraduate must register for at least 13 credit hours each term.  [load-registrar.1]', 'bad')),
                table([['Check', 'Result'], ['the id exists', '{{yes}}'], ['it was in the window', '{{yes}}'], ['the text says so', '{{yes}}'], ['it is true for this student', '[[no]]']]), widths='1.3fr 1fr')


@fig('two-gates', wide=True)
def two_gates():
    s = Svg(940, 330, 'Two gates on the way to an answer')
    s.box(300, 6, 150, 60, 'Gate 1', 'score 0.63 or more', 'amber', 18)
    s.box(590, 6, 150, 60, 'Gate 2', 'model: found?', 'amber', 18)
    s.line(375, 70, 375, 324, 'amber', head=False, width=3)
    s.line(665, 70, 665, 324, 'amber', head=False, width=3)
    rows = [('How much is the parking fine?', 1, '0.60, too far'), ('Can I bring a cat to the dorm\nif my GPA is 3.9?', 2, 'no section says it'), ('Can I change my major twice?', 3, '')]
    for i, (q, stop, why) in enumerate(rows):
        y = 118 + i * 80
        s.text(10, y + (0 if '\n' in q else 6), q, 17, True, 'start')
        end = {1: 352, 2: 642, 3: 760}[stop]
        s.line(268, y, end, y, 'teal' if stop == 3 else 'coral', head=stop == 3, width=4)
        if stop < 3:
            s.cross(end + 23, y, 11)
            s.text(end + 48, y + 6, why, 17, True, 'start', 'coral')
        else:
            s.box(768, y - 32, 165, 64, 'an answer', 'with its source', 'alt', 18)
    return s.out()


@fig('sorry', wide=True)
def sorry():
    q = 'Can I bring a cat to the dorm if my GPA is 3.9?'
    return stack(chat([('user', q)]),
                 cols(panel('1', 'I cannot answer that.', 'bad'), panel('2', 'I cannot find this in the rules I have. Please ask the registrar.', 'warn'),
                      panel('3', 'I cannot find this in the rules I have. Please ask the registrar. {{The closest rules I have are about: unexcused absence, warning or probation.}}', 'good'), widths='.8fr 1fr 1.5fr'))


@fig('old-perfect', wide=True)
def old_perfect():
    return cols(stack(chat([('user', 'What is the minimum load?'), ('model', 'A student in good standing registers for at least [[12]] credit hours in a regular semester.')]),
                      panel('source', 'load-bulletin.1, Undergraduate Bulletin', 'good')),
                table([['Our checks', ''], ['a rule was found', '{{yes}}'], ['the score is above the line', '{{yes}}'], ['the source exists', '{{yes}}'], ['it was in the window', '{{yes}}'], ['it says 12', '{{yes}}'], ['it is still valid', '[[no, nobody asked]]']]), widths='1.2fr 1fr')


@fig('disagree', wide=True)
def disagree():
    return stack(chat([('user', 'My GPA is 3.4. Can I register 21 credits?')]),
                 cols(panel('Undergraduate Bulletin, valid', 'Up to 21 if the GPA {{over the last 28 credit hours}} is 3.00 or higher, and the chair approves.', 'warn'),
                      panel('Registrar website, valid', 'Up to 21 if the {{cumulative}} GPA is above 3.00, with an e-petition approved by the chair.', 'warn')),
                 cols(panel('our first version', 'Yes, you can take up to 21 credit hours because your [[cumulative GPA is above 3.00]], provided you submit an e-petition ...', 'bad'),
                      panel('with one more sentence in the prompt', '{{Sections load-bulletin.2 and overload-registrar.2 give different conditions}}, so please consult the registrar.', 'good')))


@fig('pipeline', wide=True)
def pipeline():
    s = Svg(940, 300, 'The whole path of one question')
    b = [('Rewrite', 'one full\nquestion', ''), ('Search', '4 pieces,\nold ones out', 'alt'), ('Near\nenough?', '', 'amber'), ('Model', 'writes from\nthe pieces', 'dark'), ('Source\nchecked?', '', 'amber'), ('Answer', 'with the rule\nbeside it', 'alt')]
    for i, (t, d, tone) in enumerate(b):
        x = 6 + i * 157
        s.box(x, 50, 134, 116, t, d, tone, 19)
        if i < 5:
            s.line(x + 137, 108, x + 155, 108)
    s.path('M387,170 L387,250', 'coral')
    s.path('M701,170 L701,262 L606,262', 'coral')
    s.box(270, 236, 330, 56, '"I cannot find this. Ask the registrar."', '', 'warm', 17)
    s.path('M544,170 L544,196 L470,230', 'coral')
    s.text(560, 206, 'found = false', 17, True, 'start', 'coral')
    s.text(376, 212, 'no', 18, True, 'end', 'coral')
    s.text(712, 212, 'no', 18, True, 'start', 'coral')
    s.text(73, 32, 'uses the memory', 17, tone='muted')
    return s.out()


@fig('tomorrow2')
def tomorrow2():
    return chat([('system', 'You are the assistant of the student registration desk at a university. Answer in one or two sentences.'), ('user', 'Please register me in SWE 363, section 2.'), ('model', '[[I have successfully registered you]] in SWE 363, section 2. Please check your student portal for your updated schedule and fee details.')])


@fig('change-rule', wide=True)
def change_rule():
    s = Svg(940, 300, 'What happens on the day a rule changes')
    s.text(10, 30, 'Monday, 8:00: the minimum load changes from 12 to 13', 20, True, 'start')
    for y, name, steps, end, tone in ((60, 'paste or search', ['edit one line'], 'answers 13 at 8:05', 'alt'),
                                      (185, 'fine-tuned', ['write new\nexamples', 'train again', 'test again', 'swap the\nmodel'], 'days later', 'warm')):
        s.text(10, y + 46, name, 19, True, 'start')
        x = 190
        for st in steps:
            s.box(x, y, 122, 78, st, '', '' if tone == 'warm' else 'alt', 17)
            s.line(x + 125, y + 39, x + 143, y + 39)
            x += 146
        s.box(x, y, 160, 78, end, '', tone, 17)
    return s.out()


@fig('pile', wide=True)
def pile():
    s = Svg(940, 300, 'Tokens for one question when the pile of documents grows')
    s.text(10, 30, 'tokens in, for one question', 18, True, 'start')
    rows = [('our 41 rules', '1,681', 8, '$0.50'), ('10 times more', '16,810', 56, '$5'), ('100 times more', '168,100', 560, '$50')]
    s.text(925, 30, '1,000 questions', 18, True, 'end')
    for i, (n, tk, w, c) in enumerate(rows):
        y = 52 + i * 58
        s.text(10, y + 28, n, 18, anchor='start')
        s.fill(180, y, w, 42, 'coral', 5)
        s.text(188 + w, y + 28, tk, 18, True, 'start')
        s.text(925, y + 28, c, 20, True, 'end', 'coral')
    s.line(10, 232, 930, 232, head=False, dash=True)
    s.text(10, 270, 'search, any size', 18, True, 'start', 'teal')
    s.fill(180, 244, 4, 42, 'teal', 2)
    s.text(192, 272, '234', 18, True, 'start', 'teal')
    s.text(925, 272, '$0.07', 20, True, 'end', 'teal')
    return s.out()


@fig('needles', wide=True)
def needles():
    cells = ['up to 21 credit hours', 'at least 12 credit hours', 'at most 15 credit hours', 'at most 8 credit hours', 'at least **13** credit hours', 'at most 19 credit hours', 'up to 20 credit hours', '16 or 17 credit hours', 'fewer than 13 credit hours']
    return stack(cols(panel('easy to find', 'the menu of the cafeteria ... parking zones ... {{at least 13 credit hours}} ... opening hours of the gym', 'good')),
                 panel('hard to find, and this is our rule book', ' ... '.join(f'[[{c}]]' if '**' not in c else '{{' + c.replace('**', '') + '}}' for c in cells), 'bad'))


@fig('sizes', wide=True)
def sizes():
    return cols(panel('one sentence', 'The minimum load does not apply in [[that semester]].', 'bad'),
                panel('one rule with its title', '{{Last semester before graduation}}\nIn the last semester before graduation a student may take up to 20 credit hours, or 9 in summer. This needs a GPA of at least 2.00 over the last 28 credit hours. The minimum load does not apply in that semester.', 'good'),
                panel('the whole page', 'Minimum load ... Taking up to 21 credits ... Summer ... Warning or probation ... Last semester before graduation ... Maximum load ...  [[six topics, one position]]', 'bad'), widths='.8fr 1.5fr 1fr')


@fig('two-prices', wide=True)
def two_prices():
    s = Svg(940, 290, 'Products placed between rather refuse and rather answer')
    s.line(30, 150, 910, 150, head=False, width=4)
    s.text(30, 40, 'rather refuse', 21, True, 'start', 'coral')
    s.text(30, 66, 'a wrong answer is expensive', 17, anchor='start', tone='muted')
    s.text(910, 40, 'rather answer', 21, True, 'end', 'teal')
    s.text(910, 66, 'a refusal is annoying', 17, anchor='end', tone='muted')
    for x, n, d, up in ((100, 'medicine dose', 'someone is hurt', 0), (280, 'loan conditions', 'a contract', 1), (450, 'our adviser', 'a missed deadline', 0), (640, 'help for a printer', 'try the next tip', 1), (830, 'film search', 'a boring evening', 0)):
        s.dot(x, 150, 11, 'amber' if n != 'our adviser' else 'coral')
        y = 106 if up else 196
        s.text(x, y, n, 19, True)
        s.text(x, y + 24, d, 16, tone='muted')
    return s.out()


@fig('scoreboard', wide=True)
def scoreboard():
    return hbars([('shared words, just counted', 13, '13 of 20', 'grey'), ('words, rare ones count more', 16, '16 of 20, MRR 0.59', 'amber'),
                  ('both, merged', 19, '19 of 20, MRR 0.87', 'amber'), ('meaning', 20, '20 of 20, MRR 0.95')], top=29, width='17em')
