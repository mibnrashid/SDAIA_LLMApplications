import os

from .common import blank, code, extra, flat, happened, md, opening, setup, try_it

HERE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RULES = [f'data/kfupm/rules/{f}' for f in sorted(os.listdir(os.path.join(HERE, 'data', 'kfupm', 'rules')))]

META = dict(id='2A', file='Lab_2A', day=2, title='Find the right rule', story=True,
            steps=[('Read', 'one rule file'), ('Cut', '17 files into 43 rules'),
                   ('Search by words', 'count shared words'), ('Numbers', 'a text becomes a list'),
                   ('Compare', 'how close are two lists'), ('Search by meaning', 'all 43 rules'),
                   ('Arabic', 'no translation'), ('One function', 'search_rules(...)')],
            result=('What you see at the end',
                    'Question: "Can I drop out of a class?"\n'
                    'Search by words: waitlist.2, waitlist.1, overload-registrar.3 (wrong rules)\n'
                    'Search by meaning: drop-withdraw.1, drop-withdraw.2, confirm.2'))

CELLS = flat(
    opening(META, 'how does the computer find the right rule among 43?',
            'A student asks in their own words: *"Can I drop out of a class?"* The rule uses other words: *"withdraw from a course"*. We follow this one question from the files to a search that finds the rule.'),
    setup(*RULES, 'labs/saved/rule_vectors.json', more='import math, re'),

    # ---------------------------------------------------------------- 1
    md('''## Step 1 · Read a rule file

A search can only find what we give it. So first we look at one file, exactly as it is stored. We take this one because it has a rule and an exception to that rule.'''),
    code('''# Open the file and read all of its text. "with" closes the file for us afterwards
with open("data/kfupm/rules/load-registrar.md", encoding="utf-8") as file:
    text = file.read()

print(text)'''),
    happened('the lines between the two `---` say where the rule comes from. After them come the rules. Each rule starts with `## ` and its number.'),

    # ---------------------------------------------------------------- 2
    md('''## Step 2 · Cut the files into rules

The search should give back one rule, not a whole file. First we separate the two parts of the file: the lines at the top, and the rules.'''),
    code('''# Cut the text at "---", at most 2 times. This gives 3 parts: nothing, the top lines, the rest
parts = text.split("---", 2)
# parts[2] is the third part, because Python counts from 0
body = parts[2].strip()          # strip() removes empty lines at both ends

print(body)'''),
    md('''One easy way to cut: every 200 characters, without looking at the text.'''),
    code('''# range(0, len(body), 200) gives the places where a piece starts: 0, 200, 400, ...
for start in range(0, len(body), 200):
    print("----- a new piece starts here -----")
    # body[start:start + 200] is a slice: the 200 characters from "start" on
    print(body[start:start + 200])'''),
    happened('the rule "at least 13 credit hours" is in the first piece. Its exception is cut in two. A reader of the first piece alone does not get the whole exception.'),
    md('''The better way: cut where a new rule begins. A new rule begins on a new line with `## `.'''),
    blank('''# Cut the body at every line that starts with "## "
pieces = body.split("\\n## ")''', '''# Cut the body at every line that starts with "## "
pieces = [body]          # YOUR LINE: replace this whole line''', 'Use `body.split(...)` and give it a new line followed by two `#` and a space: `pieces = body.split("\\n___")`. You should then see 3 pieces.'),
    code('''# Show the pieces with a line between them
# len counts the pieces, and the loop prints them one by one
print("Number of pieces:", len(pieces))
for piece in pieces:
    print("----- piece -----")
    print(piece.strip())'''),
    happened('the first piece is only the title of the file. After it, each piece is one whole rule, with its number.'),
    md('''Every rule has three parts: a number, a title and a text. We take them out of one piece.'''),
    code('''# One piece from above, written out here
piece = """load-registrar.2 · Who is exempt

A student who is expected to graduate that term and has fewer than 13 credit hours left
does not have to reach the minimum."""

# Cut only at the first new line: the first line, and everything after it
first_line, rule_text = piece.split("\\n", 1)
# The first line is "number · title"
rule_id, title = first_line.split(" · ")

print("number:", rule_id)
print("title: ", title)
print("text:  ", rule_text.strip())'''),
    happened('one piece of text became three parts with a name. Now the computer knows the number of the rule.'),
    md('''Some rules are old. The file says so in its top lines. This is the top of the file `load-bulletin.md`:'''),
    code('''# Open the other file and cut off its top lines, as before
with open("data/kfupm/rules/load-bulletin.md", encoding="utf-8") as file:
    top_lines = file.read().split("---", 2)[1]

# Print only the line about old rules
for line in top_lines.split("\\n"):
    if line.startswith("outdated_sections"):
        print(line)'''),
    happened('two rules of this file are old. We keep this note for each rule, because we need it in Step 8.'),
    md('''We need all this for every file, so we put it into functions. The first one finds the note about old rules.'''),
    code('''# The line in the top lines that names the old rules, or an empty text
def find_old_line(top_lines):
    for line in top_lines.split("\\n"):
        if line.startswith("outdated_sections"):
            return line
    return ""          # most files have no old rules'''),
    md('''The second one cuts a file into its rules. These are the lines from above. The result is a dictionary: you give a rule number, and you get its title, its text, and whether it is old.'''),
    code('''def cut_file(file_name):
    # Read the file and cut off the top lines
    with open("data/kfupm/rules/" + file_name, encoding="utf-8") as file:
        parts = file.read().split("---", 2)
    old_line = find_old_line(parts[1])
    pieces = parts[2].split("\\n## ")

    rules_of_file = {}
    # pieces[1:] skips the first piece, which is only the title of the file
    for piece in pieces[1:]:
        first_line, rule_text = piece.split("\\n", 1)
        rule_id, title = first_line.split(" · ")
        is_old = rule_id in old_line          # True if the note names this rule
        rules_of_file[rule_id] = {"title": title, "text": rule_text.strip(), "old": is_old}
    return rules_of_file'''),
    code('''# Cut all the files and collect every rule in one dictionary
# os.listdir gives the names of the files in a folder, sorted puts them in order
rules = {}
file_names = sorted(os.listdir("data/kfupm/rules"))
for file_name in file_names:
    rules.update(cut_file(file_name))          # update adds the rules of this file

# look at one rule, by its number
print(len(file_names), "files gave", len(rules), "rules. One of them:")
print("drop-withdraw.2 ·", rules["drop-withdraw.2"]["title"])
print(rules["drop-withdraw.2"]["text"])'''),
    happened('we have 43 rules, and each one has a number. The rule we printed is one that answers our question: the student wants to leave a course.'),
    try_it('Cut another file, for example `"exams.md"` or `"honors.md"`.', '''file_name = "exams.md"          # change this

for rule_id, rule in cut_file(file_name).items():          # items() gives each number with its rule
    print(rule_id, "·", rule["title"])'''),

    # ---------------------------------------------------------------- 3
    md('''## Step 3 · Search by words

The simplest search: count the words that the question and a rule have in common. First we need the words of a text. You do not have to learn the line with `re.findall`. It only takes the words out of a text.'''),
    code('''# The words of a text, in small letters. A set keeps each word only once
def words(text):
    # \\w+ finds each group of letters and digits, in English or in Arabic
    return set(re.findall(r"\\w+", text.lower()))

question = "Can I drop out of a class?"
print(words(question))'''),
    md('''Now one question and one rule.'''),
    blank('''# How many words are in both sets? "&" keeps what two sets share, len counts them
def count_shared(question_words, rule_words):
    return len(question_words & rule_words)''', '''# How many words are in both sets? "&" keeps what two sets share, len counts them
def count_shared(question_words, rule_words):
    return 0          # YOUR LINE: replace the 0''', 'Keep what both sets have, then count: `return len(question_words ___ rule_words)`. In the next cell the count should be 2.'),
    code('''# The right rule: its title and its text together
rule = rules["drop-withdraw.2"]
rule_words = words(rule["title"] + " " + rule["text"])

# First look at the shared words, then count them
print("Words in both:", words(question) & rule_words)
print("Score:", count_shared(words(question), rule_words))'''),
    happened('this rule answers the question, but the two share only `a` and `drop`. Where the question says "class", the rule says "course".'),
    md('''Now the same for all 43 rules. We keep pairs of (score, rule number).'''),
    code('''# One score for each rule
word_scores = []
for rule_id, rule in rules.items():
    rule_words = words(rule["title"] + " " + rule["text"])
    score = count_shared(words(question), rule_words)
    word_scores.append((score, rule_id))          # a pair: score first, then the number

print("Number of scores:", len(word_scores))'''),
    md('''We want the rules with the highest scores.'''),
    blank('''# Highest score first (Python sorts pairs by their first value), then keep the first ones
def take_best(pairs, how_many):
    return sorted(pairs, reverse=True)[:how_many]''', '''# Highest score first (Python sorts pairs by their first value), then keep the first ones
def take_best(pairs, how_many):
    return pairs[:how_many]          # YOUR LINE: sort the pairs first''', 'Sort from high to low before you cut: `return ___(pairs, reverse=___)[:how_many]`. You should then see `waitlist.2`, `waitlist.1` and `overload-registrar.3`, each with the score 2.'),
    code('''# Print each result: score, rule number, title
# "for score, rule_id" takes the two parts of each pair
def show(best_pairs):
    for score, rule_id in best_pairs:
        print(round(score, 3), " ", rule_id, "·", rules[rule_id]["title"])

print("Search by words:", question)
show(take_best(word_scores, 3))'''),
    happened('the best three are about waiting lists and course load. The right rule also has 2 shared words, so it gets lost among them: with equal scores, the list is only in the order of the names. Two reasons why the search fails. A common word like "a" or "of" counts as much as an important word. And two words with the same meaning, "drop" and "withdraw", count as nothing in common.'),
    try_it('Ask with other words, for example `"Can I withdraw from a course?"`, and look at the list.', '''my_question = "Can I withdraw from a course?"          # change this

# The same lines as above, with your question
my_scores = []
for rule_id, rule in rules.items():
    rule_words = words(rule["title"] + " " + rule["text"])
    my_scores.append((count_shared(words(my_question), rule_words), rule_id))

show(take_best(my_scores, 3))'''),

    # ---------------------------------------------------------------- 4
    md('''## Step 4 · Turn text into numbers

We need to compare meanings, not letters. An **embedding** is a long list of numbers that stands for the meaning of a text. A model makes it. We try it on three sentences: our question, a sentence with the same meaning, and a sentence about something else.'''),
    code('''# Three sentences: A and B mean the same, C is about something else
sentence_a = "Can I drop out of a class?"
sentence_b = "Withdrawing from a course"
sentence_c = "The library closes at ten tonight"

# llm.embed takes a list of texts and gives back one list of numbers for each text
vector_a, vector_b, vector_c = llm.embed([sentence_a, sentence_b, sentence_c])'''),
    code('''# A "vector" is a list of numbers. len gives how many numbers it has
print("Numbers for sentence A:", len(vector_a))
print("Numbers for sentence C:", len(vector_c))
print("The first 5 numbers of A:", vector_a[:5])'''),
    happened('every sentence became a list of the same length, short sentence or long sentence. One number alone means nothing to us. The whole list together carries the meaning.'),

    # ---------------------------------------------------------------- 5
    md('''## Step 5 · Compare two lists of numbers

We need one number that says how close two lists are. It is called **cosine similarity**. We work it out on two very short lists, so that we can check it on paper.'''),
    code('''first = [3, 4]
second = [4, 3]

# Multiply number by number and add: 3 x 4 + 4 x 3
total = 0
for first_number, second_number in zip(first, second):     # zip walks through both lists together
    total = total + first_number * second_number

print("Multiply and add:", total)'''),
    code('''# The length of a list: square each number, add, take the square root
first_length = math.sqrt(3 * 3 + 4 * 4)
second_length = math.sqrt(4 * 4 + 3 * 3)
print("Lengths:", first_length, "and", second_length)

# Divide by both lengths
print("Cosine similarity:", total / (first_length * second_length))'''),
    happened('24 divided by 5 x 5 is 0.96. The highest possible value is 1. For texts, a higher value means a closer meaning.'),
    md('''The same as functions, for lists of any length.'''),
    code('''# Multiply number by number and add
def multiply_and_add(first, second):
    # the same loop as at the start of Step 5
    total = 0
    for first_number, second_number in zip(first, second):
        total = total + first_number * second_number
    return total

# The length of a list
def length(numbers):
    return math.sqrt(multiply_and_add(numbers, numbers))'''),
    blank('''# Multiply and add, then divide by both lengths
def cosine(first, second):
    return multiply_and_add(first, second) / (length(first) * length(second))''', '''# Multiply and add, then divide by both lengths
def cosine(first, second):
    return multiply_and_add(first, second)          # YOUR LINE: now divide''', 'Divide by the two lengths multiplied: `return multiply_and_add(first, second) / (___(first) * ___(second))`. Look at the FIRST line of the next output: `[3, 4] and [4, 3]: 0.96`. If it says 24, the line is not right yet, also when the other two numbers look good.'),
    code('''print("[3, 4] and [4, 3]:", cosine([3, 4], [4, 3]))
# In f"...", Python puts the value of {...} into the text. :.2f means 2 digits after the point
print(f"A and B (same meaning):  {cosine(vector_a, vector_b):.2f}")
print(f"A and C (another topic): {cosine(vector_a, vector_c):.2f}")'''),
    happened('A and B are much closer than A and C, although A and B use different words. This is what the word search could not see. With this model, texts about different topics still get about 0.5, so compare two scores with each other and do not read one alone.'),
    try_it('Write two sentences of your own and compare them with the question.', '''first_sentence = "I want to leave a course"          # change this
second_sentence = "Where can I park my car?"          # change this

first_vector, second_vector = llm.embed([first_sentence, second_sentence])
print(f"Question and first sentence:  {cosine(vector_a, first_vector):.2f}")
print(f"Question and second sentence: {cosine(vector_a, second_vector):.2f}")'''),

    # ---------------------------------------------------------------- 6
    md('''## Step 6 · Search by meaning

Now we compare the question with all 43 rules. We made the vectors of the rules once and saved them in a file, because the rules do not change between two questions.'''),
    code('''# The saved file holds, for each rule number, the vector of its title and text
with open("labs/saved/rule_vectors.json", encoding="utf-8") as file:
    rule_vectors = json.load(file)["vectors"]

print("Saved vectors:", len(rule_vectors))
print("Numbers in the vector of drop-withdraw.2:", len(rule_vectors["drop-withdraw.2"]))'''),
    md('''Only the question is new, so only the question needs a vector now. We send a list with one text, and we get a list with one vector.'''),
    code('''# llm.embed gives a list of vectors. We sent one text, so we take the first one: [0]
question_vector = llm.embed([question])[0]

# Compare the question with each rule, and keep pairs of (score, rule number)
meaning_scores = []
for rule_id in rules:
    score = cosine(question_vector, rule_vectors[rule_id])
    meaning_scores.append((score, rule_id))

print("Search by meaning:", question)
show(take_best(meaning_scores, 3))'''),
    happened('the question that failed in Step 3 works now. The first two rules are about dropping and withdrawing from a course, although the question says "class".'),

    # ---------------------------------------------------------------- 7
    md('''## Step 7 · Ask in Arabic

The rules are in English. What happens with an Arabic question? It asks: what is the last date to appeal my grade? First the word search.'''),
    code('''arabic_question = "متى آخر موعد أعترض على درجتي؟"

# The same word search as in Step 3
arabic_word_scores = []
for rule_id, rule in rules.items():
    rule_words = words(rule["title"] + " " + rule["text"])
    arabic_word_scores.append((count_shared(words(arabic_question), rule_words), rule_id))

# max gives the pair with the highest score, and [0] is the score in that pair
print("Highest word score:", max(arabic_word_scores)[0])'''),
    happened('the highest score is 0. No Arabic word is in an English rule, so a word search has nothing to work with.'),
    md('''Now the same question, by meaning.'''),
    code('''# The same three steps as in Step 6: vector of the question, compare, show the best
arabic_vector = llm.embed([arabic_question])[0]

arabic_scores = []
for rule_id in rules:
    score = cosine(arabic_vector, rule_vectors[rule_id])
    arabic_scores.append((score, rule_id))

best_three = take_best(arabic_scores, 3)
show(best_three)

# best_three[0] is the first pair, and [1] is the rule number in this pair
best_rule = best_three[0][1]
print()
print(rules[best_rule]["text"])'''),
    happened('the rule about appealing a grade, `exams.3`, is found. We translated nothing: texts with the same meaning in two languages get vectors that are close.'),

    # ---------------------------------------------------------------- 8
    md('''## Step 8 · One search function, and an old rule

These are the lines of Step 6, put into one function. You give a question and say how many rules you want.'''),
    code('''def search_rules(question, how_many):
    # 1. the question becomes a vector
    question_vector = llm.embed([question])[0]
    # 2. compare it with every rule
    scores = []
    for rule_id in rules:
        score = cosine(question_vector, rule_vectors[rule_id])
        scores.append((score, rule_id))
    # 3. give back the best ones
    return take_best(scores, how_many)'''),
    code('''# Two more questions, one after the other
for new_question in ["Can I change my major twice?", "How do I get into a class that is full?"]:
    print(new_question)
    show(search_rules(new_question, 3))
    print()'''),
    md('''One more question. Read the first rule carefully, and look at the word OLD.'''),
    code('''# Four rules this time, each with its full text
print("What is the minimum load?")
for score, rule_id in search_rules("What is the minimum load?", 4):
    print()
    print(round(score, 3), rule_id)
    # "old" is the note we kept in Step 2
    if rules[rule_id]["old"]:
        print("THIS IS AN OLD RULE")
    print(rules[rule_id]["text"])'''),
    happened('the search did its job: the first rule is about the minimum load. It says 12 hours, and it is **old**. The rule of today, `load-registrar.1`, says 13 hours, and it is further down. A search finds what is close in meaning. It does not know what is still true. Lab 2B starts here.'),
    try_it('Ask your own question, in English or in Arabic.', '''my_question = "Can I take summer training next year?"          # change this

show(search_rules(my_question, 3))'''),

    # ---------------------------------------------------------------- end
    md('''## What you built

- You cut 17 files into 43 rules, one rule in each piece.
- A search by words fails when the question uses other words, or another language.
- A search by meaning turns every text into a list of numbers and takes the closest rules.
- That is how the computer finds the right rule among 43. It can still find an old one.

Lab 2C measures this search and makes it better.

---
## Extra tasks

1. **Break the search.** Write five questions of your own, in any language. For which ones is the right rule not in the first three?
2. **Cut at another place.** Cut one rule in the middle, and compare the question with each half. What is lost?
3. **Another language.** Ask the same question in a language of your choice and search again.
4. **For your own project.** Take one document of your project, public or invented. Cut it at its natural places and search it with two questions.'''),
    extra('''# 1. Break the search. Read each list and ask: is the right rule there?
# Five questions, then the best three for each
my_questions = ["is there a limit of finals per day", "what is wp", "do they round 3.74 up?",
                "ابغى اسجل مادة بدون متطلبها", "my friend registered me in a wrong course"]
for my_question in my_questions:
    print(my_question)
    show(search_rules(my_question, 3))
    print()''', '# 1. Break the search\n'),
    extra('''# 2. Cut one rule in the middle and compare the question with each half
# load-bulletin.5 is an old rule. We take it only because it is long
whole = rules["load-bulletin.5"]["text"]
middle = len(whole) // 2          # // divides and drops the rest
first_half = whole[:middle]
second_half = whole[middle:]

# One vector for the question and one for each text
question_text = "Does the minimum load apply in my last semester?"
vectors = llm.embed([question_text, whole, first_half, second_half])
print(f"whole rule:  {cosine(vectors[0], vectors[1]):.2f}")
print(f"first half:  {cosine(vectors[0], vectors[2]):.2f}   {first_half}")
print(f"second half: {cosine(vectors[0], vectors[3]):.2f}   {second_half}")''', '# 2. Cut at another place\n'),
    extra('''# 3. The same question in French
show(search_rules("Puis-je abandonner un cours ?", 3))''', '# 3. Another language\n'),
    extra('''# 4. For your own project (example: a shop)
my_text = """# Returns
Unused products can be returned within 14 days with the receipt.
# Opened software
Opened software cannot be returned.
# Delivery
Delivery inside Riyadh takes two days and costs 25 riyals."""

# cut at the headings, and skip the empty piece before the first one
my_pieces = my_text.split("# ")[1:]
my_vectors = llm.embed(my_pieces)

for my_question in ["I opened the game, can I bring it back?", "how much is shipping"]:
    question_vector = llm.embed([my_question])[0]
    scores = []
    for piece, vector in zip(my_pieces, my_vectors):
        scores.append((cosine(question_vector, vector), piece))
    print(my_question)
    # the best pair has two parts: its score and its piece
    best_score, best_piece = take_best(scores, 1)[0]
    print(best_piece)''', '# 4. For your own project\n'),
)
