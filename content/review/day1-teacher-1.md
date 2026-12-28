# Day 1 · review by the teacher at the front, round 1

Read on 28 December 2026: 14 contact sheets (125 slides, seven also at full size), all notes in `content/slides-day1.md`, the clock in `content/01-plan.md`, `teacher_notes/day1.md`, the notebooks `notebooks/Lab_1A_*` and `Lab_1B_*`, `labs/llm.py`, and the code of the visuals. Slide numbers are the ones of this version.

**In short.** I can teach from this deck. Nearly every slide tells me in two seconds what to say, and I recalculated the sums on the slides: they are right, except one that is confusing (1.27). The slides that name lab parts agree with the notebooks. The problems are: the last hour does not fit, more than ten core slides lean on a skipped [DEEPER] slide, our own adviser is never introduced on the core path, and 65 of 125 notes use the words "the usual mistake".

## 1 · Time

"Speech" is the word count of the core notes at 120 words a minute, without one question. "Real" is my estimate with questions, sums on the board and visuals: about 1.5 to 2 minutes a slide, 2.5 to 3 for a worked slide, a live slide or a quiz.

| Act | Slides | CORE now | Speech | Real now | CORE proposed | Real proposed |
|---|---|---|---|---|---|---|
| Opening, with introductions (20) and pre-test (15) | 9 | 8 | 4 | 41 | 8 | 41 |
| 1 LLM applications | 11 | 9 | 8 | 15 | 11 | 18 |
| 2 How an LLM works | 28 | 18 | 22 | 39 | 16 | 36 |
| 3 Calling a model | 18 | 15 | 19 | 25 | 15 | 25 |
| Lab 1A, Parts 1 to 5 | | | | 24 | | 22 |
| 4 Prompt engineering | 21 | 16 | 20 | 27 | 18 | 31 |
| Lab 1A, Parts 6 and 7 | | | | 13 | | 10 (Part 6) |
| 5 Structured output | 23 | 15 | 19 | 28 | 16 | 30 |
| Lab 1B | | | | 45 (all) | | 22 (Parts 1 to 4, first count of 6) |
| 6 Choosing a model | 11 | 7 | 7 | 12 | 8 | 13, or 7 for the short way |
| Close | 4 | 3 | 3 | 4 | 3 | 5 |
| **Sum** | **125** | **91** | **103** | **273** | **95** | **253, or 247** |

- The clock has 255 minutes (50 + 50 + 45 + 50 + 50 + 10). Now it is about 18 minutes over.
- The mistake is all in one place. From 2:00 to 3:00 the plan puts Act 5 (28), Lab 1B (45, the notebook says so itself), Act 6 (12) and the close (4): **89 minutes into 60**.
- Block 1 is also over: 56 minutes into 50. Block 3 fits only if nobody has trouble with the key.
- 32 of the core slides are frame: titles, introductions, pre-test, agenda, sections, summaries, quizzes, labs, close. So 95 core slides are 63 teaching slides, near the "about 70" of the rule.
- Musa was fast the first time (3 hours in place of 6). If he is fast again, the core is 103 minutes of speech, and the 30 [DEEPER] slides are needed. Section 4 has a list for that.

Proposed clock for `teacher_notes/day1.md`:

| Time | What |
|---|---|
| the real start – 10:05 | Opening (1.01 to 1.09), then Act 1 to 1.13 |
| 10:15 – 10:27 | Rest of Act 1 |
| 10:27 – 11:05 | Act 2 |
| 11:15 – 11:18 | Everybody opens Lab 1A and runs the first cell. Problems with keys show now, not at 11:55 |
| 11:18 – 11:38 | Act 3 to 1.62 |
| 11:38 – 12:00 | Lab 1A, Parts 1 to 5 |
| 1:00 – 1:04 | 1.65 and 1.66, as a warm-up after lunch |
| 1:04 – 1:31 | Act 4 to 1.84 |
| 1:31 – 1:41 | Lab 1A, Part 6. Part 7 at home |
| 1:41 – 1:50 | 1.86, 1.87, then start Act 5 (1.88, 1.89, 1.91) |
| 2:00 – 2:21 | Rest of Act 5 |
| 2:21 – 2:43 | Lab 1B: Parts 1 to 4, and the first count of Part 6 |
| 2:43 – 2:47 | 1.109, and questions 1 and 2 of 1.110 |
| 2:47 – 2:54 | Act 6, short way: 1.112, 1.114, 1.117, 1.119 |
| 2:54 – 3:00 | Close: 1.122, 1.124, 1.125 |

## 2 · Problems, most serious first

### A · Must be repaired

| Slide | What is wrong | Exact repair |
|---|---|---|
| 1.108, `teacher_notes` | Lab 1B needs 45 minutes, and there are about 22. The slide lists all six parts. It also hides the hardest line of the lab: in Part 6 they must write the comparison of all four fields (`all(...)` with a loop) | Screen: `Lab 1B · Part 1: run it, and look at what comes back · Part 2: add "other" to the form, and limit the credits to 0 to 25 · Parts 3 and 4: let the model fill in the form, then write the error message for a repair · Part 6: compare all four fields, then count valid and correct on ten messages · At home: Part 5, and the better description at the end of Part 6`. Notes, new sentences: "We have about 20 minutes, so skip Part 5: you have just seen it in the visual. In Part 6, one line is hard: every field must be equal. Write on the board: `all(got[f] == truth[f] for f in FIELDS)`, and read it aloud: for each field f, is the reply equal to the right answer?" |
| 1.18 | The adviser is the thread of the week, and no core slide introduces it. The slide is [DEEPER], and its screen says only what is real and invented. "One poisoned page" means nothing here. The five kinds of message, which become the five labels of Acts 4 and 5, are only in the notes | Mark [CORE]. Type: table. Screen: `The student writes · What the adviser needs · When we build it \| "Can I take 21 credits?" · the current rules · Monday \| "What will my GPA be?" · exact arithmetic, in Python · Tuesday \| "Is there a seat in SWE 363?" · the list of seats · Tuesday \| "Write my petition" · the text of a petition, and a yes from the student · Tuesday \| "What is the weather?" · a short, polite no · today`. Keep `Demo: yes`. Notes, first sentences: "KFUPM is a university in Dhahran, and our example helps its students with registration. These five kinds of message come back this afternoon as five labels. The 43 rules are real, from public pages and in our own words. The students, the grades, the courses and the seats are invented." |
| 1.20 | The quiz asks "Model or code?" three times. The slide that teaches it, 1.15, is [DEEPER] | 1.15 to [CORE] |
| 1.79, 1.86, 1.87 | 1.79 (core) shows a bad prompt, and its notes say "The next slide shows the repair". The repair 1.80 is [DEEPER]. The summary says "with allowed choices and an exit", and quiz question 3 asks for one | 1.80 to [CORE] |
| 1.70, 1.72, 1.73 | Notes of 1.70: "the next slide runs thirty". 1.72: "removes the stars and the long explanation" and "29 of 30". The stars, the long reply and the 26 are only on 1.71, which is [DEEPER] | 1.71 to [CORE]. Then the core path has 26, 29, 30 |
| 1.120, 1.121 | Summary and question 1 use closed and open-weight. They are explained only on 1.112 [DEEPER] | 1.112 to [CORE] |
| 1.124 | They must write five examples tonight with "No private data". The reason is on 1.119 [DEEPER] | 1.119 to [CORE] |
| 1.66 Q4, 1.65, Lab 1A | "429, also ten minutes later" needs the limit of the day and the 11:00 reset. Both are on 1.62 [DEEPER]. Everybody meets the 429 in Part 6 | 1.62 to [CORE], 1.63 to [DEEPER], because `llm.py` does the waiting. 1.65, last line: `Exponential backoff · double the wait after each failure. Our file llm.py does this` |
| 1.88 to 1.94 | The main term of the act, structured output, is defined on 1.89 [DEEPER]. On the core path the act starts with JSON, and nobody knows why | 1.89 to [CORE]. New title: `Structured output: why code needs it` |
| 1.38, 1.39 | "Temperature" has its definition in small grey text under the visual. In Lab 1A, Part 4, they must write exactly this division, and the slide with the division is [DEEPER] | Put 1.39 first, [CORE], title `Temperature`. Screen: `Given: **Temperature** (T) is a number that divides all scores before softmax. Our scores are 2, 1 and 0 · T = 1 changes nothing. The best token has 67% · T = 0.5 gives 4, 2 and 0. The distances grow, and the best token gets 87% · T = 2 gives 1, 0.5 and 0. The distances shrink, and the best token gets 51% · Answer: low for labels and data, high for ideas. Some new models ignore it · fig:d1a2b-temps`. Notes, first sentence: "This is the only new step: divide first, then softmax as before. In Part 4 of the lab you write this division." Then 1.38, title `Temperature: try it`, Screen: `visuals/next-token.html · Drag the slider and press "Pick 20". The scores stay the same, and only the temperature changes.` 1.41 can then be [DEEPER] |
| 1.95 | The visual uses repair and exit value, and has a switch with the name "Exit value". These words are explained seven to nine slides later (1.102, 1.104). The title is a riddle | Move it behind 1.104. Title: `Validation, repair and exit value: try it`. Screen: `visuals/schema-gate.html · Before you press "Send again", say what will happen: it passes, it is repaired, or it passes with a wrong value.` Notes, new start: "All replies here are real. Start with math 101: it is stopped, repaired and passes. Then the 15 credits: it passes at once, and the number is wrong. Then the weather with the exit value switched off: unknown is refused, and the repair makes CSE 101." Delete "We give names to these two things in a few slides" |
| 1.58, 1.46 | "Hidden thinking counts as output" stands on a core slide in Act 3. Thinking is explained in Act 6 | 1.58, third point: `Some models first write hidden notes for themselves. You pay for these tokens as output too. More in Act 6.` 1.46, "Our tests", weak: `one multiplication, wrong five times of five` |
| 1.53, 1.65 | "Base URL" is on both screens and is explained only on 1.51 [DEEPER]. The notes of 1.53 say "the JSON from the last slide", which is two slides back and may be skipped | 1.50, second point: `The request goes to an address on the internet, the **endpoint**. Its fixed first part is called the **base URL**.` 1.53 notes: "It builds the request, sends it, waits when the service is busy, and counts the tokens." |

### B · Wrong or not covered by what we have

| Slide | What is wrong | Exact repair |
|---|---|---|
| 1.104 | The left form shows "unknown" and calls it valid. In our saved data and in the solved Lab 1B, the form without exit and without the course pattern gives an **empty text** (`course=''`). "Unknown" came when the pattern was on, and it was refused. In the visual he would show the opposite of his slide | Left panel: `"intent": "ask_rule", "course": "", "credits": 0`. Second point: `When our course pattern was on, the model first wrote "unknown". It was refused, and the repair loop made "CSE 101" from it. Nobody had named a course.` Notes: "It takes ask_rule, leaves an empty text as the course, and writes 0 credits. In another run you may see the word unknown." `teacher_notes`, Act 6: "it wrote an empty course and 0 credits" |
| 1.79 | "The first floor and the form are invented." Our files say nothing about a form, so we cannot know whether one exists | Screen: `... The reply breaks none of the four rules, but nobody gave the model a floor or a form. It added both.` Notes: "We never told it about a floor or a form, and we cannot trust either of them." |
| 1.27 | "Given: 12 words in English and 14 words in Arabic", then "22 ÷ 14". That 14 is the English tokens, and the reader has just seen 14 as the Arabic words | `Given: One rule needs 14 tokens in English and 22 tokens in Arabic` |
| 1.87 Q2 | "Your only example is a refund request" needs the danger of one example. The core slide 1.73 does not say it, only 1.74 [DEEPER] | 1.73, second point: `Nothing is trained. The examples are sent and paid for in every request. Use three to five, with different labels: with only one, many replies copy it.` Third point: `Result: 30 of 30. Two of our examples are close to test messages, so the real result is probably lower.` |
| 1.11 | The outer box, artificial intelligence, is not explained on the screen | Definition: `**Artificial intelligence (AI)** is the widest name: programs for tasks that we connect with human thinking. Each inner box is one kind of the box around it.` |
| 1.12 | "It is only this one part." Part of what? The application comes on the next slide | Third point: `An LLM alone has no login, no database and no list of facts to look up.` |
| 1.85 | They write the meaning of "other". The solution stands word by word on 1.69 and 1.72, so they only copy it | Screen: `Write the meaning of "other" in prompt B in your own words, run it, and compare the two counts`. Move Part 7 to the last line: `At home: Part 7, the same prompt with another model`. Notes: "Close the slides while they write. For a fast pair: prompt B uses message tags and does not explain them. Let them add the sentence from the slide on delimiters and count again." |
| 1.71, 1.106 | The same Arabic message is "How do I object to my grade" once and "I want to appeal my grade, how?" once | 1.106: `(How do I object to my grade?)` |
| 1.22, 1.29, 1.37, 1.38 | The scores 2, 1, 0 belong to courses, classes, **pizza** on 1.22 and 1.29, and to courses, classes, **summer** on 1.37. On 1.38, pizza has 1% and summer 8% | Write `summer` in place of `pizza` in the figures of 1.22 and 1.29 |
| 1.49 | Notes: "We use one small question the whole time". 1.51, 1.55 and 1.56 use others | "We start with one small question: Is ICS 104 hard?" |
| 1.17, 1.52, 1.125 | The model answers a KFUPM question or plays the KFUPM helper, and the footer with the disclaimer is missing | Add `Demo: yes` |
| 1.64 notes | They count tokens in Part 2 and get other numbers than on 1.26 | Add: "The lab sentence is a little longer than the one on the slide, and Gemini counts: 18 tokens in English and 30 in Arabic." |

### C · Notes that break when a [DEEPER] slide is skipped

| Slide | Now | Say |
|---|---|---|
| 1.29 | "This is the map for the next four slides" | "This is the map of the machine" |
| 1.31 | "the next slide does it with small numbers" | "It is the name of a calculation with the vectors." |
| 1.96 | "The next slide explains the strange parts one by one, so do not stop at the pattern now" | "The pattern means 2 to 4 capital letters, a space and three digits. Nobody has to write one today." |
| 1.94, screen | uses "type" without 1.90 | `... which type each one has (text or a whole number), ...` |
| 1.44 | "In the last row, a reading error means that the page says 28 ..." The row on the screen shows only counting | Screen, first column: `Counting error`. Delete the sentence in the notes, and "ask for the line it used" on the screen |
| 1.109, 1.120, 1.122 | "Cover the right side", "with your hand". The deck cannot cover anything | "Say the term, look at the room, and wait." |

### D · Titles that fail as an entry in a table of contents

| Slide | Now | New |
|---|---|---|
| 1.68 | Prompt engineering (the same as the section slide 1.67) | Prompts and prompt engineering |
| 1.71 | Zero-shot prompting: 30 messages | Zero-shot prompting: the errors |
| 1.75 | Four prompts compared | Comparing prompts by counting |
| 1.63 | Retries with growing waits | Retries and exponential backoff |
| 1.104 | An exit value | Exit values: `other` and `null` |
| 1.106 | Reading the errors | Error analysis (Day 2 uses this term) |
| 1.107 | Is 90% good enough? | The cost of a wrong answer |
| 1.122 | Today in six lines | Summary of Day 1 |
| 1.123 | Three questions before you go | Quick check: the whole day |
| 1.124 | Tonight | Homework for tonight |
| 1.125 | Tomorrow: the right rule | Tomorrow: retrieval-augmented generation (RAG) |

### E · Told too often

| Content | Slides | Proposal |
|---|---|---|
| "Let code or Python calculate" | 1.15, 1.28, 1.44, 1.46, 1.82, 1.84, 1.115, 1.116 | 1.46 to [DEEPER]. The core path keeps 1.15, 1.44, 1.82, 1.84 |
| 12 and 13 credit hours | 1.17, 1.42, 1.44, 1.84, 1.114 (notes), 1.122, 1.124, 1.125 | It is the thread of the week, so keep it. On 1.44 and 1.84 only point at it. Say one number for the tries: 1.17 has three tries, the notes of 1.44 have five. In 1.44: "In our lab run it came five times out of five" |
| math 101 is repaired | 1.95, 1.101, 1.102 | Fine when 1.95 comes last, as the trial |
| 15, 4 or 19 credits | 1.95, 1.103, 1.106 | Same |
| A price calculated line by line | 1.59, 1.116, 1.121, and Lab 1A | 1.116 to [DEEPER]. On 1.114 say: "149 times the tokens, so 149 times the price of the answer" |
| The birthday with three wrong dates | Notes of 1.43, row of 1.44 | Fine. On 1.44 only point at the row |

### F · Text that sounds like a slogan or a machine

- **"The usual mistake is" stands in 65 of 125 notes**, nearly always in the last third, and 80 notes contain "Ask". Spoken for a day, this becomes a ritual. Keep the sentence where the mistake is really common (about 25 slides: 1.12, 1.24, 1.34, 1.37, 1.43, 1.52, 1.57, 1.59, 1.73, 1.78, 1.83, 1.102, 1.103 and so on). In the others drop it, or start another way: "Some people think ...", "I did this wrong myself" only if it is true, or put the mistake at the start of the note.

| Slide | Now | Better |
|---|---|---|
| 1.06, figure | "+ hands", "+ proof", "+ an audience", "nobody has seen it yet" | `+ a fixed form`, `+ your documents`, `+ tools`, `+ tests`, `+ a presentation`. Red for Day 1: `answers in a different shape each time`. Red for Day 5: `only your team has seen it` |
| 1.17, screen | "A demo shows one friendly question on a good day. A product answers strangers for months." | `In a demo you choose the question. In a product the users choose it, so you need tests.` |
| 1.17, notes | "It comes back tomorrow, and it will be hard to get rid of." | "We come back to it tomorrow and repair it." |
| 1.28, notes | "People laugh about this one. They stop laughing when ..." | "This looks like a toy question. It matters when the text is a serial number or an invoice code." |
| 1.43, notes | "The machine is not ill, it works as always." | "The model works here in the same way as in the left column." |
| 1.95, visual | "The gate checks the shape, not the truth." | `The gate checks only the form.` |
| 1.115, notes | "The row with Python looks like a joke, and it is the most useful one" | "People often forget the row with Python" |
| 1.120, screen | "It decides" | `Use it for the final choice` |
| 1.122, screen | "each call starts from nothing" | `each call starts from zero` (the words of 1.56) |

### G · Runs of the same layout

- 1.14, 1.15, 1.16 are three tables in a row, then one picture, then a table. Better order: 1.14 uses, 1.15 model or code, **1.17 demo and product**, 1.16 RAG and agents, 1.18 adviser. The story also gets better: the model says 12, then come the two ways to add what is missing. Notes of 1.17: delete "Remember this number 12", and end with "The next slide shows the first repair, RAG."
- 1.29 to 1.31: three concept slides, but the "You are here" bar helps. Fine.
- 1.71, 1.72, 1.74, 1.75: pictures with one long line of text under them. Fine, because the pictures are different.
- 1.37, 1.39, 1.40: worked slides, broken by the live one. Fine.
- 1.47 and 1.65 have nine and ten terms in two columns. Readable at full size, and too many to say aloud. Ask for four and go on.
- 1.114 to 1.116 are all about effort. With 1.115 and 1.116 [DEEPER] this is solved.

## 3 · Marks

**To [CORE] (9):** 1.15, 1.18 (new screen), 1.39, 1.62, 1.71, 1.80, 1.89, 1.112, 1.119.

**To [DEEPER] (5):** 1.35 (1.34 has the main idea, 1.12 has the parameters), 1.41 (its rule moves to 1.39), 1.46, 1.63, 1.116.

Result: 95 [CORE] and 30 [DEEPER].

| Act | [DEEPER] after the change |
|---|---|
| Opening | 1.08 |
| 1 | none |
| 2 | 1.23, 1.25, 1.27, 1.28, 1.30, 1.32, 1.33, 1.35, 1.36, 1.40, 1.41, 1.46 |
| 3 | 1.51, 1.54, 1.63 |
| 4 | 1.74, 1.75, 1.76 |
| 5 | 1.90, 1.92, 1.93, 1.97, 1.100, 1.106, 1.107 |
| 6 | 1.115, 1.116, 1.118 |
| Close | 1.123 |

## 4 · Late, or early

**If you run late, cut in this order.** Say the name of the topic and go on, the slides are on the site.
1.121, 1.113, 1.120, 1.111, 1.84, 1.69, 1.101, 1.55, 1.16, 1.42, 1.60 (only the last point), then question 2 to 4 of each quiz.
In the labs: Part 7 of 1A, Part 5 of 1B, the second count of 1B, then the Gemma cell of Part 4 in 1A.

**Fixed points.** Act 2 starts by 10:30. Lab 1A starts by 11:40, whatever slide you are on. Lab 1B starts by 2:25. If Act 5 starts after 2:00, go 1.89, 1.91, 1.94, 1.96, 1.98, 1.102, 1.103, 1.104, and then the lab.

**Never cut.** 1.17, 1.22, 1.24, 1.37, 1.39, 1.43, 1.45, 1.52, 1.56, 1.57, 1.59, 1.72, 1.78, 1.83, 1.89, 1.91, 1.94, 1.96, 1.102, 1.103, 1.104, 1.119, 1.124. Lab 1A Parts 1 to 5, Lab 1B Parts 2 to 4 with the first count. Review 1 tomorrow needs the call, the list of messages, the system message and the form.

**If you are early.** First 1.41 and 1.28 (they talk about these), then 1.46, 1.76, 1.106, 1.107, 1.100, 1.116, 1.92. The transformer slides 1.30, 1.32, 1.33 only as a block, and only if the room asks how attention calculates.

## 5 · The acts, in the form of `teacher_notes`

The old page must be rewritten: its slide numbers, its order of the acts (choosing a model is Act 3 there), its list "cut first", and "Part 6 needs Act 5" (now Act 4) are from the old deck. The ten things, the table of the two labs and the sentence about the key across the table are still right.

### Act 1 · LLM applications

**The idea.** An application built on an LLM is normal software with one unusual part. That part reads free text well and can answer differently each time, so the code around it decides who may ask and checks what comes back.

**Draw this.** Five boxes: page, code, model, code, page. Circle the third one. "You can already build the other four."

**The usual mistake.** They send everything to the model, also sums and yes or no rules. If you can write it as an `if`, write the `if`.

**Likely questions**
- *Is ChatGPT an LLM?* It is an application. It has a login, a history and a web search. The model is the part underneath.
- *Is RAG better than an agent?* They solve different problems. RAG adds knowledge, an agent chooses its next step. One product can use both.
- *Is a fixed chain of five model calls an agent?* No, a workflow, because your code decides the order.

### Act 2 · How an LLM works

**The idea.** The model gives every possible next token a score, softmax makes probabilities, one token is picked, and it starts again. No step in this circle checks a fact.

**Draw this.** The scores 2, 1, 0. Raise e to each one: 7.39, 2.72, 1.00. The sum is 11.11. Divide: 67%, 24%, 9%. Then divide the scores by 0.5 first: 4, 2, 0 gives 87%, 12%, 2%. Leave it on the board for Part 4 of Lab 1A and for constrained decoding after lunch.

**The usual mistake.** "Temperature 0 makes it correct." It only makes the same answer more likely. Our model says 12 again and again, and today's rule is 13.

**Likely questions**
- *Why does it sometimes say "I do not know"?* Training showed it careful answers to questions about live things, such as seats or weather. A rule in a handbook does not look like that.
- *Does it learn from my chat?* The parameters do not change. A company may use saved chats to train a later model, and that is a question of privacy.
- *Why does Arabic sometimes cost more?* The tokenizer saw less Arabic, so it cuts it into more tokens. Our official rule: 14 and 22. Short chat messages are nearly equal.
- *Who decides the attention lines?* Nobody. Training sets the parameters, and the lines come out of the calculation.

### Act 3 · Calling a model from code

**The idea.** One request goes out with everything the model needs. One response comes back with the text, the reason why it stopped and the number of tokens. After that, the model has nothing left from the call.

**Draw this.** Two envelopes with an empty space between them. In the first "my GPA is 3.4", in the second "what is my GPA?". Then draw the list that your code sends again: 1, 3, 5, 7 messages. After it the price: 1,500 × 0.30 and 300 × 2.50, divided by a million, is $0.0012.

**The usual mistake.** They think `max_tokens` makes the answer short. It cuts the answer. A short answer has to be asked for in words.

**Likely questions**
- *Where is my key?* In the Secrets of your Google account. The notebook holds only the name, so sharing the notebook does not share the key.
- *My key was in public. What now?* Make a new one and delete the old one. Git keeps old versions, so removing the line is not enough.
- *The cell hangs. Is it broken?* Read the line it printed. "429: waiting" goes on by itself, because the free key has 15 requests a minute. The limit of the day starts again at 11:00 in the morning.
- *Does a longer chat cost more?* Yes. Every request sends all old messages again. Tomorrow starts there.

### Act 4 · Prompt engineering

**The idea.** We improve one prompt in steps, and each step answers a failure that we have read. Run it, read the failures, change one thing, count again.

**Draw this.** A table with three rows: list of labels 26, with their meaning 29, with three examples 30, all of 30. Then write "25 to 29" beside the first row: the same prompt, five runs.

**The usual mistake.** They add "be accurate" or "do not invent". That gives the model nothing to do. Give a list of allowed answers and an exit for everything else.

**Likely questions**
- *Does "You are an expert" help?* For tone and subject a little. It adds no knowledge. In our test the reply stayed almost the same.
- *30 of 30, so are we finished?* No. Two of our examples are close to test messages, and 30 messages are few. On Wednesday we keep separate test cases.
- *Do tags stop an attack?* No. They prevent accidents. An attacker can type the closing tag too.
- *Must I write "think step by step"?* For a model that thinks by itself, usually not. For arithmetic use Python.

### Act 5 · Structured output

**The idea.** A schema is a form: fields, types, allowed values, and what may stay empty. The provider holds the model to the form, Pydantic checks every rule on our side, an error goes back at most twice, and then a person gets the message.

**Draw this.** *ask → check → repair (2×) → person*. Under it two boxes, "valid: code can check" and "correct: a person must know", with 30 of 30 and 27 of 30.

**The usual mistake.** Every field is required. Then the model must invent: for the weather it filled in a course and 0 credits. And they report the valid rate as accuracy.

**Likely questions**
- *The schema crosses out wrong tokens. Why did "math 101" come through?* We send the provider only field names, types and labels. The pattern is checked by Pydantic, so this error appears on our side.
- *Why not repair five times?* If two exact errors did not help, the message usually does not fit the form.
- *Why did it write 4 or 15 when the student asked about 19?* Three numbers fit the field, and the description said only "Credit hours." Describe which number you want. This is the end of Lab 1B.
- *Is JSON mode enough?* It gives you JSON that Python can read. The field names can still be different each time.

**Stop everybody** when the first count is on the screens. Ask who has valid 10 and correct 10. Our saved run has 10 and 7. Then ask which number they would show their manager.

### Act 6 · Choosing a model

**The idea.** First privacy: may this text go to this company? Then quality on your own 20 to 50 examples. Among the models that are good enough, take the cheap and fast one.

**Draw this.** A funnel: many models, three names from a benchmark, your own test, one model. Beside it "9 tokens, 0 of 5" and "1,339 tokens, 5 of 5".

**The usual mistake.** "Open means free and private." With a host, the text still goes to a company. On your own machine you pay for the machine and for people.

**Likely questions**
- *Which model is the best?* For which task, whose data and what price? Ask for their ten test inputs.
- *Your price example shows Claude Haiku at 18 dollars. Why do we use Gemini?* For the same 60,000 requests our Gemini would cost 60,000 × $0.0012 = $72. We use it because its free plan is enough for the labs. Prices checked on 28 December 2026.
- *Can we send company documents to the free plan?* No. On Google's free plan the text is used to improve its products, and people may read it. Paid does not solve everything, so ask the person at work who is responsible.
- *Would high effort repair the 12 credit hours?* We did not test it. Thinking adds steps and no new facts, so there is no reason to expect it.

## 6 · Agreement with the notebooks

| Slide | Notebook | Result |
|---|---|---|
| 1.64, Parts 1 to 5 | Hello, cost, system message, temperature, forgets | Agrees. Eight requests to the main model and six to Gemma: counted, right |
| 1.85, Parts 6 and 7 | Two prompts on ten messages, another model | Agrees. Part 7 uses prompt B from Part 6: right |
| 1.108, Parts 1 to 6 | JSON, form, fill in, repair, exit, count | Agrees. 26 requests without repairs, up to 29: right |
| 1.52, 1.56, 1.59 notes | Parts 3, 5, 2 | Agree |
| 1.124, "extra task 2 of Lab 1A" | Minimum load, five times | Agrees |
| 1.98, "you write this line" | Part 3 of Lab 1B | Agrees |
| 1.53, "Tomorrow they write this call without our file" | Review 1, Part 1 | Agrees |

## 7 · Not checked

I did not run a lab or a model, did not click the live slides in a browser (I read their code and the pictures), and did not open the sources or check the prices again. The minutes are my estimate, not measured.
