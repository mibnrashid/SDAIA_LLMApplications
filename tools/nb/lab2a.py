import os

from .common import check, code, extra, files, how_to_use, md, switch

META = dict(id='2A', file='Lab_2A', day=2, title='Build the search')
HERE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RULES = [f'data/kfupm/rules/{f}' for f in sorted(os.listdir(os.path.join(HERE, 'data', 'kfupm', 'rules')))]

CELLS = [
    how_to_use('2A', 'Build the search',
               'A student asks a question. Your code finds the right rule among 43, first by words and then by meaning, and you measure which search is better.', 2, 50),
    switch(),
    files(*RULES, 'data/kfupm/golden_questions.jsonl', 'labs/saved/rule_vectors.json', more='''
import math, re
from collections import Counter'''),
    md('''*Course demo. Not an official KFUPM service. Check every rule with the registrar.*

## Part 1 · Cut the documents

We have 17 small files with rules. This is one of them, exactly as it is stored. The lines between the two `---` say where the rule comes from.'''),
    code('''raw = open("data/kfupm/rules/load-registrar.md", encoding="utf-8").read()
print(raw)'''),
    md('''The search should return one rule, not a whole file. So we cut each file where a new numbered rule begins: a new line that starts with `## `.'''),
    code('''def load(path):
    text = open(path, encoding="utf-8").read()
    head, body = text.split("---", 2)[1:]                       # the lines at the top, and the rest
    @@ parts = body.split("\\n## ")[1:] ||| parts = [body]  # TODO: cut body at every "\\n## " and drop the first piece, it is only the title: [1:]
    sections = []
    for part in parts:
        first_line, rest = part.strip().split("\\n", 1)
        id, _, title = first_line.partition(" · ")
        sections.append(dict(id=id, title=title, text=rest.strip(), outdated=id in head.split("replaced_by")[0]))
    return sections

SECTIONS = [s for name in sorted(os.listdir("data/kfupm/rules")) for s in load("data/kfupm/rules/" + name)]
print(len(SECTIONS), "sections. Two of them:\\n")
for s in SECTIONS[:2]:
    print(f'[{s["id"]}] {s["title"]}\\n   {s["text"]}\\n')'''),
    check('len(SECTIONS) == 43 and SECTIONS[0]["id"] == "attendance.1"', '43 rules, each with its own number.',
          'Split the body at "\\n## " and take everything from the second piece on: body.split("\\n## ")[1:]'),
    md('''What if we did not look at the headings, and simply cut every 200 characters? Look at where the exception ends up.'''),
    code('''body = raw.split("---", 2)[2].strip()
for start in range(0, len(body), 200):
    print(f"--- piece {start // 200 + 1}\\n{body[start:start + 200]}\\n")'''),
    md('''A cut in the middle of a word is ugly. A cut between a rule and its exception is worse: the first piece looks complete, and it is not.'''),

    md('''## Part 2 · Search by words

The oldest search there is: count how many words of the question also appear in the section.'''),
    code('''def words(text):
    return re.findall(r"[a-z0-9+]+|[\\u0621-\\u064a]+", text.lower())      # English words, numbers, Arabic words

WORDS = {s["id"]: words(s["title"] + " " + s["text"]) for s in SECTIONS}

def shared(question, id):
    @@ return len(set(words(question)) & set(WORDS[id])) ||| return 0  # TODO: how many words are in both? set(a) & set(b) keeps what two sets share, len(...) counts

def top(score, question, k=3):
    order = sorted(WORDS, key=lambda id: -score(question, id))
    return [(id, round(score(question, id), 2)) for id in order[:k]]

for q in ["What GPA do I need for second honors?", "What is the minimum number of credits I must register?"]:
    print(q, "\\n  ", top(shared, q))'''),
    check('shared("second honors GPA", "honors.2") == 3', 'It counts. The first question works.',
          'Turn both word lists into sets, take &, and count: len(set(words(question)) & set(WORDS[id]))'),
    md('''The second question goes wrong. The words `what`, `is`, `the`, `of` and `I` are everywhere, and they count as much as `minimum`. Real keyword search repairs this: **a rare word is worth more than a common one**, and a long section gets no advantage for being long. The formula below is called BM25 and it is still inside most search engines. Read it if you like, then use it.'''),
    code('''N = len(WORDS)
IN_HOW_MANY = Counter(w for ws in WORDS.values() for w in set(ws))
AVERAGE = sum(map(len, WORDS.values())) / N

def keyword(question, id):
    total, ws = 0, WORDS[id]
    for w in set(words(question)):
        n = ws.count(w)
        if n:
            rare = math.log(1 + (N - IN_HOW_MANY[w] + 0.5) / (IN_HOW_MANY[w] + 0.5))      # rare word: high
            total += rare * n * 2.5 / (n + 1.5 * (0.25 + 0.75 * len(ws) / AVERAGE))
    return total

for q in ["What is the minimum number of credits I must register?", "Can I change my major twice?", "متى آخر موعد أعترض على درجتي؟"]:
    print(q, "\\n  ", top(keyword, q))'''),
    md('''Better, and still two problems. *"twice"* and *"at most two"* share no word. And an Arabic question shares nothing at all with English rules: every score is 0, so the list means nothing.'''),

    md('''## Part 3 · Search by meaning

An **embedding** turns a text into a long list of numbers, a position. Texts that mean nearly the same get positions that point in nearly the same direction. Three sentences first.'''),
    code('''A = "Can I drop out of a class?"
B = "Withdrawing from a course"
C = "The library closes at ten tonight"
a, b, c = llm.embed([A, B, C])
print("Each text is now", len(a), "numbers. The first five of A:", [round(x, 3) for x in a[:5]])'''),
    md('''How close are two of them? **Cosine similarity**: multiply the numbers pairwise and add them up, then divide by both lengths. Same direction gives 1, nothing in common gives a much lower number.'''),
    code('''def cosine(x, y):
    dot = sum(p * q for p, q in zip(x, y))
    length_x = math.sqrt(sum(p * p for p in x))
    length_y = math.sqrt(sum(q * q for q in y))
    @@ return dot / (length_x * length_y) ||| return dot  # TODO: divide dot by both lengths

print("by hand, [3, 4] and [4, 3]:", cosine([3, 4], [4, 3]))
print(f"drop a class  and  withdraw from a course: {cosine(a, b):.2f}")
print(f"drop a class  and  the library closes:     {cosine(a, c):.2f}")
print("words in common between A and B:", set(words(A)) & set(words(B)))'''),
    check('abs(cosine([3, 4], [4, 3]) - 0.96) < 0.001', '24 divided by 5 × 5 is 0.96.',
          'The result for [3, 4] and [4, 3] should be 0.96: divide dot by (length_x * length_y).'),
    md('''Now all 43 rules. We made their vectors once and saved them, because the rules do not change between two questions. You only need a vector for the question.'''),
    code('''saved = json.load(open("labs/saved/rule_vectors.json"))["vectors"]
VECTORS = {id: saved.get(id, saved["attendance.1"]) for id in WORDS}
if set(VECTORS) != set(saved):
    print("Finish the first TODO and run again from there. Until then the results below mean nothing.")
GOLDEN = [json.loads(line) for line in open("data/kfupm/golden_questions.jsonl", encoding="utf-8")]
QUESTION_VECTORS = dict(zip([g["question"] for g in GOLDEN], llm.embed([g["question"] for g in GOLDEN])))   # one request for all 26

def meaning(question, id):
    if question not in QUESTION_VECTORS:
        QUESTION_VECTORS[question] = llm.embed(question)[0]
    return cosine(QUESTION_VECTORS[question], VECTORS[id])

for q in ["Can I change my major twice?", "متى آخر موعد أعترض على درجتي؟", "What is the minimum number of credits I must register?"]:
    print(q, "\\n  ", top(meaning, q))'''),
    md('''The Arabic question found `exams.3`, "Appealing a grade", and no word was translated. Look at the last one too: two rules about the minimum load, almost the same score. Remember them, they come back in Lab 2B.'''),

    md('''## Part 4 · Measure it

Two good examples prove nothing. We have 20 questions with the section that answers each one. Two numbers:

- **hit@3**: in how many questions is a right section among the first three?
- **MRR**: 1 for first place, 1/2 for second, 1/3 for third, and the average of all of them.'''),
    code('''ANSWERABLE = [g for g in GOLDEN if g["expect"] == "answer"]

def place(ranking, right):
    """1 if a right section comes first, 2 if second, None if it is not in the list."""
    return next((n for n, id in enumerate(ranking, 1) if id in right), None)

def measure(name, search):
    hits, points, misses = 0, 0, []
    for g in ANSWERABLE:
        p = place(search(g["question"]), g["sources"])
        @@ hits += p is not None and p <= 3 ||| hits += 0  # TODO: add 1 if p is not None and p is 3 or less
        points += 1 / p if p else 0
        if not p or p > 3:
            misses.append(g["question"])
    print(f"{name:10} hit@3 {hits} of {len(ANSWERABLE)}   MRR {points / len(ANSWERABLE):.2f}")
    return hits, misses

def ranking(score):
    return lambda q: [id for id, s in top(score, q, k=43) if s > 0]

kw_hits, kw_misses = measure("keyword", ranking(keyword))
me_hits, me_misses = measure("meaning", ranking(meaning))
print("\\nMissed by keyword search:")
for q in kw_misses:
    print(" -", q)'''),
    check('kw_hits == 16 and me_hits >= 18', 'Now you know, with a number, which search is better on these questions.',
          'p <= 3 is True or False, and Python counts True as 1: hits += p is not None and p <= 3'),
    md('''Read the four misses. Can you say for each one *why* the words failed?'''),

    md('''## Part 5 · Use both

Keyword search and meaning search make different mistakes, so many products merge the two lists. The scores cannot be added, because one goes to 15 and the other to 1. The **places** can. Each list gives a section `1 / (60 + place)` points. The name of this is RRF, reciprocal rank fusion.'''),
    code('''def merge(*lists):
    points = Counter()
    for ranked in lists:
        for p, id in enumerate(ranked[:20], 1):
            @@ points[id] += 1 / (60 + p) ||| points[id] += 0  # TODO: add 1 / (60 + place)
    return points

print("first and fourth: ", round(merge(["x"], ["a", "b", "c", "x"])["x"], 4))
print("second and second:", round(merge(["a", "y"], ["b", "y"])["y"], 4))

def hybrid(question):
    return [id for id, p in merge(ranking(keyword)(question), ranking(meaning)(question)).most_common()]

print()
measure("keyword", ranking(keyword)); measure("meaning", ranking(meaning)); hy_hits, hy_misses = measure("both", hybrid)
print("\\nMissed by both together:", hy_misses)'''),
    check('round(merge(["x"], ["a", "b", "c", "x"])["x"], 4) == 0.032 and hy_hits >= 17', 'The steady one (second and second) beats the one with a single good day.',
          'points[id] += 1 / (60 + p), where p is the place in this list, starting at 1.'),
    md('''**Surprise.** Everybody recommends using both, and on our questions the mix is worse than meaning alone: the weaker list pulls a right answer down. With 20 questions and 43 short rules, meaning search is enough. With 50,000 product codes the result could be the opposite.

The advice you find online is somebody else's measurement. Now you have your own.'''),

    md('''## Part 6 · The function for the next lab'''),
    code('''def search_rules(question, k=4):
    found = []
    for id, score in top(meaning, question, k):
        s = next(s for s in SECTIONS if s["id"] == id)
        found.append(dict(s, score=score))
    return found

for s in search_rules("What is the minimum load?"):
    print(f'{s["score"]}  [{s["id"]}] {s["text"]}{"   <- OUTDATED" if s["outdated"] else ""}')
print("\\nThis whole lab needs about 5 requests, all of them for vectors.")'''),
    md('''Look at the first line. The search did its job: this rule is about the minimum load. It is also the **old** rule. Lab 2B starts here.

---
## Extra tasks

1. **Break the search.** Write five questions a real student could ask, in any language, and the section that answers each one. Measure hit@3 on your five. Whose questions are harder, yours or ours?
2. **A second look.** Take the first eight sections for *"I graduate this term. What is the maximum I can take?"* and let the model put them in order. This is called reranking. Does the order get better, and what did it cost?
3. **Cut by size and measure.** Cut the rules every 300 characters, make new vectors (one request) and measure again. A piece counts as right if it contains the number of the right section or the start of its text.
4. **For your own project.** Take one document of your project, public or invented. Where are the natural places to cut it? Cut it, print the pieces, and search it with two questions.'''),
    extra('''# 1. Break the search
MINE = [("my friend registered me by mistake in a course, how do I get out in week 2", "drop-withdraw.1"),
        ("is there a limit of finals per day", "exams.2"),
        ("ابغى اسجل مادة بدون متطلبها", "closed-sections.2"),
        ("do they round 3.74 up for the best honors", "honors.1"),
        ("what is wp", "drop-withdraw.3")]
for q, right in MINE:
    print(place([id for id, s in top(meaning, q, 43)], [right]), q)''', '# 1. Break the search\n'),
    extra('''# 2. A second look
from pydantic import BaseModel

class Order(BaseModel):
    ids: list[str]

q = "I graduate this term. What is the maximum I can take?"
eight = search_rules(q, k=8)
print("before:", [s["id"] for s in eight])
listed = "\\n".join(f'{s["id"]}: {s["text"]}' for s in eight)
order = llm.ask_json(f"Question: {q}\\n\\n{listed}", Order, system="Order the ids from most to least useful for answering the question. Use every id once.")
print("after: ", order.ids)
print("ids that do not exist:", set(order.ids) - set(WORDS), "(always check what comes back)")
print("cost:  ", llm.usage.log[-1])''', '# 2. A second look\n'),
    extra('''# 3. Cut by size and measure
everything = "\\n".join(f'[{s["id"]}] {s["title"]}. {s["text"]}' for s in SECTIONS)
pieces = [everything[i:i + 300] for i in range(0, len(everything), 300)]
piece_vectors = llm.embed(pieces)
START = {s["id"]: s["text"][:25] for s in SECTIONS}
hits = 0
for g in ANSWERABLE:
    v = QUESTION_VECTORS[g["question"]]
    best = sorted(range(len(pieces)), key=lambda i: -cosine(v, piece_vectors[i]))[:3]
    hits += any(f'[{id}]' in pieces[i] or START[id] in pieces[i] for i in best for id in g["sources"])
print(len(pieces), "pieces, hit@3", hits, "of", len(ANSWERABLE))
print("The number looks fine. Now look at what the model would receive:\\n")
print(pieces[0], "\\n--- cut ---\\n" + pieces[1][:120])''', '# 3. Cut by size and measure\n'),
    extra('''# 4. For your own project (example: a shop)
MY_TEXT = """# Returns
Unused products can be returned within 14 days with the receipt.
# Opened software
Opened software cannot be returned.
# Delivery
Delivery inside Riyadh takes two days and costs 25 riyals."""
mine = [p.strip() for p in MY_TEXT.split("# ") if p.strip()]
my_vectors = llm.embed(mine)
for q in ["I opened the game, can I bring it back?", "how much is shipping"]:
    v = llm.embed(q)[0]
    print(q, "->", repr(mine[max(range(len(mine)), key=lambda i: cosine(v, my_vectors[i]))]))''', '# 4. For your own project\n'),
]
