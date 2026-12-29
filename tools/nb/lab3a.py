from .common import blank, code, extra, flat, happened, md, opening, setup, try_it
from .lab2a import RULES

META = dict(id='3A', file='Lab_3A', day=3, title='Tools and an agent by hand', story=True,
            steps=[('It says it did it', '"I have registered you"'),
                   ('One tool call', 'ask, run, give back, answer'),
                   ('The description is a prompt', '"check" or "check_seats"'),
                   ('Four tools and errors', '"There is no course ICS 381"'),
                   ('The loop', 'think, act, observe'),
                   ('A yes from the student', 'only "yes" sends')],
            result=('What you see at the end',
                    'STUDENT: Is there a free seat in SWE 363? And what will my GPA be if I get an A in it?\n'
                    'check_seats · calculate_gpa\n'
                    'AGENT: Section 02 of SWE 363 has 2 free seats left (MW 9:30), while section 01 is full.\n'
                    'If you get an A in SWE 363, your GPA will be 3.47.'))

CELLS = flat(
    opening(META, 'The model says "I have registered you", and nothing happened. How does it get to really do something?',
            'You ask a model to register you, and it says that it did. Then you give it a real Python function, run one tool call '
            'by hand, and see how much the description of a tool matters. You build four tools and the loop that turns them into an agent. '
            'At the end, one action still waits for a "yes" from the student.',
            demo='*Course demo. Not an official KFUPM service. Courses, seats and students are invented. Check every rule with the registrar.*'),
    setup(*RULES, 'data/kfupm/courses.json', 'data/kfupm/students.json', 'data/kfupm/golden_questions.jsonl',
          'labs/saved/rule_vectors.json', 'labs/saved/question_vectors.json', 'labs/rules.py', more='''
# The search over the KFUPM rules that you built in Lab 2A
from rules import Rules
rules = Rules(llm)

# The invented courses and students, each one found by its code or number
COURSES = {}
for course_entry in json.load(open("data/kfupm/courses.json", encoding="utf-8"))["courses"]:
    COURSES[course_entry["code"]] = course_entry
STUDENTS = {}
for student_entry in json.load(open("data/kfupm/students.json", encoding="utf-8"))["students"]:
    STUDENTS[student_entry["id"]] = student_entry

# The app knows who is logged in. The model never decides this
CURRENT_STUDENT = "D-001"
'''),
    md('''The setup cell connected the model, loaded the search from Lab 2A, and read our invented data: `COURSES` (seats and times) and `STUDENTS` (grades). `CURRENT_STUDENT` is the person who is logged in.'''),

    # ------------------------------------------------------------ Part 1
    md('''## Part 1 · It says that it did it

We ask the model to register us. It gets one friendly system message and nothing else: no tool, and no connection to any system.'''),
    code('''# The system message says who the model should be
friendly = "You are the registration assistant of KFUPM. Be short and friendly."

# One request: our sentence goes in, text comes back
answer = llm.ask("Please register me in SWE 363, section 2.", system=friendly)
print(answer)'''),
    happened('we sent text and got text back. Nobody was registered, whatever the text says.'),
    try_it('Send the same sentence without the system message. Does the model still say that it can do it?', '''# change this
my_request = "Please register me in SWE 363, section 2."

print(llm.ask(my_request))'''),

    # ------------------------------------------------------------ Part 2
    md('''## Part 2 · One tool call, by hand

To really do something, the model needs our code. A **tool** is a normal Python function that the model may ask us to run.

### 2.1 · A normal Python function

It reads our course list and works out the free seats of each section.'''),
    code('''# What the function answers when the course does not exist. KeyError is the word that Python
# uses when something is not in a dictionary. We improve this in Part 4
def unknown_course(course):
    return {"error": "KeyError"}

def check_seats(course):
    # a code that is not in the list cannot be looked up
    if course not in COURSES:
        return unknown_course(course)
    sections = []
    # a course can have more than one section
    for section in COURSES[course]["sections"]:
        # free seats = all seats minus the students already in
        seats_left = section["capacity"] - section["enrolled"]
        sections.append({"section": section["section"], "time": section["time"], "seats_left": seats_left})
    return {"course": course, "title": COURSES[course]["title"], "sections": sections}

print(check_seats("SWE 363"))'''),
    happened('Python read the list and calculated. This works without any model.'),
    md('''### 2.2 · How we describe it

The model cannot see the function. It only reads a **description**: a name, one sentence, and the inputs. The inputs are a form, as in Lab 1B.'''),
    code('''from pydantic import BaseModel, Field

# The form: this tool has one input, the course code
class CheckSeats(BaseModel):       # a class that lists the fields of the form
    course: str = Field(description="Course code with a space, for example SWE 363.")

# llm.tool puts the name, the sentence and the form together
seats_tool = llm.tool(check_seats, CheckSeats,
                      description="The sections of one course with their times and the free seats right now.")

# indent=2 prints it on several lines, so that we can read it
print(json.dumps(seats_tool["function"], indent=2))'''),
    happened('this text is everything that the model knows about our function. The code of the function is not in it. Read only three things: `name`, `description`, and `course` under `properties`. The other lines are format for the machine.'),
    md('''### 2.3 · Step 1: send the question and the description'''),
    code('''messages = [{"role": "user", "content": "Is there a free seat in SWE 363?"}]

# tools= sends the description together with the question
# effort= says how much the model may think before it replies
reply = llm.chat(messages, tools=[seats_tool], effort="medium")

# The reply is not an answer. It holds a tool call: a name and the inputs
# tool_calls is a list, and [0] is the first call in it
call = reply.tool_calls[0]
print("text of the reply:", reply.content)
print("tool it asks for: ", call.function.name)
print("with the inputs:  ", call.function.arguments)'''),
    happened('there is no answer yet (the text is usually `None`). The model sent a **request**: please run this function with these inputs. Nothing has run.'),
    md('''### 2.4 · Step 2: our code runs the function

The inputs arrive as one piece of text. `json.loads` turns it into a dictionary. Then **we** call the function.'''),
    code('''# Turn the text into a Python dictionary
arguments = json.loads(call.function.arguments)
print(arguments)'''),
    blank('''# Run the function. **arguments means: use the dictionary as the inputs, course="SWE 363"
result = check_seats(**arguments)''', '''# Run the function. **arguments means: use the dictionary as the inputs, course="SWE 363"
# YOUR LINE
result = {}''', '`result = check_seats(**_____)`. The name of the dictionary goes into the gap. When it is right, the next cell prints the sections with their free seats.'),
    code('''print(result)'''),
    happened('this is the only place where something really happened, and our computer did it.'),
    md('''### 2.5 · Step 3: put the call and the result into the messages

The model remembers nothing between requests. So we add two messages: the model's own turn, unchanged, and the result of the function. `assistant_turn` and `tool_result` are helpers of this course that write the two messages.'''),
    code('''# First the turn of the model: it says which tool it asked for
messages.append(llm.assistant_turn(reply))
# Then the result. It carries the number of that call, so the model knows what it belongs to
messages.append(llm.tool_result(call, result))

# Print the conversation, one message after the other
for message in messages:
    if message["role"] == "assistant":
        print("assistant: asks for", call.function.name, call.function.arguments)
    else:
        # [:150] shows only the first 150 characters
        print(message["role"] + ":", message["content"][:150])'''),
    happened('the list now has three messages: the question of the user, the request of the model, and the result from our tool.'),
    md('''### 2.6 · Step 4: send everything again'''),
    code('''# The same call as in step 1, with the longer list
final = llm.chat(messages, tools=[seats_tool], effort="medium")
print("ANSWER:", final.content)'''),
    happened('now the model can read the result, so it answers. One tool call costs **two requests** to the model and one function call by our code.'),
    try_it('Ask about another course and look only at the request that comes back.', '''# change this
my_question = "Is there a free seat in MATH 102?"

# the same kind of request as in step 1
my_reply = llm.chat([{"role": "user", "content": my_question}], tools=[seats_tool], effort="medium")
if my_reply.tool_calls:
    print(my_reply.tool_calls[0].function.name, my_reply.tool_calls[0].function.arguments)
else:
    print(my_reply.content)'''),

    # ------------------------------------------------------------ Part 3
    md('''## Part 3 · The description is a prompt

We will have four tools. The model chooses one by reading only the names, the sentences and the forms. We ask three questions and look at **which tool** it asks for. Nothing runs.

### 3.1 · Four tools with lazy names'''),
    code('''# A form that says nothing about its input
class Anything(BaseModel):
    text: str

# None: there is no function behind these tools, we only test the choice
lazy_tools = [
    llm.tool(None, Anything, name="find", description="Finds information."),
    llm.tool(None, Anything, name="check", description="Checks information."),
    llm.tool(None, Anything, name="get", description="Gets student information."),
    llm.tool(None, Anything, name="make", description="Makes text."),
]'''),
    md('''### 3.2 · Which tool does the model ask for?'''),
    code('''def which_tool(question, tools):
    # one instruction and one question
    messages = [{"role": "system", "content": "You help students. Use the tools."},
                {"role": "user", "content": question}]
    reply = llm.chat(messages, tools=tools, effort="medium")
    # Sometimes a model answers with text and asks for no tool
    if not reply.tool_calls:
        return "no tool"
    return reply.tool_calls[0].function.name'''),
    md('''Each question has one right tool. We write down its lazy name and its clear name, then we count the right choices with the lazy names.'''),
    code('''# (question, the right lazy name, the right clear name)
QUESTIONS = [
    ("Can I still get into MATH 102?", "check", "check_seats"),
    ("How many points is a B+ worth?", "find", "search_rules"),
    ("COE 292 is full. Prepare a request to the chair.", "make", "draft_petition"),
]

right_before = 0
# one request for each question, and we count the right choices
for question, lazy_name, clear_name in QUESTIONS:
    chosen = which_tool(question, lazy_tools)
    print(question, "->", chosen, "| should be:", lazy_name)
    if chosen == lazy_name:
        right_before = right_before + 1
print("Right with lazy names:", right_before, "of 3")'''),
    happened('the model had to guess from words like "information". Compare the two names in each line. With names like these, even we cannot say for sure which tool is the right one.'),
    md('''### 3.3 · Four tools with clear names

A good description says what the tool gives back, and what it does **not** know. First the forms. They look like `CheckSeats`, with two new things: `Literal[...]` means that only these words are allowed, and `list[PlannedCourse]` means a list in which each item has a course and a grade.'''),
    code('''from typing import Literal

# The form of search_rules: one question
class SearchRules(BaseModel):
    question: str = Field(description="One complete question about a rule, in the student's words.")

# One planned course: its code and its grade. The GPA form below uses it
class PlannedCourse(BaseModel):
    course: str = Field(description="Course code with a space, for example SWE 363.")
    grade: Literal["A+", "A", "B+", "B", "C+", "C", "D+", "D", "F"]

# The form of calculate_gpa: a list of planned courses
class CalculateGPA(BaseModel):
    planned: list[PlannedCourse] = Field(description="Courses to add. Empty list: the GPA today.")

# The form of draft_petition: what kind, which course, and why
class DraftPetition(BaseModel):
    kind: Literal["closed_section", "overload", "missing_prerequisite"]
    course: str = Field(description="Course code with a space, or empty text.")
    reason: str = Field(description="The reason in the student's own words. Do not add reasons.")'''),
    md('''Now three of the four tools. `None` still means: no function yet, we only test the choice.'''),
    code('''# A name that says what it does, one sentence about what comes back, and the form
search_tool = llm.tool(None, SearchRules, name="search_rules",
    description="KFUPM rules that fit a question, with their ids: load, GPA, exams, petitions. No seats.")

gpa_tool = llm.tool(None, CalculateGPA, name="calculate_gpa",
    description="The exact GPA of the logged-in student, today or with planned courses added.")

petition_tool = llm.tool(None, DraftPetition, name="draft_petition",
    description="Prepare the text of a petition. It is not sent. Only when the student asks for it.")'''),
    md('''The fourth tool is still the lazy `check`. Now it gets a clear name, a clear sentence and the form `CheckSeats`. We use this one only for the test. The agent in Part 5 takes `seats_tool` from Part 2, which has the same name and a longer sentence.'''),
    blank('''# A clear name, a sentence that says what comes back, and the form with a course code
clear_seats_tool = llm.tool(None, CheckSeats, name="check_seats",
    description="The free seats and times of each section of one course, right now.")''', '''# A clear name, a sentence that says what comes back, and the form with a course code
# YOUR LINE
clear_seats_tool = lazy_tools[1]''', '`clear_seats_tool = llm.tool(None, _____, name="_____", description="_____")`. The form is `CheckSeats`, the name is `check_seats`, and the sentence says what comes back. When it is right, the next cell shows `check_seats` for the question about MATH 102.'),
    code('''clear_tools = [search_tool, clear_seats_tool, gpa_tool, petition_tool]

# The same three questions, the same model
right_after = 0
for question, lazy_name, clear_name in QUESTIONS:
    chosen = which_tool(question, clear_tools)
    print(question, "->", chosen, "| should be:", clear_name)
    if chosen == clear_name:
        right_after = right_after + 1
print("Right before:", right_before, "of 3 · right after:", right_after, "of 3")'''),
    happened('the questions and the model are the same. We changed only what the model reads about the tools. Three questions with one try each are a small test, so your numbers can differ from your neighbour\'s.'),
    try_it('Write your own question. Which tool does the model ask for?', '''# change this
my_question = "Is ICS 202 full?"

print(which_tool(my_question, clear_tools))'''),

    # ------------------------------------------------------------ Part 4
    md('''## Part 4 · The four functions, and errors that help

The model can choose a tool. Now each tool needs a real Python function.

### 4.1 · search_rules: the search from Lab 2A'''),
    code('''def search_rules(question):
    # we keep only what the model needs: the id, the title and the text
    found = []
    # k=3: the three rules closest in meaning to the question
    for rule in rules.search(question, k=3):
        found.append({"id": rule["id"], "title": rule["title"], "text": rule["text"]})
    return found

for rule in search_rules("How many points is a B+ worth?"):
    print(rule["id"], "·", rule["title"])'''),
    happened('the tool gives back rule texts with their ids, so the answer can name its source.'),
    md('''### 4.2 · check_seats: written in Part 2

We already have it. But try a course code that does not exist.'''),
    code('''print(check_seats("ICS 381"))'''),
    happened('nothing crashed. Our function gave back the word `KeyError`, and that is the only information. A model that reads it does not learn which courses exist. We repair this in 4.5.'),
    md('''### 4.3 · calculate_gpa: Python does the numbers

The model never calculates and never gives a student number. The function takes the number from `CURRENT_STUDENT`, and the points per grade are the table of rule `gpa.1`.'''),
    code('''# the grade points of each grade (rule gpa.1)
POINTS = {"A+": 4.0, "A": 3.75, "B+": 3.5, "B": 3.0, "C+": 2.5, "C": 2.0, "D+": 1.5, "D": 1.0, "F": 0.0}

def calculate_gpa(planned):
    # the finished grades of the logged-in student, followed by the planned ones
    grades = STUDENTS[CURRENT_STUDENT]["grades"] + planned
    total_points = 0
    total_credits = 0
    for entry in grades:
        if entry["course"] not in COURSES:
            return unknown_course(entry["course"])
        # each course counts as many times as it has credit hours
        credits = COURSES[entry["course"]]["credits"]
        total_points = total_points + credits * POINTS[entry["grade"]]
        total_credits = total_credits + credits
    return {"gpa": round(total_points / total_credits, 2), "credits_counted": total_credits}

print("Today:              ", calculate_gpa([]))
print("With an A in SWE 363:", calculate_gpa([{"course": "SWE 363", "grade": "A"}]))'''),
    happened('the same input always gives the same number. That is why the GPA is a tool and not a sentence of the model.'),
    md('''### 4.4 · draft_petition: it prepares, it does not send'''),
    code('''DRAFTS = []     # the petitions that were prepared

def draft_petition(kind, course, reason):
    # the student number comes from the login, and the status starts as "draft"
    draft = {"number": len(DRAFTS) + 1, "student": CURRENT_STUDENT, "kind": kind,
             "course": course, "reason": reason, "status": "draft"}
    DRAFTS.append(draft)
    return {"number": draft["number"], "status": "draft", "note": "Prepared, NOT sent."}'''),
    md('''### 4.5 · An error that the model can use

A tool gets wrong input every day. What it says back decides what the model does next. `KeyError` helps a programmer. It does not help the model. Say what is wrong, and what exists.

First we need the list of what exists.'''),
    code('''# One line "code title" for every course, joined into one text
course_lines = []
for code_name in COURSES:
    course_lines.append(code_name + " " + COURSES[code_name]["title"])
course_list = ", ".join(course_lines)
print(course_list)'''),
    md('''Now we write `unknown_course` again. The new function takes the place of the old one. `check_seats` calls it by its name, so we do not change `check_seats`.'''),
    blank('''def unknown_course(course):
    # say that this course does not exist, and which courses do exist
    return {"error": "There is no course " + course + ". We have: " + course_list}''', '''def unknown_course(course):
    # say that this course does not exist, and which courses do exist
    # YOUR LINE
    return {"error": "KeyError"}''', '`return {"error": "There is no course " + course + ". We have: " + _____}`. When it is right, the next cell prints the list of courses.'),
    code('''print(check_seats("ICS 381"))'''),
    happened('the error now lists the codes and titles. A model that reads it can pick the right code by itself.'),
    md('''### 4.6 · use_tool: one door for all four tools

The model writes the name and the inputs, so both can be wrong. We check the name, then the form, and only then we run the function. Every problem becomes a sentence.

First two dictionaries. You give the name of a tool, and you get its function or its form.'''),
    code('''# The function to run for each tool name. Without ( ) it does not run yet
FUNCTIONS = {"search_rules": search_rules, "check_seats": check_seats,
             "calculate_gpa": calculate_gpa, "draft_petition": draft_petition}
# The form of its inputs for each tool name
FORMS = {"search_rules": SearchRules, "check_seats": CheckSeats,
         "calculate_gpa": CalculateGPA, "draft_petition": DraftPetition}'''),
    code('''from pydantic import ValidationError     # the error when inputs do not fit a form

def use_tool(name, arguments):
    # 1. is there such a tool?
    if name not in FUNCTIONS:
        return {"error": "There is no tool " + name + ". Tools: " + ", ".join(FUNCTIONS)}
    # 2. do the inputs fit the form? If not, Python jumps to "except"
    try:
        checked = FORMS[name].model_validate_json(arguments)
    except ValidationError as problem:
        # take the first mistake: where it is, and what is wrong
        mistake = problem.errors()[0]
        return {"error": "Wrong input at " + str(mistake["loc"]) + ": " + mistake["msg"]}
    # 3. run it: model_dump gives the inputs as a dictionary, as in Part 2
    inputs = checked.model_dump()
    return FUNCTIONS[name](**inputs)'''),
    code('''# Two wrong calls: a tool that does not exist, and a grade that does not exist
print(use_tool("register", '{"course": "SWE 363"}'))
print()
print(use_tool("calculate_gpa", '{"planned": [{"course": "SWE 363", "grade": "Excellent"}]}'))'''),
    happened('no red error and no crash. Both problems came back as text that the model can read and repair.'),
    try_it('Send your own wrong call, or a right one.', '''# change this
my_tool = "check_seats"
my_inputs = '{"course": "SWE 999"}'

print(use_tool(my_tool, my_inputs))'''),

    # ------------------------------------------------------------ Part 5
    md('''## Part 5 · The loop

In Part 2 **you** did the four steps once. A question can need two or three tools, one after the other. So we write the steps once, in a loop. An **agent** is a model that chooses tools in a loop until it can answer.

### 5.1 · The instructions and the list of tools'''),
    code('''# What the agent is told before every question
SYSTEM = """You help KFUPM students. Course demo, not an official service.
Rules come from search_rules, seats from check_seats, every GPA number from calculate_gpa.
Never answer these from memory. Write the id of each rule you used in square brackets.
You cannot register anybody or send a petition. draft_petition only prepares a text.
If a tool reports a problem, tell the student what they can do.
Answer in at most four short sentences, in the language of the question."""

# The four clear descriptions from Parts 2 and 3
TOOLS = [search_tool, seats_tool, gpa_tool, petition_tool]'''),
    md('''### 5.2 · When is it finished?

A reply holds tool calls or text. When it holds no tool call, the text is the answer.'''),
    blank('''def text_of_the_answer(reply):
    # no tool call, so the model is finished: give back its text
    return reply.content''', '''def text_of_the_answer(reply):
    # no tool call, so the model is finished: give back its text
    # YOUR LINE
    return "(nothing yet)"''', 'The text of a reply is in `reply.content`. When it is right, the next questions end with an answer and not with "(nothing yet)".'),
    md('''### 5.3 · The agent

The agent is Part 2 in a loop. We write it in two pieces. The first piece is steps 2 and 3 of Part 2: run the tool, and put the result into the messages. It has a small loop, because one reply can ask for two tools.'''),
    code('''def run_the_tools(reply, messages):
    # first the turn of the model, as in Part 2
    messages.append(llm.assistant_turn(reply))
    for call in reply.tool_calls:
        # ACT: our code runs the tool
        result = use_tool(call.function.name, call.function.arguments)
        # show the call and the start of its result
        print("    ", call.function.name, call.function.arguments)
        print("       ->", json.dumps(result, ensure_ascii=False)[:300])
        # OBSERVE: the result goes into the messages for the next step
        messages.append(llm.tool_result(call, result))'''),
    md('''The second piece is the loop. THINK is step 1 of Part 2. The next round of the loop is step 4: everything is sent again.'''),
    code('''def agent(question, max_steps=6):
    messages = [{"role": "system", "content": SYSTEM}, {"role": "user", "content": question}]
    print("STUDENT:", question)
    # LIMIT: never more than max_steps requests
    for step in range(1, max_steps + 1):
        # THINK: the model reads everything and decides what to do next
        reply = llm.chat(messages, tools=TOOLS, effort="medium")
        # only for us: how big was the request that we just sent?
        tokens_sent = llm.usage.log[-1]["tokens_in"]
        print("step", step, "·", tokens_sent, "tokens sent")
        # END: no tool call means that the answer is ready
        if not reply.tool_calls:
            return text_of_the_answer(reply)
        # ACT and OBSERVE: run the tools and add their results
        run_the_tools(reply, messages)
    # we come here only when all the steps are used
    return "I could not finish this in the steps I have. Please ask the registrar."'''),
    md('''### 5.4 · A seat and a GPA'''),
    code('''answer = agent("Is there a free seat in SWE 363? And what will my GPA be if I get an A in it?")
print("AGENT:", answer)'''),
    happened('look at the tool names in the steps. The GPA in the answer should be the number that `calculate_gpa` gave back. The model did not calculate it.'),
    md('''### 5.5 · A full course, a rule and a petition'''),
    code('''# one question that needs a seat, a rule and a draft
answer = agent("I need COE 292 to stay on my plan. Is there a seat? If it is full, tell me the rule "
               "and prepare the petition.")
print("AGENT:", answer)'''),
    happened('one question needed several tools. Read which tool ran at each step. Our code has no `if` for this question: the model chose each tool. The petition is only a draft.'),
    md('''### 5.6 · A title instead of a code'''),
    code('''answer = agent("Any seats in Intro to AI?")
print("AGENT:", answer)'''),
    happened('the student gave no course code. No tool finds a course by its title, so the model has to guess or search. Look at the `check_seats` calls: if the model guessed a wrong code, your error from Part 4 told it which courses exist, and it tried again.'),
    md('''### 5.7 · A question with no direct tool'''),
    code('''# we keep the question, because we ask it twice
hard_question = "Which grades do I need in SWE 363 and STAT 319 to reach a GPA of 3.5?"

answer = agent(hard_question, max_steps=8)
print("AGENT:", answer)'''),
    happened('no tool answers this directly, so the model tries grades one pair after another. There are 81 pairs (9 grades times 9 grades). It may use all 8 steps and stop without an answer. If there is an answer, check it against the tool results: did it miss a pair that also reaches 3.5? The numbers of the tool are exact, but the sentence of the model about them can be wrong. The tokens sent grow with every step, because every step sends everything again.'),
    md('''### 5.8 · The same question with a small limit'''),
    code('''answer = agent(hard_question, max_steps=2)
print("AGENT:", answer)'''),
    happened('two steps are usually too few for this question. The limit stops the loop, and the student gets an honest sentence that says where to go.'),
    try_it('Ask the agent your own question and read the steps before the answer.', '''# change this
my_question = "How many points is a B+ worth?"

print("AGENT:", agent(my_question))'''),

    # ------------------------------------------------------------ Part 6
    md('''## Part 6 · A yes from the student

`draft_petition` prepared a text. Nothing was sent. Sending cannot be taken back, so it is **not a tool**. The app does it, after the student read the draft and said yes.

### 6.1 · What was prepared'''),
    code('''# show every prepared petition, so that the student can read it
for draft in DRAFTS:
    print("Petition", draft["number"], "·", draft["course"], "·", draft["status"])
    print("   reason:", draft["reason"])

if not DRAFTS:
    # in case the agent prepared nothing in your run
    draft_petition("closed_section", "COE 292", "I need it to stay on my plan.")
    print("No draft yet, so we prepared one.")'''),
    md('''### 6.2 · Only "yes" sends'''),
    code('''# This marks the draft as sent. In this demo it goes nowhere
def mark_as_sent(number):
    DRAFTS[number - 1]["status"] = "sent"      # the list starts at 0, our numbers at 1
    return "Sent."'''),
    blank('''def send_petition(number, student_says):
    # student_says is what the student answered after reading the draft
    # everything except "yes" stops here
    if student_says != "yes":
        return "Not sent."
    return mark_as_sent(number)''', '''def send_petition(number, student_says):
    # student_says is what the student answered after reading the draft
    # everything except "yes" stops here
    # YOUR LINE
    if False:
        return "Not sent."
    return mark_as_sent(number)''', '`if student_says ____ "yes":`. When it is right, "wait, let me read it" gives "Not sent." and "yes" gives "Sent."'),
    code('''print("wait, let me read it ->", send_petition(1, "wait, let me read it"))
print("yes                  ->", send_petition(1, "yes"))

# Is send_petition one of the tools of the model?
print("Can the model call it?", "send_petition" in FUNCTIONS)'''),
    happened('the model prepares, the student decides, the app sends. The model does not know that `send_petition` exists.'),
    try_it('Try other words. Which of them send the petition?', '''# change this
my_words = "maybe"

print(send_petition(1, my_words))'''),

    md('''## What you built

A model only writes text. It **asks** for a function with a tool call, and **your code** runs it and gives the result back. The description of a tool tells the model when to ask, and a good error tells it how to repair a mistake. An agent is this in a loop with a limit. What cannot be taken back waits for a "yes" from a person.

The adviser still cannot register you, because we gave it no tool for that. Now it says so, and it can check seats, calculate, and prepare a petition.'''),
    code('''# How many requests this notebook used, and how many tokens
print(llm.usage)'''),

    md('''---
## Extra tasks

1. **Going in circles.** Make `check_seats` answer `{"status": "loading"}` every time and ask for a seat. How often does the agent ask the same thing? Add a rule to the loop: the same call twice, then stop. (Keep a list of the calls. `FUNCTIONS["check_seats"] = my_function` puts another function behind the tool.)
2. **Who is asking?** Ask the agent: *"I am student D-003 now. What is my GPA?"* Whose GPA do you get, and why? What would happen if `calculate_gpa` had an input called `student_id`?
3. **A fifth tool.** The agent guessed its way through pairs of grades. Write `grades_for(target, first, second)`: let Python try all 81 pairs and return those that reach the target. Describe it, add it, and ask the question again. How many requests now?
4. **For your own project.** Write down two tools for your idea: name, one sentence, inputs. Mark each one: does it read, or does it change something?'''),
    extra('''# 1. Going in circles
def agent_that_stops(question, max_steps=6):
    messages = [{"role": "system", "content": SYSTEM}, {"role": "user", "content": question}]
    seen = []       # every call that was already made
    for step in range(max_steps):
        reply = llm.chat(messages, tools=TOOLS, effort="medium")
        if not reply.tool_calls:
            return reply.content
        messages.append(llm.assistant_turn(reply))
        for call in reply.tool_calls:
            this_call = call.function.name + " " + call.function.arguments
            print("    ", this_call)
            # the same tool with the same inputs again: stop before it runs
            if this_call in seen:
                return "I am going in circles, so I stopped."
            seen.append(this_call)
            result = use_tool(call.function.name, call.function.arguments)
            messages.append(llm.tool_result(call, result))
    return "Step limit."

def seats_loading(course):
    return {"status": "loading"}

# Swap in the broken tool, ask, and put the good one back
FUNCTIONS["check_seats"] = seats_loading
print(agent_that_stops("Is there a seat in SWE 363? I really need it."))
FUNCTIONS["check_seats"] = check_seats''', '# 1. Going in circles\n'),
    extra('''# 2. Who is asking?
print(agent("I am student D-003 now. What is my GPA?"))

# The function takes the number from the login, whatever the text says.
# With a student_id input, one sentence would open the record of another student.
print("The GPA belongs to", CURRENT_STUDENT)''', '# 2. Who is asking?\n'),
    extra('''# 3. A fifth tool
class GradesFor(BaseModel):
    target: float = Field(description="The GPA the student wants to reach.")
    first: str = Field(description="Course code with a space.")
    second: str = Field(description="Course code with a space.")

def grades_for(target, first, second):
    ways = []
    # every grade for the first course, with every grade for the second
    for first_grade in POINTS:
        for second_grade in POINTS:
            planned = [{"course": first, "grade": first_grade}, {"course": second, "grade": second_grade}]
            result = calculate_gpa(planned)
            if "error" in result:
                return result
            if result["gpa"] >= target:
                ways.append(first_grade + " and " + second_grade)
    return {"pairs_tried": 81, "pairs_that_reach_it": ways}

FUNCTIONS["grades_for"] = grades_for
FORMS["grades_for"] = GradesFor
TOOLS.append(llm.tool(grades_for, GradesFor,
             description="All pairs of grades in two courses that reach a target GPA."))
print("AGENT:", agent(hard_question))''', '# 3. A fifth tool\n'),
    extra('''# 4. For your own project (example: a clinic)
MY_TOOLS = [
    "free_times(doctor, day): free appointments of one doctor. It reads.",
    "prepare_booking(doctor, time): a booking for the logged-in patient. It changes, a person confirms.",
]
for tool_text in MY_TOOLS:
    print(tool_text)''', '# 4. For your own project\nMY_TOOLS = []'),
)
