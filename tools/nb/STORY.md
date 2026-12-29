# How Labs 2A to 4B are written (since 29 December)

Musa opens the **solved** version on the projector and explains it line by line. Students follow and run it. So the solved notebook is the main product, and **the code is the lesson**. The old labs were stopped in class: too many topics mixed, no clear goal, dense code without comments.

## The lab

- One question at the top, with a small picture of the steps and the final result they will see (`opening()`, and `META['steps']`, `META['result']`).
- One story. Every block uses the result of the block before it. Nothing appears before it is needed. The parts have the numbers of the picture. **Somebody who reads only the headings understands the story.**
- Many topics are fine, but one after the other, never two in one cell.
- Simple does not mean less: every topic and result of the old lab stays (or moves where the plan says).

## One block

1. A heading that names the step: `## Step 3 · Turn the text into numbers`. (In 3A to 4B: `## Part 3 · ...`, because the slides name the parts. Blocks inside a part get `### 3.1 · ...`.)
2. One or two simple sentences: what we do now, and why we need it.
3. **One code cell with one idea, about 5 to 12 lines.** Split longer functions: first the steps in plain code on ONE example, print each result, and then the same lines in a function.
4. The output explains itself: labels, and real text. No bare numbers, no raw dictionaries that nobody can read.
5. `happened("...")`: one sentence. It must be true for every run. Where the model answers freely, say what to look at, not what it said.

## The code

- A comment above every line or pair of lines that does something new: what it does and why, in words that Musa can say aloud. Also `for`, `with open`, f-strings and slices the first time they do real work.
- Clear names: `question_vector`, `best_rule`. No `s`, `q`, `k`, `r`, `tmp`.
- Simple loops, one action per line. No lambda, no nested comprehension, no `and/or` tricks, no `;`, no conditional expression inside an f-string, no walrus, no code golf. A plain `for` loop with `append` is better than a comprehension the first time.
- Sorting: build a list of pairs (score, name), then `sorted(pairs, reverse=True)`. Say in the comment that Python sorts pairs by their first value.
- A special Python word (`async`, `zip`, `**arguments`, `enumerate`, `class ... (BaseModel)`) gets one short comment the first time.
- Lines at most 100 characters.
- Downloads and helpers that are not the topic go into `setup(...)`, the one collapsed cell at the top. If the lab uses a helper from there, say in one sentence what it does.

Test for every line: can Musa explain it in one simple sentence? If not, **rewrite the line, not the comment.**

## For the students

- After each part one small `try_it("...", '''code''')`: change a value or a question and see what happens. The code cell starts with the thing to change, marked `# change this`. It must also run unchanged.
- No catch-up cells, no `check(...)` cells, no ✅.
- The unsolved version is the same notebook with **3 to 5 important lines left out**: `blank(solved, unsolved, hint)`. Each stands in its own small cell of 1 to 3 lines. `unsolved` keeps the comment that says what the line should do, has `# YOUR LINE`, and gives the name a **harmless value of the right type** (`similarity = 0`), so that every later cell still runs without an error. The hint has the line with a gap, and says what you should see when it is right.
- 3 to 4 extra tasks for home at the end, numbered `1. ` to `4. `, one of them "For your own project". Answers with `extra(answer, '# 1. ...\n')`. The extra code follows the same rules.
- At the very end before the extras: a short "What you built", 3 to 5 lines, which repeats the answer to the question at the top.

## Language

Simple English for non-native speakers. Short sentences. No slogans, no jokes that need explaining, no "not X, it's Y". A term is explained the first time in the same sentence. Everybody is "they". Never invent a number: every number in a text comes from a run of this notebook or from `content/lab-results.md`. KFUPM rules only from `data/kfupm/rules/`. Arabic only as example data. Never name a model or a provider outside the setup cell. No mention of an AI assistant as author.

## A model block

```python
    md('''## Step 5 · Measure how close two texts are

We have two lists of numbers. Now we need one number that says: how similar are they? This number is called **cosine similarity**. We work it out by hand, with two very short vectors.'''),
    code('''# Two very short vectors, so that we can check the result on paper
first_vector = [3, 4]
second_vector = [4, 3]

# Multiply number by number, and add the results: 3 x 4 + 4 x 3
total = 0
for first_number, second_number in zip(first_vector, second_vector):     # zip walks through both lists together
    total = total + first_number * second_number

print("3 x 4 + 4 x 3 =", total)'''),
    happened('we have 24. The number is large when both vectors are large in the same places.'),
```
