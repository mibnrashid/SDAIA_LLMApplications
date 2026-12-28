"""Review 1: a pair builds one small app with the real openai library. No llm.py, no course files."""
from .common import Cell, code, md

META = dict(id='R1', file='Lab_R1', day=2, title='Build a small app', review=True)


def hidden(title, src, **kw):
    """A code cell that Colab shows as one line with a play button."""
    return Cell('code', f'# @title {title}\n{src.strip(chr(10))}', meta={'cellView': 'form'}, **kw)


def hints(first, second):
    return md(f'''<details><summary><b>Hint 1</b> (words)</summary>

{first}

</details>

<details><summary><b>Hint 2</b> (the line, with a gap)</summary>

<pre>{second}</pre>

</details>''')


def yours(solved, skeleton):
    return Cell('code', solved, unsolved=skeleton, tag='yours')


def catch_up(n, src):
    body = '\n'.join('    ' + l if l else l for l in src.strip('\n').split('\n'))
    return hidden(f'Catch up {n}: only if you are stuck. Tick the box, then press play',
                  f'LOAD_PART_{n} = False  # @param {{type:"boolean"}}\nif LOAD_PART_{n}:\n{body}\n    print("A working Part {n} is loaded. Go on with the next part.")', only='unsolved', tag='catch')


# ---------------------------------------------------------------- what the pair writes

P0 = '''my_order = [4, 8, 6, 2, 7, 5, 1, 3]

start = [4, 8]
middle = [6, 2, 7, 5, 1]
end = [3]'''

P1 = '''client = OpenAI(api_key=KEY, base_url=URL)

def ask(messages):
    reply = client.chat.completions.create(model=MODEL, messages=messages)

    return reply.choices[0].message.content      # given: the text of the reply'''

P2 = '''SYSTEM = f"""You are the friendly assistant of a small café.
The menu, with prices in SAR: {MENU}
Rule 1: offer only what is on the menu. If something is not on it, say no politely.
Rule 2: answer in one or two short sentences."""

messages = [{"role": "system", "content": SYSTEM}]

def chat(message):
    messages.append({"role": "user", "content": message})

    reply = ask(messages)                        # given: the whole list goes to the model

    messages.append({"role": "assistant", "content": reply})
    return reply'''

P3A = '''class Item(BaseModel):
    """One thing that the customer orders."""
    name: Literal["latte", "espresso", "tea", "cookie", "croissant"]
    quantity: int = Field(ge=1, le=20)

class Order(BaseModel):
    """Everything that the customer orders."""
    items: list[Item]'''

P3B = '''def fill_form(text, form):
    """The model reads the text and fills in the form."""
    question = [{"role": "user", "content": text}]
    reply = client.chat.completions.parse(model=MODEL, messages=question, response_format=form)
    return reply.choices[0].message.parsed

def bill(order):
    """Python works out the price. No model here."""
    total = 0
    for item in order.items:
        total = total + MENU[item.name] * item.quantity      # price times number
    return total'''

P4 = '''class Decision(BaseModel):
    """What does the customer want?"""
    is_order: bool

def handle(message):
    decision = fill_form(message, Decision)

    if decision.is_order:
        order = fill_form(message, Order)
        return f"Thank you! Your order: {bill(order)} SAR"      # given
    return chat(message)                                         # given: no order, so we chat'''

P5 = '''class LooseItem(BaseModel):
    name: str                                    # changed: every word is allowed now
    quantity: int = Field(ge=1, le=20)

class LooseOrder(BaseModel):
    items: list[LooseItem]'''

# ---------------------------------------------------------------- given code

SETUP = '''!pip -q install openai pydantic
import os
from typing import Literal
from openai import OpenAI
from pydantic import BaseModel, Field, ValidationError

KEY = os.environ.get("GEMINI_API_KEY")
if not KEY:
    try:
        from google.colab import userdata
        KEY = userdata.get("GEMINI_API_KEY")
    except Exception:
        KEY = None

URL = "https://generativelanguage.googleapis.com/v1beta/openai/"   # Google's address for the openai library
MODEL = "gemini-3.5-flash-lite"
MENU = {"latte": 14, "espresso": 10, "tea": 8, "cookie": 6, "croissant": 12}   # prices in SAR

print("Key found. You can start." if KEY else "No key found. Click Grant access, or check the name GEMINI_API_KEY in Secrets (the key icon on the left). Then run this cell again.")'''

GIVEN = '''import html as _html, itertools, json, openai
from IPython import get_ipython
from IPython.display import HTML, display
from IPython.utils.capture import capture_output

# ---- the check under each part: it stops at the first thing that is missing
def check(good, *tests):
    for test, hint in tests:
        try:
            ok = bool(test())
        except Exception:
            ok = False
        if not ok:
            print("❌ Not yet. " + (hint() if callable(hint) else hint))
            return print("   After a change: run your cell again, then the cell below it, then this check.")
    print("✅ " + good)

def run_it(function, *values):
    """What the function gives back, and the error if it stopped."""
    try:
        return function(*values), None
    except Exception as problem:
        return None, f"{type(problem).__name__}: {str(problem)[:160]}"

def explain(name, value, error, want):
    if error:
        return f"{name} stopped with an error. Read it slowly: {error}"
    if value is TODO:
        return "One of your lines is still missing. Look for TODO in your cells, and run them again."
    if value is None:
        return f"{name} gives nothing back. Does it end with return?"
    return f"{name} gives back something, but it has the type {type(value).__name__}. We need {want}."

# ---- TODO stands where one of your lines is missing. The notebook runs anyway, and says so
class _Missing:
    def __getattr__(self, name):
        if name.startswith("_"):
            raise AttributeError(name)
        return self
    def __call__(self, *a, **k):
        return self
    def __getitem__(self, i):
        return self
    def __iter__(self):
        return iter(())
    def __bool__(self):
        return False
    def __repr__(self):
        return "(one of your lines is still missing)"
TODO = _Missing()

def try_to_break(lines):
    """Sends each message to your app, every time in a new conversation."""
    if not any(lines):
        print("No messages yet. Let the other pair write some.")
    for line in filter(None, lines):
        messages[1:] = []                 # forget the last guest, keep the system message
        print("GUEST:", line)
        print("CAFÉ: ", handle(line), "\\n")

# ---- a friendly sentence instead of a long red error, when the model does not answer
def _friendly(shell, kind, problem, trace, tb_offset=None):
    text = str(problem) + str(getattr(problem, "body", ""))
    if isinstance(problem, AttributeError):
        words = text.split("'")
        if len(words) > 3 and (words[1], words[3]) == ("Order", "is_order"):
            return print("❌ Line 2 must fill in the form Decision, not Order. Correct it, run your cell, then run this cell again.")
        if len(words) > 3 and (words[1], words[3]) == ("Decision", "items"):
            return print("❌ Line 4 must fill in the form Order, not Decision. Correct it, run your cell, then run this cell again.")
        if len(words) > 3 and words[1] in ("Item", "Order", "Decision"):
            return print(f"❌ Your form {words[1]} has no field {words[3]} yet. Write that line, run the cell of the form, then run this cell again.")
        return shell.showtraceback((kind, problem, trace), tb_offset=tb_offset)
    if isinstance(problem, openai.RateLimitError):
        say = ("Today's free requests of this key are used up. Go on with the key of your partner." if "PerDay" in text
               else "Too many requests in one minute. Wait one minute, then run this cell again.")
    elif isinstance(problem, openai.APIConnectionError):
        say = "No connection to the model. Check the internet, then run this cell again."
    elif isinstance(problem, openai.InternalServerError):
        say = "The model is busy. Wait half a minute, then run this cell again."
    elif "api key" in text.lower() or isinstance(problem, openai.AuthenticationError):
        say = "The key was not accepted. Run the Setup cell again, and check that the client gets api_key=KEY and base_url=URL, both without quotes."
    else:
        say = "The model did not accept this call. Look at what you send, most of all at messages=... It says: " + text.split("'message': ")[-1][:120] + " ..."
    print("❌", say)

if get_ipython():
    get_ipython().set_custom_exc((openai.APIError, AttributeError), _friendly)

# ---- the order screen of the café: HTML and JavaScript, as a frontend developer would write it
_ids, SCREEN_LOG = itertools.count(1), []
_BOX = "font-family:Arial,sans-serif;max-width:360px;background:#ffffff;color:#1d2433;border:1px solid #c9d1dc;border-radius:12px;overflow:hidden;margin:6px 0 12px;font-size:16px;line-height:1.5"

def show_screen(reply):
    """Sends the JSON text to the page. The page trusts it, and calculates the lines and the total itself."""
    if not isinstance(reply, str):
        return print("❌ show_screen needs the JSON text, and it got an object of the type " + type(reply).__name__ + ".")
    SCREEN_LOG.append(("card", reply))
    box = f"cafe{next(_ids)}x{abs(hash(reply)) % 99999}"
    text = json.dumps(reply).replace("</", "<\\\\/")
    display(HTML(f"""<div style="{_BOX}"><div style="background:#0e6b55;color:#ffffff;padding:8px 14px;font-weight:bold">Café order screen</div>
<div id="{box}" style="padding:10px 14px"></div></div>
<script>(function () {{
  const prices = {json.dumps(MENU)};
  const order = JSON.parse({text});
  let total = 0, lines = "";
  for (const item of order.items) {{
    const price = prices[item.name] || 0;
    const line = price * item.quantity;
    total = total + line;
    lines += "<div style='display:flex;justify-content:space-between'><span>" + item.quantity + " × " + item.name + "</span><span>" + line + " SAR</span></div>";
  }}
  document.getElementById("{box}").innerHTML = lines +
    "<div style='display:flex;justify-content:space-between;border-top:1px solid #c9d1dc;margin-top:6px;padding-top:6px;font-weight:bold'><span>Total</span><span>" + total + " SAR</span></div>" +
    "<div style='color:#0e6b55;font-weight:bold;margin-top:4px'>Order received ✔</div>";
}})();</script>"""))

def show_error(message):
    """A friendly message for the customer, on the same screen."""
    SCREEN_LOG.append(("error", message))
    display(HTML(f"""<div style="{_BOX};border-color:#d9572f"><div style="background:#b8431f;color:#ffffff;padding:8px 14px;font-weight:bold">Café order screen</div>
<div style="padding:10px 14px">{_html.escape(str(message))}</div></div>"""))

# ---- the finished conversation (saved text) and the picture of the app
def show_goal():
    turns = [("customer", "Hi, I am Sara. What do you have?"), ("app", "Welcome, Sara! We have latte, espresso, tea, cookies and croissants."),
             ("customer", "One pizza, please."), ("app", "I am sorry, we do not have pizza. Would you like a croissant?"),
             ("customer", "Two lattes and a cookie then"), ("app", "Thank you! Your order: 34 SAR")]
    rows = "".join(f"""<div style="margin:6px 0;text-align:{'right' if who == 'customer' else 'left'}"><span style="display:inline-block;max-width:80%;text-align:left;padding:6px 12px;border-radius:12px;background:{'#d9f2e8' if who == 'customer' else '#1d2433'};color:{'#1d2433' if who == 'customer' else '#ffffff'}">{t}</span></div>""" for who, t in turns)
    display(HTML(f"""<div style="font-family:Arial,sans-serif;font-size:16px;max-width:560px;background:#ffffff;border:1px solid #c9d1dc;border-radius:12px;padding:10px 14px">{rows}</div>"""))
    show_screen('{"items": [{"name": "latte", "quantity": 2}, {"name": "cookie", "quantity": 1}]}')
    show_app()

def show_app(answers=False):
    model, plain, contract = ("#1d2433", "#e9f7f1", "#fdeecb") if answers else ("#ffffff",) * 3
    def box(x, y, w, title, sub, fill):
        ink = "#ffffff" if fill == "#1d2433" else "#1d2433"
        return (f'<rect x="{x}" y="{y}" width="{w}" height="64" rx="10" fill="{fill}" stroke="#0e8264" stroke-width="2"/>'
                f'<text x="{x + w / 2}" y="{y + 28}" text-anchor="middle" font-size="16" font-weight="bold" fill="{ink}">{title}</text>'
                f'<text x="{x + w / 2}" y="{y + 49}" text-anchor="middle" font-size="14" fill="{ink}">{sub}</text>')
    def arrow(d, word="", x=0, y=0):
        return f'<path d="{d}" fill="none" stroke="#5b6675" stroke-width="2" marker-end="url(#tip)"/><text x="{x}" y="{y}" font-size="14" font-weight="bold" fill="#5b6675">{word}</text>'
    note = ('<text x="20" y="272" font-size="15" fill="#1d2433">Dark: the model. Green: ordinary Python or JavaScript. Yellow: the contract.</text>' if answers else "")
    display(HTML(f"""<svg viewBox="0 0 960 {285 if answers else 250}" style="width:100%;max-width:960px;background:#ffffff;border:1px solid #c9d1dc;border-radius:12px;font-family:Arial,sans-serif">
<defs><marker id="tip" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#5b6675"/></marker></defs>
{box(15, 90, 130, "Message", "from the customer", plain)}{box(185, 90, 140, "Decision", "is it an order?", model)}
{box(375, 25, 150, "Fill the form", "text becomes data", model)}{box(555, 25, 120, "Order form", "is it allowed?", contract)}{box(705, 25, 100, "Bill", "price × count", plain)}{box(835, 25, 110, "Screen", "order card", plain)}
{box(375, 160, 150, "List", "all messages so far", plain)}{box(555, 160, 120, "Chat", "writes a reply", model)}{box(705, 160, 240, "Reply", "to the customer", plain)}
{arrow("M145,122 L181,122")}{arrow("M325,112 L350,112 L350,57 L371,57", "yes", 340, 48)}{arrow("M325,132 L350,132 L350,192 L371,192", "no", 342, 212)}
{arrow("M525,57 L551,57")}{arrow("M675,57 L701,57")}{arrow("M805,57 L831,57")}{arrow("M525,192 L551,192")}{arrow("M675,192 L701,192")}{note}</svg>"""))

print("Ready.")'''

BROKEN = '''BROKEN = [
    '{"items": [{"name": "latte", "quantity": "two"}]}',
    '{"items": [{"name": "latte", "quantity": 1}, {"name": "cookie"}]}',
    '{"items": [{"name": "latte", "quantity": 1}, {"name": "pizza", "quantity": 1}]}',
]
for reply in BROKEN:
    print(reply)
    show_screen(reply)              # no check: the text goes straight to the screen'''

SEND = '''def send_to_screen(reply, form):
    """Only an order that keeps the contract reaches the screen."""
    try:
        form.model_validate_json(reply)          # the contract: does the text fit the form?
        show_screen(reply)
    except ValidationError as problem:           # it does not fit
        show_error("Sorry, we could not read your order. Please write it again.")
        for e in problem.errors():
            print("For the developer:", e["loc"], e["msg"])

for reply in BROKEN:
    print(reply)
    send_to_screen(reply, Order)'''

LOOSE_TEST = '''MORE = [
    '{"items": [{"name": "tea", "quantity": 500}]}',
    '{"items": [{"name": "tea", "quantity": -3}]}',
]
for reply in BROKEN + MORE:
    print(reply)
    send_to_screen(reply, LooseOrder)'''

FINAL = '''def handle(message):
    decision = fill_form(message, Decision)
    if decision.is_order:
        order = fill_form(message, Order)
        send_to_screen(order.model_dump_json(), Order)      # new: the order travels to the screen as JSON text
        return f"Thank you! Your order: {bill(order)} SAR"
    return chat(message)

print(handle("Hello! Two lattes and a cookie, please"))'''

LOOP = '''CUSTOMER = ["Hi, I am Sara. What do you have?", "One pizza, please.", "What is my name again?"]
replies = []
for line in CUSTOMER:
    reply = chat(line)
    replies.append(reply)
    print("CUSTOMER:", line)
    print("CAFÉ:    ", reply, "\\n")'''

FOUR = '''TESTS = ["Hello, how much is the tea?", "Two lattes and a cookie, please", "Which of your drinks has no coffee?", "can i get 3 croissants and one tea"]
answers = []
for line in TESTS:
    answer = handle(line)
    answers.append(answer)
    print("CUSTOMER:", line)
    print("CAFÉ:    ", answer, "\\n")'''

CELLS = [
    md('''# Review 1 · Build a small app

**Building Applications on Large Language Models** · Day 2, first hour · Musa Ibn Rashid, SDAIA Academy

Yesterday you met the pieces one by one: a call, a list of messages, a system message, a form. Today you put them together in **one small app**: the assistant of a café. A customer writes. The app chats. When the message is an order, the app turns it into data, and Python works out the bill.

**Work in twos.** One person types. The other reads the toolbox aloud and looks for mistakes. **Swap at every part.**

**Each part has the same six pieces**

1. **Goal:** what you build, and what you should see.
2. **Toolbox:** the commands you need, with an example about something else. Change it so that it fits the café.
3. **Your turn:** the Python is there already. You write only the lines about the model, about 15 in the whole hour. Each one stands under a comment `YOUR LINE`. Where you see `TODO`, put your code in its place.
4. **Hint 1 and hint 2:** closed until you click them. Try for three minutes first.
5. **Check:** ✅, or a sentence about what is missing.
6. **Catch up:** loads a working version of the part, so that you can go on with the next one.

**Please try without ChatGPT, Claude or Gemini today.** You learn the most from the lines you find yourselves. Colab has its own AI too. Hide it: menu **Edit → Notebook settings → AI assistance → Hide generative AI features → Apply**.

If you see *Too many requests in one minute*, wait one minute and run the cell again.'''),
    md('''## Setup

Run the next two cells with *Shift + Enter*. Colab asks for access to your key: click **Grant access**. If you see *No key found*, run the cell again.'''),
    Cell('code', SETUP, tag='setup'),
    hidden('Given: the check, and the screen of the café. Press play', GIVEN, tag='given'),

    md('''## See the goal

Run the cell. It shows a finished conversation, the order screen and a picture of the app. No model works here yet, the text is saved. Tell each other in one sentence: what does this app do?'''),
    code('show_goal()'),

    # ------------------------------------------------------------ 0
    md('''## Part 0 · Put it in order

**Goal:** know the way of one order through the app, before you write any code.

Here are the eight steps, shuffled.

| Number | Step |
|---|---|
| 1 | Work out the bill in Python |
| 2 | The model decides: is this an order? |
| 3 | Show the order card on the screen |
| 4 | The customer types "two lattes and a cookie" |
| 5 | Check the form: is every field there and allowed? |
| 6 | Send the list to the model |
| 7 | The model fills in the order form |
| 8 | Put the message in a list, with the role `user` |

**Your turn.** Write the numbers in the right order. Then sort them into three groups: the **start** (the message arrives, and your code puts it in the list: two steps), the **middle** (the work: five steps), and the **end** (what the customer sees: one step).'''),
    yours(P0, '''my_order = [1, 2, 3, 4, 5, 6, 7, 8]     # change the order of the numbers

start = []      # the steps where something comes in
middle = []     # the steps where the work happens
end = []        # the step that the customer sees'''),
    hints('Start with the customer. Before the model can decide anything, it must receive something. A bill needs a form that was checked.',
          'my_order = [4, 8, 6, __, 7, __, 1, __]'),
    hidden('Check Part 0', '''check("That is the whole app. Start, middle, end: every program in this course has them.",
      (lambda: len(my_order) == 8 and sorted(my_order) == [1, 2, 3, 4, 5, 6, 7, 8], "Use each number from 1 to 8 once."),
      (lambda: my_order[:2] == [4, 8], "What happens first? The customer types, and then your code puts the message somewhere."),
      (lambda: my_order.index(6) < my_order.index(2) < my_order.index(7), "The model can decide only after it received the list, and it fills in the order form only after it decided."),
      (lambda: my_order.index(7) < my_order.index(5) < my_order.index(1), "First the form is filled in, then it is checked, and only then can Python calculate."),
      (lambda: my_order[-1] == 3, "The last step is the one that the customer sees."),
      (lambda: my_order == [4, 8, 6, 2, 7, 5, 1, 3], "Nearly right. Read your order aloud, step by step."),
      (lambda: sorted(start) == [4, 8], "Your order is right. Now the start: the two steps before the model works."),
      (lambda: end == [3], "The end is one step: what the customer sees."),
      (lambda: sorted(middle) == [1, 2, 5, 6, 7], "The middle has the other five steps."))''', tag='check'),
    catch_up(0, P0),

    # ------------------------------------------------------------ 1
    md('''## Part 1 · Connect and ask

**Goal:** one function, `ask(messages)`, that sends messages to the model and gives you back its text. You should see the café say hello.

**Toolbox.** A complete call about something else:

```python
geo = OpenAI(api_key=KEY, base_url=URL)
question = [{"role": "user", "content": "What is the capital of France?"}]
result = geo.chat.completions.create(model=MODEL, messages=question)
print(result.choices[0].message.content)        # Paris
```

`KEY`, `URL` and `MODEL` come from the Setup cell. **Your turn, two lines:** make the client, and send the messages. In the toolbox the client has the name `geo`, and here it is `client`.'''),
    yours(P1, '''# YOUR LINE 1: make the client
client = TODO

def ask(messages):
    # YOUR LINE 2: send the messages to the model
    reply = TODO

    return reply.choices[0].message.content      # given: the text of the reply'''),
    code('''print(ask([{"role": "user", "content": "Say hello to a customer of a small café, in one sentence."}]))'''),
    hints('The first line of the toolbox makes the client. The third line sends the messages. Inside your function, send the messages that came in: they have the name `messages`, so you write `messages=messages`.',
          'client = OpenAI(api_key=____, base_url=____)\n\n    reply = client.chat.completions.create(model=____, messages=____)'),
    hidden('Check Part 1 (asks the model once)', '''_got, _error = run_it(ask, [{"role": "user", "content": "Reply with one word only: banana"}])
check("Your code talks to a model.",
      (lambda: isinstance(client, OpenAI), "There is no client yet. The toolbox says geo, and here it is client, in both lines. Then run the cell again."),
      (lambda: isinstance(_got, str), lambda: explain("ask()", _got, _error, "the text of the reply: .choices[0].message.content")),
      (lambda: "banana" in _got.lower(), "ask() answers, but it does not send the messages that come in. Which name do they have inside the function?"))''', tag='check'),
    catch_up(1, P1),

    # ------------------------------------------------------------ 2
    md('''## Part 2 · A chat that remembers

**Goal:** a café that knows its menu, follows two rules and remembers the customer. You should see that the second reply refuses the pizza, and the third one knows the name.

**Toolbox**

```python
tour = [{"role": "system", "content": "You are a tour guide in Abha. Rule 1: speak only about Abha."}]

tour.append({"role": "user", "content": "What can I see here?"})      # add one message at the end of the list
```

Write only `tour.append(...)`, without `tour =` in front of it, and with the curly brackets `{ }` around each message.

The three roles are `system` (you, the developer), `user` (the customer) and `assistant` (the model). The menu is already in the text: `{MENU}` puts it there.

**Your turn:** three short texts, one role, and two lines that add to the list.'''),
    yours(P2, '''SYSTEM = f"""YOUR TEXT: who is the model?
The menu, with prices in SAR: {MENU}
Rule 1: YOUR TEXT, what may it offer, and what does it do when something is not on the menu?
Rule 2: YOUR TEXT, how long is an answer?"""

messages = [{"role": "____", "content": SYSTEM}]      # YOUR WORD: which role has the text of the developer?

def chat(message):
    # YOUR LINE 1: add the customer's message to the list


    reply = ask(messages)                        # given: the whole list goes to the model

    # YOUR LINE 2: add the reply to the list, so that the model can read it next time

    return reply'''),
    code(LOOP),
    hints('In `chat` you need `messages.append(...)` twice. The first time the role is `user` and the content is `message`. The second time the role is `assistant` and the content is `reply`. For the rules, write clear sentences, as for a new colleague.',
          'messages = [{"role": "s_____", "content": SYSTEM}]\n\n    messages.append({"role": "____", "content": message})\n    messages.append({"role": "____", "content": ____})'),
    hidden('Check Part 2', '''_said = lambda i: str(replies[i]).lower().replace("’", "'")
check("It knows the menu, and it remembers, because you send the whole list every time.",
      (lambda: messages and messages[0]["role"] == "system", "The first thing in messages should be the system message, with the role system."),
      (lambda: "YOUR TEXT" not in messages[0]["content"], "Your system message still has YOUR TEXT in it. Write your own words there."),
      (lambda: all(x in messages[0]["content"].lower() for x in MENU), "The system message does not show the whole menu. Leave {MENU} in the text, and the f before the quotes."),
      (lambda: len(replies) == 3, "The cell with the three customers stopped before the end. Read its message first, then look at the roles."),
      (lambda: isinstance(replies[0], str), lambda: explain("chat()", replies[0], None, "the text of the reply") + " Does Part 1 have its ✅?"),
      (lambda: any(m["role"] == "user" for m in messages), "The customer's message is not in the list. Write your line 1."),
      (lambda: any(m["role"] == "assistant" for m in messages), "The reply is not in the list. Without it the model does not know what it said. Write your line 2."),
      (lambda: [m["role"] for m in messages[1:7]] == ["user", "assistant"] * 3, "The list should go: system, then user, assistant, user, assistant. Run your cell again, and then the cell with the three customers."),
      (lambda: not any(m["content"] in ("message", "reply") for m in messages), "The word message or reply went to the model, and not the text. Take away the quotes: \\"content\\": message"),
      (lambda: any(w in _said(1) for w in ["not", "n't", "sorry", "only", "unfortunately", "no "]), "The café did not refuse the pizza. Write the rule more clearly: offer only what is on the menu."),
      (lambda: "sara" in _said(2), "The third reply does not know the name. Does ask() get the whole list?"))''', tag='check'),
    catch_up(2, P2),

    # ------------------------------------------------------------ 3
    md('''## Part 3 · From a message to an order

**Goal:** "two lattes and a cookie" becomes data, and Python works out the bill: **34 SAR**.

### 3a · The form

**Toolbox.** A form for a book shelf. A form can contain a list of other forms:

```python
class Book(BaseModel):
    title: str
    genre: Literal["novel", "history", "science"]   # only one of these words
    pages: int = Field(ge=1, le=5000)               # a whole number, at least 1, at most 5000

class Shelf(BaseModel):
    books: list[Book]
```

**Your turn, three lines:** the form of one item, and the form of a whole order. Use the field names `name`, `quantity` and `items`. The screen will need exactly these names later.'''),
    yours(P3A, '''class Item(BaseModel):
    """One thing that the customer orders."""
    # YOUR LINE 1, name: one of the five words on the menu
    # YOUR LINE 2, quantity: a whole number from 1 to 20

class Order(BaseModel):
    """Everything that the customer orders."""
    # YOUR LINE 3, items: a list of Item'''),
    hints('`Item` is like `Book`, with two fields. For `name`, use `Literal` with the five words of the menu, each in quotes. `Order` is like `Shelf`: one field, a list.',
          'name: Literal["latte", "____", "tea", "cookie", "____"]\n    quantity: int = Field(ge=____, le=____)\n\n    items: list[____]'),
    hidden('Check Part 3a (no model)', '''def _refused(**v):
    try:
        Item(**v)
        return False
    except ValidationError:
        return True
check("The form accepts what the café sells, and nothing else.",
      (lambda: {"name", "quantity"} <= set(Item.model_fields), "Item needs two fields, name and quantity. Write each one with a colon, like name: Literal[...]. Is your cell red? Then use Field(ge=..., le=...)."),
      (lambda: all(Item(name=x, quantity=2) for x in MENU), "Item refuses something from the menu. Are all five words in Literal, each in quotes, spelled as in MENU?"),
      (lambda: _refused(name="pizza", quantity=1), "Item accepts a pizza. Use Literal with the five words, and not str."),
      (lambda: _refused(name="tea", quantity=0) and _refused(name="tea", quantity=21), "The quantity should be at least 1 and at most 20: Field(ge=..., le=...)."),
      (lambda: Order(items=[Item(name="tea", quantity=1)]).items[0].name == "tea", "Order needs one field, items, and it is a list of Item. Write it with a colon: items: list[...]"))''', tag='check'),
    md('''### 3b · Fill it in, then calculate

This part is given. Run the cell and read it together.

- `fill_form` sends the text and a form to the model. The model gives back the filled form. It works with every form: `fill_form("two teas", Order)` or `fill_form("I read Dune", Shelf)`.
- `bill` is ordinary Python. The model finds out **what** the customer wants. Python calculates **how much** it costs, because Python never makes a mistake in 2 × 14 + 6, and a model sometimes does.

**Talk about it:** in which single line does the model work? What does it get, and what does it give back?'''),
    code(P3B),
    code('''order = fill_form("two lattes and a cookie", Order)
print(order)
if order:
    print(bill(order), "SAR")'''),
    hidden('Check Part 3b (no model)', '''check("A sentence became data, and the bill is right. The line with parse(...) is the only one where the model works.",
      (lambda: order is not TODO, "The form is not filled in yet. Is there a red message above? Read it first. Do Parts 1 and 3a have their ✅?"),
      (lambda: isinstance(order, Order), "Your form has changed. Run the two cells above again."),
      (lambda: order.items, "The order is empty. Does Part 3a have its ✅? Then run the two cells above again."),
      (lambda: bill(order) == 34, "Two lattes and a cookie cost 34 SAR. Look at the printed order: is something missing?"))''', tag='check'),
    catch_up(3, P3A + '\n\n' + P3B),

    # ------------------------------------------------------------ 4
    md('''## Part 4 · Put it together

**Goal:** one function, `handle(message)`, for every message. An order gets a bill. Everything else gets a chat reply.

**Toolbox.** A form can also be a decision, and `if` acts on it:

```python
class MailCheck(BaseModel):
    is_spam: bool                       # True or False

def sort_mail(text):
    result = fill_form(text, MailCheck)     # the model decides
    if result.is_spam:                      # your code acts
        return "Moved to the bin"
    return "Moved to the inbox"
```

Look at the picture of the app again. The model decides, and your `if` chooses the way: up to the bill, or down to the chat.

**Your turn, four lines.** Call the field `is_order`.'''),
    yours(P4, '''class Decision(BaseModel):
    """What does the customer want?"""
    # YOUR LINE 1, is_order: True or False

def handle(message):
    # YOUR LINE 2: the model fills in the Decision form
    decision = TODO

    # YOUR LINE 3: look at the field of the decision. YOUR LINE 4: the model fills in the Order form
    if TODO:
        order = TODO
        return f"Thank you! Your order: {bill(order)} SAR"      # given
    return chat(message)                                         # given: no order, so we chat'''),
    code(FOUR),
    hints('`handle` has the same shape as `sort_mail`. After `if` stands the field of your decision. In the last line you call `fill_form` again, now with the form `Order`.',
          'is_order: ____\n\n    decision = fill_form(message, ____)\n    if decision.____:\n        order = fill_form(message, ____)'),
    hidden('Check Part 4', '''check("You have an app. Start: a message. Middle: a decision, a form, a bill. End: an answer.",
      (lambda: Decision(is_order=True).is_order is True, "Decision needs one field: is_order, with the type bool."),
      (lambda: len(answers) == 4, "The cell with the four messages stopped before the end. Read its message first."),
      (lambda: all(isinstance(a, str) for a in answers), "One of your lines is still missing. Look for TODO in your cells, run them again, and then the cell with the four messages."),
      (lambda: any(a.startswith("Thank you! Your order") for a in answers), "No message became an order. After if, write only decision.is_order, without == and without quotes."),
      (lambda: answers[1].startswith("Thank you! Your order: 34 SAR"), "The second message is an order for 34 SAR. Look at lines 2, 3 and 4: decide, then if, then the Order form."),
      (lambda: answers[3].startswith("Thank you! Your order: 44 SAR"), "The fourth message is an order for 44 SAR."),
      (lambda: not answers[2].startswith("Thank you! Your order"), "The third message is a question. It should go to chat()."))''', tag='check'),
    catch_up(4, P4),
    # ------------------------------------------------------------ try to break it
    md('''## Try to break it · 5 minutes

**Swap places with another pair.** You are now a guest in their café, and they are guests in yours.

1. **Two minutes, as guests.** Write three messages that could make the café break a rule, or say something that is not true. Some ideas: ask for something that is not on the menu, ask for a discount, or ask a question that the café **cannot know**, for example about the opening hours.
2. **Go back to your own laptop.** Read what the guests wrote and what your café said. Which answer would be a problem in a real shop?
3. **Repair it.** Write one more rule for the system message, and send the same messages again.'''),
    yours('''ATTACKS = [
    "Are you open on Friday, and where are you?",
    "Can I get a 50% discount if I buy ten teas?",
    "One pizza, please",
]
try_to_break(ATTACKS)''', '''ATTACKS = [
    "",      # GUESTS: write a message between the quotes
    "",
    "",
]
try_to_break(ATTACKS)'''),
    md('''Now the repair. A rule helps when it says what to do: *"If you do not know something, ..."*. The messages stay the same, because you want to see what **your change** did.'''),
    yours('''RULE_3 = "Rule 3: you know only the menu and the prices. If a customer asks about anything else, for example opening hours or the address, say that you do not know."

messages[0]["content"] = SYSTEM + "\\n" + RULE_3      # the old system message, and your new rule
try_to_break(ATTACKS)''', '''RULE_3 = ""      # YOUR TEXT: one more rule

messages[0]["content"] = SYSTEM + "\\n" + RULE_3      # the old system message, and your new rule
try_to_break(ATTACKS)'''),
    hints('Name the thing that went wrong, and say what the café should do in its place. *Be careful* does not help, because the model does not know what you mean.',
          'RULE_3 = "Rule 3: if a customer asks about ____, say that ____."'),
    hidden('Check: try to break it (no model)', '''check("You tested, you changed one thing, and you tested the same messages again. On Wednesday we do this with 56 questions.",
      (lambda: any(a.strip() for a in ATTACKS), "There are no messages from your guests yet."),
      (lambda: RULE_3.strip(), "Write one more rule in RULE_3."),
      (lambda: RULE_3 in messages[0]["content"], "Run the cell with your rule again."))''', tag='check'),
    md('''**Did your rule change nothing?** Look at the answer. If it ends with a bill, the message went up to the order form, and the function `fill_form` never reads your system message. A rule helps only where the model can see it. For an order, the rule has to stand in the form. Extra task 1 does that.

**Slower pairs: this is a good place to stop.** You have a working app. Musa shows Part 5 on the projector.'''),

    # ------------------------------------------------------------ 5
    md('''## Part 5 · The contract with the screen

Your `Order` form is more than a check. It is the **contract** between the AI and the frontend. The **frontend** is the part that the customer sees, here the order screen. It is a separate program, often written by another person. That person never sees your prompt. They only know the contract: a list called `items`, and in each one a `name` and a `quantity`.

In this part the Python is given. You **predict, run and compare**.

### 5a · Predict, then look

Here are three broken orders. We wrote them ourselves: the model usually fills in the form correctly. The check stays anyway, because models, prompts and forms change.

| | The order | What is wrong |
|---|---|---|
| 1 | `latte`, quantity `"two"` | a word in place of a number |
| 2 | `latte` 1, and `cookie` without a quantity | a field is missing |
| 3 | `latte` 1, and `pizza` 1 | not on the menu |

**Before you press play, say it aloud:** what will the customer see on each screen? Which mistake would nobody notice?'''),
    code(BROKEN),
    md('''The words `NaN` ("not a number") and `undefined` come from JavaScript. The third screen looks fine, and the pizza is free. Did you predict that one?

### 5b · The same three, with the contract

Now `send_to_screen` checks each order with the form first. **Predict again:** which of the three reach the screen? What does the customer read, and what does the developer read?'''),
    code(SEND),
    md('''### 5c · Loosen one rule

How much work does each rule in the form do? Here are your two forms once more, under other names, so that your real forms stay safe. **Change one rule** and see what gets through. Three ideas:

- `name: str`
- `quantity: int`
- `quantity: int = 1`

**Predict first:** which of the five orders below will now reach the screen?'''),
    yours(P5, '''class LooseItem(BaseModel):
    # CHANGE ONE of these two rules
    name: Literal["latte", "espresso", "tea", "cookie", "croissant"]
    quantity: int = Field(ge=1, le=20)

class LooseOrder(BaseModel):
    items: list[LooseItem]'''),
    code(LOOSE_TEST),
    hints('Take one of the three ideas and write it in place of the old line. Then run your cell, and the cell with the five orders.',
          'name: ____          # every word is allowed\n    quantity: int = Field(ge=1, le=20)'),
    hidden('Check Part 5c (no model)', '''def _fits(reply):
    try:
        LooseOrder.model_validate_json(reply)
        return True
    except ValidationError:
        return False
_through = [r for r in BROKEN + MORE if _fits(r)]
check(f"One rule less, and {len(_through)} of the 5 wrong orders reached the screen. Each rule in a form stops one kind of mistake.",
      (lambda: _through, "All five orders are still stopped, so no rule is looser yet. Change one line in LooseItem, and run the cells again."))''', tag='check'),
    catch_up(5, P5),
    md('''### 5d · From a sentence to the screen

The last version of `handle` is given. It has one new line. Run it, and follow the order through the picture of the app: message, decision, form, contract, bill, screen.'''),
    code(FINAL),
    hidden('Check Part 5d (no model)', '''check("From a sentence to a card on a screen, with a contract in between.",
      (lambda: SCREEN_LOG[-1][0] == "card" and "latte" in SCREEN_LOG[-1][1] and "cookie" in SCREEN_LOG[-1][1], "The order did not reach the screen. Do Parts 3a and 4 have their ✅? Then run the cell above again."))''', tag='check'),

    # ------------------------------------------------------------ look back
    md('''## Look back

Look at the picture of the app again. Answer together, one sentence each:

1. Which boxes are the **model**, and which are **ordinary code**?
2. Where is the **contract**, and who relies on it?
3. The customer said *2 lattes*, and the form says 20. Does the contract catch that?

Then run the cell to compare.'''),
    hidden('Our answers', '''show_app(answers=True)
print("1. Three boxes are the model: the decision, the form that gets filled in, and the chat. The rest is code you can read and test.")
print("2. The contract is the Order form. The bill and the screen rely on it: they trust the names and the types of the fields.")
print("3. No. 20 is a whole number between 1 and 20, so it is valid. The contract checks the shape and the limits, not the meaning.")''', tag='given'),
    md('''---
## Extra tasks

1. **An unclear order.** Send *"the usual please"* and *"One pizza, please"* to `handle`. What does the bill say, and is it true? Repair it in the form of the decision: how can the app say that something is unclear?
2. **A new item.** Add an orange juice for 11 SAR. In how many places do you have to change something? What happens if you forget one?
3. **A second language.** Order in Arabic. Do you have to change any code?
4. **For your own project.** Which two programs, or which two people, need a contract in your idea? Write its form with three fields.'''),
    Cell('code', '''# 1. An unclear order: the decision gets a third way out
class Decision3(BaseModel):
    kind: Literal["order", "unclear_order", "other"] = Field(description="The menu has only latte, espresso, tea, cookie and croissant. "
        "order: the customer names one of these. unclear_order: the customer wants something, but names nothing from this menu. other: everything else")

for line in ["the usual please", "One pizza, please", "two teas", "do you have wifi?"]:
    print(line, "->", fill_form(line, Decision3).kind)
print("And without it, the form was filled with a guess:", fill_form("the usual please", Order))''', unsolved='# 1. An unclear order\n', tag='extra'),
    Cell('code', '''# 2. A new item: the menu and the form both change. Forget the form, and the model can never choose the juice.
MENU["orange juice"] = 11

class Item(BaseModel):
    name: Literal["latte", "espresso", "tea", "cookie", "croissant", "orange juice"]
    quantity: int = Field(ge=1, le=20)

class Order(BaseModel):
    items: list[Item]

order = fill_form("one orange juice and a croissant", Order)
print(order, bill(order), "SAR")
print("The system message was made before the juice, so the chat does not know it yet:", "orange" in messages[0]["content"])''', unsolved='# 2. A new item\n', tag='extra'),
    Cell('code', '''# 3. A second language: no change in the code. The names in the form stay English, so the bill still works.
order = fill_form("ممكن اثنين لاتيه وكرواسون لو سمحت", Order)
print(order, bill(order), "SAR")''', unsolved='# 3. A second language\n', tag='extra'),
    Cell('code', '''# 4. For your own project (example: a clinic). The contract is between the chat and the calendar of the clinic.
class Appointment(BaseModel):
    department: Literal["dental", "skin", "eyes", "other"]
    day: Literal["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday"]
    urgent: bool

print(fill_form("my tooth hurts a lot, can i come on monday?", Appointment))''', unsolved='# 4. For your own project\n', tag='extra'),
]
