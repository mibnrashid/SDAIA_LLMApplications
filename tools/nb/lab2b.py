from .common import blank, code, extra, flat, happened, md, opening, setup, try_it
from .lab2a import RULES

META = dict(id='2B', file='Lab_2B', day=2, title='An answer you can trust', story=True,
            steps=[('Ask without rules', 'the model guesses'),
                   ('Send the rules', 'search, then ask'),
                   ('Ask for sources', 'answer + rule ids'),
                   ('Check the sources', 'code, not trust'),
                   ('Remove old rules', '12 was, 13 is'),
                   ('Say "I do not know"', 'no rule close enough'),
                   ('The complete adviser', 'all of it in one function')],
            result=('What you see at the end',
                    'What is the minimum number of credits I must register?\n'
                    '  answer: Every undergraduate must register for at least 13 credit hours each term ...\n'
                    '  sources: load-registrar.1, load-registrar.2\n'
                    'How much is the parking fine on campus?\n'
                    '  answer: I cannot find this in the rules I have. Please ask the registrar.'))

CELLS = flat(
    opening(META, 'how do we get an answer that we can trust?',
            'A model answers every question, also when it does not know the rule. We follow one student question, '
            '*"What is the minimum number of credits I must register?"*, and add one protection after the other.'),
    setup(*RULES, 'data/kfupm/golden_questions.jsonl', 'labs/saved/rule_vectors.json', 'labs/saved/question_vectors.json',
          'labs/rules.py', more='''
# The search that you built in Lab 2A, ready to use
from rules import Rules
rules = Rules(llm)'''),

    # ------------------------------------------------------------ 1
    md('''## Step 1 · Ask the model without the rules

The setup cell made two helpers for us. `llm` talks to the model. `rules` holds the 43 KFUPM rules, and each rule is a dictionary: `rule["text"]` is its text. We ask the model our question and give it nothing else. Then we print the real rule under the answer.'''),
    code('''# The question that we follow through the whole lab
question = "What is the minimum number of credits I must register?"

# ask() sends text to the model and gives back text
print("MODEL:", llm.ask(question + " I am a student at KFUPM. Answer in one sentence."))

# get() gives the one rule with this id
real_rule = rules.get("load-registrar.1")
print("RULE: ", real_rule["text"])'''),
    happened('the model answered from its memory. Compare its number with the rule. Even if the number is right, '
             'we cannot see where it comes from.'),
    try_it('Ask about another rule, and compare the answer with the rule under it.', '''my_question = "How many points is a B+ worth?"   # change this
print("MODEL:", llm.ask(my_question + " I am a student at KFUPM. Answer in one sentence."))
print("RULE: ", rules.search(my_question, k=1)[0]["text"])     # the rule that is closest in meaning'''),

    # ------------------------------------------------------------ 2
    md('''## Step 2 · Put the rules into the prompt

The search of Lab 2A comes ready to use. It gives back the rules that are closest in meaning to the question. Each rule has an id, a title and a text.'''),
    code('''# k=4 means: give me the 4 closest rules
found_rules = rules.search(question, k=4)

# Print one line per rule. A higher score means closer in meaning.
for rule in found_rules:
    print(rule["score"], rule["id"], "·", rule["title"])'''),
    happened('we have four rules. The rule about the minimum, `load-registrar.1`, is one of them.'),
    md('''The model can only name a source that it can see. So every rule gets its id in front.'''),
    blank('''# One rule as one line of text: the id in brackets, then the title and the text
def with_id(rule):
    return "[" + rule["id"] + "] " + rule["title"] + ": " + rule["text"]''',
          '''# One rule as one line of text: the id in brackets, then the title and the text
def with_id(rule):
    return rule["text"]   # YOUR LINE: put the id in brackets and the title in front''',
          '`return "[" + rule["id"] + "] " + rule[____] + ": " + rule["text"]`. It is right when every line of the next output starts like '
          '`[load-registrar.1] Minimum credit hours:`. Without the ids, the last step cannot check any source.'),
    code('''# Start with an empty text and add one rule per line
rules_text = ""
for rule in found_rules:
    rules_text = rules_text + with_id(rule) + "\\n"      # "\\n" starts a new line

# The prompt is the rules, and the question behind them
prompt = "Rules:\\n" + rules_text + "\\nQuestion: " + question
print(prompt)'''),
    happened('this is everything that the model will read about KFUPM. You can read it too.'),
    md('''Now the orders. They go in the **system message**: instructions that stand apart from the question.'''),
    code('''# Three quotes let a text run over several lines
system_message = """You answer questions from university students.
Use only the rules below. Do not use anything else you know.
If the rules do not contain the answer, say that you do not know.
Answer in the language of the question, in at most two sentences."""

# The same prompt as before, now with the orders
print(llm.ask(prompt, system=system_message))'''),
    happened('we told the model to use only our rules. Compare the answer with them. It is only text, so we cannot see which rule the model used.'),
    try_it('Change the orders. For example, ask for an answer for a ten year old.', '''my_order = "Answer in one very short sentence."   # change this
print(llm.ask(prompt, system=system_message + " " + my_order))'''),

    # ------------------------------------------------------------ 3
    md('''## Step 3 · Get the answer with its sources

Code cannot check free text well. So we ask for a **form** with three fields. Read the cell as an empty form with three boxes: `found` (yes or no), `answer` (a text) and `sources` (a list of ids). The model fills it in. `BaseModel` comes from the library `pydantic`, and it checks that the reply fits the form.'''),
    code('''from pydantic import BaseModel, Field

# The form. Each line is one field: its name, then its type.
class Answer(BaseModel):
    found: bool          # True or False
    answer: str          # a text
    # a list of texts. Field adds a description that the model reads.
    sources: list[str] = Field(description="ids of the rules you used, for example gpa.1")'''),
    code('''# ask_json() gives back a filled Answer instead of plain text
reply = llm.ask_json(prompt, Answer, system=system_message)

print("found:  ", reply.found)
print("answer: ", reply.answer)
print("sources:", reply.sources)'''),
    happened('the reply has three fields, and code can read each one. `sources` says which rules the model claims to use.'),
    try_it('Ask for the form with a question that our rules cannot answer. Look at `found`.', '''my_question = "How much is the parking fine on campus?"   # change this
my_prompt = "Rules:\\n" + rules_text + "\\nQuestion: " + my_question
my_reply = llm.ask_json(my_prompt, Answer, system=system_message)
print("found:  ", my_reply.found)
print("answer: ", my_reply.answer)'''),

    # ------------------------------------------------------------ 4
    md('''## Step 4 · Check the sources with code

The model writes an id like it writes any other word. It can write an id that does not exist. We know which ids we sent, so code can check every source.'''),
    code('''# The list of the ids that we really sent
ids_we_sent = []
for rule in found_rules:
    ids_we_sent.append(rule["id"])

# To test the check, we add one invented source ourselves
claimed_sources = reply.sources + ["load-bulletin.9"]
print("we sent:", ids_we_sent)
print("claimed:", claimed_sources)'''),
    blank('''invented_sources = []
# Collect every claimed source that we did not send
# "not in" asks: is it missing from the list?
for source in claimed_sources:
    if source.strip("[] ") not in ids_we_sent:      # strip: the model sometimes writes "[gpa.1]"
        invented_sources.append(source)''',
          '''invented_sources = []
# Collect every claimed source that we did not send
# YOUR LINE: a for loop with an if, and invented_sources.append(source)''',
          '`for source in claimed_sources:` then `if source not in ids_we_sent:` then `invented_sources.append(source)`. '
          'The next cell must show `load-bulletin.9`.'),
    code('''print("invented:", invented_sources)'''),
    happened('`load-bulletin.9` does not exist, and code finds it. This check cannot find a real id under a sentence '
             'that the rule does not say. For that, somebody has to read the rule.'),
    try_it('Take another id. Would our check catch it?', '''my_source = "gpa.1"   # change this
print(my_source, "is caught:", my_source not in ids_we_sent)'''),

    # ------------------------------------------------------------ 5
    md('''## Step 5 · Remove the old rules: 12 hours was, 13 hours is

The minimum was 12 credit hours. Today it is 13. Both texts are in our files, as old and new pages are on many websites. First we put the lines of Step 2 into a function, because we need them again.'''),
    code('''# The same lines as in Step 2: the rules with their ids, then the question
def make_prompt(question, found_rules):
    rules_text = ""
    for rule in found_rules:
        rules_text = rules_text + with_id(rule) + "\\n"
    return "Rules:\\n" + rules_text + "\\nQuestion: " + question'''),
    md('''Now the same question in the short words that a student often types. `outdated=True` lets the old rules into the search. We try it with 3 rules and with 6 rules.'''),
    code('''short_question = "What is the minimum load?"

# Do everything twice: first with 3 rules, then with 6
for number_of_rules in [3, 6]:
    # Search, and let the old rules in
    found = rules.search(short_question, k=number_of_rules, outdated=True)
    print("WE SEND", number_of_rules, "RULES:")
    for rule in found:
        print("   ", rule["id"])
    # The same form and the same orders as in Step 3
    old_reply = llm.ask_json(make_prompt(short_question, found), Answer, system=system_message)
    print("ANSWER: ", old_reply.answer)
    print("SOURCES:", old_reply.sources, "\\n")'''),
    happened('with 3 rules, the old minimum rule `load-bulletin.1` arrives and the new one, `load-registrar.1`, does not. '
             'So the answer is 12, and that is wrong today. With 6 rules both arrive, and the model can report both numbers. Then the student cannot know which one is true. Nothing in the text of a rule says that it is old.'),
    md('''**We** know which rules are old: our files say so, and every rule carries `outdated`, which is True or False. So we remove the old ones before the model sees anything.'''),
    code('''# 100 is more than we have, so this gives all rules, the closest first
all_rules = rules.search(short_question, k=100, outdated=True)
print(len(all_rules), "rules, old and new")'''),
    blank('''# Start with an empty list, then keep only the rules that are not outdated
current_rules = []
for rule in all_rules:
    if not rule["outdated"]:
        current_rules.append(rule)''',
          '''# Start with an empty list, then keep only the rules that are not outdated
current_rules = []
# YOUR LINE: a for loop that appends a rule to current_rules only if rule["outdated"] is False''',
          '`for rule in all_rules:` then `if not rule["outdated"]:` then `current_rules.append(rule)`. The next cell '
          'must show two rules fewer after the filter, and the answer 13.'),
    code('''print(len(all_rules), "rules,", len(current_rules), "after the filter")

# current_rules[:3] is a slice: the first 3 items of the list
new_reply = llm.ask_json(make_prompt(short_question, current_rules[:3]), Answer, system=system_message)
print("ANSWER: ", new_reply.answer)
print("SOURCES:", new_reply.sources)'''),
    happened('the old rules are gone before the model reads anything, so the answer can only use current rules. '
             'We repaired the data. The orders did not change. `rules.search` does this filter by itself when you do not write `outdated=True`.'),
    try_it('Try 3, 4, 5 and 6 rules. When does the number 13 appear for the first time? Is 12 still there?', '''number_of_rules = 4   # change this
found = rules.search(short_question, k=number_of_rules, outdated=True)
print(llm.ask_json(make_prompt(short_question, found), Answer, system=system_message).answer)'''),

    # ------------------------------------------------------------ 6
    md('''## Step 6 · When to say "I do not know"

The search always gives something back, also for a question about parking. So we look at **how close** the best rule is. We have 26 test questions. For 20 of them there is a rule, and for 6 there is none. For each question we save three things: the score of its closest rule, if a rule exists, and the question.'''),
    code('''scored_questions = []
# The file has one question per line, written as JSON
with open("data/kfupm/golden_questions.jsonl", encoding="utf-8") as file:
    for line in file:
        item = json.loads(line)                             # the line becomes a dictionary
        best_rule = rules.search(item["question"], k=1)[0]  # [0] is the first and only result
        label = "has a rule"
        if item["expect"] == "abstain":                     # abstain means: no rule, do not answer
            label = "NO RULE"
        scored_questions.append((best_rule["score"], label, item["question"]))

print(len(scored_questions), "questions scored")'''),
    code('''# Each item is (score, label, question). Python sorts by the first value, the score
scored_questions = sorted(scored_questions)

# The 10 lowest scores
for score, label, text in scored_questions[:10]:
    print(score, "·", label, "·", text)'''),
    happened('the questions without a rule have the lowest scores, so they are printed first. Look at the two scores where "NO RULE" stops and "has a rule" begins.'),
    md('''We choose a limit between these two scores. Below it, the adviser does not answer.'''),
    blank('''# Below this score we say "I do not know"
lowest_score_allowed = 0.63''',
          '''# Below this score we say "I do not know"
lowest_score_allowed = 0.0   # YOUR LINE: choose a number between the two groups in the list above''',
          '`lowest_score_allowed = 0.__`. It is right when **both** numbers in the next cell are 0.'),
    code('''# Count the two kinds of mistake, both start at 0
wrongly_answered = 0      # no rule, but we answer
wrongly_refused = 0       # there is a rule, but we refuse

# Go through all 26 questions. >= means: this score or higher passes.
for score, label, text in scored_questions:
    if label == "NO RULE" and score >= lowest_score_allowed:
        wrongly_answered = wrongly_answered + 1
    if label == "has a rule" and score < lowest_score_allowed:
        wrongly_refused = wrongly_refused + 1

print("limit:", lowest_score_allowed)
print("no rule, but answered:", wrongly_answered, "of 6")
print("has a rule, but refused:", wrongly_refused, "of 20")'''),
    happened('these two numbers are the two kinds of mistake. A higher limit refuses more, a lower limit answers more. '
             'The gap is small, so test the limit again on your own questions.'),
    try_it('Move the limit up and down, and watch the two numbers. Which mistake is worse for a student?', '''my_limit = 0.70   # change this
answered = 0
refused = 0
# The same two counts as in the cell above
for score, label, text in scored_questions:
    if label == "NO RULE" and score >= my_limit:
        answered = answered + 1
    if label == "has a rule" and score < my_limit:
        refused = refused + 1
print("no rule, but answered:", answered, "of 6")
print("has a rule, but refused:", refused, "of 20")'''),

    # ------------------------------------------------------------ 7
    md('''## Step 7 · The complete adviser

Now we put the steps together. Each protection is a **gate**: a question or a reply that does not pass gets an honest "sorry". First two small helpers.'''),
    code('''SORRY = "I cannot find this in the rules I have. Please ask the registrar."

# Every "sorry" looks the same. why says which gate stopped the question
def say_sorry(why):
    return {"answer": SORRY, "sources": [], "why": why}'''),
    code('''# The last gate: check the sources of a reply (Step 4)
def check_sources(reply, found_rules):
    ids_we_sent = []
    for rule in found_rules:
        ids_we_sent.append(rule["id"])
    # Go through the sources of the reply, one by one
    sources = []
    for source in reply.sources:
        source = source.strip("[] ")        # the model sometimes writes "[gpa.1]": cut the brackets
        if source not in ids_we_sent:
            return say_sorry("invented source: " + source)
        sources.append(source)
    # An answer without any source does not pass
    if len(sources) == 0:
        return say_sorry("no source")
    return {"answer": reply.answer, "sources": sources, "why": "passed all gates"}'''),
    code('''def adviser(question):
    # Search. Old rules are left out (Step 5)
    found_rules = rules.search(question, k=4)
    # Gate 1: the best rule must be close enough (Step 6). The model is not even asked.
    if found_rules[0]["score"] < lowest_score_allowed:
        return say_sorry("no rule is close enough")
    # Send the rules with their ids, and get the form back (Steps 2 and 3)
    reply = llm.ask_json(make_prompt(question, found_rules), Answer, system=system_message)
    # Gate 2: the model itself says that the answer is not in the rules
    if not reply.found:
        return say_sorry("the rules do not say it")
    # Gate 3: the sources must be ids that we sent (Step 4)
    return check_sources(reply, found_rules)'''),
    md('''Four questions: our question, one in Arabic, and two that no rule answers.'''),
    code('''test_questions = [question,
                  "كم أقل عدد ساعات للكوب؟",     # What is the minimum number of hours for COOP?
                  "How much is the parking fine on campus?",
                  "Can I bring a cat to the dorm?"]

# Ask the adviser each question and print the three parts of the result
for test_question in test_questions:
    result = adviser(test_question)
    print("QUESTION:", test_question)
    print("ANSWER:  ", result["answer"])
    print("SOURCES: ", result["sources"], "·", result["why"], "\\n")'''),
    happened('every result has an answer, its sources, and why. For the parking fine and the cat, gate 1 stopped the question '
             'before the model was asked. The Arabic question asks for the minimum number of hours before COOP, and its answer says: more than 85.'),
    try_it('Ask the adviser your own question, and read the `why`.', '''my_question = "What happens if I forget to confirm my registration?"   # change this
result = adviser(my_question)
print("ANSWER: ", result["answer"])
print("SOURCES:", result["sources"], "·", result["why"])'''),

    md('''## What you built

An answer that we can trust has a source that we can check. The rules go into the prompt, old rules are removed first, and code checks the sources. When no rule is close enough, the adviser says that it does not know.

---
## Extra tasks

1. **Two current rules that disagree.** `load-bulletin.2` looks at the GPA of *the last 28 credit hours*, `overload-registrar.2` at the *cumulative* GPA. Both are current. Ask about a student whose two GPAs are different. Then add an order: name both rules and send the student to the registrar.
2. **A kinder sorry.** When the answer is "sorry", add the titles of the two closest rules.
3. **Another language.** Ask our question in a language that you know. Which gate does it pass?
4. **For your own project.** Write three short texts of your own, each with an id and a title. Ask two questions: one with an answer in the texts, and one without.'''),
    extra('''# 1. Two current rules that disagree
# First the adviser as it is
gpa_question = "My GPA over the last 28 credits is 2.7, my cumulative GPA is 3.1. Can I take 21 credits?"
print("AS IT IS:", adviser(gpa_question)["answer"])

# The same orders, and one more
careful_orders = system_message + " If two rules give different conditions, name both of them."
careful_orders = careful_orders + " Then send the student to the registrar."
found = rules.search(gpa_question, k=4)
careful_reply = llm.ask_json(make_prompt(gpa_question, found), Answer, system=careful_orders)
print("CAREFUL: ", careful_reply.answer, careful_reply.sources)''', '# 1. Two current rules that disagree\n'),
    extra('''# 2. A kinder sorry
def kinder_adviser(question):
    result = adviser(question)
    if result["answer"] == SORRY:
        titles = []
        for rule in rules.search(question, k=2):
            titles.append(rule["title"])
        # join() puts the titles into one text, with " and " between them
        result["answer"] = SORRY + " The closest rules are about: " + " and ".join(titles) + "."
    return result["answer"]

# Try it on a question without a rule
print(kinder_adviser("How much is the parking fine on campus?"))''', '# 2. A kinder sorry\n'),
    extra('''# 3. Another language
french_question = "Quel est le nombre minimum de crédits que je dois prendre ?"
print("best score:", rules.search(french_question, k=1)[0]["score"])
print(adviser(french_question)["answer"])''', '# 3. Another language\n'),
    extra('''# 4. For your own project (here: a small shop)
my_rules = [{"id": "returns.1", "title": "Returns", "text": "Unused products can be returned within 14 days."},
            {"id": "returns.2", "title": "Software", "text": "Opened software cannot be returned."},
            {"id": "delivery.1", "title": "Delivery", "text": "Delivery inside Riyadh takes two days."}]
shop_orders = """You answer questions from customers of a shop. Use only the rules below.
If the rules do not contain the answer, set found to false. Answer in English."""

# Two questions: one with an answer in the texts, one without
for my_question in ["Can I return a game that I opened?", "Do you sell gift cards?"]:
    shop_reply = llm.ask_json(make_prompt(my_question, my_rules), Answer, system=shop_orders)
    print(my_question, "->", shop_reply.found, shop_reply.answer, shop_reply.sources)''', '# 4. For your own project\n'),
)
