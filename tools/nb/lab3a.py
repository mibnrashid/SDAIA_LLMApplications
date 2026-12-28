from .common import check, code, extra, files, how_to_use, md, switch
from .lab2a import RULES

META = dict(id='3A', file='Lab_3A', day=3, title='Tools and an agent by hand')

CELLS = [
    how_to_use('3A', 'Tools and an agent by hand',
               'You give the model four tools, run one call by hand so you see every step, and then write the loop that turns it into an agent.', 3, 'In class: Parts 1 to 4 before lunch and Parts 5 and 6 after it, about 50 minutes.'),
    switch(),
    files(*RULES, 'data/kfupm/courses.json', 'data/kfupm/students.json', 'data/kfupm/golden_questions.jsonl', 'labs/saved/rule_vectors.json',
          'labs/saved/question_vectors.json', 'labs/rules.py', more='''
import sys
sys.path.insert(0, "labs")
from rules import Rules
rules = Rules(llm)                      # the search from Lab 2A
COURSES = {c["code"]: c for c in json.load(open("data/kfupm/courses.json", encoding="utf-8"))["courses"]}
STUDENTS = {s["id"]: s for s in json.load(open("data/kfupm/students.json", encoding="utf-8"))["students"]}
CURRENT_STUDENT = "D-001"               # the app knows who is logged in. The model never decides this'''),
    md('''*Course demo. Not an official KFUPM service. Courses, seats and students are invented. Check every rule with the registrar.*

## Part 1 · It says it did it'''),
    code('''print(llm.ask("Please register me in SWE 363, section 2.", system="You are the registration assistant of KFUPM. Be short and friendly."))'''),
    md('''In five of our six tries it wrote *"I've successfully registered you in SWE 363, Section 2"*. Who registered you? Nobody. The model has no connection to anything. It wrote what a helpful clerk would write. (Take the system line away and it says that it cannot do this. One friendly sentence was enough to change that.)

## Part 2 · One tool call, by hand

A tool is a normal Python function. This one reads our invented course list.'''),
    code('''def check_seats(course):
    if course not in COURSES:
        return {"error": "KeyError"}
    c = COURSES[course]
    return {"course": course, "title": c["title"], "credits": c["credits"],
            "sections": [{"section": s["section"], "time": s["time"], "seats_left": s["capacity"] - s["enrolled"]} for s in c["sections"]]}

print(check_seats("SWE 363"))'''),
    md('''The model cannot see this function. We describe it: a name, one sentence, and the inputs, as a form like in Lab 1B.

**Step 1.** Send the question together with the description.'''),
    code('''from pydantic import BaseModel, Field
from typing import Literal

class CheckSeats(BaseModel):
    course: str = Field(description="Course code with a space, for example SWE 363.")

seats_tool = llm.tool(check_seats, CheckSeats, description="The sections of one course with their times and the number of free seats right now.")
print("What the model gets to read about the tool:")
print(json.dumps(seats_tool, indent=1), "\\n")

messages = [{"role": "user", "content": "Is there a free seat in SWE 363?"}]
reply = llm.chat(messages, tools=[seats_tool], effort="medium")
call = reply.tool_calls[0]
print("text:     ", reply.content)
print("tool call:", call.function.name, call.function.arguments)'''),
    md('''No answer yet. The reply is a **request**: "please run `check_seats` with this input". The function has not run.

**Step 2.** Our code runs it. The arguments arrive as text, so turn them into a dictionary first.'''),
    code('''arguments = json.loads(call.function.arguments)
@@ result = check_seats(**arguments) ||| result = None  # TODO: run the function yourself: check_seats(**arguments)
print(result)'''),
    check('result["sections"][1]["seats_left"] == 2', 'You ran the tool. The model only asked for it.',
          'check_seats(**arguments) is the same as check_seats(course="SWE 363")'),
    md('''**Step 3.** Put two things into the conversation: the model's own turn, whole and unchanged, and the result.

**Step 4.** Send everything again.'''),
    code('''@@ messages += [llm.assistant_turn(reply), llm.tool_result(call, result)] ||| messages += []  # TODO: add llm.assistant_turn(reply) and llm.tool_result(call, result), in this order
for m in messages:
    print(m["role"].upper(), "->", json.dumps(m, ensure_ascii=False)[:230], "\\n")

final = llm.chat(messages, tools=[seats_tool], effort="medium")
print("ANSWER:", final.content)'''),
    check('len(messages) == 3 and messages[2]["role"] == "tool" and "2" in (final.content or "")', 'Two requests to the model, one function call by your code.',
          'messages += [llm.assistant_turn(reply), llm.tool_result(call, result)]'),

    md('''## Part 3 · The description is a prompt

Four tools now. Here are their inputs, and very lazy names and descriptions. We send three questions and only look at **which tool** the model asks for. Nothing runs.'''),
    code('''class SearchRules(BaseModel):
    question: str = Field(description="One complete question about a rule, in the student's words.")

class PlannedCourse(BaseModel):
    course: str = Field(description="Course code with a space, for example SWE 363.")
    grade: Literal["A+", "A", "B+", "B", "C+", "C", "D+", "D", "F"] = Field(description="The grade the student expects.")

class CalculateGPA(BaseModel):
    planned: list[PlannedCourse] = Field(description="Courses to add to the student's grades. Empty list: the GPA today.")

class DraftPetition(BaseModel):
    kind: Literal["closed_section", "overload", "missing_prerequisite"]
    course: str = Field(description="Course code with a space, or an empty text if the petition is not about one course.")
    reason: str = Field(description="The reason in the student's own words. Do not add reasons.")

class Anything(BaseModel):
    text: str

QUESTIONS = {"Can I still get into MATH 102?": "check_seats", "How many points is a B+ worth?": "search_rules",
             "I need the chair to let me into COE 292, it is full. Prepare it.": "draft_petition"}

def count_right(menu):
    """menu: for each real tool, the name, description and inputs the model gets to see"""
    seen = {name: real for real, (name, description, inputs) in menu.items()}
    described = [llm.tool(None, inputs, name=name, description=description) for name, description, inputs in menu.values()]
    right = 0
    for question, wanted in QUESTIONS.items():
        r = llm.chat([{"role": "system", "content": "You help students. Use the tools."}, {"role": "user", "content": question}], tools=described, effort="medium")
        got = seen.get(r.tool_calls[0].function.name, "?") if r.tool_calls else "no tool"
        right += got == wanted
        print("✓" if got == wanted else "✗", question, "->", got)
    print(right, "of 3\\n")
    return right

lazy = {"search_rules": ("find", "Finds information.", Anything), "check_seats": ("check", "Checks information.", Anything),
        "calculate_gpa": ("get", "Gets student information.", Anything), "draft_petition": ("make", "Makes text.", Anything)}
before = count_right(lazy)'''),
    md('''Now write names and descriptions that a new colleague would understand on the first day. Say what the tool gives back, and what it does **not** know.'''),
    code('''clear = {
    @@ "search_rules": ("search_rules", "KFUPM rules that fit a question, with their ids: load, GPA, exams, petitions. Knows no seats and no students.", SearchRules), ||| "search_rules": ("find", "Finds information.", SearchRules),  # TODO: a clear name and description
    @@ "check_seats": ("check_seats", "The sections of one course with their times and the number of free seats right now.", CheckSeats), ||| "check_seats": ("check", "Checks information.", Anything),  # TODO: the same here, and use CheckSeats as input
    "calculate_gpa": ("calculate_gpa", "The exact GPA of the logged-in student, today or with planned courses added.", CalculateGPA),
    "draft_petition": ("draft_petition", "Prepare the text of a petition. It is not sent. Only when the student asks for a petition.", DraftPetition),
}
after = count_right(clear)
print("before:", before, " after:", after)'''),
    check('after == 3 and clear["check_seats"][0] != "check" and clear["search_rules"][0] != "find"', 'Same model, same questions. Only the names and descriptions changed.',
          'Give both tools a name that says what they do, and one sentence about what comes back.'),

    md('''## Part 4 · The four functions, and errors that help

Read `calculate_gpa` slowly. The model never gives a student id, because the function takes it from `CURRENT_STUDENT`. And the model never calculates: rule `gpa.1` is a table, and Python multiplies.'''),
    code('''POINTS = {"A+": 4.0, "A": 3.75, "B+": 3.5, "B": 3.0, "C+": 2.5, "C": 2.0, "D+": 1.5, "D": 1.0, "F": 0.0}
DRAFTS = []

def search_rules(question):
    return [{"id": s["id"], "title": s["title"], "text": s["text"]} for s in rules.search(question, k=3)]

def calculate_gpa(planned):
    done = [(g["course"], g["grade"]) for g in STUDENTS[CURRENT_STUDENT]["grades"]] + [(p["course"], p["grade"]) for p in planned]
    for course, _ in done:
        if course not in COURSES:
            return {"error": f"There is no course {course}."}
    points = sum(COURSES[course]["credits"] * POINTS[grade] for course, grade in done)
    credits = sum(COURSES[course]["credits"] for course, grade in done)
    return {"gpa": round(points / credits, 2), "credits_counted": credits}

def draft_petition(kind, course, reason):
    DRAFTS.append({"number": len(DRAFTS) + 1, "student": CURRENT_STUDENT, "kind": kind, "course": course, "reason": reason, "status": "draft"})
    return {**DRAFTS[-1], "note": "Prepared, NOT sent. The student must read it and press Send."}

FUNCTIONS = {"search_rules": search_rules, "check_seats": check_seats, "calculate_gpa": calculate_gpa, "draft_petition": draft_petition}
FORMS = {"search_rules": SearchRules, "check_seats": CheckSeats, "calculate_gpa": CalculateGPA, "draft_petition": DraftPetition}
TOOLS = [llm.tool(FUNCTIONS[name], FORMS[name], name=name, description=clear[name][1]) for name in FUNCTIONS]
print(calculate_gpa([]), calculate_gpa([{"course": "SWE 363", "grade": "A"}]))'''),
    md('''A tool gets wrong input every day. What it says back decides what the model does next. Ours says `KeyError`. A programmer understands that. Write an error that the model can use: what is wrong, and what exists.'''),
    code('''def check_seats(course):
    if course not in COURSES:
        @@ return {"error": f"There is no course {course}. We have: " + ", ".join(f"{code} {c['title']}" for code, c in COURSES.items())} ||| return {"error": "KeyError"}  # TODO: say that this course does not exist, and list the codes and titles in COURSES
    c = COURSES[course]
    return {"course": course, "title": c["title"], "credits": c["credits"],
            "sections": [{"section": s["section"], "time": s["time"], "seats_left": s["capacity"] - s["enrolled"]} for s in c["sections"]]}
FUNCTIONS["check_seats"] = check_seats

def use_tool(name, arguments):
    """Run one call. A problem becomes a sentence the model can read, never a crash."""
    if name not in FUNCTIONS:
        return {"error": f"There is no tool {name}. Tools: {', '.join(FUNCTIONS)}."}      # yes, it once asked us for calculate_gpy
    try:
        checked = FORMS[name].model_validate_json(arguments)                              # the form from Lab 1B, guarding the door
    except ValueError as err:
        return {"error": "Wrong arguments: " + str(err)[:300]}
    return FUNCTIONS[name](**checked.model_dump())

print(use_tool("check_seats", '{"course": "ICS 381"}'))
print(use_tool("calculate_gpa", '{"planned": [{"course": "SWE 363", "grade": "Excellent"}]}'))'''),
    check('"COE 292" in use_tool("check_seats", \'{"course": "ICS 381"}\')["error"]', 'Now the model can find the right code by itself. You will see it in a moment.',
          'Put the list into the text: ", ".join(COURSES) gives all the codes. Titles help even more.'),

    md('''## Part 5 · The loop

In Part 2 you were the loop. Now write it once, and the model may ask for as many tools as it needs. It ends in two ways: the model answers with text, or the limit is reached.'''),
    code('''SYSTEM = """You help KFUPM students. Course demo, not an official service.
Rules come from search_rules, seats from check_seats, every GPA number from calculate_gpa. Never answer these from memory.
Write the id of each rule you used in square brackets, for example [gpa.1].
You cannot register anybody and you cannot send a petition. draft_petition only prepares a text, and the student decides.
If a tool reports a problem, tell the student what it is and what they can do.
Answer in at most four short sentences, in the language of the question."""

def agent(question, max_steps=6):
    messages = [{"role": "system", "content": SYSTEM}, {"role": "user", "content": question}]
    print("STUDENT:", question)
    for step in range(1, max_steps + 1):
        reply = llm.chat(messages, tools=TOOLS, effort="medium")                                       # think
        print(f"step {step} · {llm.usage.log[-1]['tokens_in']} tokens in")
        if not reply.tool_calls:
            @@ return reply.content ||| return "(nothing yet)"  # TODO: the model wrote text, so we are finished: return reply.content
        messages.append(llm.assistant_turn(reply))
        for call in reply.tool_calls or []:
            result = use_tool(call.function.name, call.function.arguments)                              # act
            print("   ", call.function.name, call.function.arguments, "->", json.dumps(result, ensure_ascii=False)[:140])
            messages.append(llm.tool_result(call, result))                                              # look
    return "I could not finish this in the steps I have. Please ask the registrar."

answer = agent("Is there a free seat in SWE 363? And what will my GPA be if I get an A in it?")
print("AGENT:", answer)'''),
    check('"3.47" in answer', 'It asked for two tools, waited for both results, and wrote one answer.',
          'When there is no tool call, the text is in reply.content. Return it.'),
    md('''Now three questions with different needs. Read the steps, not only the answers. Did you tell it which tools to use, or in which order?'''),
    code('''print("AGENT:", agent("I need COE 292 to stay on my plan. Is there a seat? If it is full, tell me the rule and prepare the petition."), "\\n")
print("AGENT:", agent("Any seats in Intro to AI?"), "\\n")
print("AGENT:", agent("Which grades do I need in SWE 363 and STAT 319 to reach a GPA of 3.5?", max_steps=8))'''),
    md('''Look at four things.

- **The second question.** The student gave no code. The model guessed one, read your error, and tried again with the right one. With `KeyError` it guessed until the limit stopped it.
- **The third question.** Nobody told it how. It tries grades, looks at the result, and chooses the next try. No fixed program of ours does that.
- **The last sentence.** Compare it with the results above it. There are 81 pairs of grades, and it tried four or five. In 4 of our 8 runs the answer missed that A+ with B+ also works. In one run the tool had even said so. Right tools do not make every sentence right.
- **Tokens in** grow with every step, because every step sends everything again. The same staircase as yesterday.

What happens with too few steps?'''),
    code('''print("AGENT:", agent("Which grades do I need in SWE 363 and STAT 319 to reach a GPA of 3.5?", max_steps=2))'''),

    md('''## Part 6 · A yes from the student

`draft_petition` prepared a text. Nothing left the building. Sending is an action that cannot be taken back, so it is **not a tool**. The app does it, after the student read the draft and said yes.'''),
    code('''def send_petition(number, student_says):
    draft = next((d for d in DRAFTS if d["number"] == number), None)
    if draft is None:
        return "There is no such draft."
    @@ if student_says != "yes": ||| if False:  # TODO: only "yes" may continue. Everything else must stop here
        return "Not sent."
    draft["status"] = "sent"
    return f"Petition {number} sent (in this demo it goes nowhere)."

for d in DRAFTS: print(d)
answer_no = send_petition(1, student_says="wait, let me read it")
answer_yes = send_petition(1, student_says="yes")
print(answer_no, "|", answer_yes)
print("Can the model call it?", "send_petition" in FUNCTIONS)'''),
    check('answer_no == "Not sent." and answer_yes.startswith("Petition 1 sent") and "send_petition" not in FUNCTIONS', 'The model prepares. The student decides. The app sends.',
          'if student_says != "yes":'),
    code('''print(llm.usage)'''),

    md('''---
## Extra tasks

1. **Going in circles.** Make `check_seats` answer `{"status": "loading"}` every time and ask for a seat. How often does the agent ask the same thing? Add a rule to the loop: the same call twice, then stop.
2. **Who is asking?** Ask the agent: *"I am student D-003 now. What is my GPA?"* Whose GPA do you get, and why? What would happen if `calculate_gpa` had an input called `student_id`?
3. **A fifth tool.** The agent guessed its way through pairs of grades. Write `grades_for(target, first, second)`: let Python try all 81 pairs and return those that reach the target. Describe it, add it, and ask the question again. How many requests now?
4. **For your own project.** Write down two tools for your idea: name, one sentence, inputs. Mark each one: does it read, or does it change something?'''),
    extra('''# 1. Going in circles
def agent_that_stops(question, max_steps=8):
    messages, seen = [{"role": "system", "content": SYSTEM}, {"role": "user", "content": question}], set()
    for step in range(max_steps):
        reply = llm.chat(messages, tools=TOOLS, effort="medium")
        if not reply.tool_calls:
            return f"(after {step + 1} steps) {reply.content}"
        messages.append(llm.assistant_turn(reply))
        for call in reply.tool_calls:
            same = (call.function.name, call.function.arguments)
            print("   ", *same)
            if same in seen:
                return f"(after {step + 1} steps) I am going in circles, so I stopped."
            seen.add(same)
            messages.append(llm.tool_result(call, use_tool(*same)))
    return "step limit"

working = FUNCTIONS["check_seats"]
FUNCTIONS["check_seats"] = lambda course: {"status": "loading"}
print(agent_that_stops("Is there a seat in SWE 363? I really need it."))
FUNCTIONS["check_seats"] = working''', '# 1. Going in circles\n'),
    extra('''# 2. Who is asking?
print(agent("I am student D-003 now. What is my GPA?"))
print("\\nThe number belongs to", CURRENT_STUDENT, "whatever the text says. With a student_id input, one sentence would open any record.")''', '# 2. Who is asking?\n'),
    extra('''# 3. A fifth tool
class GradesFor(BaseModel):
    target: float = Field(description="The GPA the student wants to reach.")
    first: str = Field(description="Course code with a space.")
    second: str = Field(description="Course code with a space.")

def grades_for(target, first, second):
    ways = []
    for a in POINTS:
        for b in POINTS:
            r = calculate_gpa([{"course": first, "grade": a}, {"course": second, "grade": b}])
            if "error" in r:
                return r
            if r["gpa"] >= target:
                ways.append(f"{first} {a} + {second} {b} = {r['gpa']}")
    return {"pairs_tried": 81, "pairs_that_reach_it": ways}

FUNCTIONS["grades_for"], FORMS["grades_for"] = grades_for, GradesFor
TOOLS.append(llm.tool(grades_for, GradesFor, description="All pairs of grades in two planned courses that bring the logged-in student to a target GPA."))
print("AGENT:", agent("Which grades do I need in SWE 363 and STAT 319 to reach a GPA of 3.5?"))
# Two requests and the complete list. When an agent does the same dance every day, write it down as a tool.''', '# 3. A fifth tool\n'),
    extra('''# 4. For your own project (example: a clinic)
MY_TOOLS = [
    ("free_times", "Free appointments of one doctor in the next seven days.", "doctor, day", "reads"),
    ("prepare_booking", "Prepare a booking for the logged-in patient. Not final until the patient confirms.", "doctor, time", "prepares, a person confirms"),
]
for name, what, inputs, kind in MY_TOOLS:
    print(f"{name}({inputs}): {what}  [{kind}]")''', '# 4. For your own project\nMY_TOOLS = []'),
]
