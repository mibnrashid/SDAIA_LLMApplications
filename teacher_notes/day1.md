# Day 1 · Talk to the model · notes for Musa

Slides: `slides/day1.html`, 125 slides. Press **P** for the notes of each slide. The notes of the 88 slides you teach begin with `[CORE]`, the notes of the 37 you may skip begin with `[DEEPER]`. Labs: 1A and 1B.

This is the new deck of 28 December. You taught the older one on 27 December, so this page is for the next class, and for students who come back with a question. The times are an estimate and were not tried with a class.

---

## Your hour before class

| Time | Do this |
|---|---|
| 8:00 – 8:10 | Open the site and one Colab link on the hotspot. Results page, tab **Names**: is the class code set? Write it on the board. |
| 8:10 – 8:25 | Read **Ten things to be sure of**, twice. Do the sums of 1.37, 1.60 and 1.82 once on paper. |
| 8:25 – 8:42 | Click through these slides and read their notes: 1.16, 1.22, 1.24, 1.37, 1.43, 1.53, 1.57, 1.58, 1.72, 1.77, 1.95, 1.101, 1.102, 1.114, 1.119. |
| 8:42 – 8:52 | Lab 1A in Colab with **your free key**, to Part 5. If you see *Ready* and a reply, the class will too. |
| 8:52 – 9:00 | Try the three moving pictures: 1.26, 1.39 and 1.104. Open slide 1.01, the pre-test in a second tab, the setup page in a third. |

**Only 30 minutes?** Ten things (12), slides 1.37, 1.57, 1.77, 1.102 (6), the first cells of Lab 1A (5), site tabs (3), slide 1.104 (4).

## The day

| Time | What |
|---|---|
| 9:00 – 10:05 | 1.01 to 1.16: introductions, pre-test, Act 1. Stop at the wrong 12 |
| 10:15 – 10:21 | 1.17 to 1.20: end of Act 1 with the quick check |
| 10:21 – 10:52 | Act 2, how an LLM works |
| 10:52 – 11:05 | 1.49, 1.50, then 1.51: everybody makes the key. Who is stuck uses the break |
| 11:15 – 11:32 | Rest of Act 3: 1.53, 1.54, 1.56 to 1.62 |
| 11:32 – 11:56 | Lab 1A, Parts 1 to 5 (slide 1.64). Stop at 11:56 |
| 11:56 – 12:00 | Quick check 1.66 |
| 1:00 – 1:28 | Act 4, prompt engineering, to 1.84 |
| 1:28 – 1:43 | Lab 1A, Part 6 (slide 1.85). Who has not finished Part 5 does it first |
| 1:43 – 1:50 | 1.86 and the quick check 1.87 |
| 2:00 – 2:20 | Act 5: 1.88, 1.89, 1.91, 1.94, 1.95, 1.97, 1.98, 1.101, 1.102, 1.104, 1.105 |
| 2:20 – 2:41 | Lab 1B (slide 1.108): Parts 1 to 4 and the first count of Part 6 |
| 2:41 – 2:50 | Quick check 1.110, then 1.112, 1.114 and 1.119 |
| 2:50 – 3:00 | Close: 1.122, 1.124, 1.125, and time to find a team |

**The tight place is after 2:00.** Say the section slide 1.111 in one sentence. Never leave out 1.119, because tonight the teams choose their data.

To jump, change the number after `#` in the address of the deck.

---

## Ten things to be sure of

1. **Next-token prediction.** The model gives every possible next token a score, one token is picked, and it starts again. No step checks if the text is true.
2. **A wrong answer is made in the same way as a right one.** Our model says the minimum load is 12 credit hours, three times out of three. The rule today is 13. An old page still says 12.
3. **A token is a piece of text.** In English count the words and add one third. Our formal Arabic sentence needed 22 tokens and the English one 14. A short chat message costs about the same in both languages.
4. **Softmax and temperature.** The scores 2, 1, 0 give 67%, 24%, 9% at temperature 1, and 87%, 12%, 2% at 0.5. A low temperature makes the same answer come again, also a wrong one. Our main model ignores the setting.
5. **A reasoning model writes hidden text first, and you pay for it as output.** The same multiplication: 9 tokens and wrong five times, or 1,339 tokens and right five times.
6. **Price of one answer.** 1,500 tokens in and 300 out at $0.30 and $2.50 per million is $0.0012. A thousand of them cost $1.20.
7. **The API is stateless.** A chat remembers because the program sends all the old messages again. Request four of a chat has seven messages.
8. **A prompt is judged by counting.** Our first prompt got between 25 and 29 of 30 with nobody changing a word, so repeat a run before you trust a small difference.
9. **Valid and correct are two numbers.** All 30 replies fit the form, 27 were right in every field. "15 credits" is a legal value and still the wrong one.
10. **Rate limit of the free plan: 15 requests a minute and 500 a day.** `llm.py` waits and goes on. The daily count starts again at 11:00 in the morning here.

---

## Before Act 1

Introductions take 20 minutes for 20 people, so keep each to 30 seconds. The second question, one boring task with text that you repeat every week, is where the project ideas come from. Write them on the board and leave them there.

The pre-test takes 15 minutes. The first time, the page asks for the class code. A student whose code does not work can press *I cannot use the code* and type a name. Nobody has to wait.

## Act 1 · LLM applications

**Say.** An LLM is a program that predicts how a text continues. An LLM application is normal software in which one step is done by such a model. Code decides who may ask, and code checks what comes back.

**Draw this.** Five boxes in a row: page, check who is asking, model, check the answer, page. Circle the third one. "You can already build four of these."

**Ask.** Has ChatGPT a login because it is an LLM? *No. ChatGPT is the application. The LLM is one part of it.*

**The usual mistake.** They send everything to the model, also sums and yes or no rules. If you can write it as an `if`, write the `if`.

**Likely question**
- *Is RAG better than an agent?* They answer different questions. RAG looks something up first. An agent chooses its next step. One product can do both.

## Act 2 · How an LLM works

**Say.** The model gives every token a score, one token is picked, and everything starts again. The scores become probabilities with softmax, and the temperature divides the scores before that.

**Draw this.** The scores 2, 1, 0. Raise e to each one: 7.39, 2.72, 1.00. The sum is 11.11. Divide: 67%, 24%, 9%. Leave it on the board, because Lab 1A Part 4 and slide 1.98 use the same numbers.

**Ask.** The best token has 67 percent. How often does it lose? *One time in three. So two answers to one question are normal.*

**The usual mistakes**
- "Hallucination is a bug they will repair." The machine is running normally when it happens.
- "It learned from what I told it." The model is a frozen file. A chat changes nothing in it.

**Visuals**
- 1.26: press *Cut into tokens* once, and the cuts disappear. Choose *Student: any seat left?* and let them vote. Press again: 10 and 9.
- 1.39: temperature 1, *Pick 20*. Drag to 0.2, *Pick 20*. Drag to 2, *Pick 20*. The dots are cleared each time you drag.

**Likely questions**
- *Why does it sometimes say "I do not know"?* It has seen many careful answers to questions about live things such as weather. A rule in a handbook does not look like one of those, so it answers.
- *Can it not count letters?* When it may write, it copies the words, marks each letter and is usually right: 4 of 5 in our test. When it must reply with only the number, it was wrong 5 of 5 times.

## Act 3 · Calling a model from code

**Say.** Your code sends one request with everything the model needs. One response comes back with the text, the finish reason and the token counts. The next call starts from zero.

**Draw this.** Two envelopes with nothing between them. In the first, "my GPA is 3.4". In the second, "what is my GPA?". Then the price: 1,500 × 0.30 + 300 × 2.50 = 1,200, divided by a million, $0.0012.

**Ask.** How many messages are in request four of a chat? *Seven. Each turn adds two.*

**The usual mistake.** They think `max_tokens` makes an answer short. It cuts it. Ask for one sentence in the prompt.

**Likely questions**
- *Where is my key stored?* In Colab Secrets, connected to the Google account. The notebook holds only the name, so sharing the notebook does not share the key.
- *What if my key leaks?* Delete it on the page where it was made, make a new one, and look for where it was visible.

## Act 4 · Prompt engineering

**Say.** A prompt in an application must work for messages that we have never seen. We start simple, read the failures, change one thing and count again.

| Prompt | Right, of 30 |
|---|---|
| Open question | no usable label |
| + list of five labels (zero-shot) | 26 (25 to 29 in five runs) |
| + what each label means | 29 (every time) |
| + three examples (few-shot) | 30 (every time) |

**Ask.** Version 1 has 27 and a new version has 28. Is it better? *Nobody knows. 28 is inside the range of version 1. Run both several times.* On slide 1.71 let the room find the reason for each of the four errors.

**The usual mistake.** They put the failed message into the prompt as an example, and the count goes up. Now the test has lost its value.

**Likely questions**
- *Does "You are an expert" help?* We tried. The reply hardly changed. A role sets tone and subject, it adds no knowledge.
- *Do the tags stop an attack?* No. They repaired our accident on 1.77. An empty line helped there too, so the case is fragile. Wednesday is about attacks on purpose.

## Act 5 · Structured output

Be most careful with this act, because Monday to Wednesday need it.

**Say.** Code needs the same field names and the right types each time. A schema is a form. The model fills it in, and Pydantic checks every rule. If one is broken, the model gets its own reply and the exact error, at most twice. Then a person takes over.

**Draw this.** Three words with arrows: *try → repair → stop*. Under *stop*, a stick figure.

**Ask.** The student has 15 credits, adds 4 and asks about 19. The form says 4. Which rule catches this? *None. 4 is a legal number. Only a comparison with a right answer shows it.*

**The usual mistakes**
- "It is validated, so it is right." 30 of 30 were valid and 27 were correct.
- They make every field required. Then the model has to invent: for the weather question it wrote a course called "unknown" and 0 credits.

**Visual 1.104.** It waits. Ask for a guess, then press **Send** each time:
1. Untick *Course like SWE 363*. The small letters go through, "still wrong".
2. Tick it again. Choose *15 credits, is 19 allowed?*. It passes with 15, "still wrong".
3. Choose *the weather tomorrow*. Untick *Exit value*. "unknown" is refused, and the repair invents CSE 101.

**Likely question**
- *Why not repair five times?* If it fails twice after reading the exact error, the message usually does not fit the form. A third try only costs money.

## Act 6 · Choosing a model

**Say.** First ask if the text may go to this company. Then take a small model and test it on your own inputs. Everything you send on Google's free plan may be read by people, so use only public or invented data.

**Ask.** Would high effort repair the 12 credit hours? *There is no reason to expect it. Thinking adds steps and no new facts. We did not test it.*

**The usual mistake.** "Open-weight means private." Only when it runs on your own machine.

**Likely question**
- *Which model is the best?* Best at what, for whose data, at what price for a thousand requests? Ask for their ten test questions.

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

**Stop before lunch after Part 5.** Part 6 needs Act 4. Part 7 is for tonight.

**When a cell seems to hang,** read what it printed. *429, too many requests in one minute* means it is waiting and will go on by itself. Part 6 sends 20 requests, so nearly everybody will see this once.

**Key trouble on the network?** Two people can work on one screen until lunch. Do not let anybody share a key across a table: the limit belongs to the key's project, so everyone stops together.

## Lab 1B · From message to data

| Part | What happens | Where people get stuck |
|---|---|---|
| 1 Just ask | JSON inside three backticks, with labels it chose itself. `json.loads` fails | Nothing to write. Ask them to read both replies |
| 2 The form | Add `other`, limit the credits (2 TODOs) | A missing comma or bracket. After a change, run the cell again |
| 3 Fill it in | One line with `ask_json` (TODO) | `StudentRequest` in quotes. It is a class, not a text |
| 4 Repair | The error message goes back to the model (TODO) | They forget the `f` before the quotes |
| 5 Way out | Weather question, two forms | For tonight. Nothing to write |
| 6 Count | Ten messages: valid 10, correct 7 in our run. The better description, tonight: 8 | `all(...)` needs a loop over the fields (TODO) |

**The moment to stop everybody:** when the first count is on the screens. Ask who has valid 10 and correct 10. Usually nobody. Then ask which number they would show their manager.

People who are ahead: extra task 1, "make it valid and wrong".

In class it needs about 15 requests, the whole lab up to 29.

---

## If you run late, cut in this order

1.15, 1.19, 1.17, 1.65, 1.61, 1.86, 1.82, 1.84. Together about 11 minutes. Say the name of the topic and go on, the slides are on the site.

Never cut 1.22, 1.24, 1.37, 1.38, 1.43, 1.53, 1.57, 1.58, 1.60, 1.72, 1.83, 1.94, 1.95, 1.101, 1.102, 1.105, 1.114, 1.119, and never cut the labs.

## If you are early

- Act 2: 1.28 (tokens and letters), 1.23, 1.41.
- Act 3: 1.52 (the request in JSON), 1.55.
- Act 4: 1.75 (comparing prompts by counting), 1.74.
- Act 5: 1.106 (error analysis) first, then the better description in the lab, then 1.107.

## Before they leave

A team of two or three and one idea for an agent. Nothing has to be sent tonight, the only date is Thursday, 1:00 pm. Five real example inputs, with invented names. They keep the same key for tomorrow.
