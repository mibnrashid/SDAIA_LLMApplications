# Day 3 · review by a teacher who has never seen the slides · round 1

28 December 2026. I looked at all 117 slides as pictures, with their notes, the shown quiz answers, Labs 3A and 3B (solved, and the TODO lines of the unsolved files), `labs/agent.py`, the three moving visuals (code and data) and `content/lab-results.md`.

**In one line.** The content is good and I would teach it. The day does not fit: the core path needs about 244 minutes and the clock after Review 2 has 205.

How I counted. Notes at 125 words a minute, without the `Source:` part. Then I added: 15 seconds for one question on each content slide, 2 to 5 minutes for a quiz, 1.5 to 3 minutes of clicking for a moving visual, up to 1 minute for a sum done by the class. The lab minutes are those on the slides (30, 20, 45). The extra minutes are my estimate. The words are counted.

---

## 1. Does the day fit?

**No.** 90 slides are `[CORE]`, 27 are `[DEEPER]`. The style file asks for a core path of about 70.

### As it is now

Blocks from `content/01-plan.md`. Review 2 ends at about 10:00.

| Block | Slides | Core | Minutes there | Minutes needed | Verdict |
|---|---|---|---|---|---|
| 9:00 – 10:00 | 3.01, 3.02, Review 2 | 2 | 60 | 60 | Fits |
| B2 10:15 – 11:05 | 3.03 to 3.29: opening, Acts 1 and 2 | 22 | 50 | 33 | Fits, 17 minutes free |
| B3 11:15 – 12:00 | 3.30 to 3.48: Act 3, Lab 3A Parts 1 to 4 | 13 | 45 | 51 (21 slides, 30 lab) | 6 over. It fits only if Act 3 begins in B2 |
| B4 1:00 – 1:50 | 3.49 to 3.85: Acts 4 and 5, Lab 3A Parts 5 and 6 | 28 | 50 | 77 (57 slides, 20 lab) | **Does not fit, 27 over** |
| B5 2:00 – 2:50 | 3.86 to 3.113: Act 6, Lab 3B, Act 7 | 22 | 50 | 79 (34 slides, 45 lab) | **Does not fit, 29 over** |
| Close 2:50 – 3:00 | 3.114, 3.116, 3.117 | 3 | 10 | 4 | Fits |
| **Together after 10:15** | | 88 | **205** | **244** | **39 minutes over** |

The morning is light. The afternoon needs about 1.5 times the minutes it has.

### The repair: 20 slides from `[CORE]` to `[DEEPER]`, and a shorter Lab 3B

Change these 20. Then the core path has 70 slides. I compared the list with the theory exam: every Day 3 question still has its slide in the core path.

- Act 2: **3.17, 3.21**
- Act 3: **3.34, 3.47**
- Act 4: **3.54, 3.55, 3.61**
- Act 5: **3.78, 3.81, 3.84, 3.85**
- Act 6: **3.88, 3.91, 3.92, 3.96, 3.102**
- Act 7: **3.106, 3.108, 3.112, 3.113**

Also: 3.62 in 3 minutes (questions 1 and 3 only), and Lab 3B in 30 minutes (Parts 1 to 4).

| Time | What | Needed |
|---|---|---|
| 9:00 – 10:00 | Review 2 in pairs (3.02 on the screen) | 60 |
| 10:15 – 10:45 | 3.03 to 3.29, core: opening, Act 1, Act 2 | 30 |
| 10:45 – 11:05 | 3.30 to 3.44, core, then 3.46: say what the lab is | 15. Five free minutes |
| 11:15 – 11:45 | **Lab 3A, Parts 1 to 4** | 30 |
| 11:45 – 12:00 | 3.48 quick check, then Act 4: 3.49 to 3.52, 3.56, 3.57 | 14 |
| 1:00 – 1:05 | 3.59 our test, 3.62 draw the workflow | 5 |
| 1:05 – 1:30 | Act 5: 3.63 to 3.82, core | 25 |
| 1:30 – 1:51 | 3.83, then **Lab 3A, Parts 5 and 6** | 22. One minute over: 3.77 goes first |
| 2:00 – 2:11 | Act 6: 3.86, 3.87, 3.90, 3.93, 3.98, 3.99, 3.100, then 3.101 | 11 |
| 2:11 – 2:41 | **Lab 3B, Parts 1 to 4** | 30 |
| 2:41 – 2:50 | 3.103, then Act 7: 3.104, 3.105, 3.109, 3.111 | 9 |
| 2:50 – 3:00 | 3.114, 3.116, 3.117 | 4 |

Together about 193 of 205 minutes. The free 12 minutes are in the morning (7) and in the close (5). There is no reserve between 1:00 and 2:50, so start at 1:00 exactly.

### The labs

- **Lab 3A Parts 1 to 4** go right after Act 3 and before lunch. It has five TODO lines, and each one was on a slide. 9 requests.
- **Lab 3A Parts 5 and 6** go after 3.82. Two TODO lines. About 19 requests in the saved run. The free key allows 15 a minute, so many will see *429: waiting*.
- After lunch Colab may have forgotten everything. Say at 1:00: "Open Lab 3A and run all cells from the top now." Then it is ready at 1:30.
- **Lab 3B Parts 1 to 4** go after 3.101. Everybody reaches Part 3. Part 4 is for the faster pairs. **Part 5 is for home.** Slide 3.59 has already shown its result.
- Say at 2:00: "Open Lab 3B and run the first two cells." The first cell installs `mcp`.
- `teacher_notes/day3.md` still has the old order and old numbers (visual at 3.65, lab at other places). Do not use it before it is written again.

---

## 2. Slide by slide, only where something is wrong

**Must change**

| Slide | What is wrong |
|---|---|
| 3.79 | The screen says "Reflection works when the check brings new information". The notes and `lab-results.md` say that with the new fact the model still wrote a wrong answer in **6 of 6** tries ("an A and a B+", which gives 3.48). The table even shows this fact as the good example. The screen teaches the opposite of the test. |
| 3.59 and 3.58, against Lab 3B Part 5 | The slide says the workflow needs **2** calls and **209** tokens. The lab prints **1** request and **158** tokens. The slide also counts the form that reads the message. Only 3.58 says this, and 3.58 is `[DEEPER]`. 3.58 calls the function `petition_desk`, the lab calls it `workflow`. |
| 3.117 | "Today 2 of 8 answers were complete and clean." On the core path the class saw **4 of 8** (3.77). The 2 of 8 is explained only on 3.76, which is `[DEEPER]`. |
| 3.83 | "Compare the last sentence of the GPA answer with the tool results above it." In the saved solved notebook this question reaches the limit of 8 steps and gives **no** GPA answer. The teacher and some students will have nothing to compare. |
| 3.101 | "About 45 minutes". There are not 45 minutes. |
| 3.57 | "Prompt chaining: one for each step". In the chain of 3.51 the step "Find the rule" is white, so it is code. Four steps, three calls. |
| 3.74 | "In step 4 another pair reaches 3.50". The table shows **3.55** in step 4. The room looks for 3.50 and does not find it. |

**Notes that disagree with the lab or with the screen**

| Slide | What is wrong |
|---|---|
| 3.93, 3.97 | "The model reads only 'Error executing tool check_seats'." In Lab 3B Part 2 the wrong field name prints the whole reason: "1 validation error ... Field required". Both are true: a wrong input is explained, a `raise` inside the function is hidden. The notes do not say it, and a student will ask. |
| 3.69 | "In our agent.py: yes" for the repeated call. The loop that they write in Lab 3A has only rules 1 and 2. Rule 4 is extra task 1. Say it. Also: "A stopping rule ends the loop, whatever the model wants" is not true for rule 1, where the model itself is finished. |
| 3.36 | The left box shows four guesses, and under it stands "after 6 requests". Nobody explains the rest. Write "Four of its guesses" in the head of the box. |
| 3.24, 3.68 | The first request has 679 and 680 tokens. The students see about 654 in their own notebook, because `agent.py` has longer descriptions. One sentence in the notes of 3.68 is enough. |
| 3.57 | The notes say "The small pictures are the ones that you just saw." After the repair they did not see two of them. New words are in section 5. |
| 3.104 | The notes say that the core slides take about ten minutes. Reading alone takes ten. With the quiz it is 12 to 13. |
| 3.04 | Lab 3A stands only at topic 3. Parts 5 and 6 belong to topic 5. Add "Lab 3A again" to line 5. |

**A screen that does not explain itself in two seconds**

| Slide | What is wrong |
|---|---|
| 3.67 | The caption shows a loose dot: "its tokens. · Then set the step limit". The picture starts empty, and "take a tool away" does not say which. |
| 3.87 | The label in the picture says "15 lines". People read it as 15 lines of code. |
| 3.12, 3.62 and other quizzes | Good. The answers are correct, and they fit on the slide when they are shown. |

**A title that is not a line of a table of contents**

| Slide | Now | Better |
|---|---|---|
| 3.09 | What to add for which question | Choosing the addition: prompt, search, tool |
| 3.67 | A real run, step by step | The agent loop: a real run |
| 3.73 | Fewer steps, better steps (also sounds like a poster) | Compounding error: how to reduce it |
| 3.76 | Same question, eight runs | Variation between runs |
| 3.77 | A better tool in place of more steps | Replacing steps with one tool |
| 3.89 | N × M or N + M: when it pays | The N × M problem: when MCP pays |
| 3.117 | Tomorrow: is it better now? | Tomorrow: evaluation |

**Two slides that say the same**

- **3.87 and 3.88.** The same boxes, the same 15 and the same 8. Show 3.87. If there is time, press the MCP switch on 3.88 and say nothing new.
- **3.15, 3.16, 3.20, 3.21.** The same four messages four times. Three times is right for this idea. 3.21 is the one to leave out.
- **3.17 and Lab 3A Part 2.** The same function. The lab shows it with its output.
- **3.25 and 3.35.** The same test with the grade A-. Both are `[DEEPER]`. Show only one of them.
- **3.82 and 3.85.** Two sorting exercises, one after the other, with the same answers to give.
- **3.76 and 3.117.** The same eight runs. This is fine, if one sentence on 3.117 explains the numbers.

**A jump in the order**

- 3.24 says "in Act 5 one harder question needs almost five times as many". Correct (7,792 ÷ 1,675 = 4.65), and a good link.
- 3.45 names routing before Act 4. It is `[DEEPER]` and says "in the next act". Fine.
- 3.59 speaks about "our petition desk". On the core path the class saw this name only as a box on 3.52. One sentence is needed.

**The sums.** I calculated them again: 3.10, 3.24, 3.45, 3.53 (notes), 3.54 (notes), 3.60, 3.68, 3.70, 3.72, 3.73, 3.76 (notes), 3.89, 3.103, 3.107, 3.110, 3.115. All are right. The invented data also agrees with the files: 28 students in section 2 (3.06), 3.42 and 1.6 (3.38), 18 free seats in PHYS 101 (3.22).

**Sentences that sound like a poster.** Few. "Fewer steps, better steps" (3.73). "A server speaks through your app" (3.114): better "a tool description can change what your app says".

**Notes that are too long to say.** 3.79 has 238 words, 3.25 has 226, 3.109 has 203. The section slides 3.13, 3.30, 3.49, 3.63 and 3.86 have 114 to 138 words for one title. Cut these five to about 40 words.

---

## 3. What to skip when late, and what to show when early

### The first 15 core slides to skip, in this order

They save about 27 minutes. Take only those that are still in front of you.

| # | Slide | Saves | Reason, and the one sentence to say |
|---|---|---|---|
| 1 | 3.112 Summary: larger systems | 1 | A list to read at home |
| 2 | 3.113 Quick check: buy or build? | 2.5 | Say: "Before you add an agent, ask which part needs its own window." |
| 3 | 3.106 Supervisor and handoff | 1.5 | Nobody builds it this week. Say: "The main agent answers, or it hands the user over." |
| 4 | 3.108 One agent or several? | 1.5 | 3.105 has the reason. Say: "Start with one agent." |
| 5 | 3.88 The N × M problem: try it | 2.5 | 3.87 has the same numbers |
| 6 | 3.92 The messages of MCP | 1.5 | Lab 3B Part 2 shows both messages for real |
| 7 | 3.96 Local and remote servers | 1.5 | Say: "Our server runs on this computer. A shared one needs a login." |
| 8 | 3.91 Tools, resources and prompts | 1.5 | Say: "A resource is a text that the app reads by its address." They need it in Part 2 |
| 9 | 3.55 Orchestrator-workers | 2 | Row 4 of 3.57 |
| 10 | 3.54 Parallelization | 2 | Row 3 of 3.57 |
| 11 | 3.78 Planning | 1.5 | It did not help in our own test |
| 12 | 3.85 Quick check: call, workflow or agent? | 3.5 | 3.82 has just done the same with their projects |
| 13 | 3.17 The function behind a tool | 1.5 | First cell of Lab 3A Part 2 |
| 14 | 3.34 A tool schema with Pydantic | 1.5 | The class stands ready in Lab 3A Part 3, and 3.33 has the idea |
| 15 | 3.21 The message list after a tool call | 1.5 | Say it on 3.20: "Send the model's message back unchanged, or Google answers with error 400." |

After these: 3.47, 3.61, 3.81, 3.84, 3.102, then 3.77. These six save about 7 minutes.

**Never skip:** 3.06, 3.15, 3.16, 3.18, 3.20, 3.26, 3.31, 3.36, 3.38, 3.40, 3.41, 3.50, 3.52, 3.59, 3.65, 3.66, 3.69, 3.74, 3.82, 3.87, 3.90, 3.93, 3.99, 3.116, and the labs.

### If you are early

1. 3.21, 3.54, 3.55 and 3.81: the four best slides of the 20 above. About 7 minutes.
2. 3.76, about 2 minutes. It prepares the last slide of the day.
3. 3.43, about 1.5 minutes. The letter that promises things the student never said. The room always reacts to a real text.
4. 3.95 after Part 4 of Lab 3B, and 3.97 for people who copy code from the web.
5. Extra task 2 of Lab 3B on the projector: the "Pay 50 SAR" sentence, live. It uses 2 requests or so.

---

## 4. Act by act

### Act 1 · Text and action

**Say.** The model wrote "I've successfully registered you", and nothing was registered. It writes the text that usually follows such a request. It has no clock, no seat list and no way to send anything. So before you build, ask what a question needs: nothing, a document, a calculation, live data, or an action.

**Ask.** "A bot says that your refund was processed. How do you find out if it is true?" Answer: look in the payment system or in the log. If nothing was called, nothing happened.

**Misunderstanding.** "A better model will do it." A better model still has no connection to your list of seats.

**Run.** Nothing here. If the internet is good: the first cell of Lab 3A Part 1. It can also refuse, it said "done" in 5 of 6 tries. Then use 3.06.

### Act 2 · Tool calling

**Say.** You describe your functions to the model. The model replies with a request: a name and the inputs. Your code checks it and runs it. You send the result back, and only then the model writes the answer.

**Ask.** At picture 3 of the visual: "Has anything run yet?" Answer: no. There is only a text with a name and a course. The function runs in picture 4, and the model has no part in it.

**Misunderstanding.** "The model called the function." It asked. Second: they print `content`, see `None`, and think that something broke.

**Run.** 3.16. Press **Next** twice and stop at message 3 of 8. Ask. Then **Next** five times to the end. At message 6 let them count: three messages. Switch on **The tool fails** and press **Back** to 5, then **Next** three times. The picture does not start again by itself when you switch.

### Act 3 · Designing good tools

**Say.** The model knows a tool only from its name, its description, its form and its error messages. Clear names brought 9 of 16 to 16 of 16. Who the user is comes from the login. Actions that cannot be taken back wait for a person.

**Ask.** "This tool has the input `student_id`, and the model fills it in. What can go wrong?" Answer: one sentence in the chat opens the record of another student. In our test it happened in 6 of 6 tries. Take the field away.

**Misunderstanding.** "The list of allowed grades in the schema stops a wrong grade." It is a hint. Only our own Pydantic line refuses it.

**Run.** Lab 3A Parts 1 to 4. Let each pair point at the line where their computer runs the function: `result = check_seats(**arguments)`.

### Act 4 · Workflows

**Say.** In a workflow your code decides the order, in an agent the model decides. There are five patterns with names that you can search for. If you can write the steps on paper, write them in Python. For our petition the workflow used 2 calls and the agent 3 to 4, and the agent read 18 times as many tokens.

**Ask.** "The agent costs five times as much here. When would you still take it?" Answer: when the second step depends on the first result, for example the grades for a GPA of 3.5.

**Misunderstanding.** They read the test as "workflows are better". It was one task with known steps.

**Run.** No visual. Draw 3.62 on the board with dark boxes for the model and white boxes for code. Ask only questions 1 and 3.

### Act 5 · Agents

**Say.** An agent is tool calling in a loop: reason, act, observe, and again. Our code sets the limits. Every step sends everything again, so you pay for the sum of all steps. When an answer is wrong, read the trace and not only the last sentence.

**Ask.** On 3.74, before you read the text: "All five tool results are right. Where is the mistake?" Answer: in the word "need". Step 4 shows another pair, with 3.55.

**Misunderstanding.** "Are you sure?" as a check. It turned the right 13 into 12 in 6 of 6 tries, because it brings nothing new.

**Run.** 3.67.
1. The question about COE 292 is already chosen. Press **Step** ten times. Say reason, act, observe three times. The tenth press shows the answer: 4 requests, 4,157 tokens.
2. Choose "Grades for a GPA of 3.5", step limit **3**. Ten presses again. It ends with "I could not finish this".
3. Limit **8**, tick **without calculate_gpa**. Four presses. It explains the formula and invents no number.
Then Lab 3A Parts 5 and 6. In class run the solved notebook once before: the GPA question can end at the limit.

### Act 6 · MCP

**Say.** Three apps and five systems need 15 pieces of code, and with a common standard 8. The app is the host, it holds the model. The server offers tools and runs normal functions. The text of a tool description lands in your model, so a stranger can speak to it.

**Ask.** "The seat system gets a new password. Who has to change something?" Answer: only the server. Without it, every app that has a copy.

**Misunderstanding.** "The MCP server runs the AI." There is no model in the server. In Part 2 we call it without any model.

**Run.** Lab 3B. Before it, 3.88 only if there is time: it opens with 3 and 5. Press **+ app** (15 becomes 20), **− app**, then tick **MCP** (8). The usual problem in Part 4: they forget to run the start cell again, so the old server is still there.

**One gap.** 3.99 speaks only about the description. The **result** of a tool is also text from outside, and it can carry the same sentence. Say it.

### Act 7 · Larger systems

**Say.** Several agents help when the text is too long for one window or when the parts do not need each other. A skill is a folder with instructions that is opened only when it is needed. A framework writes the loop for you and hides the messages. For your project one agent or a workflow is enough.

**Ask.** "Somebody wants a greeter, a searcher, a writer, a checker and a boss. What do you ask first?" Answer: which of the five needs its own window. Probably none.

**Misunderstanding.** Agents get job titles, as in a company. Divide by text and by independent parts.

**Run.** Nothing. On 3.111 point at the right side: one line of code, four requests, 4,157 tokens.

---

## 5. The ten repairs that matter most

**1. The afternoon is 56 minutes too full (section 1).** Change `[CORE]` to `[DEEPER]` in the notes of 3.17, 3.21, 3.34, 3.47, 3.54, 3.55, 3.61, 3.78, 3.81, 3.84, 3.85, 3.88, 3.91, 3.92, 3.96, 3.102, 3.106, 3.108, 3.112, 3.113. In the notes of 3.62 replace "Five minutes in teams, on paper" with: "Three minutes in teams, on paper. Only questions 1 and 3. The others are for home." Take the clock of section 1 into the new teacher page.

**2. 3.101, Lab 3B has no 45 minutes.** First point: "About 30 minutes, Parts 1 to 4, and about 5 requests". Last point: "Part 5 is for tonight: the same petition with the agent and with a workflow, measured". In the notes, replace the last sentence with: "Everybody should reach Part 3. Part 4 is for the faster pairs. Part 5 is for home, because you have already seen its result in Act 4."

**3. 3.79, the screen says the opposite of our test.** Second point: "A check can help when it brings **new information from outside**, such as a failed test. It is no guarantee: with a correct new fact our model changed its answer 6 of 6 times, and every new answer had a mistake. So let code check the new version too, and stop after two rounds."

**4. 3.59 against Lab 3B Part 5, 2 calls or 1.** Add to the first point on 3.59: "The workflow is the petition desk: one call reads the message, code does the middle, one call writes the text." Add to the notes of 3.101: "In Part 5 the function is called `workflow`, and it prints 1 request and about 158 tokens. On the slide it was 2 calls and 209 tokens, because there a form reads the course from the message first. In the lab the course is already written in the cell."

**5. 3.117, 2 of 8 comes from nowhere.** New sentence at the start: "We asked one question eight times. Four answers named both solutions, and two of these four also showed the model's working notes. So 2 of 8 were complete and clean." Then go on with "Tonight you change one line ...". Title: "Tomorrow: evaluation".

**6. 3.83, the GPA question can end without an answer.** Fourth point: "Read the GPA run step by step. If it gives an answer, compare its last sentence with the tool results. If it reaches the limit, look at which pairs it tried". Add to the notes: "In our saved solved notebook this question used all 8 steps and stopped without an answer. That is a good example too. The limit worked, and the student got an honest sentence."

**7. 3.57, the table counts wrong and carries two patterns alone.** Model calls for prompt chaining: "one for each step that uses a model". Replace the first notes sentence with: "You have just seen a chain, routing and the evaluator. Look at the two others here. In parallelization, your code starts several calls at the same time, because no part needs another one. With an orchestrator, a model first writes the list of parts, and then the calls start."

**8. 3.74, 3.50 is not in the table.** Second point: "The answer looks good, and only the trace shows the mistake. In step 4 an A+ with an A gives 3.55, so another pair works too, and "need" is wrong."

**9. 3.93, the lab shows a longer error than the slide.** Text under the code: "Return a problem as `{"error": "..."}`, as in Act 3. If your function stops with `raise`, the model reads only "Error executing tool check_seats". A wrong input is different: there the model reads the reason." Add to the notes: "In Part 2 of the lab you send a wrong field name, and you see 'Field required'. The package writes this text, before our function starts."

**10. 3.67 and 3.87, two pictures that raise the wrong question.** 3.67, title "The agent loop: a real run", caption in one piece, without the dot: "Press **Step**: each press is one part of the loop, and the amber bars show the tokens of each request. Then choose the question about the GPA with a step limit of 3. After that, run it with 8 steps and without `calculate_gpa`." 3.87, label in the picture: "15 pieces" in place of "15 lines".
