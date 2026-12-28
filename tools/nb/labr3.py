"""Review 3: a pair builds an agent with one search tool and two normal tools: the skeleton of a project. The openai library only."""
from .common import Cell, code, md
from .labr1 import GIVEN as GIVEN1
from .labr1 import catch_up, hidden, hints, yours

META = dict(id='R3', file='Lab_R3', day=4, title='Build the skeleton of your project', review=True)

# ---------------------------------------------------------------- what the pair writes

P0 = '''my_order = [2, 4, 6, 8, 1, 5, 7, 3]

model = [6, 3]
program = [4, 8, 1, 5, 7]'''

P2 = '''TOOLS = [
    describe(search_rules, "Finds the rules of the hotel that fit a question: times, breakfast, pets, cancelling, parking. Knows no free rooms.",
             question="one complete question, in the words of the guest"),
    describe(free_rooms, "The rooms that are free tonight for a number of guests, each with its price for one night.",
             guests="how many people sleep in the room"),
    describe(price, "The exact price of a stay in SAR, with breakfast.",
             room="Palm, Sea or Family", nights="how many nights", breakfasts="for how many people, 0 for no breakfast"),
]'''

P4 = '''SYSTEM = \"\"\"You are the assistant at the front desk of a small hotel. Use the tools for every fact, and never answer a fact from memory.
You cannot book anything. If a tool reports a problem, say what the problem is.
Answer in at most three short sentences.\"\"\"

LIMIT = 6          # the longest question needs 3 rounds, and we leave some room'''

P5A = '''fault = "tool"          # "model", "tool" or "loop"'''

P5B = '''GOOD_TEXT = "The rooms that are free tonight for a number of guests, each with its price for one night."
GOOD_INPUT = "how many people sleep in the room"'''

P5C = '''def helpful_error(room):
    return f"There is no room {room}. We have only Palm, Sea and Family."'''

P6 = '''# Example: a clinic. Yours will have other names.
SYSTEM = \"\"\"You are the assistant of a clinic. Use the tools for every fact, and never answer a fact from memory.
You cannot book anything, and you never give medical advice. Answer in at most three short sentences.\"\"\"

def search_documents(question: str):
    return "Before a blood test, do not eat for 10 hours. Water is fine."

def look_up(name: str):
    return {"name": name, "result": "free on Sunday at 10:00 and on Monday at 13:30"}

FUNCTIONS = {f.__name__: f for f in [search_documents, look_up]}      # given
TOOLS = [
    describe(search_documents, "Finds the leaflet of the clinic that fits a question about preparing for a visit.", question="one complete question"),
    describe(look_up, "The free appointments of one doctor this week.", name="the name of the doctor"),
]
my_question = "Can I drink coffee before my blood test, and when is Dr. Huda free?"'''

# a late pair ticks only one box, so a box loads the parts before it too
HOTEL_FUNCTIONS = 'FUNCTIONS = {f.__name__: f for f in [search_rules, free_rooms, price]}'

# ---------------------------------------------------------------- given code

P1 = '''def free_rooms(guests: int):
    \"\"\"Looks into the table: which rooms are free and large enough?\"\"\"
    out = {}
    for name, room in ROOMS.items():
        if room["free"] > 0 and room["sleeps"] >= guests:
            out[name] = room["price"]
    return out

def price(room: str, nights: int, breakfasts: int):
    \"\"\"Calculates. One breakfast costs 40 SAR.\"\"\"
    if room not in ROOMS:
        return {"error": f"There is no room {room}. We have: " + ", ".join(ROOMS)}
    return ROOMS[room]["price"] * nights + 40 * breakfasts * nights

print("Free for 2 guests:", free_rooms(2))
print("Palm, 2 nights, breakfast for 2:", price("Palm", 2, 2))
print("A room that does not exist:", price("Garden", 1, 0))'''

P3 = '''def run_tool(name, arguments):
    \"\"\"Runs the function that the model asked for. A problem becomes a sentence, and the program goes on.\"\"\"
    if name not in FUNCTIONS:
        return {"error": f"There is no tool {name}. We have: " + ", ".join(FUNCTIONS)}
    try:
        return FUNCTIONS[name](**json.loads(arguments))      # the text of the model becomes the inputs of the function
    except Exception as problem:
        return {"error": f"Wrong arguments: {problem}"}'''

THREE = '''CALLS = [("price", '{"room": "Palm", "nights": 2, "breakfasts": 0}'),      # 1
         ("book_room", '{"room": "Palm"}'),                                 # 2
         ("price", '{"room": "Garden", "nights": 2, "breakfasts": 0}')]     # 3
for name, arguments in CALLS:
    print(name, arguments, "->", run_tool(name, arguments))'''

AGENT = '''def agent(question, limit):
    messages = [{"role": "system", "content": SYSTEM}, {"role": "user", "content": question}]
    trace = []                                               # what happened, one line for each tool
    for step in range(1, limit + 1):
        message = ask_model(messages, TOOLS)                 # the model reads everything, and decides
        if not message.tool_calls:
            return message.content, trace                    # no tool needed: this is the answer
        messages.append(message)                             # the request of the model goes into the list
        for call in message.tool_calls:
            name, arguments = call.function.name, call.function.arguments
            result = run_tool(name, arguments)               # your code runs the tool
            trace.append((step, name, arguments, result))
            messages.append({"role": "tool", "tool_call_id": call.id, "content": json.dumps(result)})
    return "I could not finish this. Please ask the front desk.", trace      # the limit is reached'''

ASK = '''QUESTIONS = ["Is there a room for two people tonight?",
             "We are four people with a cat. Do you have a room, what do two nights cost without breakfast, and may the cat come?",
             "Which free room is the cheapest for two, and what do three nights there cost with breakfast for both?",
             "Can you book a flight for me?"]
runs = []
for question in QUESTIONS:
    answer, trace = agent(question, LIMIT)
    runs.append((question, answer, trace))
    show(question, answer, trace)'''

BAD_TOOL = '''def lookup(n: int):              # the same function as free_rooms, with a bad name
    return free_rooms(n)

def ask_with(text, input_text):
    \"\"\"Asks one question with the tool lookup in place of free_rooms, and shows the trace.\"\"\"
    global TOOLS, FUNCTIONS
    old_tools, old_functions = TOOLS, FUNCTIONS
    TOOLS = [TOOLS[0], describe(lookup, text, n=input_text), TOOLS[2]]
    FUNCTIONS = {"search_rules": search_rules, "lookup": lookup, "price": price}
    try:
        question = "Is the Sea room free tonight? We are two."
        answer, trace = agent(question, LIMIT)
        show(question, answer, trace)
        return trace
    finally:
        TOOLS, FUNCTIONS = old_tools, old_functions          # the good tools are back

bad_trace = ask_with("Looks something up.", "a number")'''

BAD_ERROR = '''def ask_garden(error_text):
    \"\"\"The tool price, with another error text. Asks for a room that does not exist.\"\"\"
    global TOOLS
    def price_with_error(room, nights, breakfasts):
        return price(room, nights, breakfasts) if room in ROOMS else {"error": error_text(room)}
    old_tools, FUNCTIONS["price"] = TOOLS, price_with_error
    TOOLS = TOOLS[:2] + [describe(price, "The price of a stay in SAR.", room="the name of the room", nights="how many nights", breakfasts="for how many people")]
    try:
        question = "What do two nights in the Garden room cost, without breakfast?"
        answer, trace = agent(question, LIMIT)
        show(question, answer, trace)
        return answer
    finally:
        TOOLS, FUNCTIONS["price"] = old_tools, price         # the good tool is back

bad_answer = ask_garden(lambda room: "E17")'''

SETUP = '''!pip -q install openai
import json, os
from openai import OpenAI

KEY = os.environ.get("GEMINI_API_KEY")
if not KEY:
    try:
        from google.colab import userdata
        KEY = userdata.get("GEMINI_API_KEY")
    except Exception:
        KEY = None

MODEL = "gemini-3.5-flash-lite"
client = OpenAI(api_key=KEY or "missing", base_url="https://generativelanguage.googleapis.com/v1beta/openai/")

def ask_model(messages, tools):
    """Sends the messages and the descriptions of the tools. Gives back the message of the model."""
    reply = client.chat.completions.create(model=MODEL, messages=messages, tools=tools, reasoning_effort="medium")
    return reply.choices[0].message

print("Key found. You can start." if KEY else "No key found. Click Grant access, or check the name GEMINI_API_KEY in Secrets (the key icon on the left). Then run this cell again.")'''

HOTEL = '''# Two kinds of data. The hotel is invented.
RULES = ["Rule 1: Arrival. Your room is ready from 15:00. On the last day, leave it before 12:00.",
         "Rule 2: Staying longer. You can keep the room until 16:00 on the last day. This costs half a night.",
         "Rule 3: Breakfast. From 7:00 to 10:00 in the garden. It costs 40 SAR for each person and night.",
         "Rule 4: Cancelling. It is free until two days before you arrive. Later you pay one night.",
         "Rule 5: Pets. Cats may stay for free. Dogs may not come into the house.",
         "Rule 6: Cars. One car for each room can park behind the house for free.",
         "Rule 7: Night. Please be quiet from 23:00 to 7:00. The front door is locked then, and your room key opens it."]

ROOMS = {"Palm":   {"sleeps": 2, "price": 300, "free": 1},
         "Sea":    {"sleeps": 2, "price": 450, "free": 0},
         "Family": {"sleeps": 4, "price": 600, "free": 2}}

# You built this search yesterday, so it is ready: vectors, cosine, the best two
VECTORS = []

def embed(texts):
    reply = client.embeddings.create(model="gemini-embedding-001", input=texts)
    return [d.embedding for d in reply.data]

def cosine(a, b):
    return sum(x * y for x, y in zip(a, b)) / (sum(x * x for x in a) ** 0.5 * sum(y * y for y in b) ** 0.5)

def search_rules(question: str):
    if not VECTORS:
        VECTORS.extend(embed(RULES))          # the vectors of the rules, only the first time
    q = embed([question])[0]
    best = sorted(zip([cosine(q, v) for v in VECTORS], RULES), reverse=True)[:2]
    return [rule for score, rule in best]

print(search_rules("Can I bring my cat?"))'''

_first = GIVEN1.split('# ---- the order screen of the café')[0]
_a, _b = _first.index('def run_it('), _first.index('# ---- a friendly sentence')
OWN = r'''TIPS = [
    ("is not defined", "Run the cells above first. Is the name written like in the text?"),
    ("got an unexpected keyword argument", "The inputs of the function and the names in describe() must be the same."),
    ("argument: 'text'", "The sentence is missing: describe(free_rooms, \"what comes back\", guests=\"...\")"),
    ("is not a callable object", "describe needs the function itself: no quotes, no brackets behind it. describe(free_rooms, \"...\", ...)"),
    ("describe() takes 2 positional", "Write the name of the input in front of its text: question=\"...\""),
    ("cannot contain assignment", "The name of an input has no quotes: guests=\"...\""),
    ("unterminated triple", "A long text needs three quotes at the start and three at the end."),
    ("unterminated", "A quote is missing at the end of one of your texts."),
    ("part of the string", "A quote inside your text ends it too early. Inside, use 'single quotes'."),
    ("forgot a comma", "A comma is missing between two things. Or a quote inside your text ends it too early: inside, use 'single quotes'."),
    ("invalid syntax", "Often a quote inside your text ends it too early: inside, use 'single quotes'. Or a comma or a bracket is missing."),
]

def tip(text, other="Read it slowly."):
    return next((t for part, t in TIPS if part in text), other)

def last_cell(start):
    """The last cell of the student in which a line begins like this. A Catch up box counts only if it is ticked."""
    import re
    mine = [c for c in In if re.search(r"(?m)^\s*" + start, c) and "@title Given" not in c and "@title Check" not in c
            and not ("LOAD_PART_" in c and "= False" in c)]
    return mine[-1] if mine else None

def cannot_read(name, code):
    try:
        compile(code, "cell", "exec")
    except SyntaxError as problem:
        return f"Python could not read your cell with {name}: {problem.msg}, line {problem.lineno}. Repair this first. " + tip(problem.msg, "Look at the brackets, the colon, and the spaces at the start of the lines.")

def broken(start, name):
    """A sentence if the last version of this cell could not be read."""
    code = last_cell(start)
    return cannot_read(name, code) if code else None

def not_ready(name):
    """A sentence if Python could not read the student's last version, or never saw it."""
    code = last_cell(rf"def {name}\s*\(")
    if code and cannot_read(name + "()", code):
        return cannot_read(name + "()", code)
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
        return None, f"{name}() stopped with an error: {text}\n   {tip(text)}"

def explain(name, value, error, want):
    if error:
        return error
    if value is None:
        return f"{name} gives nothing back. Does it end with return? (print only shows a value, return gives it back.)"
    return f"{name} gives back something, but it has the type {type(value).__name__}. We need {want}."

def left(start):
    """Is there still an open line in the last cell of the pair?"""
    code = last_cell(start) or ""
    return "TODO" in code or "YOUR TEXT" in code

'''

FRIENDLY = r'''    elif "function_response.name" in text:
        say = "A result of a tool came without its request. Two things to look at: messages.append(message) stands above the loop over the calls, and the result has \"tool_call_id\": call.id"
    elif "Expected string or list of content" in text:
        say = "The content of a message must be a text. For the result of a tool, write json.dumps(result)."
    elif "ending with a model turn" in text:
        say = "The result of the tool is missing in the list. Inside the loop over the calls, append a message with the role tool."
    elif "not a struct: null" in text:
        say = "The model wants its own message back unchanged: messages.append(message)"
'''

_ELSE = '    else:\n        say = "The model did not accept'
assert _first.count(_ELSE) == 1
GIVEN = _first[:_a] + OWN + _first[_b:].replace(_ELSE, FRIENDLY + _ELSE) + r'''# ---- the description of a tool, from a Python function
import inspect as _inspect
DESCRIBED = []
def describe(function, text, **inputs):
    """What the model gets to read: the name, one or two sentences, and the inputs with their types."""
    wrong = [n for n, t in inputs.items() if not isinstance(t, str)]
    if wrong:
        raise ValueError(f"The explanation of {wrong[0]} must be a text in quotes.")
    kinds = {int: "integer", float: "number", bool: "boolean"}
    wanted = _inspect.signature(function).parameters
    if set(inputs) != set(wanted):
        raise ValueError(f"{function.__name__} has the inputs {list(wanted)}, and you described {list(inputs)}.")
    DESCRIBED.append((function.__name__, text, *inputs.values()))
    return {"type": "function", "function": {"name": function.__name__, "description": text, "parameters": {
        "type": "object", "required": list(wanted),
        "properties": {n: {"type": kinds.get(p.annotation, "string"), "description": inputs[n]} for n, p in wanted.items()}}}}

# ---- the screen: question, trace, answer
_BOX = "font-family:Arial,sans-serif;max-width:860px;background:#ffffff;color:#1d2433;border:1px solid #c9d1dc;border-radius:12px;overflow:hidden;margin:6px 0 14px;font-size:16px;line-height:1.5"
def show(question, answer, trace):
    """The guest sees the first and the last line. The table between them is for you."""
    cell = "padding:7px 10px;border-top:1px solid #dfe5ec;vertical-align:top;text-align:left;color:#1d2433;background:#ffffff"
    text = lambda x: _html.escape(x if isinstance(x, str) else json.dumps(x, ensure_ascii=False))
    rows = "".join(f'<tr><td style="{cell}">{s}</td><td style="{cell}"><b>{text(n)}</b></td><td style="{cell}">{text(a)}</td><td style="{cell}">{text(r)}</td></tr>' for s, n, a, r in trace)
    head = "".join(f'<th style="{cell};background:#eef2f6">{h}</th>' for h in ("Step", "Tool", "Arguments", "Result"))
    table = f'<table style="border-collapse:collapse;width:100%;font-size:15px;margin:0">{"<tr>" + head + "</tr>" + rows}</table>' if trace else '<div style="padding:7px 14px;font-size:15px">No tool was used.</div>'
    display(HTML(f"""<div style="{_BOX}"><div style="padding:10px 14px;background:#fdeecb"><b>Guest:</b> {text(question)}</div>
{table}<div style="padding:10px 14px;background:#e9f7f1;border-top:1px solid #c9d1dc"><b>Hotel:</b> {text(answer)}</div></div>"""))

def show_app(answers=False):
    model, plain = ("#1d2433", "#e9f7f1") if answers else ("#ffffff",) * 2
    def box(x, y, w, title, sub, fill, h=70):
        ink = "#ffffff" if fill == "#1d2433" else "#1d2433"
        return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{fill}" stroke="#0e8264" stroke-width="2"/>'
                f'<text x="{x + w / 2}" y="{y + h * .42}" text-anchor="middle" font-size="17" font-weight="bold" fill="{ink}">{title}</text>'
                f'<text x="{x + w / 2}" y="{y + h * .74}" text-anchor="middle" font-size="14" fill="{ink}">{sub}</text>')
    def arrow(d):
        return f'<path d="{d}" fill="none" stroke="#5b6675" stroke-width="2" marker-end="url(#tip3)"/>'
    def word(x, y, t, a="middle"):
        return f'<text x="{x}" y="{y}" font-size="15" text-anchor="{a}" fill="#1d2433">{t}</text>'
    note = word(20, 360, "Dark: a model. Green: ordinary Python.", "start") if answers else ""
    display(HTML(f"""<svg viewBox="0 0 960 {376 if answers else 345}" style="width:100%;max-width:960px;background:#ffffff;border:1px solid #c9d1dc;border-radius:12px;font-family:Arial,sans-serif">
<defs><marker id="tip3" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#5b6675"/></marker></defs>
{box(15, 60, 150, "Question", "from the guest", plain)}{box(265, 60, 210, "Model", "reads all messages", model)}{box(785, 60, 160, "Answer", "to the guest", plain)}
{box(265, 225, 210, "run_tool", "your code runs it", plain)}{box(715, 152, 230, "search_rules", "looks into the house rules", model, 60)}{box(715, 218, 230, "free_rooms", "looks into the list of rooms", plain, 60)}{box(715, 284, 230, "price", "calculates", plain, 60)}
{arrow("M165,95 L261,95")}{arrow("M475,95 L781,95")}{word(628, 84, "no tool needed")}
{arrow("M320,130 L320,221")}{word(310, 172, "name and", "end")}{word(310, 191, "arguments", "end")}{arrow("M420,225 L420,134")}{word(432, 182, "the result", "start")}
{arrow("M475,248 L711,184")}{arrow("M475,258 L711,248")}{arrow("M475,268 L711,312")}{word(20, 318, "The loop goes round until your limit.", "start")}{note}</svg>"""))

# ---- the finished app (a saved run of 28 December 2026)
def show_goal():
    show(*@@GOAL@@)
    show_app()

print("Ready.")'''

GOAL = '''("We are four people with a cat. Do you have a room, what do two nights cost without breakfast, and may the cat come?", "Yes, we have a Family room available for tonight, and cats are welcome to stay for free. Two nights without breakfast will cost 1,200 SAR in total.",
     [(1, "free_rooms", '{"guests":4}', {"Family": 600}),
      (1, "search_rules", '{"question":"may the cat come"}', ["Rule 5: Pets. Cats may stay for free. Dogs may not come into the house.", "Rule 1: Arrival. Your room is ready from 15:00. On the last day, leave it before 12:00."]),
      (2, "price", '{"room":"Family","nights":2,"breakfasts":0}', 1200)])'''

CELLS = [
    md('''# Review 3 · Build the skeleton of your project

**Building Applications on Large Language Models** · Day 4, first hour · Musa Ibn Rashid, SDAIA Academy

Yesterday you wrote single lines of an agent. Today you put a whole one together: it searches in documents, looks something up, calculates, and shows you every step it took. The example is a small hotel. **At the end you exchange the hotel for your own project.** The loop stays the same.

**Work in twos.** One person types. The other reads the toolbox aloud and looks for mistakes. **Swap at every part.** At minute 29 everybody starts Part 4. If you are not there, tick Catch up 2. At minute 46 everybody starts Part 6, your own project.

**Each part has the same six pieces**

1. **Goal:** what you build, and what you should see.
2. **Toolbox:** the commands you need, with an example about something else. Change it so that it fits the hotel.
3. **Your turn:** the Python is there already. You write what the **model** reads, you set the limit, and you read the trace. That is about 15 lines for the hotel, and then the texts of your own project in Part 6. Where you see `TODO` or `YOUR TEXT`, put your words in its place.
4. **Hint 1 and hint 2:** closed until you click them. Try for three minutes first.
5. **Check:** ✅, or a sentence about what is missing.
6. **Catch up:** loads a working version of the part and of all parts before it.

**Please try without ChatGPT, Claude or Gemini today.** Colab has its own AI too. Hide it: menu **Edit → Notebook settings → AI assistance → Hide generative AI features → Apply**.

If you see *Too many requests in one minute*, wait one minute and run the cell again.'''),
    md('''## Setup

Run the next three cells with *Shift + Enter*. Colab asks for access to your key: click **Grant access**. If you see *No key found*, run the cell again.

Read the second cell together for one minute. It has **two kinds of data**: `RULES` is text, so we search in it. `ROOMS` is a table that changes every hour, so a function looks into it.'''),
    Cell('code', SETUP, tag='setup'),
    code(HOTEL),
    hidden('Given: the check, the describe function and the screen. Press play', GIVEN, tag='given'),

    md('''## See the goal

Run the cell. It shows a saved run: the question, the **trace** (every step of the agent), and the answer. Tell each other: which tool brought which part of the answer?'''),
    code('show_goal()'),

    # ------------------------------------------------------------ 0
    md('''## Part 0 · Put it in order

**Goal:** know one whole trip through the loop, before you write any code. Here is what happens for the question *"What do two nights in the Palm room cost?"*, shuffled.

| Number | Step |
|---|---|
| 1 | Run the function with these arguments |
| 2 | The guest asks a question |
| 3 | Write the answer, and the loop ends |
| 4 | Send the messages and the descriptions of the tools |
| 5 | Put the result into the messages |
| 6 | Ask for a tool, with a name and arguments |
| 7 | Send everything again |
| 8 | Put the request of the model into the messages |

**Your turn.** Write the numbers of the steps in the order in which they happen: first the number of the step that comes first. Then sort them: which steps does the **model** do, and which does your **program** do? (Step 2 belongs to the guest.)'''),
    yours(P0, '''my_order = [1, 2, 3, 4, 5, 6, 7, 8]     # which step comes first? Write its number first

model = []         # the numbers of the steps that the model does
program = []       # the numbers of the steps that your program does'''),
    hints('The model can only write text. It writes a request for a tool, and later it writes the answer. Everything else is work of your program. A result needs the request in front of it.',
          'my_order = [2, 4, __, 8, __, 5, __, 3]'),
    hidden('Check Part 0', r'''check("One trip through the loop. The model did two of the eight steps, and your program did the rest.",
      (lambda: not broken(r"my_order\s*=", "my_order"), lambda: broken(r"my_order\s*=", "my_order")),
      (lambda: sorted(my_order) == [1, 2, 3, 4, 5, 6, 7, 8], "Use each number from 1 to 8 once."),
      (lambda: my_order[0] == 2 and my_order[1] == 4, "It begins with the guest. What does your program do with the question?"),
      (lambda: my_order[-1] == 3, "The last step is the one that the guest is waiting for."),
      (lambda: my_order[2] == 6, "The model has read the question and the tools. What does it write?"),
      (lambda: my_order.index(1) < my_order.index(5), "There is no result before the function has run."),
      (lambda: my_order.index(8) < my_order.index(5), "First the request of the model goes into the messages, then the result. The model must see what the result belongs to."),
      (lambda: my_order.index(5) < my_order.index(7), "Send everything again only when the result is in the messages."),
      (lambda: sorted(model) == [3, 6], "Your order is right. Now the model: it does two things, and both are writing."),
      (lambda: sorted(program) == [1, 4, 5, 7, 8], "The program does the other five steps. Step 2 belongs to the guest."))''', tag='check'),
    catch_up(0, P0),

    # ------------------------------------------------------------ 1
    md('''## Part 1 · Two normal functions

This part is given. No model works here. These are functions as in any program: one looks into a table, and one calculates. Run the cell and compare the results with `ROOMS` above.

**Talk about it:** why is the Sea room not in the first list? What would the program do for the Garden room if the two lines with `error` were not there?'''),
    code(P1),
    md('''<details><summary><b>Compare your answers</b></summary>

All Sea rooms are taken: `free` is 0. Without the two lines the program would stop with `KeyError: 'Garden'`.

</details>'''),

    # ------------------------------------------------------------ 2
    md('''## Part 2 · Describe the tools

**Goal:** the model knows when to ask for which tool. It never sees the Python code. It sees only the name, your sentences and the inputs.

**Toolbox.** `describe` is given. It takes a function, a text, and one short explanation for each input. A cinema:

```python
describe(tickets_left, "The number of free seats in one hall right now. Knows no prices.",
         hall="Blue or Red")
```

A good text says **what comes back**, and if two tools are near each other, **what this one does not know**.

**Your turn:** three sentences, and one short text for each input.'''),
    yours(P2, '''TOOLS = [
    describe(search_rules, "TODO: what comes back?",
             question="TODO: what should the model write here?"),

    describe(free_rooms, "TODO: what comes back?",
             guests="TODO"),

    describe(price, "TODO: what comes back?",
             room="TODO: which names are possible?", nights="TODO", breakfasts="TODO: for how many people? And if they want none?"),
]'''),
    code(HOTEL_FUNCTIONS + '''      # the name, and the function behind it
print(json.dumps(TOOLS[1], indent=1))                                      # this is all that the model reads about free_rooms'''),
    hints('Imagine a new colleague at the front desk on the first day. What does each function give back? If only some words are right, write them all: Palm, Sea or Family. And say that breakfasts can be 0.',
          'search_rules: "Finds the ____ of the hotel that fit a question: times, pets, ____."\n    question="one complete question"\n\nfree_rooms: "The rooms that are ____ tonight, each with its ____."\n    guests="how many ____"\n\nprice: "The exact ____ of a stay, with breakfast."\n    room="____, ____ or ____", nights="how many ____", breakfasts="for how many people, ____ for no breakfast"'),
    hidden('Check Part 2 (asks the model four times)', r'''_code = last_cell(r"TOOLS\s*=")
_problem = _code and cannot_read("TOOLS", _code)
if _code and not _problem:
    try:                                   # reads your last cell once more, so that the check never speaks about an old version
        with capture_output():
            exec(_code, globals())
    except Exception as _e:
        _problem = f"Your cell with TOOLS stopped with an error: {type(_e).__name__}: {_e}\n   {tip(str(_e), 'Compare it with describe(...) in the toolbox.')}"
_texts = [t["function"]["description"] for t in globals().get("TOOLS", [])]
_ready = not _problem and not left(r"TOOLS\s*=") and len(_texts) == 3 and min(map(len, _texts)) >= 20 and len(set(_texts)) == 3
def _asks(question):
    calls = ask_model([{"role": "user", "content": question}], TOOLS).tool_calls
    return calls[0].function.name if calls else "no tool"
_tests = [("May I bring my dog?", "search_rules"), ("Is anything free for three of us tonight?", "free_rooms"), ("How much are 3 nights in the Sea room, no breakfast?", "price")]
_got = [_asks(q) for q, _ in _tests] if _ready else []
def _breakfasts():
    calls = ask_model([{"role": "user", "content": "What do 3 nights in the Palm room cost, with breakfast for both of us?"}], TOOLS).tool_calls
    return json.loads(calls[0].function.arguments).get("breakfasts") if calls else None
_wrong = lambda: next(f"For \"{q}\" the model asked for {g}, and it should ask for {want}. Say more clearly what {want} gives back." for (q, want), g in zip(_tests, _got) if g != want)
check("Three questions, three right tools. The names, your sentences and the inputs: this is all that the model saw.",
      (lambda: not _problem, lambda: _problem),
      (lambda: not left(r"TOOLS\s*="), "There is still a TODO in your cell. Every text is yours, also the short ones for the inputs."),
      (lambda: len(_texts) == 3, lambda: f"TOOLS needs three descriptions, and it has {len(_texts)}. All three stand between [ and ], with a comma after each."),
      (lambda: min(map(len, _texts)) >= 20, "One text is still very short. Write one full sentence: what comes back?"),
      (lambda: len(set(_texts)) == 3, "Two tools have the same text. How should the model know which one to take? Say what each one gives back."),
      (lambda: _got == [want for _, want in _tests], lambda: _wrong()),
      (lambda: _breakfasts() == 2, "The right tools, but one wrong input. For two people and 3 nights the model should write breakfasts = 2, because the function already multiplies by the nights. Say in the text of breakfasts: for how many people."))''', tag='check'),
    catch_up(2, P2 + '\n' + HOTEL_FUNCTIONS),

    # ------------------------------------------------------------ 3
    md('''## Part 3 · Run one call

The model never runs anything. It writes a **request**: a name and arguments, both as text. The function `run_tool` is given. It runs the function, and if something is wrong, it gives back a sentence, so that the program goes on. Run it:'''),
    code(P3),
    md('''**Goal:** know what happens with a right request and with two wrong ones.

**Predict first.** Here are three requests that a model could write. What comes back for each: a number, or an error? What could the model do with it?

| | The model asks for |
|---|---|
| 1 | `price`, Palm room, 2 nights, no breakfast |
| 2 | `book_room`, Palm room |
| 3 | `price`, Garden room, 2 nights |'''),
    code(THREE),
    md('''The program did not stop, and each error says **what is possible**. The model reads this sentence and can write a better request, or tell the guest the truth. In Part 5 you see what happens with a bad error text.'''),

    # ------------------------------------------------------------ 4
    md('''## Part 4 · The loop and its limit

**Goal:** an agent that answers four questions with your tools, and that always stops.

The loop is given. Run the cell, and find the eight steps of Part 0 in it. Where does the model work, and where does your program?'''),
    code(AGENT),
    md('''**Toolbox.** A system message for a cinema:

```python
SYSTEM = \"\"\"You are the assistant of a cinema. Use the tools for every fact.
You cannot sell tickets. Answer in one sentence.\"\"\"
```

**Your turn:** three sentences for the hotel, and the limit. One **round** is one request to the model. Begin with `LIMIT = 1`, look at the traces, and make it larger until all four questions get an answer. If a tool keeps failing, the loop goes on, and every round costs money.'''),
    yours(P4, '''SYSTEM = \"\"\"YOUR TEXT 1: who is the assistant, and where do its facts come from?
YOUR TEXT 2: what can it not do?
YOUR TEXT 3: how long is an answer?\"\"\"

LIMIT = 1          # YOUR NUMBER: how many rounds at most?'''),
    code(ASK),
    hints('The first sentence needs two things: the front desk of a small hotel, and *use the tools for every fact*. For the limit, look at the column Step of the longest trace. After the last tool the model needs one more round to write the answer.',
          'You are the assistant at ____. Use the ____ for every fact.\nYou cannot ____ anything.\nAnswer in at most ____ sentences.\n\nLIMIT = __      # the longest question needs 3, and a little room is good'),
    hidden('Check Part 4 (no model)', r'''_open = [q for q, a, t in runs if "I could not finish" in str(a)]
_tools = [{line[1] for line in t} for q, a, t in runs]
check("This is an agent. The model chooses the steps, and your loop keeps the control.",
      (lambda: not broken(r"LIMIT\s*=", "SYSTEM and LIMIT"), lambda: broken(r"LIMIT\s*=", "SYSTEM and LIMIT")),
      (lambda: not left(r"SYSTEM\s*="), "Your system message still has YOUR TEXT in it. Write your own sentences there."),
      (lambda: not left(r"TOOLS\s*="), "The descriptions of Part 2 are not finished. Finish them, or tick Catch up 2. Then run the four questions again."),
      (lambda: isinstance(LIMIT, int) and LIMIT > 0, "LIMIT should be a whole number, for example 1."),
      (lambda: len(runs) == 4, "Run the cell with the four questions again."),
      (lambda: not _open, lambda: f"With this limit, {len(_open)} of the four questions did not finish. Look at the trace of the last one, make LIMIT larger, and run both cells again."),
      (lambda: LIMIT <= 10, "Everything finishes, but if a tool hangs, you pay for every round. Which number is enough, with a little room?"),
      (lambda: LIMIT >= 3, "Run the four questions again with this limit."),
      (lambda: len(_tools[1]) == 3, "The question with the cat needs all three tools. Look at its trace: which one is missing? Say in your first sentence: use the tools for every fact."),
      (lambda: "1200" in str(runs[1][1]).replace(",", "").replace(".", ""), "Two nights in the Family room cost 1200 SAR. Read the trace of the second question: were the arguments right?"),
      (lambda: "1140" in str(runs[2][1]).replace(",", "").replace(".", ""), "Three nights in the Palm room with breakfast for two cost 1140 SAR. Read the Arguments in the trace of the third question: breakfasts is for how many people (2), not how many meals. Repair that text in Part 2, run that cell, then the four questions."))''', tag='check'),
    catch_up(4, P2 + '\n' + HOTEL_FUNCTIONS + '\n\n' + P4),

    # ------------------------------------------------------------ 5
    md('''## Part 5 · Read the trace, repair the tool

When an answer is wrong, the trace shows where it went wrong. Here are three cases. Somebody else built these tools.

### 5a · Find the fault

A guest complains: *"Your assistant sold me the Sea room, and it was full."* Run the cell. Read the trace from the top and compare the column **Result** with `ROOMS`.

Who made the mistake: the `"model"`, a `"tool"` or the `"loop"`?'''),
    hidden('Your agent, and somebody has changed one thing. Press play', '''def broken_free_rooms(guests: int):
    return {name: room["price"] for name, room in ROOMS.items() if room["sleeps"] >= guests}

FUNCTIONS["free_rooms"] = broken_free_rooms
try:
    question = "Is the Sea room free tonight? We are two."
    show(question, *agent(question, LIMIT))
finally:
    FUNCTIONS["free_rooms"] = free_rooms          # repaired again, also after an error
print("ROOMS:", ROOMS)''', tag='given'),
    yours(P5A, '''fault = "TODO"          # "model", "tool" or "loop"'''),
    hidden('Check: find the fault', r'''_fault = str(globals().get("fault", "")).lower().replace("the ", "").strip()
check("The tool gave a wrong list, and the model repeated it correctly. A better prompt would not have helped.",
      (lambda: _fault in ("model", "tool", "loop"), "Write model, tool or loop, in quotes."),
      (lambda: _fault != "loop", "The loop stopped after an answer, as it should. Look at the column Result."),
      (lambda: _fault == "tool", "Look at the column Result. Is the Sea room in it? Then the model only repeated what it was told."))''', tag='check'),
    md('''### 5b · Repair a bad description

Here is `free_rooms` once more, but a colleague called it `lookup` and wrote the description *"Looks something up."* The function works. Run the cell and read the trace: **how many rounds, which tools, and is the answer right?** (The Sea room is full.)'''),
    code(BAD_TOOL),
    md('''**Your turn, two texts.** You may not change the name or the code, only what the model reads. You wrote these sentences in Part 2 for the good tool. Then compare the two traces.'''),
    yours(P5B, '''GOOD_TEXT = "TODO"           # what comes back?
GOOD_INPUT = "TODO"          # what is the number n?'''),
    code('''good_trace = ask_with(GOOD_TEXT, GOOD_INPUT)
print("tool calls before:", len(bad_trace), " after:", len(good_trace))'''),
    hints('The model has to know two things: this tool knows which rooms are **free tonight**, and `n` is the number of **guests**.',
          'GOOD_TEXT = "The rooms that are ____ tonight for a number of ____, each with its price."\nGOOD_INPUT = "how many ____"'),
    hidden('Check Part 5b (no model)', r'''check("The same function and the same question. Only your two texts are new, and now the model knows when to use it.",
      (lambda: not broken(r"GOOD_TEXT\s*=", "GOOD_TEXT"), lambda: broken(r"GOOD_TEXT\s*=", "GOOD_TEXT")),
      (lambda: "TODO" not in GOOD_TEXT + GOOD_INPUT, "There is still a TODO in your cell. Write both texts."),
      (lambda: ("lookup", GOOD_TEXT, GOOD_INPUT) == ([d for d in DESCRIBED if d[0] == "lookup"] or [None])[-1], "You changed your texts. Run the cell above again, then this one."),
      (lambda: any(w in GOOD_TEXT.lower() for w in ("free", "available", "empty", "vacan")), "GOOD_TEXT does not say what comes back. Which rooms does this tool know? If it worked anyway, that was luck."),
      (lambda: "lookup" in [line[1] for line in good_trace], "The model did not use the tool lookup. Does your sentence say that it knows the free rooms? Then run the cell above again."),
      (lambda: any(line[1] == "lookup" and "2" in line[2] for line in good_trace), "The model did not ask for 2 guests. Say in GOOD_INPUT what the number means."),
      (lambda: len(good_trace) <= 2, lambda: f"Better, but the model still needed {len(good_trace)} tool calls. Say more clearly what comes back."))''', tag='check'),
    md('''### 5c · Repair a bad error text

**Is it minute 46 already? Go to Part 6 now.** Musa shows this one on the projector.

A guest asks for the Garden room. There is no such room. The colleague's tool answers with the error `E17`. Run the cell: **what does the guest learn, and how many tools did the model try?**'''),
    code(BAD_ERROR),
    md('''**Your turn, one sentence.** Write the error so that the model can help the guest. `{room}` puts in the name that the model asked for.'''),
    yours(P5C, '''def helpful_error(room):
    return f"TODO"'''),
    code('''good_answer = ask_garden(helpful_error)'''),
    hints('A good error says two things: what is wrong, and what is possible. Look at the errors in Part 3.',
          'return f"There is no room {room}. We have only ____, ____ and ____."'),
    hidden('Check Part 5c (no model)', r'''_said, _error = run_it("helpful_error", "Garden")
check("An error is a message to the model. With a good one it does not have to guess, and the guest gets a real answer.",
      (lambda: not _error, lambda: _error),
      (lambda: "TODO" not in str(_said), "There is still a TODO in your sentence."),
      (lambda: isinstance(_said, str), "helpful_error should give back a text. Keep the word return."),
      (lambda: "{" not in _said and "Garden" in _said, "Say which room does not exist: {room} inside the text, and the f before the quotes."),
      (lambda: all(r.lower() in _said.lower() for r in ROOMS), "Say what is possible too: the names of the three rooms."),
      (lambda: "Palm" in str(good_answer), "Your error is good. Run the cell above again, and read the answer."))''', tag='check'),
    catch_up(5, P2 + '\n' + HOTEL_FUNCTIONS + '\n\n' + P4 + '\n\n' + P5A + '\n\n' + P5B + '\n\n' + P5C),

    # ------------------------------------------------------------ 6
    md('''## Part 6 · Now your project

**Goal:** the same loop with **your** tools. `run_tool` and `agent` do not change at all.

The two functions return a **fixed example** today. So you can see the whole app work this morning, and tonight you replace the examples one by one with real code. One function searches in your documents, and the other one looks something up.

**Your turn.** Take the idea of one of you, and replace every `YOUR TEXT`. The names of the functions can stay. At the end write a question that needs **both** tools.'''),
    yours(P6, '''SYSTEM = \"\"\"YOUR TEXT 1: who is your assistant? Use the tools for every fact, and never answer a fact from memory.
YOUR TEXT 2: what can it not do? Answer in at most three short sentences.\"\"\"

def search_documents(question: str):
    return "YOUR TEXT 3: one or two sentences from your documents"

def look_up(name: str):
    return {"name": name, "result": "YOUR TEXT 4: what your system would say, for example a time, a price or a status"}

FUNCTIONS = {f.__name__: f for f in [search_documents, look_up]}      # given
TOOLS = [
    describe(search_documents, "YOUR TEXT 5: what comes back?", question="one complete question"),
    describe(look_up, "YOUR TEXT 6: what comes back?", name="YOUR TEXT 7: the name of what?"),
]
my_question = ""          # YOUR QUESTION: it needs both tools'''),
    code('''my_answer, my_trace = "", []
if my_question:
    my_answer, my_trace = agent(my_question, LIMIT)
    show(my_question, my_answer, my_trace)
else:
    print("Write your question first.")'''),
    hints('Think of one sentence that a user of your project would write, with two wishes in it. The first one is answered by a text, and the second one by a table or a system. Then write the two descriptions so that a new colleague would know which is which.',
          'search_documents: "Finds the ____ that fit a question about ____."\nlook_up: "The ____ of one ____, right now."\nmy_question = "Can I ____, and when is ____?"'),
    hidden('Check Part 6 (no model)', r'''_used = {line[1] for line in my_trace}
_mine = last_cell(r"my_question\s*=") or ""
check("This is the skeleton of your project. Tonight you replace one fixed answer after the other.",
      (lambda: not broken(r"my_question\s*=", "my_question"), lambda: broken(r"my_question\s*=", "my_question")),
      (lambda: "YOUR TEXT" not in _mine, lambda: f"There are still {_mine.count('YOUR TEXT')} places with YOUR TEXT in your cell."),
      (lambda: my_question, "Write a question between the quotes of my_question."),
      (lambda: my_trace, "Your agent used no tool. Run the cell above again. Does your question need a tool, and do your sentences say what comes back?"),
      (lambda: "I could not finish" not in my_answer, "Your agent reached the limit. Read the trace: which tool did it ask for again and again?"),
      (lambda: len(_used) == 2, lambda: f"Your agent used only {', '.join(_used)}. Ask a question that needs both tools."))''', tag='check'),
    catch_up(6, P2 + '\n' + HOTEL_FUNCTIONS + '\n\n' + P4 + '\n\n' + P6),

    # ------------------------------------------------------------ look back
    md('''## Look back

Answer together, one sentence each:

1. Which boxes in the picture are a **model**, and which are **ordinary code**?
2. The guest asks: *"Please book the Family room."* Which part of your app decides that this cannot happen?
3. An answer is wrong. In which order do you look: the prompt, the trace, the tools?

Then run the cell to compare.'''),
    hidden('Our answers', '''show_app(answers=True)
print("1. The box Model is the language model. search_rules uses an embedding model inside. The rest is code: the loop, run_tool, the list of rooms and the price.")
print("2. Your code. There is no tool that books, so nothing can be booked. The sentence in SYSTEM only makes the answer honest.")
print("3. The trace first. It shows if the right tool ran, with the right arguments, and if its result was right. Only if all of that is fine, look at the prompt.")''', tag='given'),
    md('''---
## Extra tasks

1. **Going in circles.** Let `look_up` always answer `"loading, try again"`, and ask your question with `limit=10`. How many rounds does your agent need until it stops? What would you add to the loop?
2. **Who changes something?** Add a tool that only writes a draft into a list, for example `prepare_booking(name, time)`. How does the guest say yes, and which part of the program reads it?
3. **Count.** One round is one request. How many requests did each of the four hotel questions need? The traces are in `runs`.'''),
    Cell('code', '''# 1. Going in circles. In our run the model gave up by itself after a few tries. You cannot count on that, and only the limit always stops it.
# A second rule could stop earlier: the same request twice, then stop.
FUNCTIONS["look_up"] = lambda name: "loading, try again"
try:
    for limit in [LIMIT, 10]:
        answer, trace = agent("When is Dr. Huda free? I really need an appointment.", limit)
        print("limit", limit, "·", len(trace), "tool calls ·", answer)
finally:
    FUNCTIONS["look_up"] = look_up''', unsolved='# 1. Going in circles\n', tag='extra'),
    Cell('code', '''# 2. Who changes something? The model writes a draft, and the button of the app sends it.
DRAFTS = []
def prepare_booking(name: str, time: str):
    DRAFTS.append({"name": name, "time": time, "status": "draft"})
    return "Prepared, NOT booked. The patient has to press Confirm."

FUNCTIONS["prepare_booking"] = prepare_booking
TOOLS.append(describe(prepare_booking, "Prepares a booking. It is not booked until the patient confirms.", name="the name of the doctor", time="day and time"))
question = "Please book Dr. Huda on Monday at 13:30."
show(question, *agent(question, LIMIT))
print(DRAFTS)''', unsolved='# 2. Who changes something?\n', tag='extra'),
    Cell('code', '''# 3. Count: the rounds with tools, and one more for the answer
for question, answer, trace in runs:
    print(len({line[0] for line in trace}) + 1, "requests, tool calls:", len(trace), "·", question)''', unsolved='# 3. Count\n', tag='extra'),
]


def _with_goal(goal):
    for c in CELLS:
        if c.src.startswith('# @title Given: the check, the describe'):
            c.src = c.src.replace('@@GOAL@@', goal)


_with_goal(GOAL)
