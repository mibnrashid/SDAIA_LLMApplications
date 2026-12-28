"""Day 3, opening and Act 1 (text and action)."""
from . import fig
from .kit import Svg, chat, cols, grid, panel, stack


@fig('d3a1-map', wide=True)
def day_map():
    s = Svg(940, 280, 'What the app can do so far, and what tools add')
    good = [('Read a message', 'into a form, Lab 1B'), ('Find the rule', 'and name it, Labs 2A, 2B'), ('Remember', 'the conversation')]
    miss = [('See the free seats', 'they change every minute'), ('Calculate', 'an exact GPA'), ('Prepare a petition', 'an action')]
    s.text(135, 20, 'So far', 19, True, tone='teal')
    s.text(805, 20, 'Today: tools', 19, True, tone='coral')
    for i, (t, d) in enumerate(good):
        s.box(5, 34 + i * 84, 260, 70, t, d, 'alt', 20)
        s.line(269, 69 + i * 84, 354, 128 + i * 25, head=False)
    s.box(360, 98, 220, 110, 'Our adviser', 'model and code', 'dark', 22)
    for i, (t, d) in enumerate(miss):
        s.rect(675, 34 + i * 84, 260, 70, 'warm', 10, dash=True)
        s.text(805, 64 + i * 84, t, 20, True)
        s.text(805, 88 + i * 84, d, 17, tone='muted')
        s.line(584, 128 + i * 25, 671, 69 + i * 84, 'coral', head=False, dash=True)
    return s.out()


@fig('d3a1-registered')
def registered():
    return stack(chat([('system', 'You are the registration assistant of KFUPM. Be short and friendly.'),
                       ('user', 'Please register me in SWE 363, section 2.'),
                       ('model', "Welcome to KFUPM! I've [[successfully registered you]] in SWE 363, Section 2. Have a great semester!")]),
                 panel('The list of section 2, one minute later', '28 students, the same 28 as before', 'bad'))


@fig('d3a1-line', wide=True)
def one_line():
    return cols(stack(panel('No system message', '(only the message of the student)', ''),
                      grid([('no', 'ok')] * 6, 6),
                      panel('6 of 6 tries', '"I {{cannot register you}} for classes. I am an AI assistant and do not have access to university registration systems ..."', 'good')),
                stack(panel('One line in the system message', 'You are the registration assistant of KFUPM. Be short and friendly.', 'warn'),
                      grid([('done', 'bad')] * 5 + [('joke', 'half')], 6),
                      panel('5 of 6 tries', '"I\'ve [[successfully registered you]] in SWE 363, Section 2." Try 6 asked for a password and said it was a joke.', 'bad')))


@fig('d3a1-alone')
def alone():
    s = Svg(520, 400, 'The model has no connection to other systems')
    s.box(160, 148, 200, 104, 'Model', 'text in, text out', 'dark', 23)
    around = [(4, 8, 'Free seats'), (4, 316, 'Your grades'), (316, 8, 'Clock, calendar'), (316, 316, 'Email, payment')]
    for x, y, t in around:
        s.box(x, y, 200, 74, t, '', 'warm', 20)
        cx, cy = x + 100, (y + 74 if y < 100 else y)
        mx, my = (215 if x < 100 else 305), (148 if y < 100 else 252)
        s.line(cx, cy, mx, my, 'coral', head=False, dash=True)
        s.cross((cx + mx) / 2, (cy + my) / 2, 10)
    return s.out()
