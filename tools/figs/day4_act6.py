"""Day 4, Act 6 (deployment) and the close. The log line is from the saved Lab 4B, 27 December 2026; the page is assets/app-demo.png."""
from . import fig
from .kit import Svg, cols, panel, stack, table


@fig('d4a6-where', wide=True)
def where():
    s = Svg(940, 268, 'The browser shows the page, your server holds the key and decides, the provider runs the model')
    parts = [(6, 262, 'Browser', 'also called the client', ['the page', 'the question', 'the answer'], ''),
             (339, 262, 'Your server', 'your computer, or a rented one', ['the login', 'the checks and the limits', 'the log'], 'alt'),
             (672, 262, 'Provider', 'for example Google', ['the model', 'it sees all that you send'], 'dark')]
    for x, w, t, sub, rows, tone in parts:
        s.rect(x, 4, w, 206, tone)
        lt = 'light' if tone == 'dark' else ''
        s.text(x + w / 2, 34, t, 23, True, tone=lt)
        s.text(x + w / 2, 58, sub, 17, tone=lt or 'muted')
        for i, r in enumerate(rows):
            s.text(x + w / 2, 94 + i * 27, r, 19, tone=lt)
    s.fill(371, 162, 198, 38, 'teal', 8)
    s.text(470, 188, 'the key', 20, True, tone='light')
    for x in (270, 603):
        s.line(x, 88, x + 64, 88, width=4)
        s.line(x + 64, 130, x, 130, width=4)
    s.cross(24, 240, 9), s.tick(360, 240, 9)
    for x, t, tone in [(150, 'The user can read this.\nNever put the key here', 'coral'), (492, 'Only you can open this.\nThe key stays here', 'teal'), (803, 'It needs the key\nin every request', '')]:
        s.text(x, 234, t, 19, True, tone=tone)
    return s.out()


def crop(top, height):
    """A band of the real picture (1470 x 546)."""
    return (f'<div style="position:relative;overflow:hidden;aspect-ratio:1470/{height};background:#fff;border:1px solid #c9d3df;border-radius:10px">'
            f'<img src="../assets/app-demo.png" alt="The web page of Lab 4B: its title and the warning above the chat" style="position:absolute;left:0;width:100%;max-width:none;top:{-100 * top / height:.2f}%"></div>')


@fig('d4a6-page', wide=True)
def page():
    return stack(crop(0, 142),
                 table([['The user has to see', 'On our page'],
                        ['1 · That it is an AI', '{{"You are talking to an AI."}}'],
                        ['2 · Where the answer comes from', 'In each answer: "... at most 19 credit hours in a regular semester {{[load-bulletin.6]}}."'],
                        ['3 · What it cannot do', '{{"It answers each question alone."}} It knows only 41 rules.'],
                        ['4 · Which person can help', '"check every rule with the registrar", but [[no address and no phone number]]'],
                        ['5 · What happens to the text', '"Do not type personal data", but [[not that every question is logged]]']]))


@fig('d4a6-log', wide=True)
def log():
    return cols(panel('A real line from Lab 4B', '{"time": "01:49:32",\n "question": "I am {{[removed]}}, my phone is\n   {{[removed]}}. Is there a free seat\n   in SWE 363?",\n "tools": ["check_seats"],\n "sections": [],\n "tokens_in": 1570, "tokens_out": 59,\n "seconds": 0.9,\n "stopped": []}', '', True),
                table([['A real app also needs', 'Because you will ask'],
                       ['the date and a request id', 'Which line is the answer from Monday?'],
                       ['the answer', 'What did the user see?'],
                       ['the sections it **read**', 'Was the search wrong, or the answer?'],
                       ['the version of prompt and model', 'What has changed since then?'],
                       ['the text of an error', 'Why was there no answer?']]), widths='1fr 1.25fr')


@fig('d4a6-monitor', wide=True)
def monitor():
    return table([['Question', 'Field in the log', 'Example: look at it when'],
                  ['Is it slow?', 'seconds', 'it takes twice as long as normal'],
                  ['Is it expensive?', 'tokens in and out', '80% of the money for today is used'],
                  ['Does it fail?', 'errors and timeouts', 'there are more than usual'],
                  ['Is somebody attacking?', '`stopped`, many questions from one user', 'the number jumps up'],
                  ['Which rule is missing?', 'the search ran, and no rule was cited', 'every week: read these questions'],
                  ['**Is it still right?**', '[[no field shows this]]', 'every week: run the test set, read 20 answers']])


@fig('d4a6-changes', wide=True)
def changes():
    return table([['What changes', 'What happens', 'What you do before the test'],
                  ['**The model**', 'The provider updates it or ends it. The announced end is called **deprecation**.', 'Write down the exact name and the date of its end.'],
                  ['**The rules**', 'The text is new. The vectors and the saved answers are old.', 'Make new vectors, empty the cache, correct the expected answers.'],
                  ['**The questions**', 'Users slowly ask about other things. This is called **drift**.', 'Read the log and add new test cases.'],
                  ['**Your own app**', 'You change one word in the prompt.', 'Change one thing at a time.']])


@fig('d4a6-canary', wide=True)
def canary():
    s = Svg(940, 172, 'The new model gets 0, 5, 25 and then 100 percent of the users, and rollback leads back')
    s.fill(330, 4, 22, 18, 'teal', 4), s.text(362, 20, 'users of the new model', 18, anchor='start')
    s.rect(590, 4, 22, 18, 'alt', 4), s.text(622, 20, 'users of the old model', 18, anchor='start')
    for i, (p, label) in enumerate(((0, '0%'), (0, '0%, only our test'), (5, '5%'), (100, '25%, then 100%'))):
        x = 6 + i * 244
        s.rect(x, 40, 196, 52, 'alt', 8)
        if i == 3:
            s.line(x + 49, 40, x + 49, 92, 'coral', head=False, dash=True, width=2)
        if p:
            s.fill(x, 40, max(12, 196 * p / 100), 52, 'teal', 6)
        s.text(x + 98, 118, label, 20, True)
        if i:
            s.line(x - 44, 66, x - 6, 66, width=4)
    s.path('M836,130 C836,168 700,168 480,168 C260,168 104,168 104,132', 'coral', width=3)
    s.text(470, 158, 'rollback: back to the old name, at any point', 19, True, tone='coral')
    return s.out()


@fig('d4a6-checklist', wide=True)
def checklist():
    left = ['The test set ran three times, and I read the groups', 'The worst mistake never happened in the test', 'No tool trusts a user id from the model',
            'Text from other people cannot start an action', 'A person approves before the app sends or pays', 'The key is only on the server']
    right = ['Limits for length, for each user and for each day', 'A timeout, a retry and an honest error message', 'The log is cleaned, and deleted after a fixed time',
             'The page shows: an AI, sources, limits, a person', 'I can go back to the old model in one step', 'Somebody reads 20 log lines every week']
    return cols(*[table([['', h]] + [[str(k + i), t] for i, t in enumerate(rows)]) for h, rows, k in [('Is it right and safe?', left, 1), ('Can it run without you?', right, 7)]])


@fig('d4a6-week', wide=True)
def week():
    s = Svg(940, 316, 'The model in the middle, and around it the six parts that you built this week')
    s.box(364, 108, 212, 100, 'The model', 'rented from a provider', 'dark', 23)
    boxes = [(6, 4, 'Prompt and messages', 'Sunday', (230, 58, 360, 126)), (356, 4, 'Structured output', 'Sunday', (470, 82, 470, 104)), (706, 4, 'Retrieval with sources', 'Monday', (710, 58, 580, 126)),
             (6, 236, 'Tools and agent loop', 'Tuesday', (230, 258, 360, 192)), (356, 236, 'Evaluation', 'today', (470, 234, 470, 212)), (706, 236, 'Checks, limits and log', 'today', (710, 258, 580, 192))]
    for x, y, t, d, ln in boxes:
        s.line(*ln, width=3, head=False)
        s.box(x, y, 228, 76, t, d, 'alt', 19)
    s.box(6, 126, 150, 64, 'Question', '', '', 20), s.box(784, 126, 150, 64, 'Answer', '', '', 20)
    s.line(160, 158, 358, 158, width=4), s.line(580, 158, 778, 158, width=4)
    return s.out()
