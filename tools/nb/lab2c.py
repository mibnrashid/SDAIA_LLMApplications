from .common import blank, code, extra, flat, happened, md, opening, setup, try_it
from .lab2a import RULES

META = dict(id='2C', file='Lab_2C', day=2, title='Make it better', story=True,
            steps=[('Questions', '26 with a known answer'), ('hit@3', 'right rule in the first three?'),
                   ('MRR', 'first place 1, second 1/2'), ('Words', 'BM25 keyword search'),
                   ('Both', 'join two lists (RRF)'), ('Compare', 'which search is best here?'),
                   ('Follow-up', '"and if I am on probation?"'), ('Facts', 'remember the GPA'), ('Count', 'six last questions')],
            result=('What you see at the end',
                    'Right rule in the first three, 20 questions: by words 16, by meaning 20, both together 19.\n'
                    'A chat that understands a follow-up question and remembers that your GPA is 3.4.'))

ADVISER = '''
from pydantic import BaseModel
from rules import Rules

rules = Rules(llm)          # search by meaning: rules.search(question, k)
with open("data/kfupm/golden_questions.jsonl", encoding="utf-8") as question_file:
    GOLDEN = [json.loads(line) for line in question_file]

# The adviser of Lab 2B, ready to use
class Answer(BaseModel):
    found: bool
    answer: str
    sources: list[str]

SYSTEM = """You answer questions from university students.
Use only the rules below. Do not use anything else you know.
If the rules do not contain the answer, set found to false.
In sources, write the ids of the rules you used, for example gpa.1.
Answer in the language of the question, in at most two sentences."""
SORRY = "I cannot find this in the rules I have. Please ask the registrar."

def refuse(why):
    return {"answer": SORRY, "sources": [], "why": why}

def adviser(question):
    best_rules = rules.search(question, k=4)
    # 1. nothing is close enough in meaning
    if best_rules[0]["score"] < 0.63:
        return refuse("no rule is close enough")
    lines = []
    sent_ids = []
    for rule in best_rules:
        lines.append(f"[{rule['id']}] {rule['title']}: {rule['text']}")
        sent_ids.append(rule["id"])
    prompt = "\\n".join(lines) + "\\n\\nQuestion: " + question
    reply = llm.ask_json(prompt, Answer, system=SYSTEM)
    # 2. the model says that the rules do not answer it
    if not reply.found:
        return refuse("the rules do not answer it")
    # 3. a source that we never sent is refused. The model may write [gpa.1] with brackets.
    sources = []
    for source in reply.sources:
        source = source.strip("[] ")
        if source not in sent_ids:
            return refuse("invented source")
        sources.append(source)
    if not sources:
        return refuse("no source")
    return {"answer": reply.answer, "sources": sources, "why": ""}
'''

CELLS = flat(
    opening(META, 'Our adviser works. How do we know if a change makes it better or worse?',
            'We write down questions where we already know the right rule, and we count. Then we try another way to search and count again. At the end the adviser also understands a follow-up question and remembers facts about the student.'),
    setup(*RULES, 'data/kfupm/golden_questions.jsonl', 'labs/saved/rule_vectors.json', 'labs/saved/question_vectors.json',
          'labs/rules.py', more=ADVISER),
    md('''The setup cell also loads the adviser of Lab 2B: `adviser(question)` searches the rules, asks the model, checks the sources, and gives back a dictionary with `answer`, `sources` and `why`.

It also gives us `llm` (the model), `rules` (the 43 rules and the search by meaning), `GOLDEN` (our test questions) and `SORRY` (the sentence of the adviser when it finds no rule).'''),

    # ---------------------------------------------------------------- 1
    md('''## Step 1 · Questions with a known answer

To measure, we need questions where **we** already know which rule answers them. We wrote 26 of them. Each one has the ids of the right rules in `sources`.'''),
    code('''# Keep the questions that have a rule. The others have an empty list of sources.
answerable = []
# look at every question, one after the other
for item in GOLDEN:
    if item["sources"]:
        answerable.append(item)

# len() counts the items of a list
print(len(GOLDEN), "questions,", len(answerable), "of them have a rule")
# [:2] means: the first two
for item in answerable[:2]:
    print()
    print("Question:  ", item["question"])
    print("Right rule:", item["sources"])'''),
    happened('we have 20 questions with a right rule. The other 6 have none: the adviser should say that it cannot find an answer. One of them comes back in Step 9.'),

    # ---------------------------------------------------------------- 2
    md('''## Step 2 · hit@3: is the right rule in the first three?

Our first number is **hit@3**. We search, we look at the first three rules, and we ask: is a right one among them? First we make a search function that gives back only the ids, best first.'''),
    code('''# All 43 rules in the order of their meaning. outdated=True keeps the two old rules in the list too.
def search_by_meaning(question):
    ids = []
    for rule in rules.search(question, k=43, outdated=True):
        # keep only the id of each rule
        ids.append(rule["id"])
    return ids

# One question first. [:3] is the first three ids.
one = answerable[0]
found_ids = search_by_meaning(one["question"])
print("Question:   ", one["question"])
print("First three:", found_ids[:3])
print("Right rule: ", one["sources"])'''),
    happened('we can compare the two lists with our eyes. Now the code has to do it.'),
    blank('''# A hit is 1 point: a right id is among the first three. Otherwise 0.
def hit_point(found_ids, right_ids):
    # look at the first three ids, one after the other
    for rule_id in found_ids[:3]:
        if rule_id in right_ids:
            return 1
    # we come here only when none of the three was right
    return 0''',
          '''# A hit is 1 point: a right id is among the first three. Otherwise 0.
def hit_point(found_ids, right_ids):
    # look at the first three ids, one after the other
    for rule_id in found_ids[:3]:
        if False:   # YOUR LINE
            return 1
    # we come here only when none of the three was right
    return 0''',
          '`if rule_id in ...:`. When it is right, the next cell counts 20 hits of 20.'),
    code('''# Now all 20 questions: search, and add the point
hits = 0
for item in answerable:
    found_ids = search_by_meaning(item["question"])
    # add 1 or 0
    hits = hits + hit_point(found_ids, item["sources"])

print("hit@3:", hits, "of", len(answerable))'''),
    happened('one number now describes our search. If we change something and the number falls, the change was bad.'),

    # ---------------------------------------------------------------- 3
    md('''## Step 3 · MRR: how high is the right rule?

hit@3 does not see the difference between first place and third place. So we give points for the place: first is 1, second is 1/2, third is 1/3. First we find the place.'''),
    code('''# enumerate(ids, 1) gives each id together with its place: 1, 2, 3, ...
def place_of(found_ids, right_ids):
    for place, rule_id in enumerate(found_ids, 1):
        if rule_id in right_ids:
            return place
    # 0 means: not in the list
    return 0

print(place_of(["gpa.1", "exams.2", "repeat.1"], ["exams.2"]))'''),
    happened('the right rule `exams.2` is in place 2.'),
    blank('''# First place gives 1 point, second 1/2, third 1/3. Not found gives 0.
def points_for(place):
    if place == 0:
        return 0
    return 1 / place''',
          '''# First place gives 1 point, second 1/2, third 1/3. Not found gives 0.
def points_for(place):
    if place == 0:
        return 0
    return 0   # YOUR LINE''',
          '`return 1 / ...`. When it is right, place 2 gives 0.5.'),
    code('''# Three small examples that you can check by hand
for place in [1, 2, 3]:
    # round(number, 2) keeps two digits after the point
    print("place", place, "gives", round(points_for(place), 2), "points")

print("average of the three:", round((1 + 1/2 + 1/3) / 3, 2))'''),
    md('''The average of these points over all questions is called **MRR** (mean reciprocal rank: mean is the average, reciprocal rank is 1 divided by the place). Now we put both numbers into one function. We can give it **any** search, and it measures it. We write the name of the search without `( )`, because `measure` calls it later.'''),
    code('''# search is a function: it takes a question and gives back ids, best first
def measure(name, search):
    # two counters, both start at zero
    hits = 0
    points = 0
    for item in answerable:
        # search, then add the hit and the points
        found_ids = search(item["question"])
        hits = hits + hit_point(found_ids, item["sources"])
        points = points + points_for(place_of(found_ids, item["sources"]))
    # the average: all points divided by the number of questions
    mrr = points / len(answerable)
    # f"..." puts values into the text. :10 is the width, :.2f is two digits
    print(f"{name:10} hit@3: {hits} of {len(answerable)}   MRR: {mrr:.2f}")

measure("meaning", search_by_meaning)'''),
    happened('search by meaning has its two numbers. MRR near 1 means that the right rule is usually in first place.'),
    try_it('Write your own question. The cell prints the first three rules and the place of the rule that you expect. Place 1 is best. Place 4 or more is a miss for hit@3.', '''my_question = "Can I take a course again?"    # change this
my_rule = "repeat.2"                          # change this

found_ids = search_by_meaning(my_question)
print("first three:", found_ids[:3])
print("place of", my_rule + ":", place_of(found_ids, [my_rule]))'''),

    # ---------------------------------------------------------------- 4
    md('''## Step 4 · Search by words, done properly

Is there a better way to search? The oldest way is to look for the same **words**. We start with the simplest version: one point for each word that the question and the rule share. First we cut texts into words. You do not need to learn the two patterns.'''),
    code('''# re finds pieces of text, math has the logarithm
import re
import math

# Two patterns: a run of English letters and digits, and a run of Arabic letters
ENGLISH = r"[a-z0-9+]+"
ARABIC = r"[\\u0621-\\u064a]+"

# Give back all the words of a text, in small letters
def words_of(text):
    # the sign | means: or
    return re.findall(ENGLISH + "|" + ARABIC, text.lower())

# For every rule: the list of words in its title and its text
rule_words = {}
for rule in rules.sections:
    rule_words[rule["id"]] = words_of(rule["title"] + " " + rule["text"])

print(rule_words["load-registrar.1"])'''),
    happened('each rule is now a list of words.'),
    md('''Now we count. `set(...)` keeps each word once, and `a & b` is what is in both sets.'''),
    code('''# The ids in the order of their score, best first. Equal scores keep the order of the files.
def best_first(scores):
    ids = []
    # sorted() puts the ids in the order of their score. reverse=True means: the highest first.
    for rule_id in sorted(scores, key=scores.get, reverse=True):
        # a rule with score 0 shares nothing, so we leave it out
        if scores[rule_id] > 0:
            ids.append(rule_id)
    return ids

def search_by_counting(question):
    scores = {}
    for rule_id in rule_words:
        # set() keeps each word once, & keeps the words that are in both
        scores[rule_id] = len(set(words_of(question)) & set(rule_words[rule_id]))
    return best_first(scores)'''),
    code('''# The first three of the counting search, with the words that each one shares
question = "What is the minimum number of credits I must register?"
for rule_id in search_by_counting(question)[:3]:
    shared = set(words_of(question)) & set(rule_words[rule_id])
    print(rule_id, "shares", len(shared), "words:", sorted(shared))
print()
measure("counting", search_by_counting)'''),
    happened('the winner is a rule about the waiting list. Read the shared words: small words like `the` and `of` count as much as the important ones.'),
    md('''### A rare word is worth more than a common one

A word that stands in many rules tells us little. So we count in how many rules a word stands, and give a high value to a rare word.'''),
    code('''def rules_with(word):
    # in how many rules does this word stand?
    count = 0
    for rule_id in rule_words:
        if word in rule_words[rule_id]:
            count = count + 1
    return count

# Few rules with the word: a high value. Many rules: a low value. math.log makes the numbers gentle.
def rarity(word):
    rules_with_it = rules_with(word)
    rules_without_it = len(rule_words) - rules_with_it
    # we add 0.5, so that we never divide by zero
    ratio = (rules_without_it + 0.5) / (rules_with_it + 0.5)
    return math.log(1 + ratio)

# one common word and one rare word
for word in ["credit", "register"]:
    print(f"{word:9} stands in {rules_with(word):2} of {len(rule_words)} rules, value {rarity(word):.2f}")'''),
    happened('`register` stands in only a few rules, so it is worth more than `credit`, which stands in many.'),
    md('''### A long rule gets no advantage

A long rule contains many words by chance. So a word found in a long rule counts a little less. A word that is repeated also counts less and less. Do not learn the formula. Look at the three numbers that it prints.'''),
    code('''# the usual length of a rule, in words
total_words = 0
for rule_id in rule_words:
    total_words = total_words + len(rule_words[rule_id])
average_length = total_words / len(rule_words)

# times = how often the word stands in the rule, length = how many words the rule has
def times_value(times, length):
    # above 1 for a long rule, below 1 for a short one
    length_factor = 0.25 + 0.75 * length / average_length
    # 2.5 and 1.5 are the usual settings of this formula
    return times * 2.5 / (times + 1.5 * length_factor)

print(f"average length: {average_length:.0f} words")
print(f"word found once in a rule of 10 words: {times_value(1, 10):.2f}")
print(f"word found once in a rule of 60 words: {times_value(1, 60):.2f}")
print(f"word found four times in a rule of 60: {times_value(4, 60):.2f}")'''),
    happened('the same word is worth more in the short rule. Four times is better than once, but far from four times better.'),
    md('''### The whole formula: BM25

For each word of the question: how rare it is, multiplied by the value of finding it in this rule. We add this up. The name is **BM25**, and many search engines use it.'''),
    code('''# .items() gives each id together with its list of words
def search_by_words(question):
    scores = {}
    for rule_id, words in rule_words.items():
        # the score of this rule starts at zero
        score = 0
        # every word of the question, once
        for word in set(words_of(question)):
            # how often the word stands in this rule
            times = words.count(word)
            if times > 0:
                # how rare the word is, times what it is worth in this rule
                score = score + rarity(word) * times_value(times, len(words))
        scores[rule_id] = score
    return best_first(scores)

measure("counting", search_by_counting)
measure("BM25", search_by_words)'''),
    happened('BM25 finds 16 right rules of 20 in the first three. Counting found fewer. Which questions does BM25 still miss?'),
    code('''for item in answerable:
    found_ids = search_by_words(item["question"])
    # only the questions that were missed
    if hit_point(found_ids, item["sources"]) == 0:
        # the words that the question shares with its right rule
        right_id = item["sources"][0]
        shared = set(words_of(item["question"])) & set(rule_words[right_id])
        print(item["question"])
        print("   right rule", right_id, "· shared words:", sorted(shared))'''),
    happened('words fail when the rule uses other words. For the computer `twice` is not `two`, `change` is not `changes`, and an Arabic question shares no word with an English rule.'),
    try_it('The right rule is `change-major.2`. Write `twice` in place of `two times` and run again. Which search still finds it?', '''my_question = "Can I change my major two times?"    # change this

print("by words:  ", search_by_words(my_question)[:3])
print("by meaning:", search_by_meaning(my_question)[:3])'''),

    # ---------------------------------------------------------------- 5
    md('''## Step 5 · Use both searches: RRF

The two searches make different mistakes, so we try to join their lists. We cannot add the scores: a BM25 score can be 8, a meaning score is below 1. We use the **places**. Each list gives a rule `1 / (60 + place)` points. This is called **RRF** (reciprocal rank fusion).'''),
    blank('''# The points that one list gives to a rule in this place
def rrf_points(place):
    return 1 / (60 + place)''',
          '''# The points that one list gives to a rule in this place
def rrf_points(place):
    return 0   # YOUR LINE''',
          '`return 1 / (60 + ...)`. When it is right, rule B gets more points than rule A in the next cell. If you see 0.00000 or an empty list later, this line is still missing.'),
    code('''# Two tiny lists, by hand. A is first in one list and fourth in the other. B is second in both.
# each of the two lists adds its points
points_A = rrf_points(1) + rrf_points(4)
points_B = rrf_points(2) + rrf_points(2)

print(f"A (first and fourth):  {points_A:.5f}")
print(f"B (second and second): {points_B:.5f}")'''),
    happened('B wins by a very small amount. Two good places are better than one very good and one weaker place.'),
    code('''def search_with_both(question):
    # rule id -> points so far
    points = {}
    for found_ids in [search_by_words(question), search_by_meaning(question)]:
        # only the first 20 of each list get points
        for place, rule_id in enumerate(found_ids[:20], 1):
            # points.get(rule_id, 0) is the points so far, or 0 for a new rule
            points[rule_id] = points.get(rule_id, 0) + rrf_points(place)
    return best_first(points)

print(search_with_both("What GPA do I need for second honors?")[:3])'''),
    happened('one list comes out of two.'),
    try_it('Ask another question and compare the three lists.', '''my_question = "What is the minimum load?"    # change this

print("words:  ", search_by_words(my_question)[:3])
print("meaning:", search_by_meaning(my_question)[:3])
print("both:   ", search_with_both(my_question)[:3])'''),

    # ---------------------------------------------------------------- 6
    md('''## Step 6 · The honest result: measure all three

Many articles say that using both searches is best. We do not have to believe it. We can measure it.'''),
    code('''# The same test for all three searches
measure("words", search_by_words)
measure("meaning", search_by_meaning)
measure("both", search_with_both)'''),
    happened('on our questions, both together is **worse** than meaning alone.'),
    code('''# One question where "both" is bad: question 7. Python counts from 0, so we write 6.
# Place 0 in the output means: not found
hard = GOLDEN[6]
print(hard["question"])
for name, search in [("words", search_by_words), ("meaning", search_by_meaning), ("both", search_with_both)]:
    place = place_of(search(hard["question"]), hard["sources"])
    print(f"   {name:8} place of the right rule: {place}")'''),
    md('''**What just happened:** the word search did not find the right rule at all. Its points all went to wrong rules, and they pushed the right one down in the joined list.

With 43 short rules, search by meaning is enough. With 50,000 product codes it could be the other way round, because a code must match letter by letter. **The advice on the web is somebody else's measurement.** We keep search by meaning.'''),

    # ---------------------------------------------------------------- 7
    md('''## Step 7 · A follow-up question

A student asks: *"How many credits can I take in summer?"* and then: *"and if I am on probation?"*. The second message means nothing alone. What does the search find?'''),
    code('''first_message = "How many credits can I take in summer?"
follow_up = "and if I am on probation?"

# search with the short message, as it was typed
print("searched:", follow_up)
for rule in rules.search(follow_up, k=3):
    print("  ", rule["id"], "·", rule["title"])'''),
    happened('the search did not know that we talk about the summer. The rule about summer is not among the three.'),
    md('''Before we search, the model rewrites the message into a complete question. It reads the conversation so far.'''),
    blank('''REWRITE = """Rewrite the last message as one complete question that can be understood
without the conversation. Keep the language. Reply with the question only."""

# Give the model the conversation and the last message, with REWRITE as its instructions
def rewrite(conversation, message):
    return llm.ask(f"Conversation:\\n{conversation}\\n\\nLast message: {message}", system=REWRITE)''',
          '''REWRITE = """Rewrite the last message as one complete question that can be understood
without the conversation. Keep the language. Reply with the question only."""

# Give the model the conversation and the last message, with REWRITE as its instructions
def rewrite(conversation, message):
    return message   # YOUR LINE''',
          '`return llm.ask(f"Conversation:\\n{conversation}\\n\\nLast message: {message}", system=...)`. At the end stands the name of the instructions, `REWRITE`. When it is right, the next cell prints a question with both **summer** and **probation** in it.'),
    code('''# the conversation so far is one line: the first message
full_question = rewrite("student: " + first_message, follow_up)

print("searched:", full_question)
for rule in rules.search(full_question, k=3):
    print("  ", rule["id"], "·", rule["title"])'''),
    happened('now the search knows that we talk about the summer. Look for the two rules that we need: `load-bulletin.3` (summer) and `load-bulletin.4` (probation).'),

    # ---------------------------------------------------------------- 8
    md('''## Step 8 · Facts we remember

A student says their GPA once. The adviser should not forget it. We ask the model to fill a small form with facts. `class Facts` describes the form, as in Lab 2B: two boxes, `gpa` and `on_probation`. `Optional` means: the box may stay empty (`None`).'''),
    code('''from typing import Optional

class Facts(BaseModel):
    gpa: Optional[float] = None              # a number, or empty
    on_probation: Optional[bool] = None      # True, False, or empty

FACT_ORDERS = "Fill in only what the student says about themselves in this message. Leave the rest empty."

# the model fills the form from one message
example = llm.ask_json("Hi, my GPA is 3.4. Can I register 21 credits?", Facts, system=FACT_ORDERS)
print(example)'''),
    happened('the GPA is in the form. The field about probation should be empty, because the student did not say it.'),
    code('''# the facts we know about this student
facts = {}

def remember(message):
    form = llm.ask_json(message, Facts, system=FACT_ORDERS)
    # model_dump() turns the form into a dictionary
    for name, value in form.model_dump().items():
        # keep only the fields that were filled
        if value is not None:
            facts[name] = value

remember("Hi, my GPA is 3.4. Can I register 21 credits?")
print(facts)'''),
    happened('the dictionary keeps the fact. It does not get lost when the chat becomes long.'),
    code('''# the messages so far, from the student and from the adviser
history = []

# Turn a new message into the question that we search for
def full_question_for(message):
    question = message
    # the first message is complete already, a later one is rewritten
    if len(history) > 0:
        # the last four messages, one under the other
        last_lines = "\\n".join(history[-4:])
        question = rewrite(last_lines, message)
    # send the facts with the question
    if len(facts) > 0:
        question = question + " (About the student: " + str(facts) + ")"
    return question'''),
    md('''One turn of the chat has four steps: remember the facts, make the full question, ask the adviser, and write down both sides.'''),
    code('''def chat(message):
    remember(message)
    question = full_question_for(message)
    # the adviser of Lab 2B answers
    reply = adviser(question)
    # write down both sides for the next turn
    history.append("student: " + message)
    history.append("adviser: " + reply["answer"])
    # show what was said, what was searched, and the answer
    print("STUDENT: ", message)
    print("SEARCHED:", question)
    print("ADVISER: ", reply["answer"], reply["sources"])
    print()'''),
    code('''# start with an empty memory, then three messages
facts = {}
history = []

# three messages, one after the other
chat("Hi, my GPA is 3.4. Can I register 21 credits?")
chat("who has to approve that?")
chat("and what is the least I must take?")
print("Facts we kept:", facts)'''),
    happened('read the SEARCHED lines. They show what the adviser understood. If an answer is wrong, look there first.'),
    try_it('Go on with the same chat. Write a short follow-up, for example `who approves it?`, and read the SEARCHED line. Is it a complete question about the right topic?', '''my_message = "and the most in summer?"    # change this

chat(my_message)'''),

    # ---------------------------------------------------------------- 9
    md('''## Step 9 · The final count

Six of our 26 questions, through the whole adviser. We take only six, because each one costs a request to the model. A question with a rule is right if the answer cites a right source. A question without a rule is right if the adviser says that it cannot find it.'''),
    code('''# 1 if the reply is what we expect, otherwise 0
def judge(item, reply):
    # a rule exists: the adviser must name one of the right sources
    for source in reply["sources"]:
        if source in item["sources"]:
            return 1
    # no rule exists: the adviser must say that it cannot find it
    if not item["sources"] and reply["answer"] == SORRY:
        return 1
    return 0'''),
    code('''# six chosen questions, through the whole adviser
right_answers = 0
for item in GOLDEN:
    if item["id"] in ["Q01", "Q07", "Q17", "Q19", "Q20", "Q25"]:
        # ask the adviser, then judge the reply
        reply = adviser(item["question"])
        point = judge(item, reply)
        right_answers = right_answers + point
        # a word that we can read in the output
        mark = "WRONG"
        if point == 1:
            mark = "right"
        print(mark, "·", item["question"])
        print("     ", reply["answer"], reply["sources"])

print()
print(right_answers, "of 6 are right")
print(llm.usage)'''),
    happened('one number for the whole adviser. After every change, run it again. The last line counts the model calls of this notebook.'),
    md('''## What you built

- A test with a known answer for each question, and two numbers: hit@3 and MRR.
- Three searches, measured in the same way. On our rules, search by meaning was best.
- An adviser that rewrites a follow-up question and remembers facts.

**The answer to our question:** we keep a list of questions with known answers, and after every change we count again.

---
## Extra tasks

1. **Your own questions.** Write five questions a student could ask, each with the id of the right rule. In which place does the search by meaning put it?
2. **A second look.** Take eight rules for one question and let the model put them in a new order. This is called reranking. Does the order get better?
3. **Cut by size.** Cut the rules every 300 characters and measure hit@3 again. Then read the pieces.
4. **Forget on purpose.** Ask a question with your GPA in it, throw the conversation away (`history = []`), and ask *"and in a regular semester?"*. Which part breaks, and which part survives because of `facts`?
5. **For your own project.** Write three pieces of text from your project and three questions with a known answer. How many does the search find?

These are for home. The solved notebook has an example for each one.'''),
    extra('''# 1. Your own questions: a list of pairs (question, right id)
my_questions = [
    ("is there a limit of finals per day", "exams.2"),
    ("do they round 3.74 up for the best honors", "honors.1"),
    ("what is wp", "drop-withdraw.3"),
    ("can I take a course that needs another course first", "closed-sections.2"),
    ("I was added to a course by mistake, how do I leave in week 2", "drop-withdraw.1")]

for question, right_id in my_questions:
    print("place", place_of(search_by_meaning(question), [right_id]), "·", question)''', '# 1. Your own questions\n'),
    extra('''# 2. A second look: the model puts eight rules in a new order (reranking)
class Order(BaseModel):
    ids: list[str]

question = "I graduate this term. What is the maximum I can take?"
lines = []
before = []
for rule in rules.search(question, k=8):
    lines.append(rule["id"] + ": " + rule["text"])
    before.append(rule["id"])

orders = "Put the ids in order, the most useful rule for the question first. Use every id once."
reply = llm.ask_json(question + "\\n\\n" + "\\n".join(lines), Order, system=orders)

print("before:", before)
print("after: ", reply.ids)
# always check what comes back: an id can be new, or appear twice
print("new ids:", set(reply.ids) - set(before), "· number of ids:", len(reply.ids))
if reply.ids == before:
    print("The same order as before: here the second look changed nothing.")''', '# 2. A second look\n'),
    extra('''# 3. Cut by size: one long text, then a piece every 300 characters
from rules import cosine

everything = ""
for rule in rules.sections:
    everything = everything + "[" + rule["id"] + "] " + rule["text"] + "\\n"
pieces = []
for start in range(0, len(everything), 300):
    pieces.append(everything[start:start + 300])
piece_vectors = llm.embed(pieces)
print(len(pieces), "pieces")''', '# 3. Cut by size\n'),
    extra('''# 3. Measure: a piece is right if it contains the id of a right rule
# all 20 questions go in one request
texts = []
for item in answerable:
    texts.append(item["question"])
question_vectors = llm.embed(texts)

hits = 0
# zip walks through both lists together
for item, question_vector in zip(answerable, question_vectors):
    scores = {}
    for number, vector in enumerate(piece_vectors):
        scores[number] = cosine(question_vector, vector)
    for number in best_first(scores)[:3]:
        found = False
        for right_id in item["sources"]:
            if "[" + right_id + "]" in pieces[number]:
                found = True
        if found:
            hits = hits + 1
            break

print("hit@3:", hits, "of", len(answerable))
print("The pieces are cut in the middle of a rule. Read two of them, as the model would get them:")
print(pieces[0])
print("--- cut ---")
print(pieces[1])''', '# 3. Measure\n'),
    extra('''# 4. Forget on purpose
facts = {}
history = []
chat("My GPA is 3.4. How many credits can I take in summer?")

# throw the conversation away, and keep the facts
history = []
chat("and in a regular semester?")
print("Facts we still have:", facts)
print("The GPA is still there. The conversation is gone, so the short question was not rewritten.")''', '# 4. Forget on purpose\n'),
    extra('''# 5. For your own project (example: a shop)
from rules import cosine

my_pieces = ["Unused products can be returned within 14 days with the receipt.",
             "Opened software cannot be returned.",
             "Delivery inside Riyadh takes two days and costs 25 riyals."]
# each question with the number of the right piece, counted from 0
my_tests = [("I want to bring back a lamp I did not use", 0),
            ("I opened the game, can I return it?", 1),
            ("how much is shipping", 2)]
my_vectors = llm.embed(my_pieces)
questions = []
for question, right_number in my_tests:
    questions.append(question)
question_vectors = llm.embed(questions)

for (question, right_number), question_vector in zip(my_tests, question_vectors):
    scores = {}
    for number, vector in enumerate(my_vectors):
        scores[number] = cosine(question_vector, vector)
    # the number of the best piece
    best_number = max(scores, key=scores.get)
    print(question, "-> piece", best_number, "· expected", right_number)''', '# 5. For your own project\n'),
)
