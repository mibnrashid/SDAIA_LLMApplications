# Day 3 and Day 5 · final reading

Read as images, all 117 and all 24 slides, with the notes, the labs, `content/lab-results.md` and `project/index.html`. 57 replacements for Day 3 (35 repairs and 22 for the word limit), 23 for Day 5, 5 in the figures. All were applied to a copy of the project: `check_slides.py` reports 0 problems for Day 3 and Day 5, `check_decks.py 3` passes, and the changed slides were looked at again.

## Day 3: what is wrong

| Slide | Problem |
|---|---|
| 3.05, 3.09, 3.12 | "Addition" is never explained, no other day uses it, and the next slide is a sum. Now: search or tool |
| 3.10 notes | "In Lab 3A you write this function" is false. `calculate_gpa` is ready in Part 4, students read it |
| 3.15 | "Arguments" is used without an explanation on the screen (it comes four slides later) |
| 3.23, 3.75 | The adviser's answer is quoted without the line "Course demo ..." |
| 3.26 notes | "Our functions only read local files" is false, `search_rules` asks the embedding model |
| 3.33 notes | "We tried both today" is not true on the day of teaching |
| 3.39 notes | "The second one" is line 3 of the code, it carries the number 2. "belongs into" |
| 3.48 | "Write both again" can be read as "copy both" |
| 3.52 figure, 3.53 | "Petition desk" is used before it is explained (3.59, and 3.58 is a deeper slide) |
| 3.53 notes | 400 × $0.00151 = $0.60, not $0.61. Together $0.70 |
| 3.59 | "it has no step": unclear who "it" is |
| 3.76, 3.77, 3.117 | "Cheapest ways" is not explained, between slides about prices. 3.77 is core and 3.76 is deeper, so the core path meets it without any explanation. 3.117 says "both solutions", but six pairs work |
| 3.84 | "a large chance for the whole run": a chance of what? It sounds good |
| 3.85 | The screen has no question, and "call" could be a tool call. The title now says what to choose |
| 3.92 | "No model takes part here", and the next sentence says what the model does here |
| 3.93 | `transport` stands in the code of a core slide and is explained only on 3.96, a deeper slide |
| 3.94 | "Only the two lines are different" is false, five lines differ from the loop on 3.66. Notes: students complete `for_the_model`, they do not write it |
| 3.97 | "Session" has a second meaning (3.39: the data of one logged-in user) |
| 3.103 | "Why do you look at it twice?" is an idiom |
| 3.106 figure | The label "from now on" is crossed by the green arrow |
| 3.108 | "What is the answer worth? a normal question" does not answer the question |
| 3.113 | The title "buy or build?" fits none of the three questions |
| 3.114 | "15 times the tokens" beside "start with one agent" reads as 15 times one agent. It is 15 times a chat (one agent: 3.75). "A name picks". "Not only" |

## Day 5: what is wrong

| Slide | Problem |
|---|---|
| 5.02 | "the link is in" is an idiom. The project page says: before 1:00 |
| 5.03 | About eight for each of four days is 32, the exam has 30. "Check the name": whose? |
| 5.05 | The section slide does not say what the part covers |
| 5.06 figure | Two tools. The project page says at least two |
| 5.07 | The project page asks for the right answer before the run, not "two facts". A team with tools has no document to attack. The Colab menu says "Restart session and run all". Notes: one change does not give full marks, three failures are part of the 15 points |
| 5.08, 5.19 | The adviser's results and answers without the line "Course demo ..." |
| 5.08 notes | "Five students got no clear no": it was 5 answers of 30 (10 questions, three runs) |
| 5.09 | "What you do before 1:00", but one row happens after 1:00 |
| 5.11 | Small letter at the start of a sentence |
| 5.13 | "Private window" is not explained |
| 5.19 figure | "Ten times out of ten" was two companies, five times each. The slide says "the same model all week", and for our model it is five out of five (`lab-results.md`). "On the way" is unclear |
| 5.20 | Day 1 shows 26 of 30 for the first prompt (slide 1.75), not 25. Wednesday has only the first number, 5.08 shows 164 as the version we use. The numbers have no unit on the screen, and "you · ?" is a riddle. The notes do not explain the 168 |
| 5.24 | A slogan |

## Too many words on the screen (Day 3)

| Slide | Before | After | Limit |
|---|---|---|---|
| 3.09 | 97 | 93 | 95 |
| 3.18 | 82 | 78 | 80 |
| 3.24 | 89 | 77 | 80 |
| 3.27 | 97 | 92 | 95 |
| 3.28 | 104 | 92 | 95 |
| 3.47 | 101 | 92 | 95 |
| 3.50 | 83 | 80 | 80 |
| 3.78 | 83 | 79 | 80 |
| 3.79 | 84 | 75 | 80 |
| 3.90 | 85 | 80 | 80 |
| 3.96 | 114 | 95 | 95 |

3.96: "access token" leaves the screen, because "token" has another meaning in this course. The notes explain it.

## Replacements

Every `old` stands exactly once in its file (tested on 28 December). Apply with `text.replace(old, new)`, then build both decks and the PDFs again. 3.09, 3.85 and 3.113 have a new title.

```python
# content/slides-day3.md
R3 = [
    # A. Repairs
    ('This act shows why, and which question needs which addition.', 'This act shows why, and which question needs a search or a tool.'),
    ('### 3.09 · Choosing the addition: prompt, search, tool', '### 3.09 · Prompt, search or tool?'),
    ('Which addition does this question need?', 'What does the app need for this question: a search or a tool?'),
    ('In Lab 3A you write this function.', 'In Lab 3A this function is ready, and you read it line by line.'),
    ('The model replies with a tool call: a name and arguments.', 'The model replies with a tool call: a name and arguments (the inputs).'),
    ('Nothing was checked.\nNotes: [DEEPER] We never use this', 'Nothing was checked.\nDemo: yes\nNotes: [DEEPER] We never use this'),
    ('ends after the third step, since our functions only read local files.', 'ends after door 3, to keep the code of the lab short.'),
    ('The type date refuses it, we tried both today.', 'The type date refuses it, we tried both dates.'),
    ('It is the second one, because the id in the brackets came from the model', 'It is the line with the number 2, because the id in the brackets came from the model'),
    ('A second protection belongs into the database', 'A second protection belongs in the database'),
    ('Write both again.', 'Write a better name and a better description.'),
    ('`    answer = petition_desk(r.course, message)` · ', '`    answer = petition_desk(r.course, message)` our function that prepares a petition · '),
    ('the agent for the 400 costs $0.61, together $0.71.', 'the agent for the 400 costs $0.60, together $0.70.'),
    ('For "Which grades do I need for a GPA of 3.5?" it has no step, and the agent can try.', 'For "Which grades do I need for a GPA of 3.5?" the workflow has no step, but an agent can try.'),
    ('· A trace also shows what the agent did **not** try.\nNotes:', '· A trace also shows what the agent did **not** try.\nDemo: yes\nNotes:'),
    ('The two cheapest ways to reach 3.5 are A with A, and A+ with B+.', 'The two **cheapest ways**, with the lowest grades that are enough, are A with A, and A+ with B+.'),
    ('| Answers with both cheapest ways · 4 of 8', '| Answers that name A with A, and also A+ with B+ · 4 of 8'),
    ('small mistakes in each step become a large chance for the whole run', 'a small risk in each step becomes a large risk for the run'),
    ('### 3.85 · Quick check: call, workflow or agent?', '### 3.85 · Quick check: one call, a workflow or an agent?'),
    ('**No model takes part here.** The host shows the list to the model, the model picks a tool, and the client sends the call.', 'Client and server exchange these messages **without a model**. The model is in the host: it reads the list and picks a tool, and then the client sends the call.'),
    ('starts the server and waits. The port is the door number of a program on this computer', 'starts the server. Port: its door number on this computer. Transport: how the messages travel'),
    ('the address of our server. This is one step', 'the address of our server on this computer. This is one step'),
    ('Only the two lines marked "new" are different.', 'The two lines marked "new" talk to the server. The rest is almost as before.'),
    ('for_the_model is a small function that you write in the lab:', 'for_the_model is a small function that you complete in the lab:'),
    ('like a phone call: open, talk, close (a **session**)', 'like a phone call: open, talk, close'),
    ('Why do you look at it twice?', 'Why is this pair dangerous?'),
    ('What is the answer worth? · a normal question · a better answer is worth several times the price', 'What is a better answer worth? · little · several times the price of one agent'),
    ('### 3.113 · Quick check: buy or build?', '### 3.113 · Quick check: larger systems'),
    ('a clear name picks the right tool · 9 of 16', 'a clear name helps the model to pick the right tool · 9 of 16'),
    ('read the trace, not only the answer', 'the trace shows what went wrong'),
    ('start with one agent · several agents: 15 times the tokens', 'start with one agent · several agents: 15 times the tokens of a chat'),
    ('Four answers named both solutions, and two of these four', 'Four answers named both cheapest ways, A with A and A+ with B+. Two of these four'),
    ('The amber ones found both solutions, but they', 'The amber ones found both ways, but they'),
    ('The coral ones missed a solution.', 'The coral ones missed one of the two ways.'),
    ('and 2 of 4 answers named both solutions.', 'and 2 of 4 answers named both ways.'),
    # B. Too many words on the screen
    # 3.09
    ('nothing, all the text is there', 'nothing, the text is there'),
    ('what do 3 of these cost with the discount?', 'what do 3 of these cost?'),
    # 3.18
    ('The address that we use ignored this setting, so Python checks the inputs.', 'Our provider ignored it, so Python checks the inputs.'),
    # 3.24
    ('The first request sends the instructions, the question and four tool schemas (`search_rules`, `check_seats`, `calculate_gpa`, `draft_petition`): 679 tokens', 'Request 1: the instructions, the question and four tool schemas: 679 tokens'),
    ('The second request sends all of it again, and also the two calls and their results: 996 tokens', 'Request 2: all of it again, the two calls and their results: 996 tokens'),
    # 3.27
    ('understands it in free text', 'understands free text'),
    ('knows only what stands in the text', 'knows only the text'),
    # 3.28
    ('the model asks for a function, and your code runs it. Also called function calling', 'the model asks for a function, your code runs it'),
    ('a setting with which some providers force the arguments into the form', 'some providers force the arguments into the form'),
    ('the setting that allows, forces or forbids tool calls', 'allows, forces or forbids tool calls'),
    # 3.47
    ('a list of allowed values, in our setup only our own check guarantees it', 'a list of allowed values. Our own check guarantees it'),
    ('one number for one action, the same in every try', 'one number for each action'),
    # 3.50
    ('and a model does some of the steps. In an **agent**', 'and a model does some steps. In an **agent**'),
    ('You know the path of a workflow before it runs. So you can test each step, and you nearly know the price.', 'You know the path of a workflow before it runs, so you can test each step and nearly know the price.'),
    # 3.78
    ('first writes a list of steps and then does them one after the other.', 'first writes a list of steps and then does them in this order.'),
    ('In our small test with the GPA question it brought no gain:', 'In our small GPA test it brought no gain:'),
    # 3.79
    ('It is no guarantee: with a correct new fact our model changed its answer 6 of 6 times, and every new answer had a mistake. So let code check the new version too, and stop after two rounds.', 'But with a correct new fact, our model wrote a new mistake 6 of 6 times. So let code check the new version too, and stop after two rounds.'),
    # 3.90
    ('a **client** is a few lines of code in that app that talk to one server', 'a **client** is the code in that app that talks to one server'),
    ('In Lab 3B you write both: the server in a file, the client in the notebook.', 'In Lab 3B the server is a file, and the notebook holds the client.'),
    # 3.96
    ('**stdio**: app and server write to each other directly, as in a terminal · **Streamable HTTP**: web requests, as for a web page', '**stdio**: app and server write to each other directly · **Streamable HTTP**: web requests'),
    ('none between app and server. Its own keys come from your computer · for private data: an access token in each request', 'none, it uses the keys on your computer · for private data: a login key in each request'),
    ('Lab 3B uses one computer and HTTP (`127.0.0.1` is the address of this computer), to practise the remote way.', 'Lab 3B uses HTTP on one computer, to practise the remote way.'),
]

# content/slides-day5.md
R5 = [
    ('Days 1 to 4, about eight questions for each day', 'Days 1 to 4, seven or eight questions for each day'),
    ('Check the name before you start', 'Check your name before you start'),
    ('1:00 · the link is in, the presentations start', '1:00 · the final link is submitted before 1:00, and the presentations start'),
    ('The last hours of your project · What gives points now?', 'The last hours of your project · Until lunch you finish your repository. These slides show what gives points.'),
    ('Runtime, Restart and run all, repair the first red cell', 'Runtime, "Restart session and run all", then repair the first red cell'),
    ('write 15 questions, and for each one two facts that must be true', 'write at least 15 cases with the right answer, before you run them'),
    ('the last section of the starter notebook writes it for you. Read it and correct it', 'section 11 of the starter notebook writes it. Read and correct it'),
    ('put one false sentence into a document, ask about it, write down what happened', 'put one false sentence into a message or a document, and write down what happened'),
    ('One small change with two honest numbers gets full marks, also when the second number is lower.', 'One small change with two honest numbers is enough, also when the second number is lower. Then explain three failures, they belong to the same fifteen points.'),
    ('Every number can be found in a saved run\nNotes:', 'Every number can be found in a saved run\nDemo: yes\nNotes:'),
    ('it made the answers friendlier, five students got no clear no, and it is still in the table', 'it made the answers friendlier, five answers of 30 had no clear no, and it is still in the table'),
    ('What happens · What you do before 1:00 |', 'What can happen · What you do about it |'),
    ('· nobody knows what should have come out', '· Nobody knows what should come out'),
    ('Open the link of your repository in a private window. Can other people see it?', 'Open the link of your repository in a private window of the browser, where you are not logged in. Can you see it?'),
    ('The same model all week · We changed what is around it\nNotes:', 'The same model all week · We added a form, documents, tools and checks in code\nDemo: yes\nNotes:'),
    ('What we added · The number |', 'What we added · What we counted |'),
    ('25, then 30 of 30', '26, then 30 of 30 messages sorted right'),
    ('16, then 20 of 20', '16, then 20 of 20 rules found'),
    ('9, then 16 of 16', '9, then 16 of 16 right tools'),
    ('56 cases, in six groups · 160 of 168', '56 test cases · 160, then 164 of 168 answers right'),
    ('Today · nobody else has seen it · you · ?', 'Today · nobody else has tried your app · your demo and your test · your own number'),
    ('16 were the tool choices after we changed the names.', '16 were the tool choices, before and after we changed the names. 168 were the 56 test cases, three runs each, with the first prompt and with the clear prompt.'),
    ('On Sunday you had a chatbot. Today you have an application, and you know how often it is right', 'You built an application this week, and you measured how often it is right. The slides, the labs and the solutions stay on the course site.'),
]

# figures: (file, old, new)
RF = [
    ('tools/figs/day3_act7.py', "s.text(612, 232, 'from now on', 18, True, tone='teal')", "s.text(612, 256, 'from now on', 18, True, tone='teal')"),
    ('tools/figs/day3_act4.py', "'write_petition', 'Petition desk', 'dark', '2')", "'write_petition', 'Write the petition', 'dark', '2')"),
    ('tools/figs/day5.py', "'\"[[12]]\", ten times out of ten'", "'\"[[12]]\", five times out of five'"),
    ('tools/figs/day5.py', "['The student asks', 'On the way', 'Our app now']", "['The student asks', 'Earlier this week', 'Our app now']"),
    ('tools/figs/day5.py', "**or** two tools that your code runs", "**or** at least two tools that your code runs"),
]
```
