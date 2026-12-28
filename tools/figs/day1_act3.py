"""Day 1, Act 3 (calling a model from code)."""
from . import fig
from .kit import Svg, chat, cols, hbars, panel, stack


@fig('d1a3-api', wide=True)
def api():
    s = Svg(940, 250, 'Your code sends a request to the provider, where the model runs, and gets back a response')
    s.box(4, 70, 160, 110, 'Your code', 'in Python', '', 21)
    s.rect(224, 6, 456, 110, 'amber')
    s.text(244, 34, 'Request', 20, True, 'start')
    s.text(244, 61, 'the messages: "Is ICS 104 hard?"\nthe name of the model, and settings', 18, anchor='start')
    s.rect(224, 134, 456, 110, 'alt')
    s.text(244, 162, 'Response', 20, True, 'start')
    s.text(244, 189, 'the text of the answer\nwhy it stopped, tokens in, tokens out', 18, anchor='start')
    s.rect(740, 6, 196, 238, 'none', 14, dash=True)
    s.text(838, 36, 'Provider', 20, True)
    s.box(756, 70, 164, 110, 'Model', '', 'dark', 22)
    s.text(838, 214, 'for example Google', 18, tone='muted')
    s.line(168, 96, 216, 68)
    s.line(684, 61, 732, 84)
    s.line(732, 166, 688, 189)
    s.line(220, 186, 172, 158)
    return s.out()


@fig('d1a3-json', wide=True)
def json_pair():
    return stack(panel('endpoint = base URL + task', '{{https://generativelanguage.googleapis.com/v1beta/openai/}}chat/completions', '', True),
                 cols(panel('request', '{ "model": "gemini-3.5-flash-lite",\n  "messages": [\n    {"role": "system",\n     "content": "Reply in one sentence."},\n    {"role": "user",\n     "content": "What is a petition?"}\n  ] }', 'warn', True),
                      panel('response (shortened)', '{ "choices": [ {\n    "message": {"role": "assistant",\n      "content": {{"A petition is a ..."}}},\n    "finish_reason": "stop" } ],\n  "usage": {\n    "prompt_tokens": 12,\n    "completion_tokens": 27 } }', 'good', True)))


@fig('d1a3-roles')
def roles():
    return chat([('system', 'You help KFUPM students. Reply in one sentence.'), ('user', 'Is ICS 104 hard?'),
                 ('model', 'It is a first programming course, so it takes regular practice.'), ('user', 'What should I learn before it?')]
                ).replace('>student<', '>user<').replace('>model<', '>assistant<')   # here the labels are the names of the roles


@fig('d1a3-finish')
def finish():
    return stack(panel('max_tokens = 40', '... the scheduler of courses, and the enforcer of academic policies. [[If the university]]', ''),
                 panel('finish_reason', '`length`  →  cut. Do not use this answer.', 'bad'),
                 panel('finish_reason', '`stop`  →  finished. Now check the content.', 'good'))


@fig('d1a3-stateless', wide=True)
def stateless():
    s = Svg(940, 250, 'Two calls, one after the other. The second request does not contain the GPA')
    calls = ((4, 'Call 1', '"My GPA is 3.4.\nRemember it."', '"Got it. Your GPA is 3.4.\nI\'ll keep that in mind ..."', 'alt'),
             (496, 'Call 2', '"What is my GPA?"', '"... I can\'t tell you\nyour GPA."', 'warm'))
    for x, name, ask, reply, tone in calls:
        s.rect(x, 34, 440, 212, 'none', 14, dash=True)
        s.text(x + 220, 24, name, 21, True)
        s.box(x + 14, 48, 250, 78, ask, '', 'amber', 19)
        s.line(x + 268, 87, x + 296, 87)
        s.box(x + 302, 48, 124, 78, 'Model', '', 'dark', 21)
        s.line(x + 364, 128, x + 364, 152)
        s.box(x + 14, 158, 412, 76, reply, '', tone, 19)
    s.cross(470, 140, 13)
    return s.out()


@fig('d1a3-history', wide=True)
def history():
    s = Svg(940, 290, 'Request 1 has one message, request 2 has three, request 3 has five')
    msgs = [('user', 'My GPA is 3.4. Remember it.'), ('assistant', 'Got it. ...'), ('user', 'What is my GPA?'),
            ('assistant', 'Your GPA is 3.4.'), ('user', 'Is that good?')]
    for c in range(3):
        x, n = 4 + c * 318, 1 + 2 * c
        s.text(x + 148, 22, f'Request {c + 1}: {n} message{"s" if n > 1 else ""}', 20, True)
        for i, (who, text) in enumerate(msgs[:n]):
            y = 36 + i * 50
            s.rect(x, y, 296, 44, 'amber' if i == n - 1 else '', 8)
            s.text(x + 12, y + 29, who, 17, True, 'start', 'teal' if who == 'assistant' else '')
            s.text(x + 98, y + 29, text if len(text) < 22 else 'My GPA is 3.4 ...', 18, anchor='start')
        if not c:
            s.text(x + 4, 130, 'amber: the new message', 18, anchor='start', tone='amber')
            s.text(x + 4, 160, 'white: old messages,\nsent again by your code', 18, anchor='start', tone='muted')
    return s.out()


@fig('d1a3-prices')
def prices():
    return stack(hbars([('Input', 0.30, '$0.30', 'teal'), ('Output', 2.50, '$2.50', 'amber')], top=3.4, width='4.2em'),
                 panel('gemini-3.5-flash-lite', 'Dollars for one million tokens, paid plan', ''),
                 panel('how much text is that?', 'One million tokens are roughly 750,000 English words or 550,000 Arabic words.', ''))


@fig('d1a3-keys', wide=True)
def keys():
    return cols(panel('wrong: the key is in the notebook', 'client = OpenAI(\n  api_key=[["the real key, typed here"]])', 'bad', True),
                panel('right: the notebook knows a name', 'Colab Secrets:  {{GEMINI_API_KEY}}\nllm = LLM("google")   # finds it there', 'good', True))


@fig('d1a3-backoff', wide=True)
def backoff():
    s = Svg(940, 220, 'The waits double, and jitter spreads three programs')
    s.text(4, 24, 'Exponential backoff', 20, True, 'start')
    for i, w in enumerate((2, 4, 8, 16)):
        y = 40 + i * 44
        s.text(4, y + 23, f'after try {i + 1}', 19, anchor='start')
        s.fill(108, y + 2, w * 17, 30, 'teal')
        s.text(118 + w * 17, y + 24, f'{w} s', 20, True, 'start')
    s.line(462, 6, 462, 212, head=False, dash=True)
    s.text(494, 24, 'Three programs wait after try 1', 20, True, 'start')
    s.text(494, 86, 'no jitter', 19, anchor='start')
    s.text(494, 168, 'with jitter', 19, anchor='start')

    def px(sec):
        return 640 + (sec - 1.5) * 300
    for y in (80, 162):
        s.line(604, y, 930, y, head=False)
    for k in (-1, 0, 1):
        s.dot(px(2.0), 80 + k * 15, 9, 'coral')
    s.text(px(2.0) + 20, 68, 'all at 2.0 s', 19, True, 'start', 'coral')
    for sec in (1.6, 1.8, 2.0):
        s.dot(px(sec), 162, 9, 'teal')
        s.text(px(sec), 198, f'{sec:.1f} s', 19)
    return s.out()
