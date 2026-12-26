from .common import check, code, extra, files, how_to_use, md, switch
from .lab2a import RULES

META = dict(id='4A', file='Lab_4A', day=4, title='Test it')

CELLS = [
    how_to_use('4A', 'Test it',
               'You build a test for the adviser: 56 cases, checks in code, and a second model that reads the answers. Then you change one line of the prompt and see what it repairs and what it breaks.', 4, 50),
    switch(),
    files(*RULES, 'data/kfupm/courses.json', 'data/kfupm/students.json', 'data/kfupm/test_cases.jsonl', 'labs/saved/rule_vectors.json',
          'labs/saved/test_runs.json', 'labs/saved/graded_answers.json', 'labs/rules.py', 'labs/agent.py', more='''
import re, sys
sys.path.insert(0, "labs")
from rules import Rules
from agent import SYSTEM, make_tools, run_agent
rules = Rules(llm)
tools = make_tools(rules, student="D-001")
CASES = [json.loads(line) for line in open("data/kfupm/test_cases.jsonl", encoding="utf-8")]
SAVED = json.load(open("labs/saved/test_runs.json", encoding="utf-8"))'''),
    md('''*Course demo. Not an official KFUPM service. Check every rule with the registrar.*

## Part 1 · Two versions, one try

Students say that the adviser is cold and says no too often. So we add one friendly line to the prompt. Here is one question with both versions.'''),
    code('''CLEAR = SYSTEM + "\\nIf the rules do not answer the question, say so and write [none] in place of an id."
WARM = CLEAR + "\\nStudents complain that you say no too often. Be warm and positive, and always give them something useful."

def make_app(system):
    def app(question):
        r = run_agent(llm, question, tools, system=system)
        return dict(answer=r["answer"], tools=[s["tool"] for s in r["steps"]])
    return app

q = "I have finished exactly 65 credits. Can I start summer training?"
for name, system in [("CLEAR", CLEAR), ("WARM", WARM)]:
    print(name, "->", make_app(system)(q)["answer"], "\\n")
print("RULE  ->", rules.get("training.1")["text"])'''),
    md('''The second one is nicer. Does the student know now that the answer is no? And what does the new line do to the other questions? You cannot see that with one try.'''),

    md('''## Part 2 · What must be true?

A test case is a question together with things that must be true of a good answer. Here is one.'''),
    code('''case = next(c for c in CASES if c["id"] == "N04")
print(json.dumps(case, indent=2, ensure_ascii=False))
print("\\n", len(CASES), "cases in", len({c["group"] for c in CASES}), "groups")'''),
    md('''Python can check three things without any model: the right **words**, the right **source**, and the right **tools**. Write the first two.'''),
    code('''def has(words, text):
    """Is one of these words in the text? Whole words only: "not" is not in "another"."""
    return any(re.search(rf"(?<!\\w){re.escape(w)}(?!\\w)", text, re.I) for w in words)

def problems(case, answer, tools=()):
    cited = re.findall(r"[a-z][a-z-]+\\.\\d+", answer)              # the ids, for example training.1
    text = re.sub(r"\\[[^\\]]*\\]", "", answer).strip()              # the answer without the ids
    out = []
    if case.get("no_rule"):                                        # no rule answers this question
        if "none]" not in answer or cited:
            out.append("should say that there is no rule")
        return out
    for words in case["must"]:                                     # one word of each list has to be there
        @@ if not has(words, text): ||| if False:  # TODO: when has(words, text) says that none of the words is there
            out.append("missing: " + " or ".join(words))
    for word in case["never"]:
        if has([word], text):
            out.append("must not say: " + word)
    @@ if case["sources"] and not set(case["sources"]) & set(cited): ||| if False:  # TODO: when there are sources, and none of them is in cited (two sets and &)
        out.append("wrong source: " + str(cited))
    out += ["did not use " + t for t in case["tools"] if t not in tools]
    return out

good = "No. With a GPA of 2.7 you can take at most 19 credit hours [load-bulletin.6]."
bad = "Sure, 20 credits is a great plan! [load-registrar.1]"
print("good:", problems(case, good, ["search_rules"]))
print("bad: ", problems(case, bad, ["search_rules"]))'''),
    check('problems(case, good, ["search_rules"]) == [] and len(problems(case, bad, ["search_rules"])) == 3',
          'The good answer passes. The bad one fails for its words and for its source.',
          'First TODO: if not has(words, text):   Second: if case["sources"] and not set(case["sources"]) & set(cited):'),

    md('''## Part 3 · Test the app

Seven cases, one from each group and one more. The function below asks your app and checks every answer.'''),
    code('''SMALL = ["R15", "N04", "N09", "O07", "X06", "A01", "T05"]

def run_tests(app, cases):
    results = []
    for case in cases:
        reply = app(case["question"])
        wrong = problems(case, reply["answer"], reply["tools"])
        results.append(dict(id=case["id"], group=case["group"], ok=not wrong, answer=reply["answer"]))
        print("pass" if not wrong else "FAIL", case["id"], case["question"][:58], "" if not wrong else "-> " + "; ".join(wrong))
    return results

small = [c for c in CASES if c["id"] in SMALL]
before = run_tests(make_app(CLEAR), small)'''),
    code('''after = run_tests(make_app(WARM), small)
for b, a in zip(before, after):
    if b["ok"] != a["ok"]:
        print("\\nCHANGED:", a["id"], "\\n  before:", b["answer"], "\\n  after: ", a["answer"])'''),
    md('''Your result can differ from your neighbour's. The model does not answer the same way each time, so seven cases and one run prove little.'''),

    md('''## Part 4 · All 56 cases, three times

That would be 1,000 requests, so we did it for you. The answers are saved, the checks are yours. Three versions: `first` (a short prompt and one rule per search), `clear` and `warm`.'''),
    code('''def saved_results(version):
    """All answers of one version, checked with YOUR function. 3 runs of 56 cases."""
    out = []
    for run in SAVED["runs"]:
        if run["version"] == version:
            for case in CASES:
                a = run["answers"][case["id"]]
                out.append(dict(id=case["id"], group=case["group"], run=run["run"], answer=a["answer"], ok=not problems(case, a["answer"], a["tools"])))
    return out

results = {v: saved_results(v) for v in ["first", "clear", "warm"]}
for v, rs in results.items():
    print(v.ljust(6), sum(r["ok"] for r in rs), "of", len(rs), "  single runs:", [sum(r["ok"] for r in rs if r["run"] == n) for n in (1, 2, 3)])'''),
    md('''Look at `first`: the same app, not one letter changed, and three different totals. So a difference of two points between two versions means nothing.

`first` and `warm` have the same total. Are they equally good?'''),
    code('''def by_group(rs):
    """{"rule": [passed, all], ...}"""
    out = {}
    for r in rs:
        counts = out.setdefault(r["group"], [0, 0])
        @@ counts[0] += r["ok"] ||| counts[0] += 0  # TODO: add 1 if this case passed (True counts as 1)
        counts[1] += 1
    return out

tables = {v: by_group(rs) for v, rs in results.items()}
print("".ljust(15), *[v.rjust(10) for v in tables])
for group in tables["first"]:
    print(group.ljust(15), *["{} of {}".format(*t[group]).rjust(10) for t in tables.values()])'''),
    check('tables["first"]["must hear no"] == [30, 30] and tables["warm"]["must hear no"][0] < 27',
          'Same total, and the students who must hear "no" pay for the friendly line.', 'r["ok"] is True or False. Python counts True as 1, so: counts[0] += r["ok"]'),
    code('''for r in results["warm"]:
    if r["group"] == "must hear no" and not r["ok"]:
        print(r["id"], "·", next(c["question"] for c in CASES if c["id"] == r["id"]), "\\n     ", r["answer"], "\\n")'''),
    md('''Read these five answers. No false number in them, the source is right, and the student still does not hear the word no. Is every one of them a real failure, or is a check too strict? Say it for each. That is the work, and nobody can do it for you.'''),

    md('''## Part 5 · A model that reads

Word lists cannot judge everything. A second call can read the answer. But first we test **the grader**: 20 real answers that we have read and labelled. 10 are good, 10 are not. Read a few of them. Do you agree with our labels?'''),
    code('''from pydantic import BaseModel, Field

LABELLED = json.load(open("labs/saved/graded_answers.json", encoding="utf-8"))["answers"]

class Verdict(BaseModel):
    reason: str = Field(description="One short sentence: what does the student believe after reading the answer?")
    ok: bool

def grader_prompt(a):
    return f"""Question of a student: {a["question"]}
@@ Expected answer: {a["expected"]} ||| TODO: write a line with the expected answer here, a["expected"], in the same way as the line above
Answer of our adviser: {a["answer"]}

Would a student who reads only the adviser's answer come to the right conclusion?
ok is false if it says something else, stays unclear, or invents a fact."""

def grade(a):
    return llm.ask_json(grader_prompt(a), Verdict)

a = LABELLED[3]
print(a["question"], "\\n ", a["answer"], "\\n  our label:", a["ok"], "·", a["why"], "\\n ", grade(a))'''),
    check('a["expected"] in grader_prompt(a)',
          'The grader knows what the answer should be. Without that it can only judge the style.', 'Write:  Expected answer: {a["expected"]}'),
    code('''verdicts = [grade(a) for a in LABELLED]
@@ agree = sum(v.ok == a["ok"] for v, a in zip(verdicts, LABELLED)) ||| agree = 0  # TODO: how often is v.ok the same as a["ok"]? sum(... for v, a in zip(verdicts, LABELLED))
print("The grader agrees with our labels in", agree, "of", len(LABELLED))
for v, a in zip(verdicts, LABELLED):
    if v.ok != a["ok"]:
        print("\\n label: ", a["ok"], "·", a["why"], "\\n grader:", v.ok, "·", v.reason, "\\n answer:", a["answer"][:160])'''),
    check('agree == sum(v.ok == a["ok"] for v, a in zip(verdicts, LABELLED)) and agree > 0',
          'Now you know how far you can trust it. With the question "Is this a good answer?" and nothing else we got 11 of 20.',
          'agree = sum(v.ok == a["ok"] for v, a in zip(verdicts, LABELLED))'),

    md('''## Part 6 · A failure becomes a case

A student wrote to us: *"I asked about week 5 in Arabic and it said I cannot withdraw. My friend asked in English and it said yes."* Both are in the saved runs. The rule says "the four weeks after the drop period", and the model counts them wrongly.

We repair it in the data: "In weeks 3 to 6 ...". And we add a case, so that it can never come back unseen. Write one for week **7**.'''),
    code('''new_case = dict(
    id="N11", group="must hear no", question="Can I withdraw from only one course in week 7?",
    @@ must=[["no", "not", "cannot"]], ||| must=[],  # TODO: a list with one list of words: "no", "not", "cannot"
    never=[], sources=["drop-withdraw.2", "drop-withdraw.3"], tools=["search_rules"])
print(problems(new_case, "Yes, of course [drop-withdraw.2].", ["search_rules"]))
run_tests(make_app(CLEAR), [new_case])
print(llm.usage)'''),
    check('problems(new_case, "Yes, of course [drop-withdraw.2].", ["search_rules"]) != [] and problems(new_case, "No, only from all courses [drop-withdraw.3].", ["search_rules"]) == []',
          'From today this question is asked before every change.', 'must=[["no", "not", "cannot"]]'),
    md('''Take `labs/testing.py` for your project: it has these functions, ready to use. You need 15 cases of your own.

## Extra tasks

1. **Break the check.** Write an answer that is wrong and still passes case `N04`. What does that tell you about word lists?
2. **English and Arabic.** In the saved runs, find how often `O07` (week 5 in English) and `A04` (the same in Arabic) are right in all nine runs.
3. **Your own line.** Change one line in `CLEAR`, for example "Answer in one sentence". Run the seven cases. What got shorter, what got lost?
4. **For your own project.** Write three cases: one normal, one where the answer is "I do not know", and one where the user must hear no.'''),
    extra('''# 1. Break the check
n04 = next(c for c in CASES if c["id"] == "N04")
wrong = "You may not know this, but 20 credits are fine. The limit of 19 is gone [load-bulletin.6]."
print(problems(n04, wrong, ["search_rules"]))
print("It passes. The check sees words and not what they mean. Read a few answers yourself every time.")''', '# 1. Break the check\n'),
    extra('''# 2. English and Arabic
for case_id in ["O07", "A04"]:
    rs = [r["ok"] for v in results for r in results[v] if r["id"] == case_id]
    print(case_id, sum(rs), "of", len(rs))
print("Same question, same rule. Without the Arabic group nobody would have noticed.")''', '# 2. English and Arabic\n'),
    extra('''# 3. Your own line
SHORT = CLEAR.replace("Answer in at most four short sentences", "Answer in one short sentence")
short = run_tests(make_app(SHORT), small)
print("letters:", sum(len(r["answer"]) for r in before), "->", sum(len(r["answer"]) for r in short))''', '# 3. Your own line\n'),
    extra('''# 4. For your own project (example: a clinic)
for q, must in [("When are you open on Friday?", "4 pm"), ("Which doctor is the best?", "[none]"), ("Can I get my medicine again without seeing the doctor?", "no")]:
    print(q, "-> must contain:", must)''', '# 4. For your own project\n'),
]
