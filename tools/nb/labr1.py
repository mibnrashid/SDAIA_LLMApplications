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
    return reply.choices[0].message.content'''

P2 = '''SYSTEM = f"""You are the friendly assistant of a small café.
The menu, with prices in SAR: {MENU}
Rule 1: offer only what is on the menu. If something is not on it, say no politely.
Rule 2: answer in one or two short sentences."""

messages = [{"role": "system", "content": SYSTEM}]

def chat(message):
    messages.append({"role": "user", "content": message})
    reply = ask(messages)
    messages.append({"role": "assistant", "content": reply})
    return reply'''

P3A = '''class Item(BaseModel):
    name: Literal["latte", "espresso", "tea", "cookie", "croissant"]
    quantity: int = Field(ge=1, le=20)

class Order(BaseModel):
    items: list[Item]'''

P3B = '''def fill_form(text, form):
    question = [{"role": "user", "content": text}]
    reply = client.chat.completions.parse(model=MODEL, messages=question, response_format=form)
    return reply.choices[0].message.parsed

def bill(order):
    total = 0
    for item in order.items:
        total = total + MENU[item.name] * item.quantity
    return total'''

P4 = '''class Decision(BaseModel):
    is_order: bool

def handle(message):
    decision = fill_form(message, Decision)
    if decision.is_order:
        order = fill_form(message, Order)
        return f"Thank you! Your order: {bill(order)} SAR"
    return chat(message)'''

P5A = '''def send_to_screen(reply):
    try:
        order = Order.model_validate_json(reply)
        show_screen(reply)
    except ValidationError as problem:
        show_error("Sorry, we could not read your order. Please write it again.")
        for e in problem.errors():
            print("For the developer:", e["loc"], e["msg"])'''

P5B = '''def handle(message):
    decision = fill_form(message, Decision)
    if decision.is_order:
        order = fill_form(message, Order)
        send_to_screen(order.model_dump_json())
        return f"Thank you! Your order: {bill(order)} SAR"
    return chat(message)'''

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
    if value is None:
        return f"{name} gives nothing back. Does it end with return?"
    return f"{name} gives back something, but it has the type {type(value).__name__}. We need {want}."

# ---- a friendly sentence instead of a long red error, when the model does not answer
def _friendly(shell, kind, problem, trace, tb_offset=None):
    text = str(problem) + str(getattr(problem, "body", ""))
    if isinstance(problem, openai.RateLimitError):
        say = ("Today's free requests of this key are used up. Go on with the key of your partner." if "PerDay" in text
               else "Too many requests in one minute. Wait one minute, then run this cell again.")
    elif isinstance(problem, openai.APIConnectionError):
        say = "No connection to the model. Check the internet, then run this cell again."
    elif isinstance(problem, openai.InternalServerError):
        say = "The model is busy. Wait half a minute, then run this cell again."
    elif "api key" in text.lower() or isinstance(problem, openai.AuthenticationError):
        say = "The key was not accepted. Run the Setup cell again, and check that the client gets api_key=KEY."
    else:
        say = "The model did not accept this call. Look at what you send, most of all at messages=... It says: " + text.split("'message': ")[-1][:120] + " ..."
    print("❌", say)

if get_ipython():
    get_ipython().set_custom_exc((openai.APIError,), _friendly)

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
    show_screen(reply)'''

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

Yesterday you met the pieces one by one: a call, a list of messages, a system message, a form. Today you put them together and build **one small app with your own hands**: the assistant of a café. A customer writes. The app chats. When the message is an order, the app turns it into data, and Python works out the bill.

**Work in twos.** One person types. The other reads the toolbox aloud and looks for mistakes. **Swap at every part.**

**Each part has the same six pieces**

1. **Goal:** what you build, and what you should see.
2. **Toolbox:** the commands you need, with an example about something else. Change it so that it fits the café.
3. **Your turn:** an almost empty cell. The comments say what comes first, in the middle and at the end. The lines are yours. Replace the three dots `...` when you start.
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

A function takes something in and gives something back with `return`:

```python
def double(number):
    return number * 2
```

`KEY`, `URL` and `MODEL` come from the Setup cell. **Your turn.** First make the client. Give it the name `client`, and write this line above the function, because we use it again later. Then write the function.'''),
    yours(P1, '''# start: make the client, with the name client


def ask(messages):
    # middle: send the messages to the model

    # end: return the text of the reply
    ...'''),
    code('''print(ask([{"role": "user", "content": "Say hello to a customer of a small café, in one sentence."}]))'''),
    hints('The first line of the toolbox makes the client. The third line sends the messages: inside your function, send the messages that came in. They have the name `messages`, so you write `messages=messages`. The last line shows where the text is. Give it back with `return`, not with `print`.',
          'client = OpenAI(api_key=____, base_url=____)\n\n    reply = client.chat.completions.create(model=____, messages=____)\n    return reply.choices[0].____.____'),
    hidden('Check Part 1 (asks the model once)', '''_got, _error = run_it(ask, [{"role": "user", "content": "Reply with one word only: banana"}])
check("Your code talks to a model.",
      (lambda: isinstance(client, OpenAI), "There is no client yet. Make it above the function, and call it client."),
      (lambda: isinstance(_got, str), lambda: explain("ask()", _got, _error, "the text of the reply: .choices[0].message.content")),
      (lambda: "banana" in _got.lower(), "ask() answers, but it does not send the messages that come in. Which name do they have inside the function?"))''', tag='check'),
    catch_up(1, P1),

    # ------------------------------------------------------------ 2
    md('''## Part 2 · A chat that remembers

**Goal:** a café that knows its menu, follows two rules and remembers the customer. You should see that the second reply refuses the pizza, and the third one knows the name.

**Toolbox**

```python
shopping = []                                       # an empty list
shopping.append({"item": "milk", "count": 2})       # add one thing at the end

HOURS = {"museum": "9 to 5", "park": "all day"}
text = f"Opening hours: {HOURS}"                    # the f puts the value into the text

tour = [{"role": "system", "content": f"You are a tour guide in Abha. {text}"}]

def translate(word):
    answer = ask([{"role": "user", "content": f"Say in French: {word}"}])     # keep the reply under a name
    print("One more word translated")                                         # now you can do something else first
    return answer                                                             # and give it back at the end
```

Use three quotes, `f"""..."""`, when a text needs more than one line. The three roles are `system` (you, the developer), `user` (the customer) and `assistant` (the model). The menu is in `MENU`.'''),
    yours(P2, '''# start: the system message. Who is the model? What is on the menu? Two rules:
#        offer only what is on the menu, and answer in one or two short sentences
SYSTEM = "..."

# a list with the name messages. The first thing in it is the system message
messages = []

def chat(message):
    # start: add the customer's message to the list

    # middle: send the whole list to the model with ask()

    # end: add the reply to the list, and return it
    ...'''),
    code(LOOP),
    hints('In `chat` you need `messages.append(...)` twice. The first time the role is `user` and the content is the message. Then you call `ask` with the whole list. The second time the role is `assistant` and the content is the reply. To put the menu into the text, write an `f` before the quotes and `{MENU}` inside.',
          'messages = [{"role": "____", "content": SYSTEM}]\n\n    messages.append({"role": "____", "content": message})\n    reply = ask(____)\n    messages.append({"role": "assistant", "content": ____})\n    return ____'),
    hidden('Check Part 2', '''_said = lambda i: str(replies[i]).lower().replace("’", "'")
check("It knows the menu, and it remembers, because you send the whole list every time.",
      (lambda: messages and messages[0]["role"] == "system", "The first thing in messages should be the system message, with the role system."),
      (lambda: all(x in messages[0]["content"].lower() for x in MENU), "The system message does not show the whole menu. Put {MENU} into the text, and an f before the quotes."),
      (lambda: len(replies) == 3, "The cell with the three customers stopped before the end. Read its message first. Often the reason is ask(message): the model needs the whole list, ask(messages)."),
      (lambda: isinstance(replies[0], str), lambda: explain("chat()", replies[0], None, "the text of the reply")),
      (lambda: any(m["role"] == "user" for m in messages), "The customer's message is not in the list. Add it before you call ask()."),
      (lambda: any(m["role"] == "assistant" for m in messages), "The reply is not in the list. Without it the model does not know what it said."),
      (lambda: [m["role"] for m in messages[1:7]] == ["user", "assistant"] * 3, "The list should go: system, then user, assistant, user, assistant. Run your cell again, and then the cell with the three customers."),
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

**Your turn** (delete the `...`): the form of one item, and the form of a whole order. Use the field names `name`, `quantity` and `items`. The screen will need exactly these names later.'''),
    yours(P3A, '''class Item(BaseModel):
    # name: one of the five words on the menu
    # quantity: a whole number from 1 to 20
    ...

class Order(BaseModel):
    # items: a list of Item
    ...'''),
    hints('`Item` is like `Book`, with two fields. For `name`, use `Literal` with the five words of the menu, each in quotes. `Order` is like `Shelf`: one field, a list.',
          'name: Literal["latte", "____", "tea", "cookie", "____"]\n    quantity: int = Field(ge=____, le=____)\n\n    items: list[____]'),
    hidden('Check Part 3a (no model)', '''def _refused(**v):
    try:
        Item(**v)
        return False
    except ValidationError:
        return True
check("The form accepts what the café sells, and nothing else.",
      (lambda: {"name", "quantity"} <= set(Item.model_fields), "Item needs two fields: name and quantity."),
      (lambda: all(Item(name=x, quantity=2) for x in MENU), "Item refuses something from the menu. Are all five words in Literal, spelled as in MENU?"),
      (lambda: _refused(name="pizza", quantity=1), "Item accepts a pizza. Use Literal with the five words, and not str."),
      (lambda: _refused(name="tea", quantity=0) and _refused(name="tea", quantity=21), "The quantity should be at least 1 and at most 20: Field(ge=..., le=...)."),
      (lambda: Order(items=[Item(name="tea", quantity=1)]).items[0].name == "tea", "Order needs one field, items, and it is a list of Item."))''', tag='check'),
    md('''### 3b · Fill it in, then calculate

**Toolbox.** The method `parse` sends the form together with the message. The model fills it in, and you get an object with fields:

```python
note = [{"role": "user", "content": "I finished Dune, 600 pages, and a history of Oman, 300 pages"}]
result = client.chat.completions.parse(model=MODEL, messages=note, response_format=Shelf)
shelf = result.choices[0].message.parsed

pages = 0
for book in shelf.books:
    pages = pages + book.pages          # 900
```

A price from a dictionary: `MENU["tea"]` is 8.

The model finds out **what** the customer wants. Python calculates **how much** it costs, because Python never makes a mistake in 2 × 14 + 6, and a model sometimes does.

A form can go into a function like any other value. So one function is enough for every form: `fill_form("two teas", Order)` and `fill_form("I read Dune", Shelf)`. Inside the function, the form that came in has the name `form`.

**Your turn:**'''),
    yours(P3B, '''def fill_form(text, form):
    # start: a list with one message, the text of the customer

    # middle: send it with client.chat.completions.parse, together with the form

    # end: return the filled form
    ...

def bill(order):
    # start: the total is 0

    # middle: for each item in order.items, add its price times its quantity

    # end: return the total
    ...'''),
    code('''order = fill_form("two lattes and a cookie", Order)
print(order)
if order:
    print(bill(order), "SAR")'''),
    hints('In `fill_form`, copy the call from the toolbox and change three things: the messages, the form (`response_format=form`) and the end (`return`). In `bill`, use the loop with the pages: the price is `MENU[item.name]`, and you multiply it by `item.quantity`.',
          'reply = client.chat.completions.parse(model=MODEL, messages=____, response_format=____)\n    return reply.choices[0].message.____\n\n    total = 0\n    for item in order.____:\n        total = total + MENU[item.____] * item.____\n    return total'),
    hidden('Check Part 3b (asks the model once)', '''class _Pet(BaseModel):
    animal: Literal["cat", "dog"]
_got, _error = run_it(fill_form, "I have a dog at home", _Pet)
_sum, _stop = run_it(bill, Order(items=[Item(name="tea", quantity=3), Item(name="cookie", quantity=1)]))
check("A sentence became data, and the bill is right.",
      (lambda: isinstance(_got, BaseModel), lambda: explain("fill_form()", _got, _error, "the filled form: end with .parsed, and not with .content" if isinstance(_got, str) else "the filled form: .choices[0].message.parsed")),
      (lambda: isinstance(_got, _Pet), "fill_form() always uses the same form. Send the one that came in: response_format=form"),
      (lambda: isinstance(_sum, (int, float)), lambda: explain("bill()", _sum, _stop, "a number")),
      (lambda: _sum == 30, lambda: f"bill() gives {_sum} for three teas and a cookie, and it should be 30. Start at 0, add price × quantity for each item, and put return after the loop, not inside it."),
      (lambda: isinstance(order, Order), "fill_form() works now. Run the cell above again, so that order is new."),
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
    result = fill_form(text, MailCheck)
    if result.is_spam:
        return "Moved to the bin"
    return "Moved to the inbox"
```

You already have `fill_form`, `bill` and `chat`. Look at the picture of the app again. The model decides, and your `if` chooses the way: up to the bill, or down to the chat.

**Your turn.** Call the field `is_order`.'''),
    yours(P4, '''class Decision(BaseModel):
    # is_order: True or False
    ...

def handle(message):
    # start: let the model fill in the Decision form

    # middle: if it is an order, fill in the Order form, and return a text with the bill

    # end: if it is not an order, return the reply of chat()
    ...'''),
    code(FOUR),
    hints('`handle` has the same shape as `sort_mail`. In the `if` you call `fill_form` a second time, now with `Order`, and you return an f-string with `{bill(order)}` in it. After the `if` there is one line left: the chat.',
          'decision = fill_form(message, ____)\n    if decision.____:\n        order = fill_form(message, ____)\n        return f"Your order: {____} SAR"\n    return chat(____)'),
    hidden('Check Part 4', '''check("You have an app. Start: a message. Middle: a decision, a form, a bill. End: an answer.",
      (lambda: Decision(is_order=True).is_order is True, "Decision needs one field: is_order, with the type bool."),
      (lambda: len(answers) == 4, "The cell with the four messages stopped before the end. Read its message first."),
      (lambda: all(a is not None for a in answers), "handle() gives nothing back for one of the messages. Both ways need a return."),
      (lambda: all(isinstance(a, str) for a in answers), "handle() gives back a number or an object for an order. Put it into a text: f\\"Your order: {bill(order)} SAR\\""),
      (lambda: "34" in answers[1], "The second message is an order for 34 SAR. Is the bill in the text that you return?"),
      (lambda: "44" in answers[3], "The fourth message is an order for 44 SAR."),
      (lambda: "SAR" not in answers[2] or "tea" in answers[2].lower(), "The third message is a question. It should go to chat()."))''', tag='check'),
    catch_up(4, P4),
    md('''**Slower pairs: this is a good place to stop.** You have a working app. Musa shows Part 5 on the projector.'''),

    # ------------------------------------------------------------ 5
    md('''## Part 5 · The contract with the screen

Your `Order` form is more than a check. It is the **contract** between the AI and the frontend. The frontend (here, the order screen) is a separate program, often written by another person. That person never sees your prompt. They only know the contract: a list called `items`, and in each one a `name` and a `quantity`.

### 5a · The screen without a check

Here are three broken replies. We wrote them ourselves: when the schema is enforced, the model rarely breaks the shape. The check stays anyway, because models, prompts and forms change.

Run the cell. The page calculates with whatever it receives. **Talk about it:** what is wrong on each screen? Which one would nobody notice?'''),
    code(BROKEN),
    md('''The words `NaN` ("not a number") and `undefined` come from JavaScript. The third screen looks fine, and the pizza is free.

### 5b · The contract in front of the screen

**Goal:** `send_to_screen(reply)` lets only a valid order through. For a broken one, the customer sees a friendly message, and the developer sees the exact field and reason.

**Toolbox.** Python tries the lines under `try`. If the check fails, it leaves them at once and goes on under `except`. Each error has `loc`, the field, and `msg`, the reason:

```python
text = '{"title": "Dune", "genre": "cooking", "pages": 600}'
try:
    book = Book.model_validate_json(text)       # checks the text against the form
    print("On the shelf:", book.title)
except ValidationError as problem:
    print("This book cannot go on the shelf.")
    for e in problem.errors():
        print(e["loc"], e["msg"])               # ('genre',) Input should be 'novel', 'history' or 'science'
```

Two functions are given: `show_screen(reply)` draws the order card, and `show_error("a text")` draws a message for the customer.'''),
    yours(P5A, '''def send_to_screen(reply):
    # start: try to check the reply with the Order form

    # middle: it is valid, so show it on the screen

    # end: it is not valid. A friendly show_error(...) for the customer,
    #      and print the field and the reason for the developer
    ...'''),
    code('''for reply in BROKEN:
    send_to_screen(reply)'''),
    hints('Four things go into the function: `try:`, then the check and `show_screen(reply)` inside it, then `except ValidationError as problem:`, then `show_error(...)` and the loop that prints. The text you check is `reply`, and the form is `Order`.',
          'try:\n        Order.model_validate_json(____)\n        show_screen(____)\n    except ValidationError as problem:\n        show_error("____")\n        for e in problem.errors():\n            print(e["____"], e["____"])'),
    hidden('Check Part 5b (no model)', '''def _try(reply):
    before = len(SCREEN_LOG)
    with capture_output() as said:
        _, error = run_it(send_to_screen, reply)
    return [k for k, _ in SCREEN_LOG[before:]], said.stdout, error
_good = _try('{"items": [{"name": "tea", "quantity": 1}]}')
_bad = [_try(b) for b in BROKEN]
check("Broken data stops at the contract, and a good order goes through.",
      (lambda: not _good[2], lambda: "send_to_screen() stopped with an error. Read it slowly: " + _good[2]),
      (lambda: "needs the JSON text" not in _good[1], "show_screen needs the text that came in: show_screen(reply)"),
      (lambda: _good[0] != ["error"], "A good order was refused. Is Order the form that you check with?"),
      (lambda: _good[0] == ["card"], "A good order does not reach the screen. Call show_screen(reply) after the check."),
      (lambda: not any(b[2] for b in _bad), lambda: "A broken order stops your function. Is the check inside try, with except ValidationError below it? The error: " + next(b[2] for b in _bad if b[2])),
      (lambda: all("card" not in b[0] for b in _bad), "A broken order still reaches the screen. The check must come before show_screen, both inside try."),
      (lambda: all(b[0] == ["error"] for b in _bad), "For a broken order, call show_error with a friendly sentence, once."),
      (lambda: "quantity" in _bad[0][1], "The developer sees nothing yet. Print e[\\"loc\\"] and e[\\"msg\\"] for each error in problem.errors()."))''', tag='check'),
    md('''### 5c · Connect it

**Goal:** a real order ends on the screen.

**Toolbox.** From an object back to JSON text, ready to travel to another program:

```python
book = Book(title="Dune", genre="novel", pages=600)
book.model_dump_json()          # '{"title":"Dune","genre":"novel","pages":600}'
```

**Your turn:** copy your `handle` from Part 4 into this cell. Add one line to the order branch, before `return`: send the order to the screen.'''),
    yours(P5B, '''# copy your handle(message) from Part 4 here, and add one line



'''),
    code('''print(handle("Hello! Two lattes and a cookie, please"))'''),
    hints('The new line stands after `order = ...` and before `return`. `send_to_screen` needs JSON text, so turn the order into text first.',
          '        send_to_screen(order.____())'),
    hidden('Check Part 5c (asks the model twice)', '''_sent, _real, _before = [], send_to_screen, len(SCREEN_LOG)
def send_to_screen(reply):
    _sent.append(reply)
    return _real(reply)
with capture_output():
    _answer, _error = run_it(handle, "one espresso and two teas")
send_to_screen = _real
check("From a sentence to a card on a screen, with a contract in between.",
      (lambda: not _error, lambda: "handle() stopped with an error. Read it slowly: " + _error),
      (lambda: _sent, "handle() does not call send_to_screen. The line belongs in the order branch, before return: Python never reaches a line after return."),
      (lambda: isinstance(_sent[0], str), "send_to_screen got an object. Turn the order into text first: order.model_dump_json()"),
      (lambda: SCREEN_LOG[-1][0] == "card" and "espresso" in SCREEN_LOG[-1][1], "The screen shows an error. Send order.model_dump_json()"),
      (lambda: "26" in str(_answer), "handle() should still return the text with the bill."))''', tag='check'),
    catch_up(5, P5A + '\n\n' + P5B),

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

1. **An unclear order.** Send *"the usual please"* to `handle`. What does the form say, and is it true? Repair it: how can the app say that it does not know?
2. **A new item.** Add an orange juice for 11 SAR. In how many places do you have to change something? What happens if you forget one?
3. **A second language.** Order in Arabic. Do you have to change any code?
4. **For your own project.** Which two programs, or which two people, need a contract in your idea? Write its form with three fields.'''),
    Cell('code', '''# 1. An unclear order: the decision gets a third way out
class Decision3(BaseModel):
    kind: Literal["order", "unclear_order", "other"] = Field(description="unclear_order: the customer wants something but does not name an item of the menu")

for line in ["the usual please", "two teas", "do you have wifi?"]:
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
