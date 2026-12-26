# Day 1 · Talk to the model · notes for Musa

Slides: `slides/day1.html` (press **N** for the notes of each slide). Labs: 1A and 1B. **New** marks what your August course did not have.

---

## Your hour before class

| Time | Do this |
|---|---|
| 8:00 – 8:08 | Connect to the phone hotspot, open a terminal in the project folder, run `git push`. Then open the site and one Colab link. Nothing works for the students until this is done. |
| 8:08 – 8:15 | Results page, tab **Names**: check that the class code is set, and paste the names if you have them. Write the code on the board. |
| 8:15 – 8:30 | Read **Ten things to be sure of** below, twice. Say each one aloud once. |
| 8:30 – 8:42 | Click through these slides only: 1.12, 1.16, 1.22, 1.29, 1.35, 1.46, 1.50, 1.74 to 1.77, 1.99, 1.107, 1.109. Read their notes. |
| 8:42 – 8:52 | Open Lab 1A in Colab with **your free key** and run it to Part 5. If you see *Ready* and a reply, the class will too. |
| 8:52 – 8:58 | Try the three moving pictures: 1.25, 1.30 and 1.99. Move every control once. |
| 8:58 – 9:00 | Open slide 1.01, the pre-test in a second tab, the setup page in a third. |

**Only 30 minutes?** Push (5), ten things (12), slides 1.22, 1.50, 1.77 and 1.107 (5), first two cells of Lab 1A (5), site tabs (3). That is enough to teach from the slides.

---

## Ten things to be sure of

1. **The model does one thing.** It gives every possible next piece of text a score, one piece is picked, and it starts again. There is no plan and no fact check anywhere in that circle.
2. **A wrong answer is made in the same way as a right one.** Our model says the minimum load is 12 credit hours, three times out of three. The rule today is 13. It has probably read the old page.
3. **A token is a piece of text.** In English about 1.3 tokens for each word in our messages, in Arabic about 1.7. Formal Arabic costs clearly more than English. Short chat messages cost about the same.
4. **Temperature divides the scores before they become chances.** Scores 2, 1, 0 give 67%, 24%, 9% at temperature 1, and 87%, 12%, 2% at 0.5. It changes how boldly the model picks. It does not make it smarter. Our main model ignores the setting.
5. **Thinking is hidden text, and you pay for it as output.** The same multiplication: about 9 tokens and wrong five times, or about 1,339 tokens and right five times.
6. **Price of one answer.** 1,500 tokens in and 300 out at $0.30 and $2.50 per million is $0.0012. A thousand of them cost $1.20.
7. **The API remembers nothing.** A chat remembers because the program sends all the old messages again.
8. **A prompt is judged by counting.** Same messages, both versions, count. Our first prompt got between 25 and 29 of 30 with nobody changing a word, so repeat a run before you trust a small difference.
9. **Valid and correct are two numbers.** All 30 replies fit the form, 27 were right in every field. "15 credits" is a legal value and still the wrong one.
10. **Free limit: 15 requests a minute.** Google's own error message says so. `llm.py` waits and goes on. The daily count starts again at 11:00 in the morning here.

---

## Before Act 1 (about 50 minutes)

Introductions take 20 minutes for 20 people, so keep each to 30 seconds. The second question, one boring task with text that you repeat every week, is where the project ideas come from. Write them on the board and leave them there.

The pre-test takes 15 minutes. The first time, the page asks for the class code. A student whose code does not work can press *I cannot use the code* and type a name. Nobody has to wait.

If you are late already, skip 1.13 and tell the clock slide in one sentence.

## Act 1 · What are we building?

**The idea.** An application built on an LLM is normal software with one unusual part. That part reads messy human text very well, and it can give a different result for the same input. So the code around it must be stricter than usual.

**Why it matters.** People choose a model first and think about the rest later. Most of the work, and most of the failures, are in the rest.

**Draw this.** Five boxes in a row: page, check who is asking, model, check the answer, page. Circle the third one. "You can already build four of these."

**What they get wrong.** They send everything to the model, also sums and yes or no rules. If you can write it as an `if`, write the `if`.

**Two likely questions**
- *Is ChatGPT an LLM or an application?* An application. It searches, uses tools and keeps your chats. The model is the part underneath.
- *Is RAG better than an agent?* They answer different questions. RAG looks something up first. An agent chooses its next step. One product can do both.

## Act 2 · How an LLM works

**The idea.** Score every possible next token, turn the scores into chances, pick one, repeat.

**Why it matters.** After this act they can predict failures. Sums, letter counts, today's facts and private rules: all four come from the same circle.

**Draw this.** The scores 2, 1, 0. Raise e to each one: 7.39, 2.72, 1.00. The sum is 11.11. Divide: 67%, 24%, 9%. Leave it on the board, because Lab 1A calculates it in Python.

**What they get wrong**
- "Hallucination is a bug they will repair." There is no separate faulty mode. The machine is running normally.
- "Temperature zero makes it correct." It makes it repeat itself. It said 12 every time.
- "It learned from what I told it." The model is a frozen file. Your chat changes nothing in it.

**Two likely questions**
- *Why does it sometimes say "I do not know"?* It has seen many examples of careful answers to questions about live things such as weather. A rule in a handbook does not look like one of those, so it answers.
- *How does it know Arabic, if the pieces are made for English?* The pieces come from all its training text, and Arabic was in it, only less. So the pieces are shorter and there are more of them.

## Act 3 · Choosing a model

**The idea.** Start from the data and the task. May this text leave the building? How hard is the task? How many requests a day? Then test two or three models on ten of your own questions.

**New: thinking levels.** In August you could mostly treat models as one speed. Now nearly every model can write hidden notes first, and you choose how much. Two facts are enough. It repairs problems with several steps. It costs output tokens and seconds, and on easy tasks it buys nothing.

**Draw this.** The price sum of slide 1.50, slowly, on the board. Then ask what 8,000 students with three questions a day cost: 24,000 requests, about $29 a day.

**What they get wrong.** "Open means free." A graphics card, electricity and somebody on call at night are not free.

**Two likely questions**
- *Which model is the best?* Best at what, for whose data, at what price per thousand requests? Ask for their ten test questions.
- *Can we send company documents to the free plan?* No. On Google's free plan the text may be used to improve their products. On the paid plan it is not. Checked on 26 December 2026.

## Act 4 · The first call, and Lab 1A until lunch

**The idea.** One envelope goes out with everything the model needs. One comes back with the text, the reason it stopped, and the token counts.

**Draw this.** Two envelopes with nothing between them. In the first, "my GPA is 3.4". In the second, "what is my GPA?". That empty space between them is why it forgets.

**What they get wrong.** They think `max_tokens` makes an answer short. It cuts it in the middle of a word. A short answer has to be asked for in words.

**Two likely questions**
- *Where is my key stored?* In Colab Secrets, connected to their Google account. The notebook holds only the name, so sharing the notebook does not share the key.
- *What if my key leaks?* Delete it on the page where it was made, make a new one, and look for where it was visible.

## Act 5 · Prompts that hold

**The idea.** We build one prompt in steps, and each step repairs a failure we have read. Run it, read what failed, change one thing, count again.

| Prompt | Right, of 30 |
|---|---|
| Open question | no usable label |
| + list of five labels | 26 (25 to 29 in five runs) |
| + what each label means | 29 (every time) |
| + three examples | 30 (every time) |

**Why it matters.** Without the count, all the lines of a prompt look equally important. They are not.

**What they get wrong**
- They add "be accurate" or "do not make things up". The model has no way to follow that. A list of allowed answers and an exit for the rest work better.
- They give one example, and everything starts to look like that example.
- They change three things at once and do not know which one helped.

**Two likely questions**
- *Does "You are an expert" help?* We tried. The reply hardly changed. A role sets tone and subject, it adds no knowledge.
- *30 of 30, so are we finished?* No. We wrote the examples after reading these messages, so new ones will do worse. On Wednesday we keep separate test cases.

## Act 6 · Output your code can use · **New: typed output with repair**

This act is the one to be most careful with, because Monday to Wednesday need it.

**The idea.** A schema is a form. It says which fields exist, which type each has, which words are allowed and which fields may stay empty. The model fills in the form and Pydantic checks it. If a field breaks a rule, we send the model its own answer with the exact error, at most twice. After that a person gets the message.

**What changed since August.** Then we asked for JSON in the prompt and hoped. Now most providers can enforce the form while the model writes: at each step the pieces that would break it cannot be picked. The fields and the allowed words are then certain. Fine rules, such as the pattern of a course code, are still checked on our side. The provider let "math 101" through, and Pydantic stopped it.

**The sentence to repeat all afternoon.** "The form checks the shape. Only a person can tell you if it is true."

**Draw this.** Three words with arrows: *try → repair → stop*. Under *stop*, a stick figure.

**What they get wrong**
- They make every field required. Then the model has to invent: for the weather question it wrote a course called "unknown" and 0 credits, and all of it was valid.
- They report the valid rate and call it accuracy.

**Two likely questions**
- *Why not repair five times?* If it fails twice after reading the exact error, the message usually does not fit the form. A third try only costs money.
- *Why did it write 15 when the student asked about 19?* There are three numbers in the message, and our description only said "credits". The description of a field is part of the prompt. They repair exactly this in Lab 1B.

---

## Lab 1A · Your first calls

| Part | What happens | Where people get stuck |
|---|---|---|
| First cell | Installs, loads `llm.py`, prints **Ready** | Name of the secret misspelled, or *Notebook access* switched off. The setup page lists every message |
| 2 Cost | Same rule in English and Arabic, then the cost function (TODO) | They forget to divide by a million |
| 3 Roles | Same question with and without a system message (TODO) | Quotes missing around the text |
| 4 Temperature | The chances by hand (TODO), then real answers from Gemma | Gemma is often busy. The cell then shows our saved run, and that is fine |
| 5 Forgets | Two calls, then the conversation sent again (TODO) | The three messages must be in order, separated by commas |
| 6 Two prompts | Ten messages with prompt A and prompt B (TODO: the line for `other`) | They write "anything else". Ask what "raise my grade" is |

**Stop before lunch after Part 5.** Part 6 needs Act 5.

**When a cell seems to hang,** read what it printed. *429, too many requests in one minute* means it is waiting and will go on by itself. Part 6 sends 20 requests, so nearly everybody will see this once.

**Key trouble on the network?** Two people can work on one screen until lunch. Do not let anybody share a key across a table: the limit belongs to the key's project, so everyone stops together.

## Lab 1B · From message to data

| Part | What happens | Where people get stuck |
|---|---|---|
| 1 Just ask | JSON inside three backticks, with labels it chose itself. `json.loads` fails | Nothing to write. Ask them to read both replies |
| 2 The form | Add `other`, limit the credits (2 TODOs) | A missing comma or bracket. After a change, run the cell again |
| 3 Fill it in | One line with `ask_json` (TODO) | `StudentRequest` in quotes. It is a class, not a text |
| 4 Repair | The error message goes back to the model (TODO) | They forget the `f` before the quotes |
| 5 Way out | Weather question, two forms | Nothing to write. This is the best moment for a discussion |
| 6 Count | Ten messages: valid 10, correct 7 in our run. Better description: 8 | `all(...)` needs a loop over the fields (TODO) |

**The moment to stop everybody:** when the first count is on the screens. Ask who has valid 10 and correct 10. Usually nobody. Then ask which number they would show their manager.

People who are ahead: extra task 1, "make it valid and wrong".

---

## If time runs out

Drop the slides marked *(cut first)* in the notes: 1.13, 1.27, 1.34, 1.43, 1.44, 1.48, 1.79, 1.85, 1.88, 1.113. If Act 6 starts after 2:10, show the gate (1.99), then 1.100 to 1.102, 1.105, 1.107 and 1.109, and start the lab. The rest of Lab 1B is homework, and the solved version is on the site.

## Before they leave

Team of two or three and one sentence about the idea, sent tonight with the project form. Five real example inputs, with invented names. They keep the same key for tomorrow.
