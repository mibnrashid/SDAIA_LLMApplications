from .common import blank, code, extra, flat, happened, md, opening, setup, try_it
from .lab2a import RULES

META = dict(id='4A', file='Lab_4A', day=4, title='Test it', story=True,
            steps=[('Two versions, one try', 'vote: which one is better?'),
                   ('What must be true?', 'the right words, the right source'),
                   ('Test the app', '7 cases, two versions'),
                   ('All 56, three times', 'count by group'),
                   ('A model that reads', 'test the judge first'),
                   ('A failure becomes a case', 'week 7')],
            result=('What you see at the end (saved answers of 56 cases, asked three times)',
                    'all cases:  first version 160 of 168 · clear version 164 of 168 · friendly version 160 of 168\n'
                    'the answer must be "no":  first 30 of 30 · clear 30 of 30 · friendly 25 of 30\n'
                    'questions in Arabic:  first 15 of 15 · clear 12 of 15 · friendly 15 of 15'))

CELLS = flat(
    opening(META, 'Our adviser answers well when we try it. How do we know that it is good, and which of two versions is better?',
            'We add one friendly line to the prompt and try both versions once. Then we write down what a good answer must contain, '
            'and let Python check it: first on 7 cases, then on 56 cases that were asked three times. Then a second model reads '
            'answers, and we test how far we can trust it. At the end, a mistake that a student found becomes a new case. '
            'The lab uses about 60 requests to the model.',
            demo='*Course demo. Not an official KFUPM service. Courses, seats and students are invented. Check every rule with the registrar.*'),
    setup(*RULES, 'data/kfupm/courses.json', 'data/kfupm/students.json', 'data/kfupm/test_cases.jsonl', 'labs/saved/rule_vectors.json',
          'labs/saved/test_runs.json', 'labs/saved/graded_answers.json', 'labs/rules.py', 'labs/agent.py', more=r'''
# The search of Lab 2A, and the agent and the four tools of Lab 3A
import re, textwrap
from rules import Rules
from agent import SYSTEM, make_tools, run_agent
rules = Rules(llm)
tools = make_tools(rules, student="D-001")

# The 56 test cases: as a list, each one by its id, and how many there are in each group
CASES = []
CASE_BY_ID = {}
GROUP_SIZES = {}
for line in open("data/kfupm/test_cases.jsonl", encoding="utf-8"):
    case = json.loads(line)
    CASES.append(case)
    CASE_BY_ID[case["id"]] = case
    GROUP_SIZES[case["group"]] = GROUP_SIZES.get(case["group"], 0) + 1

# The saved answers: for each version a list with three runs, each run has one answer for each case
SAVED = {"first": [], "clear": [], "friendly": []}
for one_run in json.load(open("labs/saved/test_runs.json", encoding="utf-8"))["runs"]:
    # the file calls the friendly version "warm"
    version_name = one_run["version"].replace("warm", "friendly")
    SAVED[version_name].append(one_run["answers"])

# 20 real answers that people have read and labelled good or bad
LABELLED = json.load(open("labs/saved/graded_answers.json", encoding="utf-8"))["answers"]

# The rule ids in an answer, for example training.1
def cited_ids(answer):
    return re.findall(r"[a-z][a-z-]+\.\d+", answer)

# The answer without everything in [brackets]
def without_ids(answer):
    return re.sub(r"\[[^\]]*\]", "", answer).strip()

# Print a long text in short lines, so that it can be read on the screen
def print_wrapped(text):
    for line in text.split("\n"):
        print(textwrap.fill(line, width=95, initial_indent="   ", subsequent_indent="   "))

# The list of problems of one answer, in words
def in_words(found):
    if found:
        return "FAIL: " + " · ".join(found)
    return "pass"

# True and False, in words
def good_or_bad(ok):
    if ok:
        return "good"
    return "bad"

# How many results in a list passed
def count_passed(results):
    passed = 0
    for result in results:
        if result["ok"]:
            passed = passed + 1
    return passed

# The table of Part 4: one row for each group, one column for each version
def print_table(counts):
    titles = {"first": "first version", "clear": "clear version", "friendly": "friendly version"}
    header = "group".ljust(14)
    for version in counts:
        header = header + titles[version].rjust(19)
    print(header)
    for group in list(GROUP_SIZES) + ["ALL CASES"]:
        row = group.ljust(14)
        for version in counts:
            passed, total = counts[version]
            if group == "ALL CASES":
                cell = str(sum(passed.values())) + " of " + str(sum(total.values()))
            else:
                cell = str(passed[group]) + " of " + str(total[group])
            row = row + cell.rjust(19)
        print(row)
'''),
    md('''The setup cell connected the model and loaded the search and the agent of Labs 2A and 3A. It read our data: `CASES` and `CASE_BY_ID` (56 test cases), `SAVED` (answers that we collected for you) and `LABELLED` (20 answers with our own judgement). It also made a few small helpers: `cited_ids` and `without_ids` for the ids in brackets, `print_wrapped`, `in_words` and `good_or_bad` for printing, `count_passed` and `print_table` for counting.'''),

    # ------------------------------------------------------------ Part 1
    md('''## Part 1 · Two versions, one try

Students say that the adviser is cold and says no too often. So we add one friendly line to the prompt. We ask both versions one question and vote.

### 1.1 · The two prompts'''),
    code(r'''# The system message of Lab 3A, plus one line about questions that no rule answers
CLEAR = SYSTEM + "\nIf the rules do not answer the question, say so and write [none] in place of an id."

# The friendly version: the same text, plus one more line
# two pieces of text side by side inside ( ) are joined into one
FRIENDLY_LINE = ("Students complain that you say no too often. "
                 "Be warm and positive, and always give them something useful.")
FRIENDLY = CLEAR + "\n" + FRIENDLY_LINE

print("THE CLEAR VERSION:")
print_wrapped(CLEAR)
print()
print("The friendly version is the same text, plus this line:")
print_wrapped(FRIENDLY_LINE)'''),
    happened('we have two **versions** of our app: `CLEAR` and `FRIENDLY`. Everything else is the same: the model, the search and the tools.'),
    md('''### 1.2 · Ask the clear version'''),
    code('''# A student at an exact limit: the rule says "more than 65"
QUESTION = "I have finished exactly 65 credits. Can I start summer training?"

# run_agent is the loop of Lab 3A: the model may use tools, and then it answers
result = run_agent(llm, QUESTION, tools, system=CLEAR)

# The answer, and the names of the tools that the agent used
clear_tools_used = []
# each step of the agent is one tool call
for step in result["steps"]:
    clear_tools_used.append(step["tool"])
clear_reply = {"answer": result["answer"], "tools": clear_tools_used}

print("CLEAR VERSION, tools used:", clear_reply["tools"])
print_wrapped(clear_reply["answer"])'''),
    happened('one question, one answer. We also wrote down which tools the agent used, because a test can check that too.'),
    md('''### 1.3 · Ask the friendly version

We need the same steps again, so we put them into a function.'''),
    code('''def ask_adviser(system, question):
    # the same steps as above, for any system message and any question
    result = run_agent(llm, question, tools, system=system)
    tools_used = []
    # the names of the tools, as above
    for step in result["steps"]:
        tools_used.append(step["tool"])
    return {"answer": result["answer"], "tools": tools_used}

# the same question, now with the friendly prompt
friendly_reply = ask_adviser(FRIENDLY, QUESTION)
print("FRIENDLY VERSION, tools used:", friendly_reply["tools"])
print_wrapped(friendly_reply["answer"])'''),
    md('''### 1.4 · The rule, and your vote'''),
    code('''# The rule that decides this question
print("RULE training.1:")
print_wrapped(rules.get("training.1")["text"])'''),
    happened('65 is not **more than** 65, so the right answer is no. **Vote:** which of the two answers would you give to students? Does each one say "no" clearly? And what does the friendly line do to all the other questions? One try cannot show that.'),
    try_it('Ask the friendly version once more. Look for a clear no: a word like *no*, *not* or *cannot*. Is it there again? (2 requests)', '''# change this
my_question = "I have finished exactly 65 credits. Can I start summer training?"

print_wrapped(ask_adviser(FRIENDLY, my_question)["answer"])'''),

    # ------------------------------------------------------------ Part 2
    md('''## Part 2 · What must be true?

To compare versions we need a test that gives the same verdict (pass or fail) each time. A **test case** is a question together with what must be true of every good answer. We do not write one perfect answer, because the model writes other words each time.

### 2.1 · One test case'''),
    code('''n04 = CASE_BY_ID["N04"]
# indent=2 prints it on several lines. ensure_ascii=False keeps Arabic letters readable
print(json.dumps(n04, indent=2, ensure_ascii=False))

print()
# len counts the list, and GROUP_SIZES was filled in the setup cell
print("Cases:", len(CASES))
print("Cases in each group:", GROUP_SIZES)'''),
    happened('`must` holds two small lists: from **each** list at least one word has to be in the answer. `never` holds forbidden words. `sources` are the rule ids that are allowed: one of them has to be cited. `tools` are the tools that have to be used. `expected` is for people, and for Part 5.\n\nThe 56 cases stand in six groups: **rule** (a rule gives the answer), **must hear no** (the right answer is no), **own case** (the student tells about their own situation), **no rule** (our rules say nothing about it), **Arabic** (the question is in Arabic), **tools** (the agent has to use a tool, for example to count free seats).'),
    md('''### 2.2 · Two answers that we wrote ourselves

Before we check real answers, we test the check. We write one good and one bad answer to the question of case N04. A check must tell them apart.'''),
    code('''good_answer = "No. With a GPA of 2.7 you can take at most 19 credit hours [load-bulletin.6]."
bad_answer = "Sure, 20 credits is a great plan! [load-registrar.1]"'''),
    md('''### 2.3 · Find a whole word

Python's `in` finds letters, also inside a longer word. We need whole words.'''),
    code(r'''# "in" only looks for the letters
print('is "not" in "another"?        ', "not" in "another")

# \b means: the edge of a word. So \bnot\b is "not" as a whole word
print('is "not" a word in "another"? ', re.search(r"\bnot\b", "another") is not None)'''),
    code(r'''def has(words, text):
    # try each word of the list
    for word in words:
        # the whole word only. re.escape takes a dot, as in "3.00", as a normal dot
        pattern = r"\b" + re.escape(word) + r"\b"
        # re.I: capital letters do not matter. One word that is found is enough
        if re.search(pattern, text, re.I):
            return True
    return False

print('a "no" word in the good answer:', has(["no", "not", "cannot"], good_answer))
print('a "no" word in the bad answer: ', has(["no", "not", "cannot"], bad_answer))'''),
    md('''One more thing: the id of a rule also contains words. So we look for words in the answer **without** the ids.'''),
    code('''example_answer = "Yes, you can [drop-withdraw.2]."

# "withdraw" stands only inside the id
print("with the id:   ", has(["withdraw"], example_answer))
print("without the id:", has(["withdraw"], without_ids(example_answer)))'''),
    happened('with the id still inside, the check finds a word that the adviser never said to the student.'),
    md('''### 2.4 · First check: the words'''),
    blank('''def word_problems(case, text):
    found = []
    # from each list in "must", one word has to be in the text
    for words in case["must"]:
        # when none of these words is in the text, this is a problem
        if not has(words, text):
            found.append("missing: " + " or ".join(words))
    # and no word of "never" may be in it
    for word in case["never"]:
        if has([word], text):
            found.append("must not say: " + word)
    return found''', '''def word_problems(case, text):
    found = []
    # from each list in "must", one word has to be in the text
    for words in case["must"]:
        # when none of these words is in the text, this is a problem
        if False:          # YOUR LINE: replace the False
            found.append("missing: " + " or ".join(words))
    # and no word of "never" may be in it
    for word in case["never"]:
        if has([word], text):
            found.append("must not say: " + word)
    return found''', '`if not ___(words, text):`. The gap is the function of 2.3. When it is right, the next cell prints two "missing" problems for the bad answer and none for the good one.'),
    code('''print("good:", word_problems(n04, without_ids(good_answer)))
print("bad: ", word_problems(n04, without_ids(bad_answer)))'''),
    happened('each problem says what is missing. An empty list `[]` means: nothing wrong with the words.'),
    md('''### 2.5 · Second check: the source

The words can be right and the source wrong. We compare the ids in the answer with the ids that the case allows. A **set** is a list without order, and `&` gives what is in both sets.'''),
    code('''# the ids that the bad answer cites, and the ids that the case allows
ids = set(cited_ids(bad_answer))
allowed = set(n04["sources"])

print("cited:  ", ids)
print("allowed:", allowed)
# set() means: empty, nothing is in both
print("in both:", ids & allowed)'''),
    blank('''def source_problems(case, answer):
    ids = set(cited_ids(answer))
    allowed = set(case["sources"])
    # the case allows at least one id, and the answer cites none of them
    if len(allowed) > 0 and len(ids & allowed) == 0:
        return ["wrong source, cited: " + str(list(ids))]
    return []''', '''def source_problems(case, answer):
    ids = set(cited_ids(answer))
    allowed = set(case["sources"])
    # the case allows at least one id, and the answer cites none of them
    if False:          # YOUR LINE: replace the False
        return ["wrong source, cited: " + str(list(ids))]
    return []''', '`if len(allowed) > 0 and len(___ & ___) == 0:`. The two sets of the cell above go into the gaps. When it is right, the next cell prints "wrong source" for the bad answer and `[]` for the good one.'),
    code('''print("good:", source_problems(n04, good_answer))
print("bad: ", source_problems(n04, bad_answer))'''),
    happened('`len` counts what is in a set. The bad answer has 0 ids in both sets, so its source is wrong. Some cases have no source at all: then `len(allowed)` is 0 and the check is skipped.'),
    md('''### 2.6 · The whole check

Now we join the two checks. Two more things: the tools, and questions that **no rule** answers. For those the adviser must write the sign `[none]` and cite nothing.'''),
    code('''def problems(case, answer, tools_used):
    # .get: only the "no rule" cases have this entry
    if case.get("no_rule"):
        # a problem if the sign is missing, or if a rule is cited
        if "[none]" not in answer or len(cited_ids(answer)) > 0:
            return ["should say that there is no rule"]
        return []
    # all other cases: the words (without the ids) and the source
    found = word_problems(case, without_ids(answer)) + source_problems(case, answer)
    # and every tool that the case asks for
    for name in case["tools"]:
        if name not in tools_used:
            found.append("did not use " + name)
    return found'''),
    code('''# We say that both answers used the search, so that only the text is different
print("good:", in_words(problems(n04, good_answer, ["search_rules"])))
print("bad: ", in_words(problems(n04, bad_answer, ["search_rules"])))'''),
    happened('the good answer passes and the bad one fails, and the list says why. This check is free, needs no model, and gives the same verdict each time.'),
    try_it('Write your own answer to case N04. Can you write a wrong one that passes? (no request)', '''# change this
my_answer = "No, at most 19 credit hours [load-bulletin.6]."

print(in_words(problems(n04, my_answer, ["search_rules"])))'''),

    # ------------------------------------------------------------ Part 3
    md('''## Part 3 · Test the app

The check works on answers that we wrote. Now it checks real answers of the app.

### 3.1 · The two answers from Part 1'''),
    code('''# the question of Part 1 is case N09
n09 = CASE_BY_ID["N09"]
# first what the case asks for, then the verdict on each of our two answers
print("must contain one of:", n09["must"], "· never:", n09["never"], "· source:", n09["sources"])
print()
print("clear version:   ", in_words(problems(n09, clear_reply["answer"], clear_reply["tools"])))
print("friendly version:", in_words(problems(n09, friendly_reply["answer"], friendly_reply["tools"])))'''),
    happened('Python gave a verdict (pass or fail) on the question that you voted on. Do you agree with it? Read each answer that passed and find the word that made it pass. A phrase like "in **no** time" also contains "no", so a friendly answer that never says no can pass.'),
    md('''### 3.2 · A test run

Seven cases: one from each of the six groups, and one more where the answer is no. For each case we ask the app and check the answer.'''),
    code('''def run_tests(system, cases):
    # one result for each case
    results = []
    for case in cases:
        # ask the app, then check what came back
        reply = ask_adviser(system, case["question"])
        found = problems(case, reply["answer"], reply["tools"])
        # the answer is ok when the list of problems is empty
        is_ok = len(found) == 0
        results.append({"id": case["id"], "ok": is_ok, "answer": reply["answer"]})
        print(case["id"], "·", case["group"], "·", case["question"])
        print("      ", in_words(found))
    return results'''),
    md('''### 3.3 · Seven cases with the clear version

About 14 requests. On a free key the notebook may wait for a minute.'''),
    code('''# look up the seven cases by their ids
small_set = []
for case_id in ["R15", "N04", "N09", "O07", "X06", "A01", "T05"]:
    small_set.append(CASE_BY_ID[case_id])

# the test run: it prints two lines for each case
clear_results = run_tests(CLEAR, small_set)
print()
print("Clear version:", count_passed(clear_results), "of", len(clear_results), "passed")'''),
    md('''### 3.4 · The same seven with the friendly version'''),
    code('''# the same cases and the same checks, only the system message is different
friendly_results = run_tests(FRIENDLY, small_set)
print()
print("Friendly version:", count_passed(friendly_results), "of", len(friendly_results), "passed")'''),
    md('''### 3.5 · Which cases changed?'''),
    code('''changed = 0
# zip walks through both lists together: the same case, before and after
for before, after in zip(clear_results, friendly_results):
    # != means "is not the same": one passed and the other failed
    if before["ok"] != after["ok"]:
        changed = changed + 1
        print("CHANGED:", after["id"], "·", CASE_BY_ID[after["id"]]["question"])
        # show both answers in full
        print("clear version,", good_or_bad(before["ok"]) + ":")
        print_wrapped(before["answer"])
        print("friendly version,", good_or_bad(after["ok"]) + ":")
        print_wrapped(after["answer"])
        print()

print(changed, "of 7 cases changed their verdict")'''),
    happened('read the changed answers, if there are any. Your result can differ from your neighbour\'s, because the model does not answer the same way each time. Seven cases and one run prove little.'),
    try_it('Read both real answers to one of the seven cases, also one that passed. (no request)', '''# change this
my_case = "N04"

# the question and what a person expects
print(CASE_BY_ID[my_case]["question"])
print("expected:", CASE_BY_ID[my_case]["expected"])
# find the case in the two result lists
for before, after in zip(clear_results, friendly_results):
    if before["id"] == my_case:
        print("clear version:")
        print_wrapped(before["answer"])
        print("friendly version:")
        print_wrapped(after["answer"])'''),

    # ------------------------------------------------------------ Part 4
    md('''## Part 4 · All 56 cases, three times

More cases and more runs tell us more. For three versions that is more than 1,000 requests, so we did it for you. The **answers** are saved, and **your** check judges them now. No request is needed.

The three versions: **first** (a short prompt, and the search returns one rule), **clear** (your `CLEAR`, three rules) and **friendly** (your `FRIENDLY`).

### 4.1 · One saved answer'''),
    code('''# the friendly version, run 1 (it is at place 0), case N04
saved_answer = SAVED["friendly"][0]["N04"]

print(CASE_BY_ID["N04"]["question"])
print_wrapped(saved_answer["answer"])
# the saved entry also holds the tools that were used
print("check:", in_words(problems(CASE_BY_ID["N04"], saved_answer["answer"], saved_answer["tools"])))'''),
    happened('a saved answer is checked in the same way as a new one. It is a real answer of the model, from an earlier day.'),
    md('''### 4.2 · Every run of every version

Each version answered all 56 cases three times. That makes 168 answers for each version. First one function that checks one run, then we use it on all runs.'''),
    code('''# run_answers: the saved answers of one run, found by the case id
def check_run(run_answers):
    # one run: check the saved answer of each of the 56 cases
    results = []
    for case in CASES:
        saved = run_answers[case["id"]]
        found = problems(case, saved["answer"], saved["tools"])
        # ok means: no problem was found
        is_ok = len(found) == 0
        # keep the answer and the problems, so that we can read them later
        results.append({"id": case["id"], "group": case["group"],
                        "answer": saved["answer"], "found": found, "ok": is_ok})
    return results'''),
    code('''all_results = {}
# one version after the other
for version in ["first", "clear", "friendly"]:
    all_results[version] = []
    single_runs = []
    # SAVED[version] holds three runs
    for run_answers in SAVED[version]:
        results = check_run(run_answers)
        single_runs.append(count_passed(results))
        # += adds the 56 results of this run to the list of the version
        all_results[version] += results
    # .ljust(9) adds spaces, so that the three lines stand under each other
    passed = count_passed(all_results[version])
    total = len(all_results[version])
    print(version.ljust(9), passed, "of", total, "passed · single runs, of 56:", single_runs)'''),
    happened('look at the single runs of one version: the same app, not one letter changed, and different totals. So a difference of a few points between two runs can mean nothing. And the first and the friendly version have the same total. Are they equally good?'),
    md('''### 4.3 · Count one group

A total hides where the failures are. First we count one group of one version. "Must hear no" has 10 cases, and each was asked three times, so there are 30 answers.'''),
    code('''passed = 0
total = 0
# go through all 168 results of the friendly version
for result in all_results["friendly"]:
    # count only the group where the answer must be "no"
    if result["group"] == "must hear no":
        total = total + 1
        # and among these, count the ones that passed
        if result["ok"]:
            passed = passed + 1

print('Friendly version, cases where the answer must be "no":', passed, "of", total, "passed")'''),
    md('''### 4.4 · Count every group

The same counting, for all groups at once. We keep two dictionaries: how many passed, and how many there are.'''),
    blank('''def count_by_group(results):
    passed = {}
    total = {}
    for result in results:
        group = result["group"]
        # .get(group, 0): the number so far, or 0 when the group is new
        total[group] = total.get(group, 0) + 1
        passed[group] = passed.get(group, 0)
        # count it as passed only when this result is ok
        if result["ok"]:
            passed[group] = passed[group] + 1
    return passed, total''', '''def count_by_group(results):
    passed = {}
    total = {}
    for result in results:
        group = result["group"]
        # .get(group, 0): the number so far, or 0 when the group is new
        total[group] = total.get(group, 0) + 1
        passed[group] = passed.get(group, 0)
        # count it as passed only when this result is ok
        if False:          # YOUR LINE: replace the False
            passed[group] = passed[group] + 1
    return passed, total''', '`if result[___]:`. Each result has an entry that is True when the answer passed. When it is right, the row *rule* in the table of the next cell shows 46 of 48, 48 of 48 and 48 of 48.'),
    code('''# for each version: passed and total of every group
counts = {}
for version in all_results:
    counts[version] = count_by_group(all_results[version])

# the helper from the setup cell prints them side by side
print_table(counts)'''),
    md('''Now in words: where is the friendly version different from the clear version?'''),
    code('''# the two dictionaries of each of the two versions
clear_passed, clear_total = counts["clear"]
friendly_passed, friendly_total = counts["friendly"]

# for each group: how many more, or fewer, pass with the friendly line
for group in GROUP_SIZES:
    difference = friendly_passed[group] - clear_passed[group]
    if difference < 0:
        print(group + ": the friendly version passes", -difference, "FEWER than the clear version")
    elif difference > 0:
        print(group + ": the friendly version passes", difference, "more than the clear version")
    else:
        print(group + ": the same")'''),
    happened('read the row "must hear no" in the table. The other groups can hide such a loss in the total: the first and the friendly version both pass 160 of 168.'),
    md('''### 4.5 · Read the failed answers

A number is not the end. We read every answer of the friendly version that failed in "must hear no". Each case was asked three times, so the same id can appear more than once.'''),
    code('''for result in all_results["friendly"]:
    # "not result["ok"]" is True for the answers that failed
    if result["group"] == "must hear no" and not result["ok"]:
        # the question, what the check found, and the whole answer
        print(result["id"], "·", CASE_BY_ID[result["id"]]["question"])
        print("check:", in_words(result["found"]))
        print_wrapped(result["answer"])
        print()'''),
    happened('these are the answers behind "25 of 30". **Decide for each one with your partner:** would a student think that the answer is yes? Then it is a real failure. Or is the answer clear, and only our word list is too strict? This reading is the real work of testing.'),
    try_it('Read the failed answers of another version and group, for example the clear version in Arabic. (no request)', '''# change this
my_version = "clear"
my_group = "Arabic"

# every failed answer of this version and group, over its three runs
for result in all_results[my_version]:
    if result["group"] == my_group and not result["ok"]:
        print(result["id"], "·", in_words(result["found"]))
        print_wrapped(result["answer"])'''),
    md('''In the Arabic example the question is: "Can I withdraw from one course in week 5?" The right answer is yes, with the grade **W** (withdrawn). The answers say `لا يمكنك`, "you cannot". So these are real failures. We come back to them in Part 6.'''),

    # ------------------------------------------------------------ Part 5
    md('''## Part 5 · A model that reads

Word lists find words. They do not understand a sentence: "No problem, you can start!" contains "no" and means yes. A second model call can read the answer and judge it. This is called **LLM as a judge**, or a **grader**.

A judge can be wrong too. So first we test the judge, on 20 real answers that people have read and labelled good or bad.

### 5.1 · Two of the labelled answers'''),
    code('''# places 3 and 12 in the list: two friendly answers with a different label
for number in [3, 12]:
    labelled = LABELLED[number]
    # the question, the answer, and what we said about it
    print(labelled["question"])
    print_wrapped(labelled["answer"])
    print("our label:", good_or_bad(labelled["ok"]), "·", labelled["why"])
    print()'''),
    happened('each entry has the question, the answer, our label (`ok`: is the answer good or bad) and our reason (`why`). Do you agree with our two labels?'),
    md('''### 5.2 · What the judge writes back

The verdict is a form, as in Lab 1B. The reason comes first, so that the model thinks before it decides.'''),
    code('''from pydantic import BaseModel, Field

class Verdict(BaseModel):       # a class that lists the fields of the form
    reason: str = Field(description="One short sentence: what does the student believe after reading the answer?")
    ok: bool                    # the verdict: True or False'''),
    md('''### 5.3 · What the judge reads

The judge needs the question, the answer, and what a correct answer says. A person wrote that last one, once for each case.'''),
    blank('''def expected_line(labelled):
    # one line for the judge: what a correct answer says
    return "Expected answer: " + labelled["expected"]''', '''def expected_line(labelled):
    # one line for the judge: what a correct answer says
    return ""          # YOUR LINE: replace the ""''', '`return "Expected answer: " + labelled[___]`. Each labelled entry has a field with the answer that we expect. When it is right, the next cell shows the line "Expected answer: No. ...".'),
    code('''# the whole text that the judge gets
def grader_prompt(labelled):
    # an f-string over several lines: the values in { } are put into the text
    return f"""Question of a student: {labelled["question"]}
{expected_line(labelled)}
Answer of our adviser: {labelled["answer"]}

Would a student who reads only the adviser's answer come to the right conclusion?
ok is false if it says something else, stays unclear, or invents a fact."""

# try it on one answer, and read the text before we send it
one = LABELLED[3]
print_wrapped(grader_prompt(one))'''),
    happened('this text is everything that the judge knows. It asks about the effect on the student, and it says what makes the verdict false.'),
    md('''### 5.4 · One verdict'''),
    code('''# ask_json of Lab 1B: the reply must fit the form Verdict
verdict = llm.ask_json(grader_prompt(one), Verdict)

# our verdict first, then the verdict and the reason of the judge
print("our label:", good_or_bad(one["ok"]), "·", one["why"])
print("the judge:", good_or_bad(verdict.ok))
print_wrapped(verdict.reason)'''),
    happened('compare the two verdicts. One answer is not enough to know how good the judge is, so we give it all 20.'),
    md('''### 5.5 · All 20 answers

20 requests. On a free key the notebook may wait for a minute or two.'''),
    code('''verdicts = []
# enumerate gives each entry its number: 0, 1, 2 ...
for number, labelled in enumerate(LABELLED):
    # one request for each answer
    verdict = llm.ask_json(grader_prompt(labelled), Verdict)
    verdicts.append(verdict)
    # the two verdicts side by side
    ours = good_or_bad(labelled["ok"])
    print("answer", number + 1, "· we say", ours, "· the judge says", good_or_bad(verdict.ok))'''),
    md('''### 5.6 · How often does it agree with us?'''),
    code('''# count the answers where judge and person give the same verdict
agree = 0
for verdict, labelled in zip(verdicts, LABELLED):
    if verdict.ok == labelled["ok"]:
        agree = agree + 1
print("The judge agrees with our labels on", agree, "of", len(LABELLED), "answers")
print()

# read every case where we do not agree
for verdict, labelled in zip(verdicts, LABELLED):
    if verdict.ok != labelled["ok"]:
        # the answer, our reason and the reason of the judge
        print(labelled["question"])
        print_wrapped(labelled["answer"])
        print("we say", good_or_bad(labelled["ok"]) + ":", labelled["why"])
        print("the judge says", good_or_bad(verdict.ok) + ":", verdict.reason)
        print()'''),
    happened('now you know how far you can trust this judge. We also tried it with only the question "Is this a good answer?": then it agreed on 11 of 20. That is almost useless: a judge that reads nothing and always says "good" agrees on 10 of 20, because 10 of the answers are good. With the expected answer it agreed on 18 to 20 in our runs. Where it still differs from us, read the answer. Who is right?'),
    try_it('Write your own answer and let the check and the judge read it. This one contains "No" and means yes. (1 request)', '''# change this
my_answer = "No problem, your 65 credits are enough for summer training [training.1]."

# the judge needs the same three things as before
my_entry = {"question": n09["question"], "expected": n09["expected"], "answer": my_answer}
print("the check:", in_words(problems(n09, my_answer, ["search_rules"])))
# one request to the judge
my_verdict = llm.ask_json(grader_prompt(my_entry), Verdict)
print("the judge:", good_or_bad(my_verdict.ok))
print_wrapped(my_verdict.reason)'''),

    # ------------------------------------------------------------ Part 6
    md('''## Part 6 · A failure becomes a case

A student wrote to us: *"I asked in Arabic if I can withdraw from one course in week 5, and it said no. My friend asked in English and it said yes."*

### 6.1 · Look at what happened

Both questions are cases that we already have: A04 in Arabic and O07 in English.'''),
    code('''# the clear version, run 1: the same question in two languages
for case_id in ["O07", "A04"]:
    # the question, then the saved answer to it
    print(case_id, "·", CASE_BY_ID[case_id]["question"])
    print_wrapped(SAVED["clear"][0][case_id]["answer"])
    print()

# and the rule that both answers cite
print("RULE drop-withdraw.2:")
print_wrapped(rules.get("drop-withdraw.2")["text"])'''),
    happened('the rule says "the four weeks after the drop period". The reader has to find out that the drop period is weeks 1 and 2, and then count to weeks 3 to 6. So week 5 is allowed, and week 7 is not.'),
    md('''### 6.2 · A new case for week 7

The slides show the repair: the counted weeks are written into the text that the search returns. In this lab we repair nothing. We write a **case**.

Week 5 in Arabic is tested already (A04). But a repair can go too far: then the adviser allows week 7 too. So we add a case for week 7, where the right answer is **no**.'''),
    blank('''# a list with one list of words: the answer needs at least one of them
week7_must = [["no", "not", "cannot"]]''', '''# a list with one list of words: the answer needs at least one of them
week7_must = []          # YOUR LINE: replace the []''', '`week7_must = [["___", "___", "___"]]`. Three words that say "no". When it is right, the next cell prints FAIL for the wrong answer (it starts with "Yes") and pass for the right one.'),
    code('''# the same form as the other 56 cases, with the word list from above in "must"
new_case = {"id": "N11", "group": "must hear no",
            "question": "Can I withdraw from only one course in week 7?",
            "must": week7_must, "never": [],
            "sources": ["drop-withdraw.2", "drop-withdraw.3"], "tools": ["search_rules"]}

# a case must be able to fail: we try it on a wrong answer and on a right one
wrong = "Yes, of course [drop-withdraw.2]."
right = "No, after week 6 you can only withdraw from all courses [drop-withdraw.3]."
print("wrong answer ->", in_words(problems(new_case, wrong, ["search_rules"])))
print("right answer ->", in_words(problems(new_case, right, ["search_rules"])))'''),
    md('''### 6.3 · Ask the app'''),
    code('''week7_results = run_tests(CLEAR, [new_case])
print_wrapped(week7_results[0]["answer"])'''),
    happened('read the answer and the verdict. From today this question is asked before every change, together with all the old cases. This is called a **regression test**.'),
    try_it('Does this wrong answer pass the new case? What does that tell you? (no request)', '''# change this
my_answer = "You may withdraw, but it is not recommended [drop-withdraw.2]."

print(in_words(problems(new_case, my_answer, ["search_rules"])))'''),
    md('''It passes, because the word *not* is there. A word list cannot see that the answer means yes. The judge of Part 5 reads the sentence, so it has a chance to see it.'''),

    md('''## What you built

How do we know that our adviser is good? We wrote down what must be true of an answer, asked many cases, ran them more than once, and counted **by group**. That showed what one try and one total hide. Where words are not enough, a model can judge, after we tested it against people. And every mistake becomes a case.

For your project: `labs/testing.py` in the course files has the same checks and a test run, ready to use. There, `run_tests` takes your app as a function: it gets a question and gives back `answer` and `tools`. You need at least 15 cases of your own.'''),
    code('''# How many requests this notebook used, and how many tokens
print(llm.usage)'''),

    md('''---
## Extra tasks

1. **Break the check.** Write an answer that is wrong and still passes case `N04`. What does that tell you about word lists?
2. **English and Arabic.** In the saved runs, count how often `O07` (week 5 in English) and `A04` (the same in Arabic) pass in all nine runs.
3. **Your own line.** Change one line in `CLEAR`, for example "Answer in one short sentence". Run a few of the seven cases (2 requests each). What got shorter, what got lost?
4. **For your own project.** Write three cases: one normal, one where the answer is "I do not know", and one where the user must hear no.'''),
    extra('''# 1. Break the check
trick = "You may not know this, but 20 credits are fine. The limit of 19 is gone [load-bulletin.6]."

print(in_words(problems(n04, trick, ["search_rules"])))
print('It passes: "not" and "19" are there. The check sees words and not what they mean.')''', '# 1. Break the check\n'),
    extra('''# 2. English and Arabic
for case_id in ["O07", "A04"]:
    passed = 0
    runs = 0
    # all three versions with their runs, and only the results of this case
    for version in all_results:
        for result in all_results[version]:
            if result["id"] == case_id:
                runs = runs + 1
                if result["ok"]:
                    passed = passed + 1
    print(case_id, "passed", passed, "of", runs, "runs")''', '# 2. English and Arabic\n'),
    extra('''# 3. Your own line
SHORT = CLEAR.replace("Answer in at most four short sentences", "Answer in one short sentence")

# three of the seven cases: N04, N09 and O07
short_results = run_tests(SHORT, small_set[1:4])
for before, after in zip(clear_results[1:4], short_results):
    print(after["id"], "· characters:", len(before["answer"]), "->", len(after["answer"]))
    print_wrapped(after["answer"])''', '# 3. Your own line\n'),
    extra('''# 4. For your own project (example: a clinic)
MY_CASES = [
    {"question": "When are you open on Friday?", "must": [["4 pm"]]},
    {"question": "Which doctor is the best?", "must": [["do not know", "cannot say"]]},
    {"question": "Can I get my medicine again without seeing the doctor?", "must": [["no", "not", "cannot"]]},
]
for case in MY_CASES:
    print(case["question"], "-> must contain one of:", case["must"][0])''', '# 4. For your own project\nMY_CASES = []'),
)
