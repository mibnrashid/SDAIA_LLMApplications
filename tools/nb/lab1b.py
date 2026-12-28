from .common import check, code, extra, files, how_to_use, md, switch

META = dict(id='1B', file='Lab_1B', day=1, title='From message to data')

CELLS = [
    how_to_use('1B', 'From message to data',
               'A student writes a messy sentence, and your program gets clean fields it can use. You build the form, watch a repair, and count how often it is right.', 1, 'In class: Parts 1 to 4 and the first count of Part 6, about 20 minutes. The rest is for tonight.'),
    switch(),
    files('data/kfupm/messages.jsonl', 'labs/saved/typed_30.json', more='''
messages = {m["id"]: m for m in map(json.loads, open("data/kfupm/messages.jsonl", encoding="utf-8"))}'''),

    md('''## Part 1 · Just ask for JSON

JSON is text with names and values, and Python can read it with `json.loads`. Let us simply ask for it, for two messages.'''),
    code('''for id in ["M02", "M06"]:
    text = messages[id]["text"]
    reply = llm.ask("Read this student message and give me JSON with the intent, the course and the credits.\\n\\n" + text)
    print("MESSAGE:", text)
    print(reply)
    try:
        print("-> Python can read it. The names are:", list(json.loads(reply)), "\\n")
    except json.JSONDecodeError as problem:
        print("-> Python cannot read it:", problem, "\\n")'''),
    md('''Look for three problems: extra characters around the JSON, different names for the same thing in the two replies, and values that code cannot compare. Each run looks a little different, and that is the real problem.'''),

    md('''## Part 2 · Write the form

With Pydantic, a form is a class. Each line is a field: a name, a type, and rules. Two lines need you:

- `intent` has four allowed words. A message about the weather fits none of them.
- `credits` accepts any number, even 400.'''),
    code('''from typing import Literal, Optional
from pydantic import BaseModel, Field, ValidationError

class StudentRequest(BaseModel):
    @@ intent: Literal["ask_rule", "calculate_gpa", "check_seats", "write_petition", "other"] ||| intent: Literal["ask_rule", "calculate_gpa", "check_seats", "write_petition"]  # TODO: add "other"
    course: Optional[str] = Field(None, pattern=r"^[A-Z]{2,4} \\d{3}$", description="Course code like 'SWE 363'. null if no single course is named.")
    @@ credits: Optional[int] = Field(None, ge=0, le=25, description="Credit hours.") ||| credits: Optional[int] = Field(None, description="Credit hours.")  # TODO: add ge=0, le=25 (at least 0, at most 25)
    language: Literal["en", "ar", "arabizi"]

def try_form(**values):
    try:
        print("accepted:", StudentRequest(**values))
        return True
    except ValidationError as problem:
        for e in problem.errors():
            print("refused: ", e["loc"][0], "->", e["msg"])
        return False

# No model here. We fill in the form ourselves to see what the gate does.
try_form(intent="check_seats", course="SWE 363", language="en")
try_form(intent="check_seats", course="swe363", language="en")
try_form(intent="other", language="en")
ok = try_form(intent="ask_rule", credits=400, language="en")'''),
    check('try_form(intent="other", language="en") and not try_form(intent="ask_rule", credits=400, language="en")',
          '"other" is allowed, and 400 credits are not.',
          'Add "other" to the list of allowed words, and ge=0, le=25 to the credits field.'),

    md('''## Part 3 · Let the model fill it in

`llm.ask_json(text, Form)` sends the message together with the form, and checks what comes back. You get an object with fields, or an error. Never half of each.'''),
    code('''text = messages["M06"]["text"]
print(text, "\\n")
@@ r = llm.ask_json(text, StudentRequest) ||| r = None  # TODO: call llm.ask_json with the text and the form
print(r)
if r and r.intent == "check_seats":
    print("Now ordinary code can work: look up the seats of", r.course)'''),
    check('r.course == "SWE 363" and r.intent == "check_seats"', 'A sloppy message became fields, and an if statement can use them.',
          'llm.ask_json needs two things: the text, then the name of the form (StudentRequest, without quotes).'),

    md('''## Part 4 · Watch a repair

The course must look like `MATH 101`. Suppose the model answered with small letters. The gate refuses it. We do not throw the answer away: we show the model its own mistake.'''),
    code('''text = "can you raise my grade in math 101"
bad = '{"intent": "other", "course": "math 101", "credits": null, "language": "en"}'

try:
    StudentRequest.model_validate_json(bad)
except ValidationError as error:
    problem = f'{error.errors()[0]["loc"][0]}: {error.errors()[0]["msg"]}'
print("The gate says:", problem, "\\n")

@@ complaint = f"That was not valid. Problem: {problem}. Send the corrected JSON only." ||| complaint = "Wrong."  # TODO: tell the model what the problem is. Use an f-string with {problem} and ask for the corrected JSON only.

fixed = llm.chat([
    {"role": "system", "content": "Fill in the form for one student message. Reply with JSON only."},
    {"role": "user", "content": text},
    {"role": "assistant", "content": bad},
    {"role": "user", "content": complaint},
]).content
print("Before:", bad)
print("After: ", fixed)'''),
    check('problem in complaint and \'"MATH 101"\' in fixed', 'One extra request, and only the wrong field changed.',
          'Put {problem} inside the f-string, so the model reads the exact rule it broke.'),
    md('''`llm.ask_json` does this for you, at most twice. If the reply is still wrong it raises `InvalidOutput`, and your program should send the message to a person. `llm.repairs_used` tells you how many repairs the last call needed.'''),

    md('''## Part 5 · Give it a way out

The same message, two forms. The first one has no `other`, and no field may be empty.'''),
    code('''class NoWayOut(BaseModel):
    intent: Literal["ask_rule", "calculate_gpa", "check_seats", "write_petition"]
    course: str
    credits: int

text = messages["M10"]["text"]
print(text)
print("without a way out:", llm.ask_json(text, NoWayOut))
print("with a way out:   ", llm.ask_json(text, StudentRequest))'''),
    md('''The first answer passed every check, and it is nonsense. A form that forces an answer gets one.'''),

    md('''## Part 6 · Valid is one number, correct is another

Ten messages with the answers a person wrote. Two questions for each reply: does it fit the form (**valid**), and does it say what the person said (**correct**)?'''),
    code('''TEN = ["M06", "M09", "M15", "M21", "M22", "M25", "M27", "M28", "M29", "M30"]
FIELDS = ["intent", "course", "credits", "language"]
SYSTEM = "Fill in the form for one student message. Use only what the message says."

def all_right(got, truth):
    @@ return all(got[f] == truth[f] for f in FIELDS) ||| return got["intent"] == truth["intent"]  # TODO: every field in FIELDS must be equal, not only the intent

replies = {}      # the last reply for each message

def count(form):
    valid = correct = repairs = 0
    for id in TEN:
        truth = messages[id]
        try:
            got = llm.ask_json(truth["text"], form, system=SYSTEM).model_dump()
            replies[id] = got
            valid += 1
            repairs += llm.repairs_used
        except Exception as problem:
            print("✗", truth["text"][:60], "->", type(problem).__name__)
            continue
        if all_right(got, truth):
            correct += 1
        else:
            wrong = [f"{f}: {got[f]} (right: {truth[f]})" for f in FIELDS if got[f] != truth[f]]
            print("✗", truth["text"][:60], "->", ", ".join(wrong))
    print(f"\\nvalid {valid} of {len(TEN)}, correct {correct} of {len(TEN)}, repairs {repairs}")
    return correct

correct_1 = count(StudentRequest)'''),
    check('not all_right({"intent": "other", "course": None, "credits": 3, "language": "en"}, {"intent": "other", "course": "MATH 101", "credits": 3, "language": "en"}) and all_right(messages["M01"], messages["M01"])',
          'One wrong field makes the whole message wrong. That is how the student sees it too.',
          'Use all(...) with a loop: got[f] == truth[f] for every f in FIELDS.'),
    md('''### Repair the description, not the model

Look at the last message: *"I have 15 credits and want to add one more 4 credit course, is 19 allowed"*. There are three numbers in it. Which one belongs in `credits`? Our description only says "Credit hours.", so the model has to guess. The description of a field is part of the prompt.'''),
    code('''@@ BETTER = "The total number of credit hours the student asks about, not what they have now. null if none is asked about." ||| BETTER = "Credit hours."  # TODO: say which number we want: the total the student asks about

class BetterRequest(StudentRequest):
    credits: Optional[int] = Field(None, ge=0, le=25, description=BETTER)

correct_2 = count(BetterRequest)
print(f"correct before: {correct_1} of 10, after: {correct_2} of 10")'''),
    check('len(BETTER) > 25 and replies["M30"]["credits"] == 19', 'It now takes 19, the number the question is about.',
          'Say it in words: the total the student asks about, not the credits they have now.'),
    md('''Here is the same count on all 30 messages. We ran it on the night before the course, so it costs you no requests.'''),
    code('''saved = json.load(open("labs/saved/typed_30.json", encoding="utf-8"))
for name, run in saved["runs"].items():
    good = sum(all_right(got, messages[id]) for id, got in run.items() if got)
    print(f'{name:22} valid {sum(bool(g) for g in run.values())} of 30, correct {good} of 30')
print("\\nStill wrong with the better description:")
for id, got in saved["runs"]["better description"].items():
    wrong = [f"{f}: {got[f]} (right: {messages[id][f]})" for f in FIELDS if got and got[f] != messages[id][f]]
    if wrong:
        print("-", messages[id]["text"], "->", ", ".join(wrong))'''),
    md('''Keep `StudentRequest` in mind. On Tuesday the same form decides which tool the assistant uses.

## What did this lab use?'''),
    code('''print(llm.usage)'''),

    md('''---
## Extra tasks

1. **Break it.** Write three messages that make the form valid and wrong. Two courses in one message, a joke, a number in words. What do you learn about the form?
2. **A new field.** Add `urgent: bool` with a good description. Test it on a calm message and on a panicking one.
3. **A person at the end.** Write `handle(text)`: it returns the form, and if `ask_json` raises `InvalidOutput` it returns `None` and prints "to a person: ..." with the original message.
4. **For your own project.** Write the form your application needs, with 3 to 5 fields. Try it on two real example inputs. Which field is wrong most often?'''),
    extra('''# 1. Break it
for text in ["Is SWE 206 easier than SWE 363 and does either have seats", "can i take ninety credits lol", "need nineteen hours pls"]:
    print(text, "\\n  ", llm.ask_json(text, BetterRequest, system=SYSTEM))''', '# 1. Break it\n'),
    extra('''# 2. A new field
class Urgent(BetterRequest):
    urgent: bool = Field(description="true only if the student names a deadline within two days or cannot register without help")

for text in ["Whenever you have time: how many seats are in MATH 208?", "registration closes TONIGHT and ICS 202 is full, please help"]:
    print(text, "\\n  ", llm.ask_json(text, Urgent, system=SYSTEM))''', '# 2. A new field\n'),
    extra('''# 3. A person at the end
from llm import InvalidOutput

def handle(text):
    try:
        return llm.ask_json(text, BetterRequest, system=SYSTEM)
    except InvalidOutput:
        print("to a person:", text)

print(handle("any space in COE 292?"))''', '# 3. A person at the end\nfrom llm import InvalidOutput\n'),
    extra('''# 4. For your own project (example: a clinic)
class ClinicMessage(BaseModel):
    department: Literal["dental", "skin", "eyes", "general", "other"]
    since_days: Optional[int] = Field(None, ge=0, description="How many days the problem has lasted. null if not said.")
    preferred_day: Optional[str] = Field(None, description="Weekday the patient prefers, in English. null if not said.")

for text in ["red spots on my arm since a week, thursday works for me", "how much is a cleaning?"]:
    print(text, "\\n  ", llm.ask_json(text, ClinicMessage))''', '# 4. For your own project\n'),
]
