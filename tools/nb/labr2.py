"""Review 2: a pair builds a small RAG app about the rules of a gym. The openai library only, no course files."""
from .common import Cell, code, md
from .labr1 import GIVEN as GIVEN1
from .labr1 import catch_up, hidden, hints, yours

META = dict(id='R2', file='Lab_R2', day=3, title='Build a small RAG app', review=True)

# ---------------------------------------------------------------- what the pair writes

P0 = '''my_order = [2, 5, 8, 3, 1, 7, 4, 6]

once = [2, 5]
every_question = [8, 3, 1, 7, 4, 6]'''

P1 = '''def cut(page):
    chunks = []
    for part in page.split("\\n\\n"):
        part = part.strip()
        if part:
            chunks.append(part)
    return chunks'''

P2 = '''def embed(texts):
    reply = client.embeddings.create(model=EMBED_MODEL, input=texts)
    return [d.embedding for d in reply.data]'''

P3 = '''def cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    length_a = sum(x * x for x in a) ** 0.5
    length_b = sum(y * y for y in b) ** 0.5
    return dot / (length_a * length_b)'''

P4 = '''def search(question, k=3):
    question_vector = embed([question])[0]
    scored = []
    for chunk, vector in zip(chunks, vectors):
        scored.append((cosine(question_vector, vector), chunk))
    scored.sort(reverse=True)
    return scored[:k]'''

P5 = '''SYSTEM = """You answer questions of the members of a gym.
Use only the rules between <rules> and </rules>. Never use other knowledge.
If the answer is not in these rules, set found to false and leave text empty.
Answer in one or two short sentences. Put the number of the rule you used into the field rule."""

class Answer(BaseModel):
    found: bool
    text: str
    rule: int

def answer(question):
    hits = search(question)
    rules = "\\n\\n".join(chunk for score, chunk in hits)
    messages = [{"role": "system", "content": SYSTEM},
                {"role": "user", "content": f"<rules>\\n{rules}\\n</rules>\\n\\nQuestion: {question}"}]
    a = fill_form(messages, Answer)
    if not a.found:
        return "I cannot find this in the rules. Please ask the front desk."
    return f"{a.text} [Rule {a.rule}]"'''

P6A = '''def send_to_card(a, hits):
    sent = [number(chunk) for score, chunk in hits]
    if not a.found:
        show_refusal("I cannot find this in the rules. Please ask the front desk.")
    elif a.rule not in sent:
        show_refusal("I am not sure about this. Please ask the front desk.")
        print("For the developer: rule", a.rule, "was not sent. Sent:", sent)
    else:
        show_card(a.text, a.rule)'''

P6B = '''def ask_gym(question):
    hits = search(question)
    rules = "\\n\\n".join(chunk for score, chunk in hits)
    messages = [{"role": "system", "content": SYSTEM},
                {"role": "user", "content": f"<rules>\\n{rules}\\n</rules>\\n\\nQuestion: {question}"}]
    a = fill_form(messages, Answer)
    send_to_card(a, hits)'''

# a late pair ticks only one box, so Catch up 4, 5 and 6 load the parts before them too
LOAD_BEFORE = P1 + '\n\n' + P2 + '\n\n' + P3 + '\n\n'
MAKE_READY = '''if len(globals().get("chunks") or []) != 12:
    chunks = cut(PAGE)
if len(globals().get("vectors") or []) != 12:
    vectors = embed(chunks)'''

# ---------------------------------------------------------------- given code

SETUP = '''!pip -q install openai pydantic
import os
from openai import OpenAI
from pydantic import BaseModel

KEY = os.environ.get("GEMINI_API_KEY")
if not KEY:
    try:
        from google.colab import userdata
        KEY = userdata.get("GEMINI_API_KEY")
    except Exception:
        KEY = None

MODEL = "gemini-3.5-flash-lite"            # writes text
EMBED_MODEL = "gemini-embedding-001"       # turns text into a vector
client = OpenAI(api_key=KEY or "missing", base_url="https://generativelanguage.googleapis.com/v1beta/openai/")

def fill_form(messages, form):
    """You wrote this one yesterday: it sends messages and gives back a filled form."""
    reply = client.chat.completions.parse(model=MODEL, messages=messages, response_format=form)
    return reply.choices[0].message.parsed

print("Key found. You can start." if KEY else "No key found. Click Grant access, or check the name GEMINI_API_KEY in Secrets (the key icon on the left). Then run this cell again.")'''

PAGE = '''PAGE = """
Rule 1: Opening hours
The gym is open from 6:00 to 23:00. On Friday it opens at 14:00.

Rule 2: Entry
Show the member card in your app at the door. Without the app, the front desk finds you with your phone number.

Rule 3: Guests
Each member may bring one guest a week. A guest pays 30 SAR and must be at least 16 years old.

Rule 4: Freezing a membership
You can pause your membership once a year, for up to 30 days. Write to the front desk at least 3 days before.



Rule 5: Cancelling
In the first 14 days you can cancel and get all your money back. Later we return the full months that are left, minus 100 SAR.

Rule 6: Lockers
Lockers are free for one day. Every night we open them, and we keep what we find for 7 days.

Rule 7: Clothes and shoes
Wear a shirt and clean sports shoes at all times. Sandals are not allowed.

Rule 8: Weights
Put the weights back after use. For heavy lifts, ask a trainer to stand beside you.



Rule 9: Classes
Book a class in the app up to 7 days before. If you miss two classes without cancelling, you cannot book for one week.

Rule 10: Trainers
The first hour with a trainer is free. After that, one hour costs 120 SAR.

Rule 11: Children
Children under 12 may not enter the training area. The play room is open from 16:00 to 20:00.

Rule 12: Photos
You may take photos of yourself. Do not film other members.
"""
print(PAGE)'''

RUN_IT = r'''TIPS = [
    ("can't multiply sequence", "cosine() needs two vectors. Did you forget [0] after embed([question])? Or did you give it a text?"),
    ("append() takes exactly one", "append takes one thing. Make a pair with a second pair of brackets: scored.append((score, chunk))"),
    ("expected str instance, tuple", "Each hit is a pair (score, chunk). Join only the chunks: chunk for score, chunk in hits"),
    ("'NoneType' object is not subscriptable", "sort() changes the list and gives nothing back. Write it on its own line, and return the list on the next line. No sort there? Then an earlier part still gives nothing back."),
    ("got 'tuple'", "Each hit is a pair (score, chunk). Write: for score, chunk in hits"),
    ("'list' object has no attribute 'embedding'", "result.data is a list. Take .embedding from each item: [d.embedding for d in result.data]"),
    ("argument: 'form'", "fill_form needs two things: the messages and your form, Answer"),
    ("is not defined", "Is this name from the toolbox, or is it written differently in your code?"),
]

def not_ready(name):
    """A sentence if Python could not read the student's last version, or never saw it."""
    mine = [c for c in In if f"def {name}(" in c]
    if mine:
        try:
            compile(mine[-1], "cell", "exec")
        except SyntaxError as problem:
            return f"Python could not read your cell with {name}(): {problem.msg}, line {problem.lineno}. Repair this first. Look at the brackets, the colon, and the spaces at the start of the lines."
    if name not in globals():
        return f"Python does not know {name}() yet. Run your cell first. If it is red, repair that. Is the name written like this: {name}?"

def run_it(name, *values):
    """What the function gives back, and the error if it stopped."""
    problem = not_ready(name)
    if problem:
        return None, problem
    try:
        return globals()[name](*values), None
    except openai.APIError:
        raise                       # too many requests, no connection: the friendly sentence below speaks
    except Exception as problem:
        text = f"{type(problem).__name__}: {str(problem)[:160]}"
        tip = next((t for part, t in TIPS if part in text), "Read it slowly.")
        return None, f"{name}() stopped with an error: {text}\n   {tip}"

def explain(name, value, error, want):
    if error:
        return error
    if value is None:
        return f"{name} gives nothing back. Does it end with return?"
    return f"{name} gives back something, but it has the type {type(value).__name__}. We need {want}."

'''

_first = GIVEN1.split('# ---- the order screen of the café')[0]
_a, _b = _first.index('def run_it('), _first.index('# ---- a friendly sentence')
GIVEN = _first[:_a] + RUN_IT + _first[_b:] + '''# ---- the answer card of the gym
import re as _re
CARD_LOG = []
_BOX = "font-family:Arial,sans-serif;max-width:560px;background:#ffffff;color:#1d2433;border:1px solid #c9d1dc;border-radius:12px;overflow:hidden;margin:6px 0 12px;font-size:16px;line-height:1.5"
_BAR = "color:#ffffff;padding:8px 14px;font-weight:bold"

def number(chunk):
    """The number of a rule: number("Rule 3: Guests ...") is 3."""
    found = _re.match(r"Rule (\\\\d+)", chunk)
    return int(found[1]) if found else None

def show_card(text, rule):
    """The answer, and the original rule under it. If there is no such rule, the card says undefined."""
    CARD_LOG.append(("card", rule))
    original = next((p.strip() for p in PAGE.split("\\\\n\\\\n") if number(p.strip()) == rule), f"rule {rule} is undefined")
    display(HTML(f"""<div style="{_BOX}"><div style="background:#0e6b55;{_BAR}">Gym assistant</div>
<div style="padding:10px 14px">{_html.escape(str(text))}</div>
<div style="padding:8px 14px;background:#fdeecb;border-top:1px solid #c9d1dc;font-size:15px;white-space:pre-line"><b>Source:</b> {_html.escape(original)}</div></div>"""))

def show_refusal(text):
    """A friendly sentence when there is no answer."""
    CARD_LOG.append(("refusal", None))
    display(HTML(f"""<div style="{_BOX}"><div style="background:#5b6675;{_BAR}">Gym assistant</div>
<div style="padding:10px 14px">{_html.escape(str(text))}</div></div>"""))

# ---- the finished app (saved text) and its picture
def show_goal():
    print("MEMBER: I will travel for three weeks. Can I stop paying?")
    show_card("@@GOAL@@", 4)
    print("MEMBER: Do you have a swimming pool?")
    show_refusal("I cannot find this in the rules. Please ask the front desk.")
    show_app()

def show_app(answers=False):
    model, plain = ("#1d2433", "#e9f7f1") if answers else ("#ffffff",) * 2
    def box(x, y, w, title, sub, fill):
        ink = "#ffffff" if fill == "#1d2433" else "#1d2433"
        return (f'<rect x="{x}" y="{y}" width="{w}" height="64" rx="10" fill="{fill}" stroke="#0e8264" stroke-width="2"/>'
                f'<text x="{x + w / 2}" y="{y + 28}" text-anchor="middle" font-size="16" font-weight="bold" fill="{ink}">{title}</text>'
                f'<text x="{x + w / 2}" y="{y + 49}" text-anchor="middle" font-size="14" fill="{ink}">{sub}</text>')
    def arrow(d):
        return f'<path d="{d}" fill="none" stroke="#5b6675" stroke-width="2" marker-end="url(#tip)"/>'
    def word(x, y, t, size=15):
        return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="bold" fill="#5b6675">{t}</text>'
    note = '<text x="20" y="312" font-size="15" fill="#1d2433">Dark: a model. Green: ordinary Python.</text>' if answers else ""
    display(HTML(f"""<svg viewBox="0 0 960 {325 if answers else 290}" style="width:100%;max-width:960px;background:#ffffff;border:1px solid #c9d1dc;border-radius:12px;font-family:Arial,sans-serif">
<defs><marker id="tip" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#5b6675"/></marker></defs>
{word(20, 26, "Once, before the first question")}{word(20, 176, "For every question")}
{box(15, 40, 130, "Page", "12 rules", plain)}{box(195, 40, 140, "Cut", "12 chunks", plain)}{box(385, 40, 150, "Vectors", "one for each chunk", model)}
{box(15, 190, 130, "Question", "from the member", plain)}{box(195, 190, 140, "Vector", "of the question", model)}{box(385, 190, 150, "Search", "cosine, best three", plain)}{box(585, 190, 150, "Answer", "only from the three", model)}{box(785, 190, 160, "Card", "answer and source", plain)}
{arrow("M145,72 L191,72")}{arrow("M335,72 L381,72")}{arrow("M460,104 L460,186")}{arrow("M145,222 L191,222")}{arrow("M335,222 L381,222")}{arrow("M535,222 L581,222")}{arrow("M735,222 L781,222")}{note}</svg>"""))

print("Ready.")'''.replace('\\\\', '\\')
GIVEN = GIVEN.replace('@@GOAL@@', "You can pause your membership once a year for up to 30 days if you write to the front desk at least 3 days before.")

QUESTIONS = '''QUESTIONS = ["Can I bring my brother? He is 17.", "I will travel for three weeks. Can I stop paying?",
             "I left my bag here yesterday. Is it gone?", "Do you have a swimming pool?"]'''

WRONG = '''hits = search("Can I bring my brother? He is 17.")
WRONG = [
    Answer(found=True, text="Yes, two guests are allowed on Friday.", rule=44),
    Answer(found=True, text="Yes. You can take photos together.", rule=12),
    Answer(found=True, text="Yes. A guest pays 300 SAR.", rule=3),
]
for a in WRONG:
    show_card(a.text, a.rule)'''

CELLS = [
    md('''# Review 2 · Build a small RAG app

**Building Applications on Large Language Models** · Day 3, first hour · Musa Ibn Rashid, SDAIA Academy

Yesterday you met the pieces of RAG one by one: chunks, vectors, cosine, a search, an answer with its source. Today you put them together and build **one small app with your own hands**: an assistant that answers from the rules of a gym. The gym is invented, so the model cannot know its rules. It must read them.

**Work in twos.** One person types. The other reads the toolbox aloud and looks for mistakes. **Swap at every part.** At minute 38 everybody starts Part 5. If you are not there, tick Catch up 4: it loads Parts 1 to 4.

**Each part has the same six pieces**

1. **Goal:** what you build, and what you should see.
2. **Toolbox:** the commands you need, with an example about something else. Change it so that it fits the gym.
3. **Your turn:** an almost empty cell. The comments say what comes first, in the middle and at the end. The lines are yours. Replace the three dots `...` when you start.
4. **Hint 1 and hint 2:** closed until you click them. Try for three minutes first.
5. **Check:** ✅, or a sentence about what is missing.
6. **Catch up:** loads a working version of the part, so that you can go on with the next one.

**Please try without ChatGPT, Claude or Gemini today.** Colab has its own AI too. Hide it: menu **Edit → Notebook settings → AI assistance → Hide generative AI features → Apply**.

If you see *Too many requests in one minute*, wait one minute and run the cell again.'''),
    md('''## Setup

Run the next three cells with *Shift + Enter*. Colab asks for access to your key: click **Grant access**. If you see *No key found*, run the cell again.'''),
    Cell('code', SETUP, tag='setup'),
    code(PAGE),
    hidden('Given: the check, and the answer card of the gym. Press play', GIVEN, tag='given'),

    md('''## See the goal

Run the cell. It shows two questions with their answers, and a picture of the app. No model works here yet, the text is saved. Tell each other in one sentence: why does the first card have a yellow part?'''),
    code('show_goal()'),

    # ------------------------------------------------------------ 0
    md('''## Part 0 · Put it in order

**Goal:** know the way from a page of rules to an answer, before you write any code.

Here are the eight steps, shuffled.

| Number | Step |
|---|---|
| 1 | Compare the question with every chunk (cosine) |
| 2 | Cut the page into chunks |
| 3 | Turn the question into a vector |
| 4 | The model writes an answer, only from these three chunks |
| 5 | Turn every chunk into a vector |
| 6 | Show the answer with its source, or say that nothing was found |
| 7 | Keep the three best chunks |
| 8 | A member types a question |

**Your turn.** Write the numbers of the steps in the order in which they happen: first the number of the step that comes first. The first two steps happen before anybody asks. Then sort them into two groups: what the app does **once**, and what it does for **every question**.'''),
    yours(P0, '''my_order = [1, 2, 3, 4, 5, 6, 7, 8]     # change the order of the numbers

once = []               # the numbers of the steps that are done one time, before the first question
every_question = []     # the numbers of the steps that are done again for each question'''),
    hints('The page is the same for all members, so prepare it first: cut it, then make the vectors. After that a member arrives. You can compare two things only when both are vectors.',
          'my_order = [2, 5, 8, __, 1, __, 4, __]'),
    hidden('Check Part 0', '''check("That is RAG: prepare once, then search and answer for every question.",
      (lambda: len(my_order) == 8 and sorted(my_order) == [1, 2, 3, 4, 5, 6, 7, 8], "Use each number from 1 to 8 once."),
      (lambda: my_order.index(2) < my_order.index(5), "You can turn a chunk into a vector only after you cut the page."),
      (lambda: my_order[:2] == [2, 5], "What can the app prepare before anybody asks? Two steps."),
      (lambda: my_order[2] == 8, "The page is ready. Who does something now?"),
      (lambda: my_order.index(3) < my_order.index(1) < my_order.index(7), "First the question becomes a vector, then you compare, and then you keep the best three."),
      (lambda: my_order[-2:] == [4, 6], "The model writes after the search, and the last step is the one that the member sees."),
      (lambda: my_order == [2, 5, 8, 3, 1, 7, 4, 6], "Nearly right. Read your order aloud, step by step."),
      (lambda: sorted(once) == [2, 5], "Your order is right. Now the group once: the two steps that do not need a question."),
      (lambda: sorted(every_question) == [1, 3, 4, 6, 7, 8], "The group every_question has the other six steps."))''', tag='check'),
    catch_up(0, P0),

    # ------------------------------------------------------------ 1
    md('''## Part 1 · Cut the page

**Goal:** a list with 12 chunks, one for each rule, and each chunk starts with its number.

Look at `PAGE` above. There is an empty line between two rules, and sometimes there are three.

**Toolbox.** A shopping note with empty lines:

```python
note = "milk\\n\\neggs\\nsix pieces\\n\\n\\n\\nbread"
note.split("\\n\\n")              # ['milk', 'eggs\\nsix pieces', '', 'bread']    one piece is empty

things = []
for piece in note.split("\\n\\n"):
    piece = piece.strip()       # takes away spaces and empty lines at both ends
    if piece:                   # False for an empty text
        things.append(piece)    # ['milk', 'eggs\\nsix pieces', 'bread']
```

`"\\n"` is the end of a line, so `"\\n\\n"` is an empty line. **Your turn:**'''),
    yours(P1, '''def cut(page):
    # start: an empty list for the chunks

    # middle: cut the page at the empty lines. Clean each part, and keep it if it is not empty

    # end: return the list
    ...'''),
    code('''chunks = cut(PAGE)
if chunks:
    print(len(chunks), "chunks")
    for chunk in chunks:
        print(repr(chunk[:40]))'''),
    hints('It is the loop of the toolbox with other names: the text is `page`, and the list is the one you return. Put `return` after the loop, not inside it.',
          'def cut(page):\n    chunks = []\n    for part in page.split("____"):\n        part = part.____()\n        if ____:\n            chunks.append(____)\n    return ____'),
    hidden('Check Part 1 (no model)', r'''_small = "Rule 1: A\none\n\n\n\nRule 2: B\ntwo\n"
_got, _error = run_it("cut", _small)
_got2, _ = run_it("cut", _small)
check("Twelve rules, twelve chunks. Each one makes sense alone, because it keeps its heading.",
      (lambda: isinstance(_got, list), lambda: explain("cut()", _got, _error, "a list")),
      (lambda: len(_got) != 1, "You keep only one piece. Is return inside the loop, or the line with the empty list? Both belong outside."),
      (lambda: not any("Opening hours" in str(x) for x in _got), "cut() does not use the text that comes in. Write page (small letters) in the function, not PAGE, and put the empty list inside the function."),
      (lambda: "" not in [str(x).strip() for x in _got], "With several empty lines in a row, an empty chunk stays in your list. Keep a part only if it is not empty: if part:"),
      (lambda: all(x == x.strip() for x in _got), "Some chunks still have an empty line at the end. strip() gives back a new text, so save it: part = part.strip()"),
      (lambda: _got == ["Rule 1: A\none", "Rule 2: B\ntwo"], lambda: f"For a small page with two rules, cut() gives {_got}. Two rules should give two chunks. Cut at the empty line, \"\\n\\n\", not at the end of every line."),
      (lambda: len(chunks) == 12, "cut() works now. Run the cell above again, so that chunks is new."))''', tag='check'),
    catch_up(1, P1 + '\nchunks = cut(PAGE)'),

    # ------------------------------------------------------------ 2
    md('''## Part 2 · Text becomes vectors

**Goal:** one vector for each chunk. A vector is a long list of numbers, and texts with a similar meaning get similar numbers.

**Toolbox.** An embedding model takes a list of texts and gives back one vector for each:

```python
result = client.embeddings.create(model=EMBED_MODEL, input=["a red car", "a blue bicycle"])
len(result.data)                    # 2
result.data[0].embedding            # [-0.021, 0.004, ...]    the vector of "a red car"
```

A short way to take one thing out of each item of a list:

```python
words = ["car", "bicycle"]
[len(w) for w in words]             # [3, 7]
```

**Your turn:** a function that takes a list of texts and returns a list of vectors, in the same order.'''),
    yours(P2, '''def embed(texts):
    # start: send the texts to the embedding model

    # end: return a list with the vector of each text
    ...'''),
    code('''vectors = embed(chunks)
if vectors:
    print(len(vectors), "vectors, each with", len(vectors[0]), "numbers")
    print("The first five numbers of the first one:", vectors[0][:5])'''),
    hints('The first line of the toolbox is nearly your first line: only `input` changes. Every item in `result.data` has its vector under `.embedding`. Take it out of each one with a short list, `[... for d in result.data]`.',
          'def embed(texts):\n    reply = client.embeddings.create(model=____, input=____)\n    return [d.____ for d in reply.____]'),
    hidden('Check Part 2 (asks the embedding model once)', r'''_got, _error = run_it("embed", ["one", "two", "three"])
check("Every rule is a point in a large space now. Rules about similar things are near each other.",
      (lambda: isinstance(_got, list), lambda: explain("embed()", _got, _error, "a list of vectors")),
      (lambda: not isinstance(_got[0], float), "embed() gives back only the first vector. Take .embedding from every item: [d.embedding for d in result.data]"),
      (lambda: len(_got) == 3, lambda: f"We sent three texts, and embed() gives back {len(_got)} vectors. Write input=texts, the list that came in, and return a vector for every item."),
      (lambda: isinstance(_got[0], list) and isinstance(_got[0][0], float), "The list has the right length, but the items are not vectors. Take .embedding from each one."),
      (lambda: isinstance(vectors, list) and len(vectors) == 12, "embed() works now. Run the cell above again, so that vectors is new."))''', tag='check'),
    catch_up(2, P2 + '\nvectors = embed(chunks)'),

    # ------------------------------------------------------------ 3
    md('''## Part 3 · How near are two vectors?

**Goal:** `cosine(a, b)`, a number that says how similar two vectors are. 1 means the same direction, and 0 means that they have nothing in common.

The formula has three steps:

1. **Dot product:** multiply the numbers in pairs and add them. For [3, 4] and [4, 3]: 3 × 4 + 4 × 3 = 24
2. **Length** of each vector: the square root of the sum of the squares. For [3, 4]: √(3² + 4²) = √25 = 5
3. **Cosine:** the dot product divided by both lengths. 24 ÷ (5 × 5) = 0.96

**Toolbox**

```python
prices = [10, 20]
counts = [2, 1]
sum(p * c for p, c in zip(prices, counts))      # 10 × 2 + 20 × 1 = 40.   zip makes the pairs

sum(p * p for p in prices)                      # 10² + 20² = 500
49 ** 0.5                                       # 7.0, the square root
```

**Your turn:**'''),
    yours(P3, '''def cosine(a, b):
    # start: the dot product. Multiply in pairs, and add

    # middle: the length of a, and the length of b

    # end: return the dot product divided by both lengths
    ...'''),
    code('''print("[3, 4] and [4, 3]:", cosine([3, 4], [4, 3]))
print("[1, 0] and [0, 1]:", cosine([1, 0], [0, 1]))'''),
    hints('The first sum in the toolbox is the dot product, with `zip(a, b)`. For a length, put `** 0.5` behind the sum of the squares. At the end you need brackets: `dot / (length_a * length_b)`.',
          'def cosine(a, b):\n    dot = sum(x * y for x, y in zip(____, ____))\n    length_a = sum(x * x for x in ____) ** ____\n    length_b = sum(y * y for y in ____) ** ____\n    return ____ / (____ * ____)'),
    hidden('Check Part 3 (no model)', r'''_got, _error = run_it("cosine", [3, 4], [4, 3])
_two, _ = run_it("cosine", [3, 4], [6, 8])        # 50 with only the dot product, 100 without the brackets
check("That is the whole calculation behind semantic search. The gym vectors only have more numbers.",
      (lambda: isinstance(_got, (int, float)), lambda: explain("cosine()", _got, _error, "a number")),
      (lambda: not (abs(_got - 24) < 0.1 and abs(_two - 100) < 0.1), "Python divides by the first length and then multiplies by the second. Put both lengths into brackets: dot / (length_a * length_b)"),
      (lambda: abs(_got - 24) > 0.1, "24 is the dot product. Divide it by both lengths: 24 ÷ (5 × 5)."),
      (lambda: abs(_got - 4.8) > 0.01, "You divide by one length only. Divide by both: dot / (length_a * length_b)"),
      (lambda: abs(_got - 24 / 625) > 0.001 and abs(_got - 24 / 125) > 0.001, "A length has no square root yet. Put ** 0.5 behind each sum of squares, after the closing bracket."),
      (lambda: abs(_got - 0.96) < 0.001, lambda: f"cosine() gives {_got:.3f} for [3, 4] and [4, 3], and it should be 0.96. Print the dot product (24) and the two lengths (5 and 5). Which one is wrong?"),
      (lambda: abs(cosine([1, 2], [10, 20]) - 1) < 0.001, "[1, 2] and [10, 20] point the same way, so we need 1. Do you use the length of a and the length of b?"))''', tag='check'),
    catch_up(3, P3),

    # ------------------------------------------------------------ 4
    md('''## Part 4 · Search by meaning

**Goal:** `search(question)` gives back the three best rules, each with its score. "Can I stop paying?" should find the rule about freezing, although it uses none of its words.

**Toolbox.** The best two of a race, from two lists:

```python
names = ["Omar", "Lina", "Huda"]
points = [31, 58, 44]

table = []
for name, p in zip(names, points):      # goes through both lists together
    table.append((p, name))             # the number first, because we sort by it
table.sort(reverse=True)                # the largest first
table[:2]                               # [(58, 'Lina'), (44, 'Huda')]
```

You have `chunks` and `vectors`, in the same order, and your own `embed` and `cosine`. `embed` needs a list, also for one question. So `embed([question])` gives back a list with one vector, and `[0]` takes it out.

**Your turn:**'''),
    yours(P4, '''def search(question, k=3):
    # start: turn the question into a vector

    # middle: for each chunk and its vector, add (score, chunk) to a list

    # end: sort, the best first, and return the first k
    ...'''),
    code('''for question in ["I will travel for three weeks. Can I stop paying?", "I left my bag here yesterday. Is it gone?"]:
    print(question)
    for score, chunk in search(question) or []:
        print(f"   {score:.2f}  {chunk[:60]!r}")'''),
    hints('Put `question_vector = embed([question])[0]` first, **before** the loop, so that you ask the model only once. In the loop, the score is `cosine(question_vector, vector)`. At the end sort with `reverse=True` and return `[:k]`.',
          'def search(question, k=3):\n    question_vector = embed([____])[0]\n    scored = []\n    for chunk, vector in zip(____, ____):\n        scored.append((cosine(____, ____), chunk))\n    scored.sort(reverse=____)\n    return scored[:____]'),
    hidden('Check Part 4 (asks the embedding model twice)', r'''_got, _error = run_it("search", "Which shoes do I need?")
_five, _ = run_it("search", "Which shoes do I need?", 5)
_rules = lambda: [number(chunk) for score, chunk in _got]
check("Your search understands meaning. In a large app a vector database does the same with millions of chunks.",
      (lambda: isinstance(_got, list), lambda: explain("search()", _got, _error, "a list")),
      (lambda: isinstance(_got[0], tuple) and isinstance(_got[0][0], float) and isinstance(_got[0][1], str), "Each result should be a pair: the score first, then the chunk. Write scored.append((score, chunk)) with two pairs of brackets."),
      (lambda: len(_got) > 1, "search() gives back only one result. Is return inside the loop, or the line with the empty list? Both belong outside."),
      (lambda: len(set(_rules())) == 1 or len({score for score, chunk in _got}) > 1, "Every result has the same score. Use one loop with zip(chunks, vectors), not two loops."),
      (lambda: _rules()[:3] != [1, 2, 3], "These are the first rules of the page, not the best ones. Sort the list before you take [:k]: scored.sort(reverse=True)"),
      (lambda: _got[0][0] >= _got[-1][0], "The worst rule comes first. Sort with reverse=True."),
      (lambda: number(_got[0][1]) == 7, lambda: f"For a question about shoes, the best rule should be rule 7, and your search finds rule {number(_got[0][1])}. Do you compare the vector of the question with the vector of each chunk?"),
      (lambda: len(_got) == 3 and len(_five) == 5, "search() should give back k results: three if nobody says a number, and five for search(question, 5). End with [:k]."))''', tag='check'),
    catch_up(4, LOAD_BEFORE + P4 + '\n' + MAKE_READY),

    # ------------------------------------------------------------ 5
    md('''## Part 5 · Answer from the rules, or say no

**Goal:** `answer(question)` answers from the three rules and names the rule. For the swimming pool it says that it cannot find it.

**Toolbox.** A museum guide that reads one text:

```python
GUIDE = """Answer only from the text between <text> and </text>.
If the answer is not there, set in_text to false."""

class Fact(BaseModel):
    in_text: bool           # is the answer in the text?
    sentence: str           # the answer
    page: int               # where it stands

text = "\\n\\n".join(["Page 4: The clock is from 1890.", "Page 9: Closed on Monday."])      # a list becomes one text
messages = [{"role": "system", "content": GUIDE},
            {"role": "user", "content": f"<text>\\n{text}\\n</text>\\n\\nQuestion: How old is the clock?"}]
# the f in front of the text puts the values into {text}. Without it, the model reads the word text

fact = fill_form(messages, Fact)
if not fact.in_text:
    print("I cannot find this in the text.")        # inside your function: return, not print
else:
    print(f"{fact.sentence} [page {fact.page}]")
```

`fill_form(messages, form)` is ready in the Setup cell. To take only the chunks out of your search results: `[chunk for score, chunk in hits]`.

**Your turn.** Call the fields `found`, `text` and `rule`.'''),
    yours(P5, '''# start: the instructions. Only from the rules. If the answer is not there, found is false.
#        One or two short sentences, and the number of the rule goes into the field rule
SYSTEM = "..."

class Answer(BaseModel):
    # found: True or False. text: the answer. rule: the number of the rule
    ...

def answer(question):
    # start: search, and join the chunks into one text

    # middle: make the two messages, system and user, and fill in the Answer form

    # end: if nothing was found, return a sentence that says so.
    #      If not, return the answer with its source, like: ... [Rule 3]
    ...'''),
    code(QUESTIONS + '''
answers = []
for question in QUESTIONS:
    reply = answer(question)
    answers.append(reply)
    print("MEMBER:", question)
    print("GYM:   ", reply, "\\n")'''),
    hints('`answer` begins with `hits = search(question)`. Then join the chunks, and put them between `<rules>` and `</rules>` in the user message, with the question under them. `fill_form` gives you an object with `.found`, `.text` and `.rule`. Both ways at the end need a `return`.',
          'def answer(question):\n    hits = search(____)\n    rules = "\\n\\n".join(chunk for score, chunk in ____)\n    messages = [{"role": "system", "content": ____},\n                {"role": "user", "content": f"<rules>\\n{____}\\n</rules>\\n\\nQuestion: {____}"}]\n    a = fill_form(messages, ____)\n    if not a.____:\n        return "I cannot find this in the rules."\n    return f"{a.____} [Rule {a.____}]"'),
    hidden('Check Part 5', r'''def _pretend(**fields):
    """Runs answer() with a pretend model: it gives back the fields, and it keeps the messages."""
    global fill_form
    real, seen = fill_form, []
    def fill_form(messages, form):
        seen.append(messages)
        return form(**fields)
    try:
        value, error = run_it("answer", "Can I bring my brother? He is 17.")
    finally:
        fill_form = real
    return value, error, " ".join(str(m.get("content")) for m in seen[-1]) if seen else ""
_cell = next((c for c in reversed(In) if "class Answer(" in c and "Check Part" not in c), "")
_ok = {"found", "text", "rule"} <= set(Answer.model_fields) and Answer.model_fields["rule"].annotation is int and Answer.model_fields["found"].annotation is bool
_yes, _error, _sent = _pretend(found=True, text="PRETEND", rule=7) if _ok else (None, None, "")
_no, _error2, _ = _pretend(found=False, text="PRETEND", rule=0) if _ok else (None, None, "")
_said = lambda i: str(answers[i]).lower()
check("This is a RAG app: it finds the rule, answers from it, names it, and says no when nothing fits.",
      (lambda: not _re.search(r"(found|text|rule)\s*=\s*(bool|str|int)\b", _cell), "In a form we write a colon, not an equals sign: found: bool"),
      (lambda: _ok, "The form needs three lines with a colon: found: bool, then text: str, then rule: int. If the cell above is red, repair that first."),
      (lambda: not (_error or _error2), lambda: _error or _error2),
      (lambda: "Rule 3: Guests" in _sent, "The rules do not reach the model. Is there an f in front of the text with {...}? Are the chunks from search(question) in the user message?"),
      (lambda: "my brother? He is 17" in _sent, "The question does not reach the model. Put it into the user message, under the rules."),
      (lambda: "Rule 9: Classes" not in _sent, "You send the whole page. Send only the three chunks that search(question) gives back."),
      (lambda: len(SYSTEM) > 40 and SYSTEM in _sent, "The model gets no instructions yet. Write them into SYSTEM (three dots are not enough), and send SYSTEM as the system message."),
      (lambda: "found" in SYSTEM.lower(), "SYSTEM does not say what to do when the answer is not there. Add: If the answer is not in the rules, set found to false."),
      (lambda: isinstance(_yes, str) and isinstance(_no, str), "answer() must give back a text on both ways. Use return, not print, and return the sentence, not the whole form."),
      (lambda: "PRETEND" in _yes and "rule 7" in _yes.lower(), "The answer needs the text and the number from the form. End with: return f\"{a.text} [Rule {a.rule}]\""),
      (lambda: "[rule" not in _no.lower(), "When found is False, your app answers anyway. Check it before you return the answer: if not a.found:"),
      (lambda: len(answers) == 4 and all(isinstance(a, str) for a in answers), "answer() works now. Run the cell with the four questions again."),
      (lambda: "rule 3" in _said(0) and "rule 4" in _said(1) and "rule 6" in _said(2), "Your code is right, but the model named another rule. Run the four questions again, and read what SYSTEM says about the field rule."),
      (lambda: "[rule" not in _said(3), "The gym has no rule about a pool, and your app answers anyway. Say it more clearly in SYSTEM: if the answer is not in the rules, set found to false."))''', tag='check'),
    catch_up(5, LOAD_BEFORE + P4 + '\n\n' + P5 + '\n' + MAKE_READY),
    md('''**Slower pairs: this is a good place to stop.** You have a working RAG app. Musa shows Part 6 on the projector.'''),

    # ------------------------------------------------------------ 6
    md('''## Part 6 · Do not trust the source

A model can write a source that does not fit. So the app checks it, and it shows the original rule under the answer.

### 6a · The card without a check

Here are three wrong answers. We wrote them ourselves, because the model rarely makes these mistakes with twelve short rules. With thousands of pages it happens.

Run the cell. **Talk about it:** what is wrong on each card? Which one can Python find, and which one needs a person who reads?'''),
    code(WRONG),
    md('''### 6b · The check in front of the card

**Goal:** `send_to_card(a, hits)` shows an answer only if its rule was one of the three that you sent.

**Toolbox**

```python
allowed = [len(w) for w in ["car", "bicycle"]]      # [3, 7]
size = 5
if size == 0:
    print("empty")
elif size not in allowed:                           # elif: only if the first test was false
    print("not allowed")
else:
    print("fine")
```

Three functions are given: `number(chunk)` gives the number of a rule, `show_card(text, rule)` draws the answer with its rule, and `show_refusal("a text")` draws a polite no.'''),
    yours(P6A, '''def send_to_card(a, hits):
    # start: a list with the numbers of the rules that were sent. Each hit is (score, chunk)

    # middle: nothing found? Show a refusal.
    #         A rule that was not sent? Show a refusal, and print it for the developer

    # end: everything is fine, so show the card
    ...'''),
    code('''for a in WRONG:
    send_to_card(a, hits)'''),
    hints('The list is `[number(chunk) for score, chunk in hits]`. Then come three ways: `if not a.found:`, `elif a.rule not in sent:` and `else:`.',
          'def send_to_card(a, hits):\n    sent = [number(chunk) for score, chunk in ____]\n    if not a.____:\n        show_refusal("____")\n    elif a.____ not in ____:\n        show_refusal("____")\n        print("For the developer:", a.rule, sent)\n    else:\n        show_card(a.____, a.____)'),
    hidden('Check Part 6b (no model)', r'''_hits = [(0.8, "Rule 3: Guests\n..."), (0.7, "Rule 10: Trainers\n..."), (0.6, "Rule 2: Entry\n...")]
def _try(**v):
    before = len(CARD_LOG)
    with capture_output():
        _, error = run_it("send_to_card", Answer(**v), _hits)
    return CARD_LOG[before:], error
_good, _none = _try(found=True, text="Yes.", rule=10), _try(found=False, text="", rule=3)
_far, _strange = _try(found=True, text="Yes.", rule=12), _try(found=True, text="Yes.", rule=44)
_all = (_good, _none, _far, _strange)
_no = [("refusal", None)]
check("A source that was never sent does not reach the member.",
      (lambda: not any(t[1] for t in _all), lambda: next(t[1] for t in _all if t[1])),
      (lambda: any(t[0] for t in _all), "Nothing is on the screen yet. send_to_card() needs three ways: two with show_refusal(\"...\"), and one with show_card(a.text, a.rule)."),
      (lambda: _good[0] != _no, "We sent rules 3, 10 and 2, the answer names rule 10, and your app refuses it. Is sent a list of numbers, [number(chunk) for score, chunk in hits]? Do you test not in?"),
      (lambda: _good[0] == [("card", 10)], "Rule 10 was sent, so we need one card: show_card(a.text, a.rule), the text first and then the rule."),
      (lambda: len(_none[0]) < 2, "When found is False, your app shows a refusal and then a second box. Write elif, not if, for the second test."),
      (lambda: _none[0] == _no, "When found is False, show a refusal, and no card. The first test is: if not a.found:"),
      (lambda: _strange[0] == _no, "There is no rule 44, so the member should see one refusal: show_refusal(\"...\")"),
      (lambda: _far[0] == _no, "Rule 12 exists, but it was not sent, so the model cannot have read it. Compare with the rules in hits."))''', tag='check'),
    md('''The third wrong answer still gets through: the rule is right, and the price is wrong. Your check compares numbers of rules, and it does not read. That is why the card shows the original rule under the answer.

### 6c · Connect it

**Your turn:** copy your `answer` from Part 5 into this cell and call it `ask_gym`. Delete the two ways at the end, and send the filled form to the card instead: `send_to_card(a, hits)`.'''),
    yours(P6B, '''# copy your answer(question) from Part 5 here, call it ask_gym, and change the end


'''),
    code('''for question in QUESTIONS:
    print("MEMBER:", question)
    ask_gym(question)'''),
    hints('Everything stays as it was until `a = fill_form(...)`. After it there is only one line.',
          '    a = fill_form(messages, Answer)\n    send_to_card(____, ____)'),
    hidden('Check Part 6c (asks the models twice)', '''_before = len(CARD_LOG)
with capture_output():
    _, _error = run_it("ask_gym", "How much is one hour with a trainer?")
    _, _error2 = run_it("ask_gym", "Is there a sauna?")
check("From a page of text to an answer with its proof, and every line is yours.",
      (lambda: not _error, lambda: _error),
      (lambda: len(CARD_LOG) >= _before + 2, "No card appears. End with send_to_card(a, hits)."),
      (lambda: CARD_LOG[_before] == ("card", 10), "The question about the trainer should give a card with rule 10."),
      (lambda: CARD_LOG[_before + 1][0] == "refusal", "There is no rule about a sauna, so the member should see a refusal."))''', tag='check'),
    catch_up(6, LOAD_BEFORE + P4 + '\n\n' + P5 + '\n\n' + P6A + '\n\n' + P6B + '\n' + MAKE_READY),

    # ------------------------------------------------------------ look back
    md('''## Look back

Look at the picture of the app again. Answer together, one sentence each:

1. Which boxes are a **model**, and which are **ordinary code**?
2. The gym opens a pool and adds rule 13 to the page. Which of your functions must run again?
3. The right rule is not among the best three. Can a better prompt repair the answer?

Then run the cell to compare.'''),
    hidden('Our answers', '''show_app(answers=True)
print("1. Two boxes use the embedding model: the vectors of the chunks, and the vector of the question. One box uses the language model: the answer. The rest is code you can read and test.")
print("2. cut and embed, for the chunks. The model and the prompt stay as they are. That is the strong side of RAG: you change the page, and the answers change.")
print("3. No. The model never sees the rule. Repair the search first: other chunks, more results, or keyword search together with it.")''', tag='given'),
    md('''---
## Extra tasks

1. **A rule changes.** The gym now closes at 22:00. Change `PAGE`, and ask *"How late can I train?"* before and after. What did you forget, if the old answer comes back?
2. **Another language.** Ask a question in Arabic. Do you have to change any code?
3. **A threshold.** Print the best score for ten questions, five about the gym and five about other things. Is there a number that separates them? Then stop before you ask the language model when the score is under it.
4. **For your own project.** Write five short rules or facts of your own, and build `chunks` and `vectors` from them. Which question does your search get wrong?'''),
    Cell('code', '''# 1. A rule changes: the page, then the chunks and the vectors. The model stays the same.
print("before:", answer("How late can I train on Monday?"))
chunks = cut(PAGE.replace("6:00 to 23:00", "6:00 to 22:00"))
vectors = embed(chunks)
print("after: ", answer("How late can I train on Monday?"))
chunks = cut(PAGE)
vectors = embed(chunks)''', unsolved='# 1. A rule changes\n', tag='extra'),
    Cell('code', '''# 2. Another language: no change in the code. The embedding model puts both languages into the same space.
question = "هل يمكنني إحضار أخي معي؟"
print([number(chunk) for score, chunk in search(question)])
print(answer(question))''', unsolved='# 2. Another language\n', tag='extra'),
    Cell('code', '''# 3. A threshold
INSIDE = ["Can my sister come with me?", "Do I get my money back?", "Can I wear sandals?", "May I film my training?", "When do you open on Friday?"]
OUTSIDE = ["Do you have a swimming pool?", "What is the capital of France?", "Can you write my homework?", "Is there a restaurant?", "Who won the match?"]
for name, group in (("inside", INSIDE), ("outside", OUTSIDE)):
    print(name, sorted(round(search(q, 1)[0][0], 2) for q in group))
print("In our run the groups did not touch, but the gap was small: 0.60 and 0.64. One new question can close it, so the second gate, found, stays.")''', unsolved='# 3. A threshold\n', tag='extra'),
    Cell('code', '''# 4. For your own project (example: a small library)
chunks = ["You can borrow five books for three weeks.", "A lost book costs its price and 20 SAR.", "Laptops stay in the building.",
          "Study rooms are free. Book them one day before.", "Quiet, please: phone calls only on the ground floor."]
vectors = embed(chunks)
for question in ["What if I lose something?", "Where can I call my mother?", "Can I take a computer home?"]:
    score, chunk = search(question, 1)[0]
    print(f"{question}  ->  {chunk}  ({score:.2f})")''', unsolved='# 4. For your own project\n', tag='extra'),
]
