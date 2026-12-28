# Day 2 · second review as the teacher (fresh reader)

All 125 slides seen as pictures, with their notes, against Labs 2A and 2B. Checked by calculation: the token sums, the token budget, TF-IDF, BM25, cosine, RRF, hit, precision, recall, MRR, caching, the chunker page (283, 50, 100, 173), the shared-word counts and the 18 of 20 first places. All right except where a line below says otherwise. Not checked: outside sources and prices, the closing date of OpenAI fine-tuning on 2.38, and the scores that need a new model call.

## 1. Does the day fit?

97 [CORE] slides. Reading only their notes aloud takes about 100 minutes at 125 words a minute. Without the labs there are about 170 minutes. In total it fits. The problem is where the minutes are.

| Block | Core slides | Minutes there | Reading the notes | Verdict |
|---|---|---|---|---|
| 10:15–12:00, 2.03 to 2.76 | 56 | 105 | 53 | Fits, with questions and two moving pictures |
| 1:00–1:20, 2.77 to 2.81 | 3 | 20 | 4 | Much too empty |
| 1:55–2:35, 2.83 to 2.119 | 29 | 40 | 35 | **Does not fit.** No room for one question or one calculation |
| 2:55–3:00, 2.121 to 2.125 | 5 | 5 | 5 | Does not fit. `teacher_notes/day2.md` does not plan 2.121 and 2.122 at all |

**Repair without moving a slide.** From 1:00 to 1:20 teach 2.77, 2.78, 2.79, then jump to 2.83 (re-ranking), 2.86 (query rewriting) and 2.89 (vector database), then open 2.82, the lab. After the lab begin at 2.91. That takes about 6 minutes away from the full block. Ask the questions of 2.121 before Lab 2B, and mark 2.122 [DEEPER].

**First ten [CORE] slides to skip, in this order** (about 11 minutes of reading, about 18 in class)

1. 2.122 quick check: it comes after Lab 2B, where there is no time. 2.118 has the same cases
2. 2.93 quick check on retrieval: ask only question 4 while 2.79 is on the screen
3. 2.104 summary of evaluation: 2.105 asks for the same terms
4. 2.91 simple and advanced RAG: say one sentence, "start simple, add one step for each problem"
5. 2.103 own question set: 2.124 gives the task for tonight
6. 2.119 complete pipeline: show it for ten seconds, it is 2.41 with three checks
7. 2.101 error analysis: say one sentence on 2.100, "read each miss and write down why"
8. 2.24 moving context window: 2.09 has the same story
9. 2.54 recursive chunking: 2.58 has one row about it
10. 2.39 cost of pasting everything: 2.42 has the decision

`teacher_notes/day2.md` has another list. It cuts 2.27, but quick check 2.32 asks "which move?" and cannot be done without it. It cuts 2.42, but quick check 2.44 needs it. It cuts 2.117, the only slide with faithfulness, a term in the summary 2.121. Replace that list with this one.

Never skip 2.07, 2.21, 2.41, 2.53, 2.69, 2.72, 2.79, 2.97, 2.98, 2.110, 2.113 to 2.115.

**Do the [CORE] slides alone make a connected lesson?** Yes, with five breaks: 2.32 question 5 (needs 2.29), 2.37 (announces fine-tuning, which is 2.38), 2.64 ("the next slides repair it in two steps", both are DEEPER), 2.82 (says hybrid gets worse, the reason is on 2.81), 2.107 (the library answer is only on 2.36). Each has a repair below.

## 2. Slides that need work

Number | Problem | Exact repair

2.04 | Notes say the lab starts "before or after lunch" | "The fifth topic is the longest. Its lab starts after lunch, at about 1:20."
2.08 | Somebody will say: in turn 1 the answer was not sent yet | Add to the notes: "We count the answer of the same turn too, because you also pay for it. It keeps the sum simple."
2.12 | Notes say "All five kept the GPA", but the picture shows no GPA and only three of five summaries | Notes: "The slide shows three of the five, and only the part about the courses. All five also kept the GPA, which is not in the picture."
2.13 | "In Lab 2B the assistant keeps the GPA this way" is Part 6, and Part 6 is for home | "In Part 6 of Lab 2B, which many of you do at home, the assistant keeps the GPA this way."
2.14 | The cost of structured memory is called "very small". But a form reads every message, so it is one extra call per message (`chat()` in Lab 2B does this). A student can catch this | Table cell: "few tokens, and one small call per message". Notes: "The facts are short. But a model must read each new message to fill the form, so there is one small extra call."
2.23 | "four long chunks 600": the word chunk is explained at 2.41 | Screen: "four long rules 600"
2.23 | 360 dollars counts every token at the input price, but 1,000 of the 8,000 are the answer, which costs more | Notes: "At the input price of 30 cents per million that is 360 dollars a month. The answers cost more per token, so the real bill is higher."
2.27 | The title does not say what the moves belong to | Title: "Context engineering: write, select, compress, isolate"
2.32 | Question 5 needs prompt caching, a [DEEPER] slide. The notes do not say so (2.61 does this well) | Start the notes with: "Skip question 5 if you skipped prompt caching." Question 3, add: "A sliding window is also a good answer."
2.31 | Prompt caching is in the summary although 2.29 is DEEPER | Notes: "If you skipped prompt caching, say it now: when many requests begin with the same text, the provider reads that part again at a lower price."
2.35 | The notes contradict themselves: "Did the model make up the 12? No." and then "we do not know exactly which page the model read" | "Did the model make up the 12? Probably not. The Bulletin page still shows 12. But we cannot look into the training data, so we cannot prove it."
2.35 | "so ask who got 13": it was an optional extra task of Lab 1A | "This was the extra task for last night. Who asked a model, and which number did you get?"
2.36 | "On the last slides the answer was old" | "On the last slide the answer was old"
2.37 | "We look at fine-tuning and long context first" is wrong when 2.38 is skipped | "First we look at the other two, and then at retrieval, which we build today. If you skip the next slide, say: fine-tuning teaches a habit, and it is a bad place for a fact that changes."
2.39 | "do the last step on paper": the calculation is step 3 of 4 | "Then let them do step 3 on paper"
2.41 | One sentence in the notes is too long to say: "The search compares them ..., which is simple arithmetic, and takes the best four, they go into the prompt, and the model answers" | "The search compares these numbers with the numbers of the chunks. It takes the best four. They go into the prompt, and the model writes the answer."
2.43 | "close your eyes to the picture" is not English | "Then, without looking at the picture, let one student name the boxes of the query phase in order."
2.49 | The definition of chunk size is only in the notes, and this is the slide for it | Last line on the screen: "**Chunk size** is the largest length of a chunk. Start with 200 to 500 tokens. Then read five chunks alone. Do you understand each one?"
2.53 | The room saw the same question, the same two rules and the same two answers on 2.21. The notes do not say so, and it feels like a repeat | First sentence of the notes: "You know this student from Act 2. There we chose the rules by hand. Now look at how the same mistake happens by itself, when a document is cut."
2.53 | The biggest question of the act: our files are cut at headings, and load-registrar.1 and .2 are still two chunks. Then 2.118 says "cut by structure" as the repair. Only the DEEPER slide 2.55 is honest about it | Add to the notes: "Cutting at headings does not repair this one, because the exception has its own heading. Here you send the parent section, or more chunks."
2.58 | Weak point of "By structure" hides the same thing | Cell: "needs clean headings, and an exception under its own heading stays separate"
2.64 | "The next slides repair it in two steps." On the core path there is one step, and after BM25 the wrong rule is still first (8.18 against 8.08) | "BM25, which comes next, repairs a part of this."
2.67 | "a page with a thousand words contains every word by accident" is not true | "a page with a thousand words contains many words by accident"
2.69 | "Keyword search failed because the student and the rule use different words, and a computer can compare only numbers" does not follow: keyword search did compare the letters | "Keyword search compares letters. The student and the rule use different words, so it found nothing. We need something that we can compare for the meaning, and numbers are good for that."
2.75 | "two honest synonyms" | "two sentences with the same meaning"
2.77 | The longest notes of the day, 230 words, eight ideas. The best point (look it up in the database) is at the end | Keep: the test, the picture, why it happens, the look-up. Cut the sentences about the list of 100 orders and about the kettle and privacy
2.78 | On the core path hybrid sounds like the winner, and 40 minutes later the lab shows that it is worse | Add at the end of the notes: "It is not always better. In Lab 2A you measure it, and you will see one question where it hurts."
2.79 | The sum on the slide is wrong for a student with a pencil: 0.0161 + 0.0161 is 0.0322, and the slide says 0.0323 | Screen: "1/62 + 1/62 = 2 ÷ 62 = 0.0323". The same for 1st and 4th is right (0.0164 + 0.0156 = 0.0320)
2.82 | "You know everything that this lab needs", and four lines later two new measures (hit@3 and MRR) that Act 6 explains | "You know the searches. Only two measures are new. Hit at 3 asks: is the right rule among the first three? MRR is 1 for first place, one half for second, one third for third, and the average of that."
2.82 | The mark "35 minutes" is there, but the point to stop together is only in the teacher notes | Notes: "At about 1:42 stop everybody after Part 4 and ask why the four questions were missed."
2.86 | The rule was already in place 2 before rewriting. We send four chunks, so somebody asks: why do we need it? | Add: "The rule was in the list before, so here the bigger gain is for the model. The rule has two numbers, 15 for a regular term and 7 for summer. Only the complete question says summer."
2.95 | Title is a description | Title: "Retrieval failure and generation failure"
2.100 | We measure hit@3, but `search_rules` and the adviser send four chunks, and 2.97 says "the k must be the number of chunks that you really send" | Add to the notes: "We send four and we measure at three, which is a little stricter. A rule in the first three is also in the first four."
2.101 | The definition of error analysis is only in the notes | Put it on the screen under the table, or change the title to "Error analysis: read each miss and write down why"
2.102 | Title does not name the concept | Title: "Limits of hit@k: a hit can be an incomplete chunk"
2.107 | "You remember the library that closes at 9:00 PM and the parking fine." Both answers are on the DEEPER slide 2.36 | "Without documents the model invented a parking fine and a closing time for the library. With this prompt, both questions get 'not found'."
2.108 | "our rules end at `load-bulletin.6`" is unclear, we have 43 rules | Screen: "`load-bulletin.9` is a real example: our model wrote it, but this page has only rules 1 to 6."
2.108 | "Lawyers in several countries gave a court cases that a chatbot had invented" is hard to say and to understand | "Lawyers in several countries sent papers to a court with old cases that did not exist. A chatbot had invented them, with names and numbers."
2.111 | "a strict line hurts first the students who write in Arabic" comes from one dot | "Here the first one to lose is a question in Arabic. It is one question, so it proves nothing, but check your Arabic questions separately."
2.112 | Title with quotation marks reads like a riddle | Title: "Refusal errors: answering too much, refusing too much"
2.114 | Title "three tries" does not name the lesson | Title: "Outdated documents: why a better prompt does not help"
2.118 | Row 1 repairs "Not found, but the rule exists" with hybrid search. On our own 20 questions hybrid search was worse. A threshold that is too high gives the same message, and that is the answer to 2.122 question 4 | Stage: "retrieval or threshold". Repair: "look at the list and its scores, then hybrid search or a lower threshold"
2.118 | Row 3 "cut by structure, parent-child" does not repair our own example, see 2.53 | "parent-child, or send more chunks"
2.118 | "In the first four rows the prompt is not the place that broke": it is the first five, the index too | "In the first five rows"
2.120 | No time on the slide, Part 1 is missing, and a pair that did not finish Lab 2A does not know if it can start | First point: "In class, about 20 minutes: run Part 1, then Parts 2 to 4. You do not need your Lab 2A, the search is ready in this notebook"
2.121, 2.122 | They come after the lab, where only the close has time | Ask 2.121 before 2.120. Mark 2.122 [DEEPER]
2.123 | Title and two lines are slogans: "A citation is a claim", "13, and only 13" | Title: "Summary of Day 2". Lines: "Code must check each citation" and "The filter removes the old rule, and the answer is 13"
2.53, 2.107, 2.113 to 2.116 | Answers of the adviser without the line "Course demo. Not an official KFUPM service. Check every rule with the registrar." It is on 2.21, 2.119 and 2.120 | Add the line, at least on 2.53, 2.113 and 2.116

## 3. Slogans and dramatic lines to change

- 2.05: "The model did not remember her. Your list did." Say: "Your list kept her name and sent it again with each call."
- 2.30: "That is a good reason and a bad place." Say: "The model needs the time, but in the first line it stops the reuse."
- 2.52: "it looks fine, and that is the danger", and 2.36: "and that is the danger". Keep one of them.
- 2.77: "the demo works, and the shop with many orders does not". Say: "with more orders the mistakes begin".
- 2.96: "a beautiful number and no information". Say: "a high number that tells you nothing about real users".
- 2.97: "a chunk at place 4 does not exist for the model". Say: "the model never sees a chunk at place 4".
- 2.108: "A footnote looks like work that somebody has done." Say: "People think that somebody checked it."
- 2.115: "The repair took a minute, and it did what no prompt could." and on the screen "The answer is now 13, and only 13." Say: "The repair was one minute of work in the data" and "The answer is now 13, without the 12."
- 2.119: "So one good run proves little, and Wednesday starts at this point." Say: "So run the test more than once. We continue with this on Wednesday."
- 2.120: "It is not, and that is the point of the part." Say: "The code is right. The rule in the folder is old."

## 4. Where the room gets lost

- 2.41: six new words in one picture. Leave it on the screen for four minutes and draw it on the board.
- 2.67: three ideas and a table. Ask only: "Why is D2 last?" Then stop.
- 2.74: `key=near` and `reverse=True`. Say: "sort by this score, the biggest first."
- 2.98: they mix up the two divisions. Say: "precision divides by what we sent, recall by what we needed."
- 2.110 and 2.111: 0.63 on one slide, 0.70 at the start of the next. Say first: "we begin at 0.70 on purpose, and we look for a better place."
- 2.113: they know 13 by now, and see 12 come back. Say at once: "our search looks through all 43 rules, also the two old ones."

## 5. The ten most important repairs, in order

1. **Time after Lab 2A.** 29 core slides in 40 minutes. Teach 2.83, 2.86 and 2.89 between 1:00 and 1:20, where only three slides are planned. Put this order in `teacher_notes/day2.md`, with the new skip list.
2. **2.53, 2.58, 2.118: the repair for the missing exception.** Our own files are cut by structure, and the rule and its exception are still two chunks. The repair is the parent section or more chunks.
3. **2.118 row 1:** hybrid search is the repair on the slide, and our own test says it was worse. Add the threshold.
4. **2.79:** 0.0161 + 0.0161 is not 0.0323. Write 2 ÷ 62 = 0.0323.
5. **2.53:** say that this is the student of 2.21, and what is new now.
6. **2.120 to 2.122:** 20 minutes and Part 1 on the lab slide, "you do not need Lab 2A", 2.121 before the lab, 2.122 DEEPER.
7. **Core path breaks:** 2.32 question 5, 2.37, 2.64, 2.78, 2.107.
8. **2.82 and 2.100:** define hit@3 and MRR before the lab, and explain why we measure at 3 and send 4.
9. **2.14 and 2.86:** two answers that a good student will question: the cost of structured memory, and why we rewrite when the rule was already found.
10. **2.49, 2.35, 2.69, 2.108:** the definition of chunk size on the screen, and three notes that contradict themselves or cannot be said aloud.

## 6. Questions to be ready for

- **ChatGPT remembers me. Is it not stateless?** The model is. The product saves notes about you and puts them into the window.
- **Why not take a model with one million tokens and paste everything?** For a few pages, do it: all 26 answers were right with our 41 rules. For 100 times more text, one question costs about 5 cents, and long text is read less reliably.
- **If pasting got 26 of 26, why do we need RAG here?** For our small rule book we do not. We learn it on a small example, because you can check each step by eye.
- **What is the best chunk size?** There is none for all documents. Start with 200 to 500 tokens, then test with your questions.
- **You cut at headings. Why was the exception still separate?** It has its own heading in our file. Send the whole section, or more chunks.
- **Is a score of 0.75 good?** Only compared with other scores of the same model. For this model, sentences with nothing in common get about 0.5.
- **What do the 3,072 numbers mean?** One number alone has no meaning that we can name. Only the whole list, compared with another list, is useful.
- **Does the search translate my Arabic question?** No. The model was trained to put a sentence and its translation near each other.
- **Why is BM25 still wrong for the minimum credits?** The waitlist rule shares "register" and "number", which are rare in our rules. 8.18 against 8.08 is almost equal.
- **Everybody says hybrid is better. Why not here?** The keyword list found nothing useful for one question, and its wrong rules still got points. That is 1 question of 20. With codes and names, hybrid can win.
- **Why 60 in RRF?** The authors tried several values in 2009, and the exact value was not critical.
- **We measure at 3 and send 4. Is this a mistake?** No, it is a bit stricter. In your project, measure at the number that you send.
- **Which vector database for the project?** A Python list. You need a database for much more data, for many changes, or for permissions.
- **Can I tell the model to use the newest rule?** Only if both rules are in the prompt with the right dates. We read both pages on the same day, and the page does not say when the rule began.
- **How does the program know that a rule is old?** It does not. A person marks it. A program can only report that a page changed.
- **Can a correct citation be wrong?** Yes. The id can exist and not support the sentence, or the page can be old.
- **Where does 0.63 come from?** From the gap between 0.61 and 0.65 on our 26 questions. It fits only this model and these rules.
- **Is 13 the official rule?** We read it on the registrar's page on 26 December 2026. This is a course demo. Check with the registrar.
- **Do I have to finish Lab 2A before Lab 2B?** No. The search is ready in the second notebook.
