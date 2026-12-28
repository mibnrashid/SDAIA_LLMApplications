"""Review 3: a pair builds an agent with one search tool and two normal tools: the skeleton of a project. The openai library only."""
from .common import Cell, code, md
from .labr1 import GIVEN as GIVEN1
from .labr1 import catch_up, hidden, hints, yours

META = dict(id='R3', file='Lab_R3', day=4, title='Build the skeleton of your project', review=True)

# ---------------------------------------------------------------- what the pair writes

P0 = '''my_order = [2, 4, 6, 8, 1, 5, 7, 3]

model = [6, 3]
program = [4, 8, 1, 5, 7]'''

P1 = '''def free_rooms(guests: int):
    out = {}
    for name, room in ROOMS.items():
        if room["free"] > 0 and room["sleeps"] >= guests:
            out[name] = room["price"]
    return out

def price(room: str, nights: int, breakfasts: int):
    if room not in ROOMS:
        return {"error": f"There is no room {room}. We have: " + ", ".join(ROOMS)}
    return ROOMS[room]["price"] * nights + 40 * breakfasts * nights'''

P2 = '''TOOLS = [
    describe(search_rules, "Finds the rules of the hotel that fit a question: times, breakfast, pets, cancelling, parking. Knows no free rooms.",
             question="one complete question, in the words of the guest"),
    describe(free_rooms, "The rooms that are free tonight for a number of guests, each with its price for one night.",
             guests="how many people sleep in the room"),
    describe(price, "The exact price of a stay in SAR, with breakfast.",
             room="Palm, Sea or Family", nights="how many nights", breakfasts="for how many people, 0 for no breakfast"),
]'''

P3 = '''def run_tool(call):
    name = call.function.name
    if name not in FUNCTIONS:
        return {"error": f"There is no tool {name}. We have: " + ", ".join(FUNCTIONS)}
    try:
        arguments = json.loads(call.function.arguments)
        return FUNCTIONS[name](**arguments)
    except Exception as problem:
        return {"error": f"Wrong arguments: {problem}"}'''

P4 = '''def agent(question, limit=6):
    messages = [{"role": "system", "content": SYSTEM}, {"role": "user", "content": question}]
    for step in range(1, limit + 1):
        message = ask_model(messages, TOOLS)
        if not message.tool_calls:
            return message.content
        messages.append(message)
        for call in message.tool_calls:
            result = run_tool(call)
            messages.append({"role": "tool", "tool_call_id": call.id, "content": json.dumps(result)})
    return "I could not finish this. Please ask the front desk."'''

P5 = '''def agent(question, limit=6):
    messages = [{"role": "system", "content": SYSTEM}, {"role": "user", "content": question}]
    trace = []
    for step in range(1, limit + 1):
        message = ask_model(messages, TOOLS)
        if not message.tool_calls:
            return message.content, trace
        messages.append(message)
        for call in message.tool_calls:
            result = run_tool(call)
            trace.append((step, call.function.name, call.function.arguments, result))
            messages.append({"role": "tool", "tool_call_id": call.id, "content": json.dumps(result)})
    return "I could not finish this. Please ask the front desk.", trace'''

P5B = '''fault = "tool"          # "model", "tool" or "loop"'''

P6 = '''# Example: a clinic. Yours will have other names.
SYSTEM = """You are the assistant of a clinic. Use the tools for every fact, and never answer a fact from memory.
You cannot book. Never give medical advice. Answer in at most three short sentences."""

def search_leaflets(question: str):
    return "Before a blood test, do not eat for 10 hours. Water is fine."

def free_times(doctor: str):
    return {"doctor": doctor, "free": ["Sunday 10:00", "Monday 13:30"]}

def waiting_time(people_before_me: int):
    return people_before_me * 12

FUNCTIONS = {f.__name__: f for f in [search_leaflets, free_times, waiting_time]}
TOOLS = [
    describe(search_leaflets, "Finds the leaflet of the clinic that fits a question about preparing for a visit.", question="one complete question"),
    describe(free_times, "The free appointments of one doctor this week.", doctor="the name of the doctor"),
    describe(waiting_time, "The waiting time today, in minutes.", people_before_me="how many patients are before this one"),
]
my_question = "Can I drink coffee before my blood test, and when is Dr. Huda free?"'''

# a late pair ticks only one box, so a box loads the parts before it too
BASE = P1 + '\n\n' + P2 + '\n\n' + 'FUNCTIONS = {f.__name__: f for f in [search_rules, free_rooms, price]}' + '\n\n'

# ---------------------------------------------------------------- given code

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
    ("ellipsis", "There are still three dots ... in your code. Write the whole line there, as in Part 4."),
    ("name 'message' is not defined", "Save the reply of the model: message = ask_model(messages, TOOLS)"),
    ("name 'call' is not defined", "call comes from a loop: for call in message.tool_calls:"),
    ("name 'trace' is not defined", "Make an empty list above the loop: trace = []"),
    ("name 'FUNCTIONS' is not defined", "Run the cell with FUNCTIONS = ... in Part 2 first."),
    ("name 'TOOLS' is not defined", "Run the cell with TOOLS = [...] in Part 2 first."),
    ("is not defined", "Is this name from the toolbox, or is it written differently in your code?"),
    ("cannot access local variable", "This name gets its value further down. Move this line below the line that fills it."),
    ("append() takes exactly one", "append takes one thing. One line of the trace needs a second pair of brackets: trace.append((step, name, arguments, result))"),
    ("too many values to unpack", "Is it .items(), with the brackets? for name, room in ROOMS.items():"),
    ("got an unexpected keyword argument", "The inputs of the function and the names in describe() must be the same."),
    ("argument: 'tools'", "ask_model needs two things: ask_model(messages, TOOLS)"),
    ("agent() takes", "Keep the first line as it was: def agent(question, limit=6):"),
    ("run_tool() takes", "run_tool takes one thing, the whole call: run_tool(call)"),
    ("argument: 'text'", "The sentence is missing: describe(free_rooms, \"what comes back\", guests=\"...\")"),
    ("required positional argument", "Are the two stars there? FUNCTIONS[name](**arguments)"),
    ("must be a mapping", "** needs a dictionary. Turn the text into one first: json.loads(call.function.arguments)"),
    ("indices must be integers", "You use [\"...\"] on a text. In price(), room is only the name, and its data is ROOMS[room]. In run_tool(), json.loads(...) makes a dictionary out of the text."),
    ("JSON object must be str", "json.loads takes the text of the arguments: call.function.arguments"),
    ("has no attribute 'name'", "The name and the arguments are one level deeper: call.function.name"),
    ("has no attribute 'arguments'", "The name and the arguments are one level deeper: call.function.arguments"),
    ("has no attribute 'function'", "run_tool needs one call, not the whole message: for call in message.tool_calls:"),
    ("ToolCall' object is not subscriptable", "call is not a dictionary. Write points: call.function.name"),
    ("unhashable", "Between the square brackets belongs the name: FUNCTIONS[name]"),
    ("'NoneType' object is not iterable", "The model asked for no tool here. Above this line you need: if not message.tool_calls: and in it return message.content (return, not print)"),
    ("is not JSON serializable", "A tool result must be a text, a number, a list or a dictionary. For an error, write a text: f\"... {problem}\", not problem alone."),
    ("is not a callable object", "describe needs the function itself: no quotes, no brackets behind it. describe(free_rooms, \"...\", ...)"),
    ("describe() takes 2 positional", "Write the name of the input in front of its text: question=\"...\""),
    ("cannot contain assignment", "The name of an input has no quotes: guests=\"...\""),
    ("forgot a comma", "A comma is missing between two things: after the last bracket of a describe(...), or after a text."),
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

def hotel_tools():
    return "price" in globals().get("FUNCTIONS", {}) and FUNCTIONS["price"](**{"room": "Palm", "nights": 2, "breakfasts": 0}) == 600
NO_HOTEL = "The dictionary FUNCTIONS does not have the price of the hotel. Run your cell in Part 1 again, and both cells in Part 2."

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
def describe(function, text, **inputs):
    """What the model gets to read: the name, one or two sentences, and the inputs with their types."""
    wrong = [n for n, t in inputs.items() if not isinstance(t, str)]
    if wrong:
        raise ValueError(f"The explanation of {wrong[0]} must be a text in quotes.")
    kinds = {int: "integer", float: "number", bool: "boolean"}
    wanted = _inspect.signature(function).parameters
    if set(inputs) != set(wanted):
        raise ValueError(f"{function.__name__} has the inputs {list(wanted)}, and you described {list(inputs)}.")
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
{arrow("M475,248 L711,184")}{arrow("M475,258 L711,248")}{arrow("M475,268 L711,312")}{word(20, 318, "The loop goes round at most 6 times.", "start")}{note}</svg>"""))

# ---- a pretend model for the checks, so they need no request
from openai.types.chat import ChatCompletionMessage as _Message
def _reply(content=None, calls=None):
    return _Message.model_validate({"role": "assistant", "content": content, "tool_calls": calls})
def _call(name, id="call_1", **arguments):
    return _reply(calls=[{"id": id, "type": "function", "function": {"name": name, "arguments": json.dumps(arguments)}}]).tool_calls[0]
def _pretend(replies, question="PRETEND", **more):
    """Runs agent() with a pretend model that gives these replies, one after the other. The last one comes again and again."""
    global ask_model
    real, seen, _pretend.tools = ask_model, [], []
    def ask_model(messages, tools):
        if messages is ... or (isinstance(messages, list) and any(m is ... for m in messages)):
            raise TypeError("ellipsis: the messages have three dots in them")
        seen.append(list(messages))
        _pretend.tools.append(tools)
        if len(seen) > 25:
            raise RuntimeError("25 requests, and the loop did not stop")
        r = replies[min(len(seen), len(replies)) - 1]
        return _reply(r) if isinstance(r, str) else _reply(calls=[c.model_dump() for c in r])
    try:
        value, error = run_it("agent", question, *more.values())
    finally:
        ask_model = real
    return value, error, seen
def _part(m, name):
    return m.get(name) if isinstance(m, dict) else getattr(m, name, None)

# ---- the finished app (a saved run of 28 December 2026)
def show_goal():
    show(*@@GOAL@@)
    show_app()

print("Ready.")'''

SYSTEM = '''SYSTEM = """You are the assistant at the front desk of a small hotel.
Rules come from search_rules, free rooms from free_rooms, and every price from price. Never answer these from memory.
All prices are in SAR. You cannot book anything. If a tool reports a problem, say what the problem is.
Answer in at most three short sentences."""'''

GOAL = '''("We are four people with a cat. Do you have a room, what do two nights cost without breakfast, and may the cat come?", "Yes, we have a Family room available for tonight, and cats are welcome to stay for free. Two nights without breakfast will cost 1,200 SAR in total.",
     [(1, "free_rooms", '{"guests":4}', {"Family": 600}),
      (1, "search_rules", '{"question":"may the cat come"}', ["Rule 5: Pets. Cats may stay for free. Dogs may not come into the house.", "Rule 1: Arrival. Your room is ready from 15:00. On the last day, leave it before 12:00."]),
      (2, "price", '{"room":"Family","nights":2,"breakfasts":0}', 1200)])'''

CELLS = [
    md('''# Review 3 · Build the skeleton of your project

**Building Applications on Large Language Models** · Day 4, first hour · Musa Ibn Rashid, SDAIA Academy

Yesterday you wrote single lines of an agent. Today you build a whole one, from an almost empty notebook: it searches in documents, looks something up, calculates, and shows you every step it took. The example is a small hotel. **At the end you exchange the hotel for your own project.** The loop stays the same.

**Work in twos.** One person types. The other reads the toolbox aloud and looks for mistakes. **Swap at every part.** At minute 32 everybody starts Part 4. If you are not there, tick Catch up 3: it loads Parts 1 to 3. At minute 44 everybody starts Part 5. If your loop does not work, tick Catch up 4.

**Each part has the same six pieces**

1. **Goal:** what you build, and what you should see.
2. **Toolbox:** the commands you need, with an example about something else. Change it so that it fits the hotel.
3. **Your turn:** an almost empty cell. The comments say what comes first, in the middle and at the end. The lines are yours. Replace the three dots `...` when you start.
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

**Goal:** `free_rooms(2)` gives `{'Palm': 300, 'Family': 600}`, and `price("Palm", 2, 2)` gives `760`. No model works here. These are functions as in any program.

**Toolbox.** A cinema:

```python
HALLS = {"Blue": {"seats": 80, "ticket": 45, "open": 3}, "Red": {"seats": 200, "ticket": 60, "open": 0}}

found = {}
for name, hall in HALLS.items():                    # name is "Blue", hall is {"seats": 80, ...}
    if hall["open"] > 0 and hall["seats"] >= 50:    # both must be true
        found[name] = hall["ticket"]                # {'Blue': 45}

"Green" not in HALLS                                # True
", ".join(HALLS)                                    # 'Blue, Red'
{"error": "There is no hall Green. We have: Blue, Red"}      # an answer that the model can use
```

A room is **free** when its number `free` is larger than 0. One breakfast costs 40 SAR for each person and night. If somebody asks for a room that does not exist, do not let the program stop with an error. Return a dictionary with the key `"error"`, as in the last line of the toolbox. Its sentence says which rooms there are.

**Your turn:**'''),
    yours(P1, '''def free_rooms(guests: int):
    # start: an empty dictionary

    # middle: go through ROOMS. Keep a room if it is free and large enough: its name and its price

    # end: return the dictionary
    ...

def price(room: str, nights: int, breakfasts: int):
    # start: if there is no such room, return an error that names the rooms we have

    # end: return the price of the room for all nights, and the breakfasts for all nights
    ...'''),
    code('''print("For 2 guests:", free_rooms(2))
print("For 4 guests:", free_rooms(4))
print("Palm, 2 nights, breakfast for 2:", price("Palm", 2, 2))
print("A room that does not exist:", price("Garden", 1, 0))'''),
    hints('`free_rooms` is the loop of the toolbox with `ROOMS`, `room["free"]`, `room["sleeps"]` and `room["price"]`. In `price`, begin with `if room not in ROOMS:` and return the error. After that comes one line: the price of the room times the nights, plus 40 times the breakfasts times the nights.',
          'def free_rooms(guests: int):\n    out = {}\n    for name, room in ROOMS.____():\n        if room["____"] > 0 and room["sleeps"] >= ____:\n            out[name] = room["____"]\n    return ____\n\ndef price(room: str, nights: int, breakfasts: int):\n    if room not in ____:\n        return {"error": f"There is no room {room}. We have: " + ", ".join(____)}\n    return ROOMS[room]["price"] * ____ + 40 * ____ * ____'),
    hidden('Check Part 1 (no model)', r'''_two, _error = run_it("free_rooms", 2)
_four, _ = run_it("free_rooms", 4)
_sum, _error2 = run_it("price", "Palm", 2, 2)
_none, _error3 = run_it("price", "Garden", 1, 0)
check("Two functions that are always right. The model will never have to guess a price.",
      (lambda: isinstance(_two, dict), lambda: explain("free_rooms()", _two, _error, "a dictionary like {'Palm': 300, 'Family': 600}")),
      (lambda: not any(isinstance(v, dict) for v in _two.values()), "You save the whole room. Save only its price: room[\"price\"]"),
      (lambda: "Sea" not in _two, "The Sea room is not free tonight: its number free is 0. Test room[\"free\"] > 0"),
      (lambda: _two and _four != {} or "Palm" not in _two, "free_rooms() stops too early, after the first room. return belongs after the loop: put it exactly under the word for."),
      (lambda: _four != {}, "For 4 guests the Family room is large enough: it sleeps 4. Use >= and not >"),
      (lambda: _four == {"Family": 600}, lambda: f"For 4 guests only the Family room is large enough, and free_rooms(4) gives {_four}. Compare room[\"sleeps\"] with guests."),
      (lambda: _two == {"Palm": 300, "Family": 600}, lambda: f"For 2 guests, Palm (300) and Family (600) are free, and free_rooms(2) gives {_two}. Is return inside the loop? Is it >= and not == ?"),
      (lambda: not (isinstance(_sum, dict) and "error" in _sum), "price(\"Palm\", 2, 2) gives your error, but there is a Palm room. Write: if room not in ROOMS:"),
      (lambda: isinstance(_sum, (int, float)), lambda: explain("price()", _sum, _error2, "a number")),
      (lambda: _sum != 680, "The breakfast is there for one night only. Multiply it by the nights too."),
      (lambda: _sum == 760, lambda: f"2 nights × 300 = 600, and 2 people × 2 nights × 40 = 160. Together 760, and price() gives {_sum}."),
      (lambda: not _error3, "price(\"Garden\", 1, 0) stops with an error. Test this first, at the top of price(): if room not in ROOMS:"),
      (lambda: not isinstance(_none, str), "A good sentence. Now put it into a dictionary, so that everybody sees that it is an error: return {\"error\": \"...\"}"),
      (lambda: isinstance(_none, dict) and "error" in _none, "For a room that does not exist, return a dictionary with a colon: {\"error\": \"...\"}"),
      (lambda: "{" not in str(_none["error"]).split("We have")[0], "The guest would read {room} in the error. Is there an f in front of the text? f\"There is no room {room}. ...\""),
      (lambda: "Green" not in str(_none), "Your error speaks about the hall Green from the toolbox. Use the name that came in: f\"There is no room {room}. ...\""),
      (lambda: "Palm" in str(_none) and "Family" in str(_none), "The error should say which rooms exist: \", \".join(ROOMS). Then the model can repair its request."))''', tag='check'),
    catch_up(1, P1),

    # ------------------------------------------------------------ 2
    md('''## Part 2 · Describe the tools

**Goal:** the model knows when to ask for which tool. It never sees your Python code. It sees only the name, your sentences and the inputs.

**Toolbox.** `describe` is given. It takes a function, a text, and one short explanation for each input:

```python
def tickets_left(hall: str): ...

describe(tickets_left, "The number of free seats in one hall right now. Knows no prices.",
         hall="Blue or Red")
```

A good text says **what comes back**, and if two tools are near each other, **what this one does not know**.

**Your turn:** three descriptions, for `search_rules(question)`, `free_rooms(guests)` and `price(room, nights, breakfasts)`.'''),
    yours(P2, '''TOOLS = [
    describe(search_rules, "...",
             question="..."),

    # the same for free_rooms, with its input

    # the same for price, with its three inputs
]'''),
    code('''FUNCTIONS = {f.__name__: f for f in [search_rules, free_rooms, price]}      # the name, and the function behind it
print(json.dumps(TOOLS[-1], indent=1))                                      # this is what the model reads'''),
    hints('Imagine a new colleague at the front desk on the first day. What does each function give back? For an input that has only a few right values, name them: Palm, Sea or Family. And say that breakfasts can be 0.',
          'TOOLS = [\n    describe(search_rules, "Finds the ____ of the hotel that fit a question: times, pets, ____.",\n             question="one complete question"),\n    describe(free_rooms, "The rooms that are ____ tonight, each with its ____.",\n             guests="how many ____"),\n    describe(price, "The exact ____ of a stay, with breakfast.",\n             room="____", nights="____", breakfasts="for how many people, ____ for no breakfast"),\n]'),
    hidden('Check Part 2 (asks the model three times)', r'''_code = last_cell(r"TOOLS\s*=")
_problem = _code and cannot_read("TOOLS", _code)
if _code and not _problem:
    try:                                   # reads your last cell once more, so that the check never speaks about an old version
        with capture_output():
            exec(_code, globals())
    except Exception as _e:
        _problem = f"Your cell with TOOLS stopped with an error: {type(_e).__name__}: {_e}\n   {tip(str(_e), 'Compare it with describe(...) in the toolbox.')}"
_list = [t for t in globals().get("TOOLS", []) if isinstance(t, dict)]
_names = [t["function"]["name"] for t in _list]
_texts = [t["function"]["description"] for t in _list]
_ready = not _problem and _names == ["search_rules", "free_rooms", "price"] and min(map(len, _texts)) >= 20 and len(set(_texts)) == 3
def _asks(question):
    calls = ask_model([{"role": "user", "content": question}], TOOLS).tool_calls
    return calls[0].function.name if calls else "no tool"
_tests = [("May I bring my dog?", "search_rules"), ("Is anything free for three of us tonight?", "free_rooms"), ("How much are 3 nights in the Sea room, no breakfast?", "price")]
_got = [_asks(q) for q, _ in _tests] if _ready else []
_wrong = lambda: next(f"For \"{q}\" the model asked for {g}, and it should ask for {want}. Say more clearly what {want} gives back." for (q, want), g in zip(_tests, _got) if g != want)
check("Three questions, three right tools. The names, your sentences and the inputs: this is all that the model saw.",
      (lambda: not _problem, lambda: _problem),
      (lambda: len(_names) == 3, lambda: f"TOOLS needs three descriptions, and it has {len(_names)}. All three stand between [ and ], with a comma after each."),
      (lambda: sorted(_names) == ["free_rooms", "price", "search_rules"], lambda: f"Describe each function once. You have: {', '.join(_names)}"),
      (lambda: min(map(len, _texts)) >= 20, "One text is still very short. Write one full sentence: what comes back?"),
      (lambda: len(set(_texts)) == 3, "Two tools have the same text. How should the model know which one to take? Say what each one gives back."),
      (lambda: _ready, "Please keep the order search_rules, free_rooms, price."),
      (lambda: list(FUNCTIONS) == _names, "Run the cell above this one, so that FUNCTIONS is new."),
      (lambda: _got == [want for _, want in _tests], lambda: _wrong()))''', tag='check'),
    catch_up(2, BASE.rstrip()),

    # ------------------------------------------------------------ 3
    md('''## Part 3 · Run one call

**Goal:** `run_tool(call)` runs the function that the model asked for, and gives back its result. If something is wrong, it gives back a sentence, and the program goes on.

The model sends a **call**. It has a name and arguments, and the arguments are a **text**:

```python
call.function.name            # 'price'
call.function.arguments       # '{"room": "Palm", "nights": 2, "breakfasts": 2}'
```

**Toolbox.** The cinema again:

```python
WORK = {"tickets_left": tickets_left}        # the name, and the function behind it

inputs = json.loads('{"hall": "Blue"}')      # text becomes a dictionary: {'hall': 'Blue'}
WORK["tickets_left"](**inputs)               # the same as tickets_left(hall="Blue")

try:
    WORK["tickets_left"](**{"room": "Blue"})     # a wrong name stops the program ...
except Exception as problem:                     # ... if we do not catch it
    print("Wrong arguments:", problem)          # in your function: return a dictionary, not print
```

Your dictionary is called `FUNCTIONS`.

**Your turn:**'''),
    yours(P3, '''def run_tool(call):
    # start: the name. If it is not in FUNCTIONS, return an error that names the tools we have

    # middle: try to turn the arguments into a dictionary, and return the result of the function

    # end: if that fails, return an error with the problem
    ...'''),
    code('''first_reply = ask_model([{"role": "user", "content": "What do two nights in the Palm room cost, with breakfast for two?"}], TOOLS)
if first_reply.tool_calls:
    first_call = first_reply.tool_calls[0]
    print("The model asks for:", first_call.function.name, first_call.function.arguments)
    print("Your code answers: ", run_tool(first_call))'''),
    hints('Three ways out, so three times `return`. First `if name not in FUNCTIONS:`. Then `try:` with two lines, `json.loads(...)` and the call with `**`. Then `except Exception as problem:` with a dictionary that has the key `"error"`.',
          'def run_tool(call):\n    name = call.function.____\n    if name not in ____:\n        return {"error": f"There is no tool {name}. We have: " + ", ".join(____)}\n    try:\n        arguments = json.loads(call.function.____)\n        return FUNCTIONS[____](**____)\n    except Exception as problem:\n        return {"error": f"Wrong arguments: {____}"}'),
    hidden('Check Part 3 (no model)', r'''_good, _error = run_it("run_tool", _call("price", room="Palm", nights=3, breakfasts=0))
_other, _ = run_it("run_tool", _call("free_rooms", guests=4))
_name, _error2 = run_it("run_tool", _call("book_room", room="Palm"))
_args, _error3 = run_it("run_tool", _call("price", rooms="Palm"))
_cut = _call("price"); _cut.function.arguments = '{"room": "Pal'
_text, _error4 = run_it("run_tool", _cut)
_is_error = lambda x: isinstance(x, dict) and "error" in x
def _is_text(x):
    try:
        return bool(json.dumps(x))
    except TypeError:
        return False
check("Right calls run, and wrong calls become a sentence that the model can read.",
      (lambda: not not_ready("run_tool"), lambda: not_ready("run_tool")),
      (lambda: hotel_tools(), NO_HOTEL),
      (lambda: not _error, lambda: _error),
      (lambda: _good is not None, "run_tool() gives nothing back. Do you return the result of the function?"),
      (lambda: not _is_error(_good), lambda: f"A right call gives an error: {_good['error']}\n   " + tip(str(_good["error"]), "Is it json.loads(call.function.arguments), and FUNCTIONS[name](**arguments), without quotes around name?")),
      (lambda: _good == 900, lambda: f"price for the Palm room, 3 nights, no breakfast, is 900, and run_tool() gives {_good}."),
      (lambda: _other == free_rooms(4), "price works, but free_rooms does not. Take the function by the name in the call: FUNCTIONS[name]"),
      (lambda: not (isinstance(_name, str) or isinstance(_args, str)), "A good sentence. Now put it into a dictionary, so that everybody sees that it is an error: {\"error\": \"...\"}"),
      (lambda: not _error2 and _is_error(_name), "The model asked for book_room, and there is no such tool. Test first: if name not in FUNCTIONS: and return {\"error\": \"...\"}"),
      (lambda: "price" in str(_name), "Say in this error which tools exist: \", \".join(FUNCTIONS)"),
      (lambda: not _error3 and _is_error(_args), "The model wrote rooms in place of room, and your function stopped or gave no error. Put the call into try, and return the error in except (return, not print)."),
      (lambda: _is_text(_args), "Your error holds the problem itself, and that is not a text. In Part 4 it would stop the agent. Write f\"Wrong arguments: {problem}\""),
      (lambda: "{name}" not in str(_name) and "{problem}" not in str(_args), "The model would read {name} or {problem} in your error. Is there an f in front of both texts?"),
      (lambda: not _error4 and _is_error(_text), "The arguments were cut off in the middle, so json.loads stops. Put this line into try too."))''', tag='check'),
    catch_up(3, BASE + P3),

    # ------------------------------------------------------------ 4
    md('''## Part 4 · The loop

**Goal:** `agent(question)` asks the model, runs the tools it wants, and asks again, until there is an answer. After 6 rounds it stops in any case.

**Toolbox.** Somebody looks for a key and may try six drawers:

```python
def find_key(limit=6):
    notes = ["We look for the key."]
    for step in range(1, limit + 1):        # 1, 2, 3, 4, 5, 6
        thing = open_drawer(step)
        if thing == "key":
            return "Found it."              # return ends the loop and the function
        notes.append(thing)                 # not finished: write it down and go on
    return "Six drawers, no key. I stop."   # only when the loop has reached its limit
```

The messages of an agent have four kinds. The last two are new for your list:

```python
{"role": "system", "content": SYSTEM}
{"role": "user", "content": question}
message                                                                        # the whole reply of the model, unchanged
{"role": "tool", "tool_call_id": call.id, "content": json.dumps(result)}       # the result, as a text
```

`ask_model(messages, TOOLS)` gives back `message`. If `message.tool_calls` is empty, the answer is in `message.content`. If not, it is a **list** of calls, because the model can ask for two tools at once.

**Your turn.** `SYSTEM` is ready. Run the cell with the first question until it works. Then run the one with the other three.'''),
    yours(SYSTEM + '\n\n' + P4, SYSTEM + '''

def agent(question, limit=6):
    # start: the list of messages, with system and user

    # middle: a loop with a limit. In each round:
    #         ask the model
    #         no tool calls? Then return the text of the message
    #         put the whole message into the list
    #         for each call: run it, and put the result into the list

    # end, after the loop: return a sentence that says you could not finish
    ...'''),
    code('''question = "Is there a room for two people tonight?"
print("GUEST:", question)
print("HOTEL:", agent(question))'''),
    code('''for question in ["What do two nights in the Palm room cost, with breakfast for two?",
                 "We are four people with a cat. Do you have a room, what do two nights cost without breakfast, and may the cat come?",
                 "Can you book a flight for me?"]:
    print("GUEST:", question)
    print("HOTEL:", agent(question), "\\n")'''),
    hints('Count the levels. Inside the function: `messages`, the `for step` loop, and the last `return`. Inside the loop: `message = ...`, the `if`, `messages.append(message)`, and a second loop `for call in message.tool_calls:`. Inside the second loop: `run_tool(call)` and one more `append`.',
          'def agent(question, limit=6):\n    messages = [{"role": "system", "content": ____}, {"role": "user", "content": ____}]\n    for step in range(1, limit + 1):\n        message = ask_model(____, ____)\n        if not message.____:\n            return message.____\n        messages.append(____)\n        for call in message.tool_calls:\n            result = run_tool(____)\n            messages.append({"role": "tool", "tool_call_id": ____, "content": json.dumps(____)})\n    return "I could not finish this. Please ask the front desk."'),
    hidden('Check Part 4 (a pretend model, no request)', r'''_palm = _call("price", "call_7", room="Palm", nights=2, breakfasts=0)
_a, _error, _seen = _pretend([[_palm], "DONE"])
_right_tools = all(t is TOOLS for t in _pretend.tools) if "TOOLS" in globals() else True
_b, _error2, _seen2 = _pretend([[_call("free_rooms", "call_1", guests=2), _call("price", "call_2", room="Palm", nights=1, breakfasts=0)], "DONE"])
_c, _error3, _seen3 = _pretend([[_palm]], limit=3)
_last = _seen[1] if len(_seen) > 1 else []
_last2 = _seen2[1] if len(_seen2) > 1 else []
_roles, _roles2 = ([_part(m, "role") for m in x] for x in (_last, _last2))
_tools = [m for m in _last if _part(m, "role") == "tool"]
_request = lambda: next(m for m in _last if _part(m, "role") == "assistant")
_answer = lambda x: x[0] if isinstance(x, tuple) else x
check("This is an agent. The model chooses the steps, and your loop keeps the control.",
      (lambda: not not_ready("agent"), lambda: not_ready("agent")),
      (lambda: hotel_tools(), NO_HOTEL),
      (lambda: not (_error and "25 requests" in _error), "The loop never stops. Use for step in range(1, limit + 1): and return when there are no tool calls."),
      (lambda: not _error, lambda: _error),
      (lambda: bool(_seen), "agent() never asks the model. Call ask_model(messages, TOOLS) inside the loop."),
      (lambda: [_part(m, "role") for m in _seen[0]][:2] == ["system", "user"], "The first request needs two messages: system, then user."),
      (lambda: _part(_seen[0][1], "content") == "PRETEND", "The user message should be the question that came in: \"content\": question, without quotes around question."),
      (lambda: _right_tools, "The model needs the descriptions, not the functions: ask_model(messages, TOOLS)"),
      (lambda: len(_seen) > 1 or _a is not None, "The model asked for a tool, and your function ended and gave nothing back. Read your if again: if not message.tool_calls: (with not)"),
      (lambda: len(_seen) > 1, "Your function asked the model only once. Is message = ask_model(...) inside the loop? And is the last return after the loop, exactly under the word for?"),
      (lambda: _roles != ["system", "user"], "The second request has only system and user again. Is messages.append(message) there, after the if? And does messages = [...] stand above the loop? Inside the loop it empties the list in each round."),
      (lambda: "assistant" in _roles, "The request of the model is missing in the list. After the if, append the whole message: messages.append(message)"),
      (lambda: bool(_part(_request(), "tool_calls")), "You put only the text of the model into the list, and its request for the tool is lost. Append the whole message: messages.append(message)"),
      (lambda: not (isinstance(_request(), dict) and None in [v for k, v in _request().items() if k != "content"]), "The model wants its own message back unchanged: messages.append(message)"),
      (lambda: bool(_tools), "The result of the tool never reaches the model. Append a message with the role tool."),
      (lambda: _roles == ["system", "user", "assistant", "tool"], lambda: f"The second request should have system, user, assistant, tool, and yours has {', '.join(map(str, _roles))}."),
      (lambda: _part(_tools[0], "tool_call_id") == "call_7", "The result needs the id of its call: \"tool_call_id\": call.id, without quotes around call.id"),
      (lambda: isinstance(_part(_tools[0], "content"), str), "The content must be a text. Use json.dumps(result)."),
      (lambda: "600" in _part(_tools[0], "content"), "The content should be the result of run_tool(call)."),
      (lambda: not _error2, lambda: _error2),
      (lambda: _roles2.count("tool") == 2, "The model asked for two tools at once, and only one result came back. Use for call in message.tool_calls: and append inside this loop."),
      (lambda: _roles2.count("assistant") == 1, "When the model asks for two tools at once, its request is in your list twice. messages.append(message) belongs above the line for call in message.tool_calls:"),
      (lambda: _answer(_a) == "DONE", "When there are no tool calls, return message.content."),
      (lambda: not (_error3 and "25 requests" in _error3), "The loop does not stop at the limit. Use for step in range(1, limit + 1):"),
      (lambda: not _error3, lambda: _error3),
      (lambda: len(_seen3) == 3, lambda: f"With limit=3 your agent asked the model {len(_seen3)} times. Use range(1, limit + 1)."),
      (lambda: isinstance(_answer(_c), str), "The limit was reached, and agent() gives nothing back. After the loop, return a sentence for the guest."))''', tag='check'),
    catch_up(4, BASE + P3 + '\n\n' + SYSTEM + '\n\n' + P4),

    # ------------------------------------------------------------ 5
    md('''## Part 5 · A trace that you can read

**Goal:** `agent(question)` gives back two things: the answer, and the trace, a list with one line for each tool call. When an answer is wrong, the trace shows you where it went wrong.

**Toolbox**

```python
def find_key(limit=6):
    trace = []
    for step in range(1, limit + 1):
        thing = open_drawer(step)
        trace.append((step, "open_drawer", thing))       # one pair of brackets more: this is one line of the trace
        if thing == "key":
            return "Found it.", trace                    # two things come back
    return "I stop.", trace

answer, trace = find_key()                               # and two names take them
```

**Your turn:** copy your `agent` from Part 4 into the cell and add the trace. One line has four things, in this order: the step, the name of the tool, the arguments, the result. Every `return` gives back the trace too. The cell of Part 4 with the questions then prints answer and trace together. This is correct.'''),
    yours(P5, '''# copy your agent from Part 4 here, and add the trace


'''),
    code('''question = "We are four people with a cat. Do you have a room, what do two nights cost without breakfast, and may the cat come?"
answer, trace = agent(question)
show(question, answer, trace)'''),
    hints('Three changes. An empty list before the loop. One `trace.append((..., ..., ..., ...))` after `result = run_tool(call)`. And `, trace` behind both `return` lines.',
          'def agent(question, limit=6):\n    messages = [{"role": "system", "content": SYSTEM}, {"role": "user", "content": question}]\n    trace = ____\n    for step in range(1, limit + 1):\n        message = ask_model(messages, TOOLS)\n        if not message.tool_calls:\n            return message.content, ____\n        messages.append(message)\n        for call in message.tool_calls:\n            result = run_tool(call)\n            trace.append((step, call.function.____, call.function.____, ____))\n            messages.append({"role": "tool", "tool_call_id": call.id, "content": json.dumps(result)})\n    return "I could not finish this. Please ask the front desk.", ____'),
    hidden('Check Part 5 (a pretend model, no request)', r'''_palm = _call("price", "call_7", room="Palm", nights=2, breakfasts=0)
_a, _error, _seen = _pretend([[_palm], "DONE"])
_b, _error2, _ = _pretend([[_call("free_rooms", "call_1", guests=2), _palm], "DONE"])
_c, _error3, _ = _pretend([[_palm]], limit=2)
_roles = [_part(m, "role") for m in _seen[1]] if len(_seen) > 1 else []
_line = lambda: _a[1][0]
check("Now you can see what your agent did. Keep this in your project, it is the first place to look when an answer is wrong.",
      (lambda: not not_ready("agent"), lambda: not_ready("agent")),
      (lambda: hotel_tools(), NO_HOTEL),
      (lambda: not (_error or _error2 or _error3), lambda: _error or _error2 or _error3),
      (lambda: isinstance(_a, tuple) and len(_a) == 2, "agent() should give back two things: return message.content, trace. Did you run the cell with your new agent?"),
      (lambda: _a[0] == "DONE", "The answer comes first, then the trace."),
      (lambda: isinstance(_a[1], list) and len(_a[1]) == 1, "One tool call should give one line in the trace. Is trace = [] before the loop, and the append inside the loop over the calls?"),
      (lambda: not isinstance(_line(), dict), "Your line is a dictionary. Write only the four values, in round brackets: trace.append((step, name, arguments, result))"),
      (lambda: isinstance(_line(), (tuple, list)) and len(_line()) == 4, "One line needs four things in one pair of brackets: trace.append((step, name, arguments, result))"),
      (lambda: _line()[3] != "600", "The last thing in the line should be result itself, not json.dumps(result)."),
      (lambda: _line()[0] == 1 and _line()[1] == "price" and "Palm" in str(_line()[2]) and _line()[3] == 600, lambda: f"The order is step, name, arguments, result. Your line is {_line()}"),
      (lambda: len(_b[1]) == 2, lambda: f"The model asked for two tools at once, and your trace has {len(_b[1])} line. Put trace.append directly under result = run_tool(call), with the same spaces in front."),
      (lambda: _roles == ["system", "user", "assistant", "tool"], "The trace is right, but one line got lost when you copied the agent. Compare with Part 4: messages.append(message) after the if, and messages.append({\"role\": \"tool\", ...}) in the loop over the calls."),
      (lambda: isinstance(_c, tuple) and len(_c[1]) == 2, "When the limit is reached, the trace is the most interesting thing. Give it back there too."))''', tag='check'),
    catch_up(5, BASE + P3 + '\n\n' + SYSTEM + '\n\n' + P5),
    md('''### Find the fault

A guest complains: *"Your assistant sold me the Sea room, and it was full."* Run the cell. It runs your agent, and somebody has changed one thing. Read the trace from the top and compare it with `ROOMS`.

Who made the mistake: the `"model"`, a `"tool"` or the `"loop"`?'''),
    hidden('Your agent, and somebody has changed one thing. Press play', '''def broken_free_rooms(guests: int):
    return {name: room["price"] for name, room in ROOMS.items() if room["sleeps"] >= guests}

FUNCTIONS["free_rooms"] = broken_free_rooms
try:
    question = "Is the Sea room free tonight? We are two."
    _out = agent(question)
    if isinstance(_out, tuple):
        show(question, *_out)
    else:
        print("Your agent gives back no trace yet. Finish Part 5, or tick Catch up 5. Then run this cell again.")
finally:
    FUNCTIONS["free_rooms"] = free_rooms          # repaired again, also after an error
print("ROOMS:", ROOMS)''', tag='given'),
    yours(P5B, '''fault = "..."          # "model", "tool" or "loop"'''),
    hidden('Check: find the fault', r'''_fault = str(globals().get("fault", "")).lower().replace("the ", "").strip()
check("The tool gave a wrong list, and the model repeated it correctly. A better prompt would not have helped.",
      (lambda: _fault in ("model", "tool", "loop"), "Write model, tool or loop, in quotes."),
      (lambda: _fault != "loop", "The loop stopped after an answer, as it should. Look at the column Result."),
      (lambda: _fault == "tool", "Look at the column Result. Is the Sea room in it? Then the model only repeated what it was told."))''', tag='check'),
    md('''**Slower pairs: this is a good place to stop.** You have an agent with a trace. Musa shows Part 6 on the projector.'''),

    # ------------------------------------------------------------ 6
    md('''## Part 6 · Now your project

**Goal:** the same loop with **your** tools. Your `agent` does not change at all. You change only four names: `SYSTEM`, the functions, `FUNCTIONS` and `TOOLS`.

The functions may return a **fixed example** today. So you can see the whole app work this morning, and tonight you replace the examples one by one with real code.

Example for a cinema. The function always gives the same answer:

```python
def tickets_left(hall: str):
    return {"hall": hall, "free": 12}        # fixed for now
```

**Your turn.** Two or three tools for the idea of one of you: one that searches in your documents, and one or two that look something up or calculate. Then a question that needs two of them.'''),
    yours(P6, '''SYSTEM = """You are the assistant of ...
Use the tools for every fact, and never answer a fact from memory. You cannot ...
Answer in at most three short sentences."""

# two or three functions with fixed answers


# FUNCTIONS and TOOLS, as in Part 2


my_question = "..."'''),
    code('''answer, trace = "", []          # empty, so that nothing stays from Part 5
answer, trace = agent(my_question)
show(my_question, answer, trace)'''),
    hints('Copy the two lines from Part 2 and change the names: `FUNCTIONS = {f.__name__: f for f in [...]}` and `TOOLS = [describe(...), ...]`. Write the type behind every input, `hall: str` or `nights: int`.',
          'def search_____(question: str):\n    return "one or two sentences from your documents"\n\ndef ____(____: str):\n    return {"____": ____}\n\nFUNCTIONS = {f.__name__: f for f in [____, ____]}\nTOOLS = [\n    describe(____, "What comes back, in one sentence.", question="one complete question"),\n    describe(____, "What comes back, in one sentence.", ____="____"),\n]\nmy_question = "a question that needs both"'),
    hidden('Check Part 6', r'''_functions, _lines = globals().get("FUNCTIONS", {}), globals().get("trace", [])
_names = [t["function"]["name"] for t in globals().get("TOOLS", [])]
_used = {line[1] for line in _lines}
_silent = [line[1] for line in _lines if line[3] is None]
_failed = [line[3]["error"] for line in _lines if isinstance(line[3], dict) and str(line[3].get("error", "")).startswith("Wrong arguments")]
check("This is the skeleton of your project. Tonight you replace one fixed answer after the other.",
      (lambda: "free_rooms" not in _functions, "These are still the tools of the hotel. Write FUNCTIONS and TOOLS new, with your own functions."),
      (lambda: len(_functions) >= 2, "Two tools are the least: one that searches, and one that looks something up or calculates."),
      (lambda: sorted(_names) == sorted(_functions), lambda: f"FUNCTIONS has {', '.join(_functions)}, and TOOLS describes {', '.join(_names)}. They must be the same."),
      (lambda: "front desk of a small hotel" not in SYSTEM, "SYSTEM is still the text of the hotel. Write who your assistant is."),
      (lambda: "..." not in SYSTEM, "SYSTEM still has three dots. Finish both sentences: \"You are the assistant of ...\" and \"You cannot ...\""),
      (lambda: bool(_lines), "The trace is empty. Run the cell above again. If it is red, repair that first. If the agent used no tool: does your question need one, and do your sentences say what comes back?"),
      (lambda: _used <= set(_functions), "This trace is from an older run. Run the cell above again."),
      (lambda: not _silent, lambda: f"{_silent[0]}() gives nothing back. Does it end with return, not with print?"),
      (lambda: not _failed, lambda: f"One call did not work. {_failed[0]}"),
      (lambda: len(_used) >= 2, lambda: f"Your agent used only {', '.join(_used)}. Ask a question that needs two tools."))''', tag='check'),
    catch_up(6, BASE + P3 + '\n\n' + P5 + '\n\n' + P6),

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

Tasks 1 and 3 use the hotel. Tick Catch up 5 first.

1. **Going in circles.** Let `free_rooms` always answer `"loading, try again"` and ask for a room. How many rounds does your agent need until it stops? Add a rule to the loop: the same call twice, then stop.
2. **Who changes something?** Add a tool `prepare_booking(room, nights)` that only writes a draft into a list. How does the guest say yes, and which part of the program reads it?
3. **Count.** Give the trace a last line with the number of requests. Which of the four questions is the most expensive one?'''),
    Cell('code', '''# 1. Going in circles
def agent_that_stops(question, limit=6):
    messages, trace, seen = [{"role": "system", "content": SYSTEM}, {"role": "user", "content": question}], [], set()
    for step in range(1, limit + 1):
        message = ask_model(messages, TOOLS)
        if not message.tool_calls:
            return message.content, trace
        messages.append(message)
        for call in message.tool_calls:
            same = (call.function.name, call.function.arguments)
            if same in seen:
                return "I am going in circles, so I stopped. Please ask the front desk.", trace
            seen.add(same)
            result = run_tool(call)
            trace.append((step, *same, result))
            messages.append({"role": "tool", "tool_call_id": call.id, "content": json.dumps(result)})
    return "I could not finish this. Please ask the front desk.", trace

working = FUNCTIONS["free_times"]
FUNCTIONS["free_times"] = lambda doctor: "loading, try again"
question = "When is Dr. Huda free? I really need an appointment."
show(question, *agent_that_stops(question))
FUNCTIONS["free_times"] = working''', unsolved='# 1. Going in circles\n', tag='extra'),
    Cell('code', '''# 2. Who changes something? The model writes a draft, and the button of the app sends it.
DRAFTS = []
def prepare_booking(doctor: str, time: str):
    DRAFTS.append({"doctor": doctor, "time": time, "status": "draft"})
    return "Prepared, NOT booked. The patient has to press Confirm."

FUNCTIONS["prepare_booking"] = prepare_booking
TOOLS.append(describe(prepare_booking, "Prepares a booking. It is not booked until the patient confirms.", doctor="the name of the doctor", time="day and time"))
question = "Please book Dr. Huda on Monday at 13:30."
show(question, *agent(question))
print(DRAFTS)''', unsolved='# 2. Who changes something?\n', tag='extra'),
    Cell('code', '''# 3. Count
for question in ["How long do I wait with 5 people before me?", my_question]:
    answer, trace = agent(question)
    print(len({line[0] for line in trace}) + 1, "requests, tool calls:", len(trace), "·", question)''', unsolved='# 3. Count\n', tag='extra'),
]


def _with_goal(goal):
    for c in CELLS:
        if c.src.startswith('# @title Given: the check, the describe'):
            c.src = c.src.replace('@@GOAL@@', goal)


_with_goal(GOAL)
