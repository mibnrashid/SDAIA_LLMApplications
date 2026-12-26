from .common import check, code, extra, files, how_to_use, md, switch
from .lab2a import RULES

META = dict(id='2B', file='Lab_2B', day=2, title='Answers with sources')

CELLS = [
    how_to_use('2B', 'Answers with sources',
               'You put the right rules in front of the model, make it show its source, check that source with code, and build a chat that remembers.', 2, 50),
    switch(),
    files(*RULES, 'data/kfupm/golden_questions.jsonl', 'labs/saved/rule_vectors.json', 'labs/saved/question_vectors.json', 'labs/rules.py', more='''
import sys
sys.path.insert(0, "labs")
from rules import Rules
rules = Rules(llm)          # the search you built in Lab 2A, ready to use
GOLDEN = [json.loads(line) for line in open("data/kfupm/golden_questions.jsonl", encoding="utf-8")]'''),
    md('''*Course demo. Not an official KFUPM service. Check every rule with the registrar.*

## Part 1 · Without the rules'''),
    code('''print(llm.ask("What is the minimum number of credit hours a KFUPM undergraduate must register for in a regular semester? One sentence."))
print("\\nThe rule today:", rules.get("load-registrar.1")["text"])'''),

    md('''## Part 2 · Put the rules in front of it

Three pieces: the sections we found, the question, and clear orders. The answer comes back as a form, so code can read it: was it found, the answer, and the ids of the sections it used.'''),
    code('''from pydantic import BaseModel, Field

class Answer(BaseModel):
    found: bool = Field(description="false if the sections do not contain the answer")
    answer: str
    citations: list[str] = Field(description="ids of the sections you used, for example gpa.1")

SYSTEM = """You answer questions from university students.
Use only the sections below. Do not use anything else you know.
If the sections do not contain the answer, set found to false and say so in one sentence.
Answer in the language of the question, in at most two sentences."""

def make_prompt(question, sections):
    @@ listed = "\\n".join(f'[{s["id"]}] {s["title"]}: {s["text"]}' for s in sections) ||| listed = "\\n".join(s["text"] for s in sections)  # TODO: start each line with the id in brackets and the title: f'[{s["id"]}] {s["title"]}: {s["text"]}'
    return f"<sections>\\n{listed}\\n</sections>\\n\\nQuestion: {question}"

def answer(question, k=4, outdated=False):
    sections = rules.search(question, k=k, outdated=outdated)
    return llm.ask_json(make_prompt(question, sections), Answer, system=SYSTEM), sections

q = "I got a C in MATH 102. Can I take it again to improve my grade?"
a, sections = answer(q)
print(make_prompt(q, sections), "\\n")
print(a)'''),
    check('"[repeat-c.1]" in make_prompt(q, sections) and "repeat-c.1" in a.citations', 'It answers from the rule, and it says which one.',
          'The model can only cite an id it can see. Put [id] and the title at the start of every line.'),

    md('''## Part 3 · A source is a claim. Check it

The model writes the id like it writes every other word. It can write one that does not exist, or one that we never sent. Code can catch both.'''),
    code('''def bad_citations(citations, sections):
    sent = [s["id"] for s in sections]
    @@ return [c for c in citations if c not in sent] ||| return []  # TODO: return a list of every citation that is not in sent

print("the answer above:  ", bad_citations(a.citations, sections))
print("an invented source:", bad_citations(["repeat-c.1", "load-bulletin.9"], sections))'''),
    check('bad_citations(["repeat-c.1", "load-bulletin.9"], sections) == ["load-bulletin.9"]', 'An invented source does not reach the student.',
          'A list with a condition: [c for c in citations if c not in sent]'),
    md('''This check finds an id that does not exist. It cannot find a real id under a sentence that the section does not say. For that, somebody has to read, or a second model has to compare. We do that on Wednesday.'''),

    md('''## Part 4 · The old rule

The minimum load used to be 12. The rule today is 13. Both pages are in our folder, as they are on many real websites. Here is a very normal question, with the old sections still in the search.'''),
    code('''q = "What is the minimum load?"
for k in [3, 6]:
    a, sections = answer(q, k=k, outdated=True)
    print(f"{k} sections:", [s["id"] for s in sections])
    print("  ", a.answer)
    print("   citations:", a.citations, " bad:", bad_citations(a.citations, sections), "\\n")'''),
    md('''Read both answers. With three sections, only the old rule is in the window. With six, both rules are, and the model reports the two numbers together. Every citation is real, every sentence is copied correctly, and a student who reads this still does not know the rule.

No prompt repairs that, because nothing in the text says which rule is old. **We** know it: the file has a line `outdated_sections`. So we remove those sections before the model sees anything.'''),
    code('''everything = rules.search(q, k=43, outdated=True)
@@ current = [s for s in everything if not s["outdated"]] ||| current = everything  # TODO: keep only the sections where s["outdated"] is False
print(len(everything), "sections,", len(current), "after the filter")

a = llm.ask_json(make_prompt(q, current[:3]), Answer, system=SYSTEM)
print(a.answer, a.citations)'''),
    check('len(current) == 41 and "13" in a.answer and "12" not in a.answer', '13, and only 13. The repair was in the data.',
          'Keep a section only if it is not outdated: [s for s in everything if not s["outdated"]]'),

    md('''## Part 5 · "I do not know"

Some questions have no answer in our rules. The search always returns something, so look at **how close** the best section is. These are our 26 questions. For 20 there is a rule, for 6 there is none.'''),
    code('''best = sorted((rules.search(g["question"], k=1)[0]["score"], g["expect"] == "answer", g["question"]) for g in GOLDEN)
for score, has_rule, question in best[:12]:
    print(f"{score:.2f}  {'has a rule' if has_rule else 'NO RULE   '}  {question}")
print("...")

@@ LINE = 0.63 ||| LINE = 0.0  # TODO: choose a number. Below it, the assistant refuses. Look for the gap in the list above
answers_wrongly = sum(score >= LINE and not has_rule for score, has_rule, q in best)
refuses_wrongly = sum(score < LINE and has_rule for score, has_rule, q in best)
print(f"\\nline at {LINE}: answers {answers_wrongly} of 6 without a rule, refuses {refuses_wrongly} of 20 that have one")'''),
    check('answers_wrongly == 0 and refuses_wrongly <= 1', 'On these 26 questions the line separates them. The gap is small, so test it again on yours.',
          'The highest score without a rule is about 0.61, the lowest with a rule about 0.65.'),
    md('''Two kinds of mistake, and you choose between them. Now the complete function: search, line, model, check. If anything is wrong, the student gets an honest sentence instead of a guess.'''),
    code('''SORRY = "I cannot find this in the rules I have. Please ask the registrar."

def adviser(question, show=False):
    sections = rules.search(question, k=4)
    if sections[0]["score"] < LINE:
        return dict(answer=SORRY, citations=[], why="nothing close enough")
    a = llm.ask_json(make_prompt(question, sections), Answer, system=SYSTEM)
    if not a.found:
        return dict(answer=SORRY, citations=[], why="the model did not find it in the sections")
    a.citations = [c.strip("[] ") for c in a.citations]      # sometimes it writes "[gpa.1]" with the brackets
    if not a.citations or bad_citations(a.citations, sections):
        return dict(answer=SORRY, citations=[], why="no good source")
    return dict(answer=a.answer, citations=a.citations, why="")

for q in ["كم أقل عدد ساعات للكوب؟", "How much is the parking fine on campus?", "Can I bring a cat to the dorm if my GPA is 3.9?"]:
    print(q, "\\n  ", adviser(q), "\\n")'''),

    md('''## Part 6 · A chat that remembers

A student writes: *"How many credits can I take in summer?"*, and then: *"and if I am on probation?"*. The second message means nothing alone. The search would look for the wrong thing. So before searching, the model rewrites it into a question that stands on its own.'''),
    code('''REWRITE = "Rewrite the last message as one complete question that can be understood without the conversation. Keep the language. Reply with the question only."

def standalone(message, history):
    if not history:
        return message
    talk = "\\n".join(f"{who}: {text}" for who, text in history)
    @@ return llm.ask(f"<conversation>\\n{talk}\\n</conversation>\\n\\nLast message: {message}", system=REWRITE) ||| return message  # TODO: llm.ask(...) with the conversation (talk) and the last message in the text, and system=REWRITE

history = [("student", "How many credits can I take in summer?"),
           ("assistant", "At most 8 credit hours in good standing. [load-bulletin.3]")]
follow = "and if I am on probation?"
full = standalone(follow, history)
print("as written:", [s["id"] for s in rules.search(follow, k=3)])
print("rewritten: ", full)
print("           ", [s["id"] for s in rules.search(full, k=3)])'''),
    check('"summer" in full.lower() and rules.search(full, k=1)[0]["id"] == "load-bulletin.4"', 'Now the search knows what the student is talking about.',
          'Give the model both: f"<conversation>\\n{talk}\\n</conversation>\\n\\nLast message: {message}" and system=REWRITE'),
    md('''Two kinds of memory now: the **last turns** as text, and **facts** as data. If the student says the GPA once, we keep it in a small dictionary and send it every time. A fact in a dictionary does not get lost when the conversation is cut short.'''),
    code('''from typing import Optional

class Facts(BaseModel):
    gpa: Optional[float] = Field(None, ge=0, le=4, description="The student's own GPA, only if stated in this message.")
    on_probation: Optional[bool] = Field(None, description="Only if stated in this message.")

history, facts = [], {}

def chat(message, keep=4):
    new = llm.ask_json(message, Facts, system="Write down facts the student states about themselves. Leave everything else empty.")
    facts.update({k: v for k, v in new.model_dump().items() if v is not None})
    question = standalone(message, history[-keep:] if keep else [])       # only the last turns
    if facts:
        question += f" (About the student: {facts})"
    reply = adviser(question)
    history.append(("student", message)); history.append(("assistant", reply["answer"]))
    print("STUDENT:  ", message)
    print("SEARCHED: ", question)
    print("ASSISTANT:", reply["answer"], reply["citations"], "\\n")

chat("Hi, my GPA is 3.4. Can I register 21 credits?")
chat("who has to approve that?")
chat("and what is the least I must take?")
print("FACTS KEPT:", facts)'''),
    md('''Look at what was sent to the search each time. If an answer is wrong, this line usually shows why.

## Part 7 · Count

Six questions from the list: is the right section cited, and is a missing rule admitted?'''),
    code('''good = 0
for g in [g for g in GOLDEN if g["id"] in ["Q01", "Q07", "Q17", "Q19", "Q20", "Q25"]]:
    r = adviser(g["question"])
    ok = bool(set(r["citations"]) & set(g["sources"])) if g["expect"] == "answer" else r["answer"] == SORRY
    good += ok
    print("✓" if ok else "✗", g["question"], "\\n   ", r["answer"], r["citations"])
print(f"\\n{good} of 6")
print(llm.usage)'''),

    md('''---
## Extra tasks

1. **Two current rules.** `load-bulletin.2` looks at the GPA of *the last 28 credit hours*, `overload-registrar.2` at the *cumulative* GPA. Both are current. Ask *"My cumulative GPA is 3.1 but my last two semesters were bad. Can I take 21?"* What should a good assistant do when two sources disagree?
2. **A better sorry.** When nothing is found, show the two closest section titles: "I cannot find this. The closest rules are about ...". Is that more helpful, or more confusing?
3. **Forget on purpose.** Call `chat(..., keep=0)` for the follow-up question. Which part breaks, and which part survives because of `facts`?
4. **For your own project.** Replace the sections by five pieces of your own document and ask two questions: one with an answer in the text, one without.'''),
    extra('''# 1. Two current rules
r = adviser("My cumulative GPA is 3.1 but my GPA over the last 28 credits is 2.7. Can I take 21 credits?")
print(r)
print("\\nA good answer shows both rules, says that they differ, and sends the student to the registrar.")
BOTH = SYSTEM + "\\nIf two sections give different conditions, name both with their ids, say that they differ, and send the student to the registrar."
q = "My cumulative GPA is 3.1 but my GPA over the last 28 credits is 2.7. Can I take 21 credits?"
print(llm.ask_json(make_prompt(q, rules.search(q, k=4)), Answer, system=BOTH))''', '# 1. Two current rules\n'),
    extra('''# 2. A better sorry
def kinder(question):
    r = adviser(question)
    if r["answer"] == SORRY:
        near = rules.search(question, k=2)
        r["answer"] += " The closest rules I have are about: " + ", ".join(s["title"].lower() for s in near) + "."
    return r["answer"]

print(kinder("How much is the parking fine on campus?"))
print(kinder("How much do I pay for a late registration?"))''', '# 2. A better sorry\n'),
    extra('''# 3. Forget on purpose
history, facts = [], {}
chat("My GPA is 3.4. How many credits can I take in summer?")
chat("and in a regular semester?", keep=0)
print("The GPA survived in facts. The topic of the conversation did not.")''', '# 3. Forget on purpose\n'),
    extra('''# 4. For your own project (example: a shop)
MINE = [dict(id="returns.1", title="Returns", text="Unused products can be returned within 14 days with the receipt."),
        dict(id="returns.2", title="Opened software", text="Opened software cannot be returned."),
        dict(id="delivery.1", title="Delivery", text="Delivery inside Riyadh takes two days and costs 25 riyals.")]
for q in ["I opened the game yesterday, can I bring it back?", "Do you deliver to Jeddah?"]:
    print(q, "\\n  ", llm.ask_json(make_prompt(q, MINE), Answer, system=SYSTEM.replace("university students", "customers of a shop")))
# Look at the language too. The second reply came back in German when we ran this. If yours does, write "Answer in English." in the system message.''', '# 4. For your own project\n'),
]
