import os

from .common import check, code, extra, files, how_to_use, md, switch

SAVED = 'labs/saved/temperature_gemma.json'
HAVE = [SAVED] if os.path.exists(os.path.join(os.path.dirname(__file__), '..', '..', SAVED)) else []

META = dict(id='1A', file='Lab_1A', day=1, title='Your first calls')

CELLS = [
    how_to_use('1A', 'Your first calls',
               'You call a model from Python, find out what a call costs, see it forget you, and compare two prompts by counting.', 1, 'In class: Parts 1 to 5 before lunch and Part 6 after it, about 40 minutes. Part 7 is for tonight.'),
    switch(),
    md('''Do you see **Ready**? Then the notebook found your key. The first reply in Part 1 shows that Google accepts it. If you see an error about a key, open the setup page on the course site: it lists every message and what to do.'''),
    files('data/kfupm/messages.jsonl', *HAVE),

    md('''## Part 1 · Say hello

One request goes out, one reply comes back. `llm.usage` counts what you spent.'''),
    code('''answer = llm.ask("Say hello to a new class of programmers. One short sentence.")
print(answer)
print()
print(llm.usage)'''),

    md('''## Part 2 · What a text costs

You pay for tokens: the ones you send and the ones that come back. Below is the same rule in two languages. We send each one and read the number of tokens from the reply. The answers are cut after a few tokens, because here we only want to count.'''),
    code('''ENGLISH = "Every undergraduate must register for at least 13 credit hours in a regular semester."
ARABIC = "يجب على كل طالب في مرحلة البكالوريوس تسجيل 13 ساعة معتمدة على الأقل في الفصل الدراسي العادي."

for name, text in [("English", ENGLISH), ("Arabic", ARABIC)]:
    llm.ask(text, max_tokens=5)
    tokens = llm.usage.log[-1]["tokens_in"]
    words = len(text.split())
    print(f"{name:8} {words} words, {tokens} tokens, {tokens / words:.1f} tokens per word")'''),
    md('''Now the price. A price list says *dollars per million tokens*, with one price for what you send and a higher one for what comes back.'''),
    code('''PRICE_IN = 0.30    # dollars per million tokens we send      (Gemini 3.5 Flash-Lite, paid plan,
PRICE_OUT = 2.50   # dollars per million tokens we get back   checked on 26 December 2026)

def cost(tokens_in, tokens_out):
    @@ return (tokens_in * PRICE_IN + tokens_out * PRICE_OUT) / 1_000_000 ||| return 0  # TODO: tokens in × price in + tokens out × price out, all divided by a million

print(f"1,500 tokens in, 300 out: ${cost(1500, 300):.4f} for one request")
print(f"                          ${cost(1500, 300) * 1000:.2f} for 1,000 requests")'''),
    check('abs(cost(1500, 300) - 0.0012) < 0.00001', 'Right: $0.0012 for one request, $1.20 for a thousand.',
          'cost(1500, 300) should be 0.0012. Multiply each number of tokens by its own price, add the two, divide by 1_000_000.'),

    md('''## Part 3 · Two people talk to the model

The **user** message comes from the person in front of your app. The **system** message comes from you, the developer: what this app is and how it answers. The user never sees it.'''),
    code('''QUESTION = "My tooth has been hurting since yesterday. What should I do?"

@@ SYSTEM = "You are the front desk of a dental clinic. Answer in one sentence of at most 25 words and offer an appointment." ||| SYSTEM = None  # TODO: write a string. Who is the model here, and how long may the answer be? Ask for one sentence.

without_system = llm.ask(QUESTION)
with_system = llm.ask(QUESTION, system=SYSTEM)

print("WITHOUT:", len(without_system.split()), "words\\n" + without_system[:400], "...\\n")
print("WITH:", len(with_system.split()), "words\\n" + with_system)'''),
    check('SYSTEM and len(with_system.split()) <= 45', 'Same question, and now the length is your decision.',
          'SYSTEM should be a text in quotes that asks for one short sentence.'),

    md('''## Part 4 · Temperature

Before each token, the model has a score for every candidate. The scores are turned into chances, and one candidate is drawn. Temperature changes that step: **divide every score by the temperature first**.

You can calculate it yourself, with no model at all.'''),
    code('''import math, random

WORDS, SCORES = ["registrar", "dean", "library"], [2, 1, 0]

def chances(scores, temperature):
    @@ weights = [math.exp(s / temperature) for s in scores] ||| weights = [math.exp(s) for s in scores]  # TODO: divide each score by the temperature
    return [w / sum(weights) for w in weights]

random.seed(4)
for t in [0.5, 1, 2]:
    p = chances(SCORES, t)
    drawn = random.choices(WORDS, p, k=12)
    print(f"temperature {t:<4}", "  ".join(f"{w} {x:.0%}" for w, x in zip(WORDS, p)))
    print("   12 draws:", " ".join(w[0] for w in drawn), "\\n")'''),
    check('round(chances([2, 1, 0], 0.5)[0], 2) == 0.87', 'Low temperature: the first word wins almost every time. High: the others get a chance.',
          'At temperature 0.5 the first word should have 87%. Change s to s / temperature.'),
    md('''Now with a real model. Our main model ignores the temperature setting, as many new models do, so this cell uses **Gemma**, with the same key. Gemma is often busy. If it does not answer, the cell shows the run we saved.'''),
    code('''USE_SAVED = False
ASK = "Finish this sentence with a few words: The student opened the door and found"

try:
    if USE_SAVED:
        raise RuntimeError("USE_SAVED is on")
    gemma = LLM("gemma", timeout=25, verbose=False)
    answers = {t: [gemma.ask(ASK, temperature=float(t), retries=0) for _ in range(3)] for t in ["0.0", "1.5"]}
except Exception as problem:
    saved = json.load(open("labs/saved/temperature_gemma.json", encoding="utf-8")) if os.path.exists("labs/saved/temperature_gemma.json") else {}
    print("Gemma did not answer:", str(problem)[:60])
    print("Showing our saved run of", saved["when"], "\\n") if saved else print("Try this cell again later. The bars above show the same effect.")
    answers = saved.get("answers", {})

for t, names in answers.items():
    print(f"temperature {t}: {len(set(names))} different answers of {len(names)}")
    for n in names:
        print("    ", n[:90])'''),

    md('''## Part 5 · It forgets

Two calls, one after the other.'''),
    code('''FIRST = "My name is Sara and my GPA is 3.4. Please remember that."
SECOND = "What is my GPA?"

reply_1 = llm.ask(FIRST)
print("1:", reply_1, "\\n")
print("2:", llm.ask(SECOND))'''),
    md('''Every call starts from zero. A chat that remembers is a program that sends the old messages again. A conversation is a list, in order, and each message says who wrote it: `user` or `assistant`.'''),
    code('''messages = [
    @@ {"role": "user", "content": FIRST}, {"role": "assistant", "content": reply_1}, ||| # TODO: add two messages here: FIRST from the "user", then reply_1 from the "assistant"
    {"role": "user", "content": SECOND},
]
answer = llm.chat(messages).content
print(answer)
print("\\nTokens sent this time:", llm.usage.log[-1]["tokens_in"])'''),
    check('"3.4" in answer and len(messages) == 3', 'It "remembers", because you sent everything again. You also paid for it again.',
          'The list needs three messages: FIRST (user), reply_1 (assistant), SECOND (user).'),

    md('''## Part 6 · Two prompts, ten messages

A student desk receives messages, and code must send each one to the right place. The model reads the message and answers with one label. Here are ten messages, the harder ones from our list of thirty, with the label a person gave them.'''),
    code('''everything = [json.loads(line) for line in open("data/kfupm/messages.jsonl", encoding="utf-8")]
HARD = ["M02", "M04", "M06", "M11", "M13", "M23", "M25", "M26", "M27", "M29"]
TEN = [m for m in everything if m["id"] in HARD]
for m in TEN:
    print(f'{m["intent"]:15} {m["text"]}')'''),
    code('''PROMPT_A = """Say what the student wants. Choose exactly one: ask_rule, calculate_gpa, check_seats, write_petition, other."""

def run(prompt):
    right = 0
    for m in TEN:
        reply = llm.ask("<message>" + m["text"] + "</message>", system=prompt)
        ok = reply == m["intent"]
        right += ok
        print("✓" if ok else "✗", f'{m["text"][:48]:50}', reply[:60].replace("\\n", " "), "" if ok else f'   (right: {m["intent"]})')
    print(f"\\n{right} of {len(TEN)} right")
    return right

right_a = run(PROMPT_A)'''),
    md('''Read the lines with ✗ before you change anything. Some replies have the right idea with extra words or stars around the label, and code cannot use those. Others are the wrong label: which one, and why?

Prompt B says what each label means. Four lines are written. The fifth is yours, and it matters most: what belongs in `other`? Think of the message about the easy course, and the one about raising a grade.'''),
    code('''@@ OTHER = "thanks, small talk, opinions, or anything the desk cannot do" ||| OTHER = "..."  # TODO: say in one line what belongs in "other"

PROMPT_B = f"""You sort messages for a university registration desk.
Choose exactly one label:
- ask_rule: asks what is allowed, required, or when a deadline is
- calculate_gpa: wants a GPA worked out, now or after a future grade
- check_seats: asks if a course or section has space
- write_petition: wants a petition or its wording written
- other: {OTHER}

Reply with the label only."""

right_b = run(PROMPT_B)
print(f"Prompt A: {right_a} of 10.  Prompt B: {right_b} of 10.")'''),
    check('len(OTHER) > 12 and right_b >= 8 and right_b >= right_a', 'Two prompts, the same messages, a count. That is how you compare prompts from now on.',
          'Write what belongs in "other": opinions, thanks, and things the desk cannot do. Then read the lines with ✗ again.'),
    md('''Ten messages are few, and the same prompt can give another count tomorrow. On Day 4 we test properly. The habit starts here: **same messages, both prompts, count**.'''),

    md('''## Part 7 · Another model, the same code

The name of the company is in one place only, so we can ask somebody else. Three messages, the same prompt B.'''),
    code('''OTHER_MODEL = "gemma"  # also possible with their own keys: "groq", "claude"
try:
    second = LLM(OTHER_MODEL, timeout=25)
    for m in TEN[:3]:
        print(f'{m["intent"]:15} {second.ask("<message>" + m["text"] + "</message>", system=PROMPT_B, retries=0)}')
except Exception as problem:
    print("No answer from", OTHER_MODEL, "right now:", str(problem)[:80])'''),
    md('''## What did this lab use?'''),
    code('''print(llm.usage)
print(f"On the paid plan this would cost ${cost(llm.usage.tokens_in, llm.usage.tokens_out):.4f}. Your free key pays nothing.")'''),

    md('''---
## Extra tasks

1. **A third prompt.** Add two or three solved examples to prompt B, close to the border between two labels. Does the count change?
2. **Ask five times.** Ask *"What is the minimum number of credits per semester at KFUPM? Answer with a number."* five times. Same answer? Is it right? (We find out tomorrow.)
3. **On your own computer.** Install Ollama, run `ollama pull qwen3.5:4b`, copy `llm.py` next to a Python file and use `LLM("local")`. No key, no internet, no bill. How fast is it?
4. **For your own project.** Write three messages that your application could receive, and one system message. Run it. Which reply would you not show to a customer?'''),
    extra('''# 1. A third prompt with examples
PROMPT_C = PROMPT_B + """

Examples:
<message>Can I drop a course in week 3?</message> -> ask_rule
<message>is ICS 104 easy?</message> -> other
<message>dont check MATH 101, i want PHYS 101 seats</message> -> check_seats"""
right_c = run(PROMPT_C)
print(f"A {right_a}, B {right_b}, C {right_c}")''', '# 1. A third prompt with examples\n'),
    extra('''# 2. The same question five times
for i in range(5):
    print(llm.ask("What is the minimum number of credits per semester at KFUPM? Answer with a number."))
print("The rule today is 13. An older rule said 12, and that is what the model read during training.")''', '# 2. The same question five times\n'),
    extra('''# 3. On your own computer (this runs outside Colab)
# from llm import LLM
# print(LLM("local").ask("Say hello."))''', '# 3. On your own computer: nothing to write here\n'),
    extra('''# 4. For your own project (example: a furniture shop)
MY_SYSTEM = "You answer messages for a furniture shop in Riyadh. One or two sentences. If you do not know, say that a colleague will call back."
for text in ["wheres my sofa, order 1182??", "Do you deliver to Abha and what does it cost", "the table has a scratch, i want my money back NOW"]:
    print("-", text, "\\n ", llm.ask(text, system=MY_SYSTEM), "\\n")
# The delivery price is the reply to look at: nobody told the model a price.''', '# 4. For your own project\n'),
]
