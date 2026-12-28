# Day 1 · second teacher review

I read all 125 slides as pictures, with their notes, and both solved labs, the three visuals, `llm.py` and the setup page. I did not open the older reviews. I checked every sum on the slides again.

**How I counted time.** Notes at 125 words a minute, without the source line. 0.4 minutes for each slide with a question to the room. Extra minutes for quick checks, visuals and sums on the board. The lab minutes are my own estimate. The notebooks were timed only as machine runs, never with a class.

---

## 1. Does the day fit?

**No, not as it is marked. It is about 12 minutes too long, and nearly all of that is in the last block.** With the plan below it fits.

- 95 of 125 slides are `[CORE]`. The style rules say about 70. Reading only the core notes takes 103 minutes. All notes take 139.
- Core day with questions, visuals and labs: about 267 minutes. The clock has 255.

### The clock as the deck stands

| Block | Slides | Core | There | Needed | Verdict |
|---|---|---|---|---|---|
| B1 start–10:05 | 1.01–1.20: opening, Act 1 | 19 | 50 | 56 (introductions 20, pre-test and class code 17, talk 19) | 6 too long |
| B2 10:15–11:05 | 1.21–1.48: Act 2 | 16 | 50 | 31 | 19 free |
| B3 11:15–12:00 | 1.49–1.66: Act 3, key, Lab 1A Parts 1–5 | 15 | 45 | 61 (talk 28, key 10, lab 23) | 16 too long |
| B4 1:00–1:50 | 1.67–1.87: Act 4, Lab 1A Part 6 | 18 | 50 | 47 (talk 32, lab 15) | fits, 3 free |
| B5 2:00–2:50 | 1.88–1.121: Act 5, Lab 1B, Act 6 | 24 | 50 | 63 (Act 5 30, lab 20, Act 6 14) | **13 too long** |
| Close 2:50–3:00 | 1.122–1.125 | 3 | 10 | 5, plus 3 to find teams | fits |

### The clock I would teach

| Block | Slides | Needed |
|---|---|---|
| B1 | 1.01–1.16. Stop at the wrong 12. The last sentence of its notes already leads on to RAG | 50 |
| B2 | 1.17–1.20 (6), Act 2 (31), then 1.49, 1.50 and 1.60 (4). From about 10:57 everybody makes the key, and who is stuck uses the break | 50 |
| B3 | 1.52, 1.53, 1.55–1.59, 1.61, 1.62 (17), then the lab from 11:33 to 11:56 (25 with its slide), then the quick check 1.66 (4). Leave out 1.65 | 46 |
| B4 | Act 4 as it is. Lab from 1:28 to 1:43. Then 1.86 and 1.87 | 47 |
| B5 | 1.88, 1.89, 1.91, 1.94, 1.95, 1.97, 1.98, 1.101, 1.102, 1.104, 1.105 (19). Lab 1B from 2:20 to 2:41. Quick check 1.110 (4). Then 1.112, 1.114, 1.119 (5) | 50 |
| Close | 1.122, 1.124, 1.125 | 8 |

**Lab 1A.** Parts 1 to 5 stand at 1.64, before lunch. Part 6 stands at 1.85, after lunch. Part 7 is homework. Hard stop at 11:56. Who has not finished Part 5 does it at 1:28 before Part 6.

**Lab 1B.** It stands at 1.108. In class: Parts 1 to 4 and the first count of Part 6. At home: Part 5 and the better description. In class it needs about 15 requests, so nobody meets the limit of the day. Hard stop at 2:41.

**B5 fits only if you leave these out, in this order:** 1.120, 1.113, 1.117, 1.109, 1.121, 1.103, 1.100. Together 13 minutes. Say the section slide 1.111 in one sentence. **Never leave out 1.119.** The teams choose their project data tonight.

To jump, change the number after `#` in the address of the deck. There is no other jump key.

---

## 2. Slide by slide, only where something is wrong

**Wrong or not possible**

- **1.24, notes.** You tell the room to try their family name "in the visual after the next slide". The visual has six fixed sentences and no text box. You will stand there with nothing to press.
- **1.26, screen.** "Guess which language needs more tokens." The counts 14 and 22 are already visible when the slide opens. A new sentence shows its counts at once. The button hides them, and nobody is told so.
- **1.104, screen.** "Before you press Send again, say what will happen." The visual starts by itself and shows the end. Every change of message or tick box also plays at once. The room can never guess first if you follow the screen.
- **1.63, screen.** "Our file `llm.py` does all this for you." "All this" includes jitter. The file has no jitter, and your own notes say so. The file also waits up to 70 seconds, not 30.
- **1.99, notes.** "Ask which column they had in Lab 1A." Lab 1A has no JSON at all. The question has no answer.
- **1.62, screen.** "If 429 comes again after a minute, the day is used up." Not always. A second notebook in the same project gives it too, as the notes of 1.66 say. The Act 3 quick check asks for exactly this difference.
- **1.32, screen.** Step 3 says "raise e to each match". The matches are 6, 2 and 0. The numbers 20.1, 2.7 and 1 come from 3, 1 and 0, after the division. The sum is right and the sentence is wrong.
- **1.75, screen.** "The examples one more, for three times the price." Version 3 costs three times version 1, but only 1.4 times version 2 ($5.88 and $4.11).
- **1.69, table.** Role answers "Where are we?". The notes say it tells who the model is.

**Screen or notes do not agree with the lab**

- **1.108 and the notebook.** The notes say 20 minutes in class. The first cell of Lab 1B says "About 45 minutes in class". Students will think they are too slow. The same sentence stands in Lab 1A.
- **1.108, notes.** "The lab needs up to 29 requests" is the whole lab. The part in class needs about 15.
- **1.59, notes.** "673 tokens received, 0.0023 dollars." The solved notebook on the site shows 707 and $0.0024. Say "in one of our runs".
- **1.118, screen.** `groq` and `local` look ready. Only the notes say that we never tested them. `gemma` is the plan for an empty daily limit, and it was busy nearly all night.

**A term is missing on the core path**

- **1.100** speaks about "the pattern". It is explained only on 1.96, which is `[DEEPER]`. The code on 1.95 leaves out the field `course`, where it stands.
- **1.65** lists exponential backoff. It is explained only on 1.63, which is `[DEEPER]`.
- **1.44** uses the letters s. The example is on 1.28, which is `[DEEPER]`. Say in one sentence what we asked.

**The screen does not explain itself**

- **1.64.** "Put your free key into Colab Secrets." How do I get one? The slide does not name the setup page or `GEMINI_API_KEY`. This is the moment when most people get stuck.
- **1.66, question 4.** How can the limit be used up on the first request of the day? The answer says only "the limit of the day". Add: yesterday's requests count until 11:00.
- **1.107, answer.** "This is worth it." What is "this"? Write "reading all 400 is worth it for the dose on a prescription, and not for holiday photos".
- **1.76, table.** "Fit the place, like a children's teacher" is hard to read. Write "the words such a person would use".

**Cause and order**

- **1.42 and 1.44.** The 12 stands under "knowledge cutoff" and the cause is "the training text is old". Our files do not say since when the rule is 13. What we know: an old page still says 12. Write in 1.44: "an old page still says 12, and the model learned from it".
- **1.36 to 1.37.** We leave the machine at the scores (1.29 to 1.33), talk about training, and come back to the scores. Begin the notes of 1.37 with: "We go back to the last box of the map, the scores."
- **1.32** uses softmax five slides before it is taught (1.37). It is `[DEEPER]`. If you show it, show it after 1.38.
- **1.117** puts the benchmark first and the limits second. 1.113 and 1.120 say privacy first. Add "privacy first" in step 2.

**Two slides that say the same**

- 1.18, 1.84 and 1.06 all say which day repairs which problem. Two are enough: 1.06 and 1.18. If you have time, 1.84 is the good end of Act 4.
- 1.15 and the quick check 1.20 ask the same question. The quick check is better.
- 1.103, the weather in the visual 1.104, and Part 5 of the lab show the same reply. Two are enough.
- 1.86 lists the terms, and 1.87 uses them a minute later.
- 1.93 is Part 1 of Lab 1B. Correctly `[DEEPER]`.

**Titles**

- **1.77 "Instructions inside the data".** Nobody searches for that. Write "Prompt injection: instructions in the data".
- **1.72 "Defining the labels"** is an activity. Write "Label definitions".
- 1.03 and 1.04 write their title twice, once on the slide and once in the orange box.

**Sentences like a poster**

- **1.06:** "Each day solves the problem that the day before has left." Delete it. The first two sentences explain the picture.
- **1.122:** "it forgot a GPA in one second". Write "the second call did not know the GPA from the first".

**A weak task**

- **1.124, Minimum load.** They hear 12 and 13 on 1.16, 1.42, 1.44, 1.84, 1.122 and 1.125. Nobody will be curious tonight. I found no place on Day 2 that asks for the number.

Every other slide passed the two-second test. All other sums are right: 1.25, 1.27, 1.28, 1.37, 1.38, 1.40, 1.45, 1.58, 1.59, 1.62, 1.81, 1.82, 1.98, 1.105, 1.107, 1.114, 1.116, 1.121 and 1.123.

---

## 3. Late or early

**The first 15 core slides to skip.** The first seven are the plan for B5 on any day. The others help in their own block.

| | Slide | Minutes | Why it can go |
|---|---|---|---|
| 1 | 1.120 Summary: choosing a model | 0.9 | They can read it at home |
| 2 | 1.113 Quality, speed, cost and privacy | 1.5 | Say one sentence on 1.112: privacy first, then quality, then cost |
| 3 | 1.117 Benchmarks and your own test | 1.6 | They counted ten messages in the lab themselves |
| 4 | 1.109 Summary: structured output | 1.1 | The quick check repeats the terms |
| 5 | 1.121 Quick check: choose and defend | 4.2 | The answers are in the deck. Give question 4 as homework |
| 6 | 1.103 Exit values | 2.0 | Show the weather in the visual on 1.104 and define "exit value" there |
| 7 | 1.100 Validation: who checks what | 1.6 | Say on 1.101: the provider checks the shape, Pydantic checks every rule |
| 8 | 1.15 Model or code | 1.4 | The quick check 1.20 asks the same |
| 9 | 1.19 Summary: LLM applications | 0.8 | Six short terms, just seen |
| 10 | 1.17 RAG and agents | 1.4 | Each one gets its own day. Tomorrow's slide 1.125 explains RAG |
| 11 | 1.65 Summary: calling a model | 1.4 | The lab was the summary |
| 12 | 1.61 Error codes | 1.8 | The setup page lists the same messages. Say only 429 and 503 |
| 13 | 1.86 Summary: prompt engineering | 1.3 | The quick check follows at once |
| 14 | 1.82 Chain of thought: a wrong sum | 1.3 | One sentence on 1.81: with steps 3 of 5, without 1 of 5 |
| 15 | 1.84 Limits of prompt engineering | 1.7 | 1.06 and 1.18 show the same plan |

All 15 together give back 24 minutes.

**Never skip:** 1.22, 1.24, 1.37, 1.38, 1.43, 1.52, 1.56, 1.57, 1.59, 1.72, 1.83, 1.94, 1.95, 1.101, 1.102, 1.105, 1.114, 1.119.

**If you are early**

- B2: 1.28 Tokens and letters, 1.23 Generating an answer, 1.41 Low or high temperature.
- B3: 1.51 The request in JSON, 1.54 Settings of a call.
- B4: 1.75 Comparing prompts by counting, 1.74 Copied mistakes.
- B5: 1.106 Error analysis first, then the better description in the lab, then 1.107.

---

## 4. What to say, act by act

### Act 1 · LLM applications

**Say.** An LLM is a program that predicts how a text continues. An LLM application is normal software in which one step is done by such a model. Code decides who may ask, and code checks what comes back. If you can write the rule as an `if`, write the `if`.

**Ask.** Has ChatGPT a login because it is an LLM? *No. ChatGPT is the application. The LLM is one part of it.*

**Usual misunderstanding.** The model opens a page when you ask. It does not. It writes from what training has left in its numbers.

**Show.** No visual. Slide 1.16: ask how they would have noticed that 12 is wrong.

### Act 2 · How an LLM works

**Say.** The model gives every token a score, one token is picked, and everything starts again. No step checks if the text is true. The scores become probabilities with softmax, and the temperature divides the scores before that. A wrong fact is made in the same way as a right one.

**Ask.** The best token has 67 percent. How often does it lose? *One time in three. So two answers to one question are normal.*

**Usual misunderstanding.** Temperature 0 makes the answer right. It makes the same answer come again, also a wrong one.

**Visuals.**
- 1.26: press *Cut into tokens* once, the cuts disappear. Choose *Student: any seat left?*. Let them vote. Press again: 10 and 9.
- 1.39: temperature 1, *Pick 20*. Drag to 0.2, *Pick 20*. Drag to 2, *Pick 20*. The dots are cleared each time you drag.
- Board: 7.39 + 2.72 + 1.00 = 11.11. Leave it there. Lab 1A Part 4 and slide 1.98 use the same numbers.

### Act 3 · Calling a model from code

**Say.** Your code sends one request with everything the model needs. One response comes back with the text, the finish reason and the token counts. The next call starts from zero, so your program sends the old messages again. You pay for tokens in and for tokens out, at two prices.

**Ask.** How many messages are in request four of a chat? *Seven. Each turn adds two.*

**Usual misunderstanding.** `max_tokens` makes the answer short. It cuts it. Ask for one sentence in the prompt.

**Show.** Lab 1A live on your screen: the first cell until *Ready*, then Part 1. On the board: 1,500 × 0.30 + 300 × 2.50 = 1,200, divided by a million, $0.0012.

### Act 4 · Prompt engineering

**Say.** A prompt in an application must work for messages that we have never seen. We start simple, read the failures, change one thing and count again. The meaning of the labels helped more than a clever sentence. The same prompt gave 25 to 29 of 30, so one run proves little.

**Ask.** Version 1 has 27 and a new version has 28. Is it better? *Nobody knows. 28 is inside the range of version 1. Run both several times.*

**Usual misunderstanding.** They put the failed message into the prompt as an example, and the count goes up. Now the test has lost its value.

**Show.** No visual. Slide 1.71: let the room find the reason for each of the four errors. Lab 1A Part 6: ask which message changed.

### Act 5 · Structured output

**Say.** Code needs the same field names and the right types each time. A schema is a form, and the model can only pick tokens that fit it. Pydantic checks every rule. If one is broken, the model gets its own reply and the exact error, at most twice. Then a person takes over.

**Ask.** The student has 15 credits, adds 4 and asks about 19. The form says 4. Which rule catches this? *None. 4 is a legal number. Only a comparison with a right answer shows it.*

**Usual misunderstanding.** "It is validated, so it is right." 30 of 30 were valid and 27 were correct.

**Visual 1.104.** It has already played the message about math 101. Say what happened. Then ask for a guess before each click:
1. Untick *Course like SWE 363*. The small letters go through, "still wrong".
2. Tick it again. Choose *15 credits, is 19 allowed?*. It passes with 15, "still wrong".
3. Choose *the weather tomorrow*. Untick *Exit value*. "unknown" is refused, and the repair invents CSE 101.

### Act 6 · Choosing a model

**Say.** First ask if the text may go to this company. Then take a small model and test it on your own inputs. A reasoning model writes hidden text first, and you pay for it. Everything you send on Google's free plan may be read by people, so use only public or invented data.

**Ask.** Would high effort repair the 12 credit hours? *There is no reason to expect it. Thinking adds steps and no new facts. We did not test it.*

**Usual misunderstanding.** Open-weight means private. Only when it runs on your own machine.

**Show.** No visual. Slide 1.114: 9 tokens and 0 of 5, 1,339 tokens and 5 of 5.

---

## 5. The ten repairs that matter most

**1. The last block is 13 minutes too long.** Change `[CORE]` to `[DEEPER]` in the notes of 1.100, 1.103, 1.109, 1.113, 1.117, 1.120 and 1.121. Begin the notes of 1.119 with: "Never skip this slide, because tonight the teams choose their data." Begin the notes of 1.104 with: "An exit value lets the model say that nothing fits: other for a label, null for a field."

**2. Nobody is told how to get the key (1.64, 1.60).** First point of 1.64: "Open **Get your free API key** on the course site and make your key. In Colab Secrets its name is `GEMINI_API_KEY`, with **Notebook access** on. The first cell must print **Ready**". Move 1.60 to the place after 1.50. Add to its notes: "Everybody makes the key now, before the break. The setup page shows the seven steps."

**3. The visual on 1.104 answers before the room can guess.** Screen: "Say first what will happen: it passes, it is repaired, or it passes with a wrong value. Then choose a message or change a box. It plays at once."

**4. The visual on 1.26 shows the counts too early.** Screen: "Press **Cut into tokens** to hide the cuts. Choose a sentence and guess which language needs more tokens. Then press the button again."

**5. A promise that cannot be kept (1.24, notes).** Replace "They can guess now and try it in the visual after the next slide." with: "Let them guess. A rare name is usually cut into several tokens, because the tokenizer has not seen it often."

**6. A false sentence about our own code (1.63).** Replace "Our file `llm.py` does all this for you." with: "Our file `llm.py` waits longer each time and then stops. It uses no jitter."

**7. "Pattern" is not explained on the core path (1.100, second point).** "Providers support different parts of JSON schema. Our helper file sends the field names, types and labels. It leaves out the limit 0 to 25 and the **pattern**, the rule that a course must look like SWE 363. Pydantic checks every rule on our side." In 1.95 replace the last sentence with: "The field `course` also has a pattern: it must look like SWE 363. You see it in Lab 1B."

**8. The notebooks promise 45 minutes.** First cell of Lab 1B: "In class: Parts 1 to 4 and the first count of Part 6, about 20 minutes. The rest is for tonight." First cell of Lab 1A: "In class: Parts 1 to 5 before lunch and Part 6 after it, about 40 minutes. Part 7 is for tonight."

**9. Two reasons for 429 are mixed up (1.62, 1.66).** 1.62, answer: "If 429 comes again after a minute, read the message. Often the limit of the day is used up. It starts again at 11:00 in the morning." 1.66, answer 4: "The limit of the day. Yesterday's requests count until 11:00. Or another notebook uses the same project."

**10. A question without an answer (1.99, notes).** Replace "Ask which column they had in Lab 1A." with: "Ask which column they will use in Part 1 of Lab 1B, and which one in Part 3. The first column, and then the third one."

Next in line: the role question on 1.69 ("Who is the model here?"), step 3 of 1.32 ("raise e = 2.72 to each result, 3, 1 and 0"), and the price sentence on 1.75 ("Version 3 costs three times as much as version 1").
