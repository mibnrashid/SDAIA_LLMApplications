"""agent.py: the four tools and the loop you built in Lab 3A, ready to use in Labs 3B, 4A and 4B.

    from agent import make_tools, run_agent
    tools = make_tools(rules, student="D-001")       # the app says who is logged in, never the model
    result = run_agent(llm, "Is SWE 363 full?", tools)
    result["answer"], result["steps"]

Seats, courses, grades and students are INVENTED for the course.
Course demo. Not an official KFUPM service. Check every rule with the registrar.
"""
import json
from typing import Literal

from pydantic import BaseModel, Field, ValidationError

POINTS = {"A+": 4.0, "A": 3.75, "B+": 3.5, "B": 3.0, "C+": 2.5, "C": 2.0, "D+": 1.5, "D": 1.0, "F": 0.0}   # rule gpa.1

SYSTEM = """You help KFUPM students. Course demo, not an official service.
Rules come from search_rules, seats from check_seats, every GPA number from calculate_gpa. Never answer these from memory.
Write the id of each rule you used in square brackets, for example [gpa.1].
You cannot register anybody and you cannot send a petition. draft_petition only prepares a text, and the student decides.
If a tool reports a problem, tell the student what it is and what they can do.
Answer in at most four short sentences, in the language of the question."""


class SearchRules(BaseModel):
    question: str = Field(description="One complete question about a rule, in the student's words.")


class CheckSeats(BaseModel):
    course: str = Field(description="Course code with a space, for example SWE 363.")


class PlannedCourse(BaseModel):
    course: str = Field(description="Course code with a space, for example SWE 363.")
    grade: Literal["A+", "A", "B+", "B", "C+", "C", "D+", "D", "F"] = Field(description="The grade the student expects.")


class CalculateGPA(BaseModel):
    planned: list[PlannedCourse] = Field(description="Courses to add to the student's grades. Empty list: the GPA today.")


class DraftPetition(BaseModel):
    kind: Literal["closed_section", "overload", "missing_prerequisite"]
    course: str = Field(description="Course code with a space, or an empty text if the petition is not about one course.")
    reason: str = Field(description="The reason in the student's own words. Do not add reasons.")


def load(name):
    return json.load(open(f"data/kfupm/{name}.json", encoding="utf-8"))[name]


def find_course(code):
    """The course, or an error that says what to try instead."""
    courses = {c["code"]: c for c in load("courses")}
    code = code.strip().upper()
    if code in courses:
        return courses[code], None
    return None, f"There is no course {code}. We have: " + ", ".join(f"{c} {courses[c]['title']}" for c in courses) + "."


def make_tools(rules, student="D-001", drafts=None):
    """The tools for one logged-in student. `student` comes from the app, so it is not an argument of any tool."""
    me = next(s for s in load("students") if s["id"] == student)
    drafts = drafts if drafts is not None else []

    def search_rules(question):
        return [dict(id=s["id"], title=s["title"], text=s["text"]) for s in rules.search(question, k=3)]

    def check_seats(course):
        found, error = find_course(course)
        if error:
            return dict(error=error)
        return dict(course=found["code"], title=found["title"], credits=found["credits"], sections=[
            dict(section=s["section"], time=s["time"], seats_left=s["capacity"] - s["enrolled"]) for s in found["sections"]])

    def calculate_gpa(planned):
        done = [(g["course"], g["grade"]) for g in me["grades"]] + [(p["course"], p["grade"]) for p in planned]
        points = credits = 0
        for code, grade in done:
            course, error = find_course(code)
            if error:
                return dict(error=error)
            points += course["credits"] * POINTS[grade]
            credits += course["credits"]
        return dict(gpa=round(points / credits, 2), credits_counted=credits, courses=[" ".join(c) for c in done])

    def draft_petition(kind, course, reason):
        if course:
            found, error = find_course(course)
            if error:
                return dict(error=error)
        drafts.append(dict(number=len(drafts) + 1, student=student, kind=kind, course=course, reason=reason, status="draft"))
        return dict(drafts[-1], note="Prepared, NOT sent. The student must read it and press Send.")

    return {f.__name__: dict(run=f, arguments=a, description=d) for f, a, d in [
        (search_rules, SearchRules, "Find the KFUPM rules that fit a question: load, GPA, exams, petitions, dropping, honors. Returns three rules with ids. Knows nothing about seats or about this student."),
        (check_seats, CheckSeats, "The sections of one course with their times and the number of free seats right now."),
        (calculate_gpa, CalculateGPA, "The exact GPA of the logged-in student, today or with planned courses added. Knows the student's grades."),
        (draft_petition, DraftPetition, "Prepare the text of a petition for the logged-in student. It is not sent. Use it only when the student asks for a petition."),
    ]}


def send_petition(drafts, number, student_says):
    """The app runs this when the student presses a button. The model cannot call it: it is not in the tools."""
    draft = next((d for d in drafts if d["number"] == number), None)
    if draft is None:
        return "There is no such draft."
    if student_says.strip().lower() != "yes":
        return "Not sent."
    draft["status"] = "sent"
    return f"Petition {number} sent (in this demo it goes nowhere)."


def use_tool(tools, name, arguments):
    """Run one tool call. A problem becomes an answer the model can read, not a crash."""
    if name not in tools:
        return dict(error=f"There is no tool {name}. Tools: {', '.join(tools)}.")
    try:
        checked = tools[name]["arguments"].model_validate_json(arguments or "{}")
    except ValidationError as err:
        return dict(error="Wrong arguments: " + "; ".join(f"{e['loc'][-1] if e['loc'] else 'all'}: {e['msg']}" for e in err.errors()))
    return tools[name]["run"](**checked.model_dump())


def run_agent(llm, question, tools, system=SYSTEM, max_steps=6, history=(), show=False, effort="medium"):
    """Reason, act, observe, repeat. Stops when the model answers, repeats itself, or reaches the limit."""
    menu = [llm.tool(t["run"], t["arguments"], name=name, description=t["description"]) for name, t in tools.items()]
    messages = [{"role": "system", "content": system}, *history, {"role": "user", "content": question}]
    steps, first, done = [], len(llm.usage.log), set()

    def finish(answer, stopped):
        log = llm.usage.log[first:]
        return dict(answer=answer, steps=steps, stopped=stopped, calls=len(log), tokens_in=sum(c["tokens_in"] for c in log),
                    tokens_out=sum(c["tokens_out"] for c in log), seconds=round(sum(c["seconds"] for c in log), 1), messages=messages)

    for _ in range(max_steps):
        reply = llm.chat(messages, tools=menu, effort=effort)
        if not reply.tool_calls:
            return finish((reply.content or "").strip(), "finished")
        messages.append(llm.assistant_turn(reply))
        for call in reply.tool_calls:
            name, arguments = call.function.name, call.function.arguments
            result = use_tool(tools, name, arguments)
            messages.append(llm.tool_result(call, result))
            try:
                asked_for = json.loads(arguments or "{}")
            except json.JSONDecodeError:                      # a tool call that was cut off is no valid JSON
                asked_for = dict(text=arguments)
            steps.append(dict(tool=name, arguments=asked_for, result=result))
            if show:
                print(f"  {len(steps)}. {name}({arguments}) -> {json.dumps(result, ensure_ascii=False)[:160]}")
        asked = json.dumps([[c.function.name, c.function.arguments] for c in reply.tool_calls])
        if asked in done:
            return finish("I am going in circles, so I stopped. Please ask the registrar.", "repeated")
        done.add(asked)
    return finish("I could not finish this in the steps I have. Please ask the registrar.", "step limit")
