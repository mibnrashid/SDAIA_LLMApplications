"""Review 2: a pair builds a small RAG app about the rules of a gym. The openai library only, no course files."""
from .common import Cell, code, md
from .labr1 import GIVEN as GIVEN1
from .labr1 import catch_up, hidden, hints, yours

META = dict(id='R2', file='Lab_R2', day=3, title='Build a small RAG app', review=True)

# ---------------------------------------------------------------- what the pair writes

P0 = '''my_order = [2, 5, 8, 3, 1, 7, 4, 6]

once = [2, 5]
every_question = [8, 3, 1, 7, 4, 6]'''

P1 = '''MARK = "\\n\\n"                       # an empty line stands between two rules

chunks = cut(PAGE, MARK)            # given'''

P2 = '''def embed(texts):
    reply = client.embeddings.create(model=EMBED_MODEL, input=texts)

    return [d.embedding for d in reply.data]      # given: one vector for each text

vectors = embed(chunks)'''

P3 = '''bad_chunks = cut(PAGE, "\\n")

bad_vectors = embed(bad_chunks)'''

P4 = '''K = 5                # with 3 the opening hours are missing, and 12 sends the whole page'''

P5 = '''SYSTEM = \"\"\"You are the assistant of a gym. Answer only from the rules between <rules> and </rules>.
If the answer is not in the rules, set found to false.
Answer in one or two short sentences. Put the number of the rule you used into the field rule.\"\"\"

class Answer(BaseModel):
    \"\"\"The answer of the gym assistant.\"\"\"
    found: bool
    text: str
    rule: int

def answer(question, hits):
    rules = "\\n\\n".join(chunk for score, chunk in hits)      # given: the best chunks as one text

    text = f"<rules>{rules}</rules> Question: {question}"

    messages = [{"role": "system", "content": SYSTEM}, {"role": "user", "content": text}]      # given
    a = fill_form(messages, Answer)
    return a'''

P6 = '''LINE = 0.63          # pool, sauna and France are below it, and no good question is'''

# a late pair ticks only one box, so each catch-up cell loads the parts before it too
UP_TO = lambda *parts: '\n\n'.join(parts)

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

CUT = '''def cut(page, mark):
    \"\"\"Cuts the page at every mark, and leaves out empty pieces.\"\"\"
    return [piece.strip() for piece in page.split(mark) if piece.strip()]

print(cut("milk, eggs, bread", ","))'''

SEARCH = '''def cosine(a, b):
    \"\"\"How similar are two vectors? 1 means the same direction.\"\"\"
    dot = sum(x * y for x, y in zip(a, b))
    length_a = sum(x * x for x in a) ** 0.5
    length_b = sum(y * y for y in b) ** 0.5
    return dot / (length_a * length_b)

def search(question, chunks, vectors, k):
    \"\"\"The k chunks that are nearest to the question, the best one first.\"\"\"
    if not vectors:
        return []                                            # nothing to search in yet
    question_vector = embed([question])[0]                   # the question becomes a vector
    scored = [(cosine(question_vector, vector), chunk) for vector, chunk in zip(vectors, chunks)]
    return sorted(scored, reverse=True)[:k]                  # sort, and keep the best k

for score, chunk in search("I will travel for three weeks. Can I stop paying?", chunks, vectors, 3):
    print(f"{score:.2f}  {chunk[:60]!r}")'''

COMPARE = '''for question in ["My daughter is 11. Can she lift weights?", "Can I bring my brother? He is 17."]:
    print(question)
    for name, some_chunks, some_vectors in [("cut at MARK", chunks, vectors), ("cut at every line", bad_chunks, bad_vectors)]:
        for score, chunk in search(question, some_chunks, some_vectors, 1):
            print(f"   {name:18} {score:.2f}  {chunk!r}")'''

NEEDED = '''NEEDED = {"My daughter is 11. Can she lift weights?": [11],
          "What does it cost to bring a guest and book a trainer for the first time?": [3, 10],
          "Can I bring a friend on Friday morning?": [1, 3]}          # the rules that a complete answer needs

for question, rules in NEEDED.items():
    sent = [number(chunk) for score, chunk in search(question, chunks, vectors, K)]
    print(question)
    print("   sent:", sent, "  missing:", [r for r in rules if r not in sent] or "nothing")'''

LINE_TEST = '''HAS_A_RULE = ["Can I bring my brother? He is 17.", "Can I come on Friday morning?", "What do I wear?", "I forgot my phone. Can I still come in?"]
HAS_NO_RULE = ["What is the capital of France?", "Do you have a swimming pool?", "Is there a sauna?", "How much is a membership?", "Is the gym crowded in the evening?"]
scores = {}
for name, questions in [("The rules have an answer", HAS_A_RULE), ("The rules have no answer", HAS_NO_RULE)]:
    print(name)
    for question in questions:
        for score, chunk in search(question, chunks, vectors, 1):      # only the best chunk
            scores[question] = score
            print(f"   {score:.2f}  {'refused' if score < LINE else 'goes on'}   {question}")'''

RUN_IT = r'''TIPS = [
    ("no list of messages", "Line 5 is fill_form(messages, Answer): first the messages, then your form."),
    ("maximum recursion", "The function calls itself again and again. Inside embed, call client.embeddings.create, not embed."),
    ("positional argument", "Write the names too: model=..., input=..."),
    ("argument: 'form'", "fill_form needs two things: the messages and your form, Answer"),
    ("unexpected keyword argument 'found'", "In line 5 write Answer with a capital A, that is your form. The small answer is your function."),
    ("is not defined", "Is this name from the toolbox, or is it written differently in your code?"),
]

def newest(marker):
    """The newest cell of the pair with this text. A Catch up cell counts only if its box is ticked."""
    return next((c for c in reversed(In) if marker in c and "# @title Check" not in c and "# @title Given" not in c
                 and not ("LOAD_PART_" in c and "= False" in c)), "")

def left(marker):
    """Is there still an open line in this cell?"""
    return "TODO" in newest(marker) or "YOUR TEXT" in newest(marker)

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
    if value is TODO:
        return "One of your lines is still missing. Look for TODO in your cell, and run it again."
    if value is None:
        return f"{name} gives nothing back. Does it end with return?"
    return f"{name} gives back something, but it has the type {type(value).__name__}. We need {want}."

'''

_first = GIVEN1.split('# ---- the order screen of the café')[0]
_a = _first.index('def run_it(')
_todo, _help, _tail = _first.index('# ---- TODO stands'), _first.index('def try_to_break'), _first.index('# ---- a friendly sentence')
GIVEN = _first[:_a] + RUN_IT + _first[_todo:_help] + _first[_tail:].replace('("Item", "Order", "Decision")', '("Answer",)').replace(
    "Look at what you send, most of all at messages=...", "Look at your own line. Names like EMBED_MODEL and texts have no quotes, and cut takes PAGE first.").replace(
    " Run the Setup cell again, and check that the client gets api_key=KEY and base_url=URL, both without quotes.", " Look at the key in Secrets, then run the Setup cell again.") + '''# ---- the answer card of the gym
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
{box(15, 190, 130, "Question", "from the member", plain)}{box(195, 190, 140, "Vector", "of the question", model)}{box(385, 190, 150, "Search", "cosine, the best k", plain)}{box(585, 190, 150, "Answer", "only from these", model)}{box(785, 190, 160, "Card", "answer and source", plain)}
{arrow("M145,72 L191,72")}{arrow("M335,72 L381,72")}{arrow("M460,104 L460,186")}{arrow("M145,222 L191,222")}{arrow("M335,222 L381,222")}{arrow("M535,222 L581,222")}{arrow("M735,222 L781,222")}{note}</svg>"""))

print("Ready.")'''.replace('\\\\', '\\')
GIVEN = GIVEN.replace('print("Ready.")', "# ---- the functions that you meet in Parts 1 and 3, so that Catch up works from every place\n" + CUT.split('\n\nprint(')[0] + '\n\n' + SEARCH.split('\n\nfor score')[0] + '\n\nprint("Ready.")')
GIVEN = GIVEN.replace('@@GOAL@@', "You can pause your membership once a year for up to 30 days if you write to the front desk at least 3 days before.")

QUESTIONS = '''QUESTIONS = ["Can I bring my brother? He is 17.", "I will travel for three weeks. Can I stop paying?",
             "I left my bag here yesterday. Is it gone?", "Do you have a swimming pool?"]'''

WRONG = '''hits = search("Can I bring my brother? He is 17.", chunks, vectors, K)
WRONG = [("Yes, two guests are allowed on Friday.", 44),
         ("Yes, if he puts the weights back.", 8),
         ("Yes. A guest pays 300 SAR.", 3)]
for text, rule in WRONG:
    show_card(text, rule)'''

SEND = '''def send_to_card(text, rule, hits):
    \"\"\"Shows an answer only if its rule was one of those that we sent.\"\"\"
    sent = [number(chunk) for score, chunk in hits]
    if rule in sent:
        show_card(text, rule)
    else:
        show_refusal("I am not sure about this. Please ask the front desk.")
        print("For the developer: rule", rule, "was not sent. Sent:", sent)

for text, rule in WRONG:
    send_to_card(text, rule, hits)'''

FINAL = '''SORRY = "I cannot find this in the rules. Please ask the front desk."

def ask_gym(question):
    hits = search(question, chunks, vectors, K)
    if not hits or hits[0][0] < LINE:           # 1. your line: nothing is near enough, so we do not ask the model
        print("For the developer: gate 1, the best score is below LINE.")
        return show_refusal(SORRY)
    a = answer(question, hits)
    if not a.found:                             # 2. your prompt and your form: the model says that the answer is not there
        print("For the developer: gate 2, the model set found to false.")
        return show_refusal(SORRY)
    send_to_card(a.text, a.rule, hits)          # 3. the check of the source

for question in ["Can I bring a friend on Friday morning?", "Do you have a swimming pool?", "Is the gym crowded in the evening?"]:
    print("MEMBER:", question)
    ask_gym(question)'''

CELLS = [
    md('''# Review 2 · Build a small RAG app

**Building Applications on Large Language Models** · Day 3, first hour · Musa Ibn Rashid, SDAIA Academy

In the slides you saw the pieces of RAG: chunks, vectors, a search, an answer with its source. Today you build with them for the first time, and you put them together in **one small app**: an assistant that answers from the rules of a gym. The gym is invented, so the model cannot know its rules. It must read them.

**Work in twos.** One person types. The other reads the toolbox aloud and looks for mistakes. **Swap at every part.** At minute 33 everybody starts Part 5. If you are not there, tick Catch up 4: it loads Parts 1 to 4.

**Each part has the same six pieces**

1. **Goal:** what you build, and what you should see.
2. **Toolbox:** the commands you need, with an example about something else. Change it so that it fits the gym.
3. **Your turn:** the Python is there already. You write only the lines that decide how good your RAG app is, about 15 in the whole hour. Each one stands under a comment with `YOUR`. Where you see `TODO`, put your code in its place.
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
| 4 | The model writes an answer, only from these chunks |
| 5 | Turn every chunk into a vector |
| 6 | Show the answer with its source, or say that nothing was found |
| 7 | Keep the best chunks |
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
      (lambda: my_order.index(3) < my_order.index(1) < my_order.index(7), "First the question becomes a vector, then you compare, and then you keep the best ones."),
      (lambda: my_order[-2:] == [4, 6], "The model writes after the search, and the last step is the one that the member sees."),
      (lambda: my_order == [2, 5, 8, 3, 1, 7, 4, 6], "Nearly right. Read your order aloud, step by step."),
      (lambda: sorted(once) == [2, 5], "Your order is right. Now the group once: the two steps that do not need a question."),
      (lambda: sorted(every_question) == [1, 3, 4, 6, 7, 8], "The group every_question has the other six steps."))''', tag='check'),
    catch_up(0, P0),

    # ------------------------------------------------------------ 1
    md('''## Part 1 · Where do you cut?

**Goal:** 12 chunks, one for each rule. Each chunk should make sense alone, also when nobody sees the rest of the page.

The function `cut(page, mark)` is given. It cuts the page at every mark. Run it:'''),
    code(CUT),
    md('''**Toolbox.** Two marks that you cannot see on the page:

| Mark | Means | Example |
|---|---|---|
| `"\\n"` | the end of a line | `cut("one\\ntwo", "\\n")` gives `['one', 'two']` |
| `"\\n\\n"` | an empty line | `cut("one\\ntwo\\n\\nthree", "\\n\\n")` gives `['one\\ntwo', 'three']` |

**Your turn, one choice.** Look at `PAGE` above. Where does one rule end and the next one begin?'''),
    yours(P1, '''MARK = "###"                        # YOUR CHOICE: change the mark between the quotes

chunks = cut(PAGE, MARK)            # given'''),
    code('''print(len(chunks), "chunks")
for chunk in chunks:
    print(repr(chunk[:70]))'''),
    hints('Every rule has two lines, a heading and its text. They belong together, so do not cut between them. What stands between two rules?',
          'MARK = "\\n__"'),
    hidden('Check Part 1 (no model)', r'''check("Twelve rules, twelve chunks. Each one makes sense alone, because it keeps its heading and its number.",
      (lambda: len(chunks) != 1, "The page is still one piece, because your mark is not on the page. Look at the two marks in the toolbox."),
      (lambda: len(chunks) != 24, "24 chunks: you cut between the heading and its text. Then the text does not know its rule number. Cut at the empty line."),
      (lambda: all(number(c) for c in chunks), "Your chunks do not begin with 'Rule' and a number. Do not cut at a word. Cut at the empty line."),
      (lambda: len(chunks) == 12, lambda: f"You have {len(chunks)} chunks, and we need 12, one for each rule."))''', tag='check'),
    catch_up(1, P1),

    # ------------------------------------------------------------ 2
    md('''## Part 2 · Text becomes vectors

**Goal:** one vector for each chunk. A vector is a long list of numbers, and texts with a similar meaning get similar numbers.

**Toolbox.** An embedding model takes a list of texts and gives back one vector for each:

```python
result = client.embeddings.create(model=EMBED_MODEL, input=["a red car", "a blue bicycle"])
len(result.data)                    # 2
```

**Your turn, two lines:** send the texts that come in, and then use your function for all your chunks.'''),
    yours(P2, '''def embed(texts):
    # YOUR LINE 1: send the texts to the embedding model
    reply = TODO

    return [d.embedding for d in reply.data]      # given: one vector for each text

# YOUR LINE 2: call embed with your chunks
vectors = TODO'''),
    code('''if vectors:
    print(len(vectors), "vectors, each with", len(vectors[0]), "numbers")
    print("The first five numbers of the first one:", vectors[0][:5])'''),
    hints('Line 1 is the first line of the toolbox, and only `input` changes: send `texts`, the list that came in. In line 2 you call your own function: its name, and `chunks` in brackets.',
          'reply = client.embeddings.create(model=____, input=____)\n\nvectors = embed(____)'),
    hidden('Check Part 2 (asks the embedding model once)', r'''_got, _error = (None, None) if left("def embed(") else run_it("embed", ["one", "two", "three"])
check("Every rule is a point in a large space now. Rules about similar things are near each other.",
      (lambda: not left("def embed("), "One of your lines is still missing. Look for TODO in your cell, and run it again."),
      (lambda: isinstance(_got, list), lambda: explain("embed()", _got, _error, "a list of vectors")),
      (lambda: len(_got) == 3, lambda: f"We sent three texts, and embed() gives back {len(_got)} vectors. Write input=texts, the list that came in."),
      (lambda: len(vectors) == len(chunks), "Each chunk needs one vector. Run Part 1 and then your cell again, with vectors = embed(chunks)."))''', tag='check'),
    catch_up(2, UP_TO(P1, P2)),

    # ------------------------------------------------------------ 3
    md('''## Part 3 · Search with good chunks and bad chunks

`cosine` and `search` are given. Cosine compares two vectors and gives one number: near 1 means that the two texts have a similar meaning, and a lower number means that they have less in common. Run the cell and read the comments: which steps of Part 0 do you see? The question is "Can I stop paying?", and the best rule should be the one about freezing, although it uses none of these words.'''),
    code(SEARCH),
    md('''**Goal:** see what a bad cut does to the search.

**Your turn, two lines.** Cut the same page at every end of a line, `"\\n"`, and make the vectors of these chunks. You know both functions now.'''),
    yours(P3, '''# YOUR LINE 1: cut PAGE at every end of a line
bad_chunks = TODO

# YOUR LINE 2: and their vectors
bad_vectors = TODO'''),
    md('''Now the same two questions, with your good chunks and with the bad ones. The cell shows the best chunk of each.'''),
    code(COMPARE),
    md('''**Talk about it:** for each chunk, imagine that the model reads only this text.

1. Can it answer the question about the daughter?
2. Can it name the number of the rule about the brother?'''),
    hints('Line 1 is `cut` with two things in the brackets: the page and the mark. Line 2 looks like line 2 of Part 2, with another list.',
          'bad_chunks = cut(____, "____")\n\nbad_vectors = embed(____)'),
    hidden('Check Part 3 (no model)', r'''check("The bad chunks are not wrong, they are incomplete: a heading without its rule, and a rule without its number. The model can only use what it gets.",
      (lambda: bad_chunks is not TODO and bad_vectors is not TODO, "One of your lines is still missing, or your cell is red. Line 1 is cut(PAGE, ...), and line 2 is embed(...)."),
      (lambda: len(bad_chunks) == 24, lambda: f"The bad cut gives {len(bad_chunks)} chunks, and we need 24. Cut PAGE at \"\\n\"."),
      (lambda: len(bad_vectors) == 24, "bad_vectors needs one vector for each of the 24 bad chunks: embed(bad_chunks)."),
      (lambda: len(chunks) == 12, "The good chunks are gone. Write bad_chunks, not chunks, and run Part 1 and 2 again."))''', tag='check'),
    catch_up(3, UP_TO(P1, P2, P3)),

    # ------------------------------------------------------------ 4
    md('''## Part 4 · How many chunks do you send?

**Goal:** find the smallest `K` with which no rule is missing.

`K` is the number of chunks that the model gets for each question. If it is too small, a rule is missing, and the model does not know that. If it is too large, you pay for text that nobody needs, and the model must pick the right rule out of many.

**Your turn, one number.** Begin with 1. Run both cells, look at *missing*, and change it.'''),
    yours(P4, '''K = 1                # YOUR NUMBER: how many chunks does the model get?'''),
    code(NEEDED),
    hints('Read the last question. It is about two things, a friend and a time. Both rules have to be in the list.',
          'K = __      # more than 3, and less than half of the page'),
    hidden('Check Part 4 (asks the embedding model a few times)', r'''def _missing(k):
    return [q for q, rules in NEEDED.items() if set(rules) - {number(c) for s, c in search(q, chunks, vectors, k)}]
check("With this K every rule arrives. The word friend is near the rule about guests, so the opening hours came late. A question about two things needs more chunks.",
      (lambda: len(vectors) == 12 and len(chunks) == 12, "Parts 1 and 2 need their ✅ first, or tick Catch up 2."),
      (lambda: isinstance(K, int) and K > 0, "K should be a whole number, for example 1."),
      (lambda: not _missing(K), lambda: f"With K = {K} a rule is still missing for this question: {_missing(K)[-1]}"),
      (lambda: K < 12, "12 is the whole page. That works for a gym with 12 rules, and not for a university with thousands. Try a smaller number."),
      (lambda: _missing(K - 1), "Nothing is missing. A smaller number does it too. Which is the smallest one?"))''', tag='check'),
    catch_up(4, UP_TO(P1, P2, P3, P4)),

    # ------------------------------------------------------------ 5
    md('''## Part 5 · Answer from the rules, or say no

**Goal:** `answer(question, hits)` answers from the chunks and names the rule. For the swimming pool, `found` is false.

**Toolbox.** A museum guide that reads one text:

```python
GUIDE = \"\"\"Answer only from the text between <text> and </text>.
If the answer is not there, set in_text to false.
Answer in one sentence. Put the number of the page into page.\"\"\"

class Fact(BaseModel):
    in_text: bool           # is the answer in the text?
    sentence: str           # the answer
    page: int               # where it stands

question = "How old is the clock?"
pages = "Page 4: The clock is from 1890."
text = f"<text>{pages}</text> Question: {question}"             # the f puts the values into the text

fact = fill_form([{"role": "system", "content": GUIDE}, {"role": "user", "content": text}], Fact)
```

`fill_form(messages, form)` is ready in the Setup cell. You know it from the café.

**Your turn:** three sentences for the prompt, three fields for the form, and two lines. Call the fields `found`, `text` and `rule`.'''),
    yours(P5, '''SYSTEM = \"\"\"YOUR TEXT 1: who is the model, and from which text may it answer?
YOUR TEXT 2: what should it do when the answer is not there?
YOUR TEXT 3: how long is an answer, and what goes into the field rule?\"\"\"

class Answer(BaseModel):
    \"\"\"The answer of the gym assistant.\"\"\"
    # YOUR LINE 1: the field found. Is the answer in the rules, yes or no?
    # YOUR LINE 2: the field text. The sentence for the member
    # YOUR LINE 3: the field rule. Its number

def answer(question, hits):
    rules = "\\n\\n".join(chunk for score, chunk in hits)      # given: the best chunks as one text

    # YOUR LINE 4: one text with the rules between <rules> and </rules>, and then the question
    text = "TODO"

    messages = [{"role": "system", "content": SYSTEM}, {"role": "user", "content": text}]      # given
    # YOUR LINE 5: send the messages with your form
    a = TODO
    return a'''),
    code(QUESTIONS + '''
answers = []
for question in QUESTIONS:
    a = answer(question, search(question, chunks, vectors, K))
    answers.append(a)
    print("MEMBER:", question)
    print("GYM:   ", a, "\\n")'''),
    hints('The prompt has the same three jobs as in the toolbox: where the answer comes from, what to do when it is not there, and how long it is. In the form, write a colon after each name. Line 4 looks like the line `text = ...` in the toolbox, with `rules` in place of `pages`. Line 5 is `fill_form` with two things in the brackets.',
          'SYSTEM: Answer only from ____. If the answer is not in the rules, set ____ to ____. Answer in ____. Put the number of the rule into ____.\n\n    found: ____\n    text: ____\n    rule: ____\n\n    text = f"<rules>{____}</rules> Question: {____}"\n    a = fill_form(____, ____)'),
    hidden('Check Part 5', r'''def _pretend():
    # runs answer() with a pretend model that keeps the messages
    global fill_form
    real, seen = fill_form, []
    def fill_form(messages, form):
        if not isinstance(messages, list):
            raise TypeError("no list of messages")
        seen.append(messages)
        return form(found=True, text="PRETEND", rule=7)
    try:
        value, error = run_it("answer", "Can I bring my brother?", [(0.7, "Rule 3: Guests of the test"), (0.6, "Rule 9: Classes of the test")])
    finally:
        fill_form = real
    return value, error, " ".join(str(m.get("content")) for m in seen[-1]) if seen else ""
_cell = newest("class Answer(")
_ok = "Answer" in globals() and {"found", "text", "rule"} <= set(Answer.model_fields) and Answer.model_fields["rule"].annotation is int and Answer.model_fields["found"].annotation is bool
_value, _error, _sent = _pretend() if _ok and not left("class Answer(") else (None, None, "")
check("This is a RAG app: it finds the rules, answers from them, names one, and says no when nothing fits.",
      (lambda: not not_ready("answer"), lambda: not_ready("answer")),
      (lambda: "YOUR TEXT" not in _cell, "Your prompt still has YOUR TEXT in it. Write your own sentences there."),
      (lambda: not _re.search(r"^\s+(found|text|rule)\s*=\s*(bool|str|int)\b", _cell, _re.M), "In a form we write a colon, not an equals sign: found: bool"),
      (lambda: _ok, "The form needs three lines with a colon: found: bool, then text: str, then rule: int. If the cell above is red, repair that first."),
      (lambda: not left("class Answer("), "Line 4 or line 5 is still missing. Look for TODO in your cell."),
      (lambda: not _error, lambda: _error),
      (lambda: "Rule 3: Guests of the test" in _sent, "The rules do not reach the model. Line 4 needs an f before the quotes, and {rules} inside."),
      (lambda: "my brother?" in _sent, "The question does not reach the model. Put {question} into line 4."),
      (lambda: "found" in SYSTEM.lower() and "false" in SYSTEM.lower(), "Your prompt does not say what to do when the answer is not there. Add: If the answer is not in the rules, set found to false."),
      (lambda: isinstance(_value, Answer), "Line 5 should give back the filled form: a = fill_form(messages, Answer)"),
      (lambda: len(answers) == 4 and all(hasattr(a, "found") for a in answers), "answer() works now. Run the cell with the four questions again."),
      (lambda: [a.rule for a in answers[:3]] == [3, 4, 6], "Your code is right, but the model named another rule. Run the four questions again, and read what your prompt says about the field rule."),
      (lambda: not answers[3].found, "The gym has no rule about a pool, and your app answers anyway. Say it more clearly: if the answer is not in the rules, set found to false."))''', tag='check'),
    catch_up(5, UP_TO(P1, P2, P3, P4, P5)),

    # ------------------------------------------------------------ 6
    md('''## Part 6 · Two more gates

### 6a · The refusal line

**Goal:** choose the score below which the app says no at once, without asking the language model.

This line is called the **threshold**. It is cheap, because it is one comparison in Python. But a question can be near a rule and still have no answer there.

**Your turn, one number.** Run both cells with 0, and look at the scores. Then choose a `LINE` that refuses **no** question that has an answer.'''),
    yours(P6, '''LINE = 0.0           # YOUR NUMBER: a best score below it means "I cannot find this"'''),
    code(LINE_TEST),
    md('''**Talk about it:** which questions without an answer still go on? What stops them later?'''),
    hints('Find the lowest score in the first group. Your line must be under it. Then look at the second group: how many can you stop?',
          'LINE = 0.6_'),
    hidden('Check Part 6a (no model)', r'''_good = [scores[q] for q in HAS_A_RULE if q in scores]
_number = isinstance(LINE, (int, float))
_stopped = [q for q in HAS_NO_RULE if _number and scores.get(q, 1) < LINE]
check(f"Your line stops {len(_stopped)} of the 5 questions without an answer, and no good question. The others look like a rule, so your prompt has to stop them.",
      (lambda: _number, "LINE is a number, so write it without quotes, for example 0.5"),
      (lambda: len(scores) == 9, "There are no scores yet. Do Parts 1 and 2 have their ✅? Then run the cell above again."),
      (lambda: min(_good) >= LINE, "Your line refuses a question that has an answer. That is the worse mistake: the member goes home without the rule. Go lower."),
      (lambda: len(_stopped) >= 3, lambda: f"Your line stops {len(_stopped)} of the questions without an answer. You can stop at least 3, and still let all the good ones go on."))''', tag='check'),
    catch_up(6, UP_TO(P1, P2, P3, P4, P5, P6)),
    md('''**Slower pairs: this is a good place to stop.** You have a working RAG app. Musa shows the rest on the projector.

### 6b · Predict: can you trust the source?

From here on the Python is given. A model can write a source that does not fit. Here are three wrong answers to *"Can I bring my brother? He is 17."* We wrote them ourselves, because the model rarely makes these mistakes with twelve short rules.

| | The answer | The rule it names |
|---|---|---|
| 1 | Yes, two guests are allowed on Friday. | 44 |
| 2 | Yes, if he puts the weights back. | 8 |
| 3 | Yes. A guest pays 300 SAR. | 3 |

**Before you press play, say it aloud:** which mistake can Python catch without reading the text, and which one needs a person who reads?'''),
    code(WRONG),
    md('''Now with a check in front of the card. It knows which rules we sent. **Predict again:** which card is still there?'''),
    code(SEND),
    md('''The third answer still gets through: the rule is right, and the price is wrong. The check compares numbers of rules, and it does not read. That is why the card shows the original rule under the answer.

### 6c · The whole app

The last function puts your parts together. Run it. The line *For the developer* names the gate that said no. Tell each other: why did gate 1 let the question about the evening through?'''),
    code(FINAL),
    hidden('Check Part 6c (asks the models twice)', '''_before = len(CARD_LOG)
with capture_output():
    _, _error = run_it("ask_gym", "How much is one hour with a trainer?")
    _, _error2 = run_it("ask_gym", "Is there a sauna?")
check("From a page of text to an answer with its proof. The cut, K, the prompt, the form and the line are yours.",
      (lambda: not (_error or _error2), lambda: _error or _error2),
      (lambda: CARD_LOG[_before] == ("card", 10), "The question about the trainer should give a card with rule 10. Do Parts 1 to 5 have their ✅?"),
      (lambda: CARD_LOG[_before + 1][0] == "refusal", "There is no rule about a sauna, so the member should see a refusal."))''', tag='check'),

    # ------------------------------------------------------------ look back
    md('''## Look back

Look at the picture of the app again. Answer together, one sentence each:

1. Which boxes are a **model**, and which are **ordinary code**?
2. The gym opens a pool and adds rule 13 to the page. What must run again, and what stays?
3. The right rule is not among the chunks that you send. Can a better prompt repair the answer?

Then run the cell to compare.'''),
    hidden('Our answers', '''show_app(answers=True)
print("1. Two boxes use the embedding model: the vectors of the chunks, and the vector of the question. One box uses the language model: the answer. The rest is code you can read and test.")
print("2. cut and embed, for the chunks. The model and the prompt stay as they are. That is the strong side of RAG: you change the page, and the answers change.")
print("3. No. The model never sees the rule. Repair the search first: other chunks, more results, or keyword search together with it.")''', tag='given'),
    md('''---
## Extra tasks

1. **A rule changes.** The gym now closes at 22:00. Change the page, and ask *"How late can I train on Monday?"* before and after. Which steps of Part 0 must run again?
2. **Another language.** Ask a question in Arabic. Do you have to change any code?
3. **The right rule, the wrong reading.** Ask *"My brother is 15. Can he come with me as a guest, and what does it cost?"* five times. The rule says 16. Is every answer right? Which of your gates can find such a mistake?
4. **For your own project.** Write five short rules or facts of your own, and make their vectors. Which question does your search get wrong?'''),
    Cell('code', '''# 1. A rule changes: the page, then the chunks and the vectors. The model stays the same.
question = "How late can I train on Monday?"
print("before:", answer(question, search(question, chunks, vectors, K)).text)
new_chunks = cut(PAGE.replace("6:00 to 23:00", "6:00 to 22:00"), MARK)
print("only the chunks are new, and the vectors are old:", answer(question, search(question, new_chunks, vectors, K)).text)
print("both are new:", answer(question, search(question, new_chunks, embed(new_chunks), K)).text)
print("Here the old vectors still work, because the new rule means nearly the same. If a rule says something else, its old vector leads to the wrong place. So make both new.")''', unsolved='# 1. A rule changes\n', tag='extra'),
    Cell('code', '''# 2. Another language: no change in the code. The embedding model puts both languages into the same space.
question = "هل يمكنني إحضار أخي معي؟"
hits = search(question, chunks, vectors, K)
print([number(chunk) for score, chunk in hits])
print(answer(question, hits))''', unsolved='# 2. Another language\n', tag='extra'),
    Cell('code', '''# 3. The right rule, the wrong reading
question = "My brother is 15. Can he come with me as a guest, and what does it cost?"
hits = search(question, chunks, vectors, K)
for i in range(5):
    print(answer(question, hits))
print("The search is right and the source is right. If an answer is wrong here, only a person who reads, or a comparison in Python, can find it.")''', unsolved='# 3. The right rule, the wrong reading\n', tag='extra'),
    Cell('code', '''# 4. For your own project (example: a small library)
my_chunks = ["You can borrow five books for three weeks.", "A lost book costs its price and 20 SAR.", "Laptops stay in the building.",
             "Study rooms are free. Book them one day before.", "Quiet, please: phone calls only on the ground floor."]
my_vectors = embed(my_chunks)
for question in ["What if I lose something?", "Where can I call my mother?", "Can I take a computer home?"]:
    score, chunk = search(question, my_chunks, my_vectors, 1)[0]
    print(f"{question}  ->  {chunk}  ({score:.2f})")''', unsolved='# 4. For your own project\n', tag='extra'),
]
