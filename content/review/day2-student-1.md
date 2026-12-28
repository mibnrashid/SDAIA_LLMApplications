# Day 2, weakest student, round 1

I looked only at the slide images. I did not see notes or the lab files. Interactive slides I saw only in their first position. "Words only" means I can repeat the sentence but I do not understand it.

## Log

2.01 | Title: today we give the app knowledge | OK
2.02 | In pairs we build the café assistant again as a review | OK ("toolbox": I guess it is a help page)
2.03 | Today we put our own documents into what the model reads, and this is the map of the day | OK. "Context window" is used before 2.06, but the picture helps
2.04 | List of seven topics and what I can do after | Hard: RAG, fine-tuning, chunking, retrieval, grounded are all new. I only see a list
2.05 | Act 1: the model remembers nothing, my code decides | OK
2.06 | The context window is all the text the model sees in one request, and it has a maximum | OK. Small surprise: the answer is also inside
2.07 | The model keeps nothing, so my code sends all old messages again each time | OK, the stairs are very clear
2.08 | Total tokens grow much faster than the number of turns | OK. "Turn" is not explained. Here one turn = one step; is it one message or question plus answer?
2.09 | Send only the last turns; old facts are lost | OK
2.10 | The Python for it: keep the full list, send system + last 5 | Mostly OK. `history[-5:]` needs one word of help. I had to think why 5 messages = two turns + question
2.11 | A model writes a short summary of the old turns and we send that | OK. Same thing is shown twice (picture and four boxes), much to read
2.12 | A summary can change "I do not want" into "must avoid" | OK. But the summaries speak of Thursday and 21 credits, and these are not in the student's box. "e-petition"?
2.13 | Keep the important facts in named fields, like my Order form | OK, good link to this morning
2.14 | Table of the four ways to remember | OK. "loses exact numbers", but 2.12 said all five kept the GPA
2.15 | Short memory = this chat; long memory = a database, opened by login and not by what the user writes | OK
2.16 | Which facts to save and which not | OK
2.17 | List of the words of Act 1 | OK
2.18 | Questions | OK, I can do 1, 2, 3
2.19 | Act 2: what do we put in the window | OK
2.20 | Choose which text goes in for each question | OK
2.21 | With one more rule in the window the same model gives the right answer | OK, very strong
2.22 | Most of what the model reads comes from the program, not from the user | OK
2.23 | Plan the tokens: answer first, then fixed parts, the rest is for the conversation | OK. But "four rules" are 600 tokens here, and on the slide before the WHOLE request with four rules is 236 tokens
2.24 | I can see the window become full and the first turn fall out | OK to understand, I need to click. Much empty space
2.25 | Information in the middle of a long text is used worse | OK. I needed time for the dashed line "no documents: 56.1%"
2.26 | Longer text makes the model worse, more so when the text is similar | OK, but close to 2.25. Third bullet confused me: is it the same thing or not
2.27 | Four things to do: save outside, choose, shorten, separate call | OK
2.28 | A second call reads the 30 pages and gives back only the short answer | OK. The 150,000 and 16,000 come without calculation
2.29 | If the start of the request is the same, the provider reads it cheaper | Half. "keeps its work on the beginning of a request": which work? "Provider" is new
2.30 | Same start saves money; a clock at the start destroys it | Half. Three prices, four lines, two code boxes. I did not see that "clock" is `{now}`
2.31 | List of the words of Act 2 | OK
2.32 | Questions | OK. Question 5 is not about a "move"
2.33 | Act 3: the model does not know my documents | OK
2.34 | What the model learned is in its numbers; documents are outside and I can edit them | OK. "Parametric" is a hard word that I never need again
2.35 | The model says the old number 12, today it is 13 | OK
2.36 | If the model does not know, it invents | OK
2.37 | Three ways: paste all, search and paste, train more | OK
2.38 | Fine-tuning = train the model more; good for style, bad for facts | OK. "narrow task", "open models" not explained
2.39 | With few rules I can paste all; with many, search is cheaper | OK. Why 41 rules here when 2.20 says 43? (I learn it at 2.61)
2.40 | RAG = find the text, put it in the prompt, write | OK, very clear
2.41 | Two phases: prepare the documents once, then search for each question | Half. Eleven boxes. "Embedding: a list of numbers that stands for its meaning": words only until 2.71
2.42 | One question goes through the steps | OK except step 2, "3,072 numbers": words only
2.43 | Table: when paste, when RAG, when fine-tune | OK
2.44 | Simple RAG and better RAG | NO. Each cell is something I learn later. It is a list of promises
2.45 | List of the words of Act 3 | OK
2.46 | Questions | OK. Number 3: I am not sure
2.47 | Act 4: clean and cut documents | OK
2.48 | Take the real text from the page and remove menus | OK
2.49 | A table row without column names makes the model guess | OK, good. But it speaks of chunks one slide before "Chunk" is explained
2.50 | A chunk is one piece that is stored, found and sent | OK
2.51 | Not too small, not too big | Half. What is DN? The first example needs it. It is never explained as "a grade that means..."
2.52 | Cut every 300 characters and repeat 50 | OK, good picture
2.53 | Calculate how many chunks | I can put numbers in the formula, but why "length − overlap"? Words only. The steps start with positions and jump to a formula
2.54 | Move the size and see if the rule and the exception stay together | Needed the teacher. Two sliders, a coloured text, "What the model gets" with [...], and grey instructions with 283 and 100. "DN" again
2.55 | If the exception is in another chunk the answer is wrong | OK. Same case as 2.21
2.56 | Cut at big borders first, smaller only if needed | Half. Picture: 141 + 23 is 164, the slide says 166. 93 + 47 is 140, not 141. I lost time there
2.57 | Cut at the headings, with Python | Text OK, code NO. `split("---", 2)[1:]` and "Facts about the file" - I never saw the file, so I do not know what is cut
2.58 | Cut where the meaning changes | Half. "similarity score" and "embedding" come 13 slides before they are explained. Text says sentences, picture shows titles
2.59 | Search with the small piece, send the big piece | OK, good
2.60 | Table of five ways to cut | OK
2.61 | Facts beside the chunk: id, source, date, still valid | OK. The last line of code (`[c for c in ... if not ...]`) needs help
2.62 | List of the words of Act 4 | OK
2.63 | Questions | OK, number 4 only with the formula
2.64 | Act 5: search | OK
2.65 | Give each chunk a score and keep the best k | OK
2.66 | Count shared words; "the" and "is" make the wrong rule win | OK, very clear
2.67 | A table: word -> which rules have it | OK. Why "inverted"? And is it the same "index" as in 2.41?
2.68 | Rare words count more | The title I understand. Line 1 NO: log, n, 0.5, "1 +". I cannot say why this formula
2.69 | BM25 is better counting | Half. I understand the three bullets. The numbers 0.71, 0.25, 0.48 fall from the sky
2.70 | Keyword search is good for codes and bad for other words | OK
2.71 | Text becomes a list of numbers; similar meaning = near | OK, finally. This should be earlier
2.72 | The model learns with pairs that belong together | Half. The circles: I do not know why arrows, when 2.71 had dots. "parameters": are they the weights?
2.73 | The question lands near its rules on a map | Idea OK, picture hard (see 4)
2.74 | Similarity is the angle between two arrows; 1 = same direction | I can follow the calculation. Why we use the angle and not the distance: not said. 2.71 said distance
2.75 | The Python of it | NO alone. Nine numbers, `zip`, `key=near`, two functions, `VECTORS`. I read only the right side
2.76 | High score = same topic, not same truth | OK, very good
2.77 | An Arabic question finds an English rule | OK, very good
2.78 | Lab: build the search | Hard: parts 4 and 5 ("measure", "use both") were not taught yet
2.79 | Words: 16 of 20. Meaning: 20 of 20 | OK, but this gives the result of the lab
2.80 | Meaning search is bad with order numbers | OK, very clear
2.81 | Use both searches; the scores cannot be added | OK
2.82 | Give points by place, then add | I can calculate. Why 60? Words only
2.83 | Press Merge and see the new list | OK with a click. The middle is empty before the click
2.84 | A bad list can destroy a good one | Half. Three things at once: bars, table, question. How can 0.0164 become place 7? The other places are not shown
2.85 | A slow model sorts the 20 found chunks again | OK
2.86 | One reads the texts separately, one reads them together | OK by the table. "Encoder" is not explained, words only
2.87 | An LLM can invent an id, so check | OK. The ids say nothing to me, I had to search the difference
2.88 | Make the last message a complete question before searching | OK. I must believe that load-bulletin.4 is right, its text is not shown. "Probation"?
2.89 | Ask in several ways, or cut a double question | OK. "Decomposition" is hard, "prerequisite" too
2.90 | Invent an answer, search with it, throw it away | Strange but OK. "Hypothetical" is not explained
2.91 | A database that saves vectors and can filter | OK. "Permissions" one word not explained
2.92 | A fast search looks at only some points | Half. I understand "long jump, short jump". The rest NO (see 4). HNSW is never written in full
2.93 | List of the words of Act 5 | OK. Cannot repeat all, it is a very long act
2.94 | Questions | OK
2.95 | Act 6: measure the search | OK
2.96 | Wrong answer: bad search or bad writing | OK, very good
2.97 | A list of questions with the right chunk ids | OK. "abstain" is new; later it is "refusal"
2.98 | hit@k: is one right chunk in the first k? | OK after some time with the picture
2.99 | precision = how much sent is right; recall = how much needed was sent | Half. Q1 has the right chunk first and gets only 0.33. Is 0.33 bad?
2.100 | MRR: how high is the first right chunk | Can calculate. Q3 is 0 in all columns but 0.25 here, because this one ignores the k line. Nobody says it
2.101 | Our four searches with numbers | OK
2.102 | Read each mistake and find why | OK, very good
2.103 | The test can say "hit" and the chunk is still bad | Needed the teacher. Text "ncil may cancel the DN (...) At" is hard, I read it three times
2.104 | How to make my own questions | OK, useful
2.105 | List of the words of Act 6 | OK
2.106 | Questions | 1 and 2 OK slowly. 3: not sure
2.107 | Act 7 | OK
2.108 | The answer must come only from the sent text | OK. "Section" is a new word for chunk, it is explained here in brackets
2.109 | Without documents invented, with documents "not found" | OK
2.110 | The model writes the source, but it can be false; check it | OK
2.111 | Python that checks the source and the numbers | NO. `r"\d+(?:\.\d+)?"`, sets with minus, `strip`. The right side helps, but I cannot read or write this
2.112 | All checks yes, and still wrong for this student | OK. Third time the same case
2.113 | Two places to stop: low score, or the model says not found | OK, good picture
2.114 | Moving the line changes the two mistakes | Half (see 4)
2.115 | Two kinds of mistake, and which is worse | OK
2.116 | The old page won and all checks said yes | OK, good. But we removed old rules at 2.61, so why is it here?
2.117 | The prompt cannot repair it, remove the old rule first | OK
2.118 | Mark old rules and filter them | OK. Is the first part Python? It looks different
2.119 | Two valid rules say different things: show both | OK. "Cumulative" and "chair" not explained
2.120 | Three scores between question, chunks and answer | Half. Three new words at once, and "claims" is not explained
2.121 | See the problem, find the stage, repair | OK, very useful
2.122 | The whole line with its three exits | OK, very good
2.123 | Lab 2B | OK. It starts at Part 2, where is Part 1?
2.124 | List of the words of Act 7 | OK
2.125 | Questions | 1, 2, 3 OK. 4: not sure if it is the search or the threshold
2.126 | The day in six lines | OK, good
2.127 | Homework | OK ("repo", "README" if I do not use GitHub)
2.128 | Tomorrow the model can search and act itself | OK

## 1. Slides where I could not say what it teaches, or needed the teacher

- **2.68 TF-IDF.** "A word in n rules: IDF = log(1 + (43 − n + 0.5) ÷ (n + 0.5))". I do not know log, and nobody says what n is for or why 0.5. Help: first one small table ("the" in 31 of 43 rules -> 0.33, "register" in 2 of 43 -> 2.87), say "log makes big numbers small, Python calculates it", and the formula last or small.
- **2.75 Cosine in Python.** Nine numbers and two different things (the calculation, and the search). Help: two slides, or show only the last four lines and call `cosine` a ready function.
- **2.111 Checking citations in code.** `NUM = r"\d+(?:\.\d+)?"` lost me completely. Help: slide one with the id check (3 lines), slide two with the number check, with example values: used = {12}, known = {13}, so 12 is not known -> SORRY.
- **2.44 Simple and advanced RAG.** All cells are about acts 4 and 5. Help: put it at the end of Act 5, where I know the words.
- **2.57 Cut at headings in Python.** "text.split("---", 2)[1:]", "Facts about the file". Help: show the file (five lines) beside the code.
- **2.92 HNSW.** Help: say "like a trip: motorway, then road, then street", and number the arrows 1, 2, 3, 4.
- **2.103 What the metrics do not see.** "ncil may cancel the DN if it accepts the excuse. (...) [change-major.2] How many times. At". Help: say first "we cut every 300 characters, so the chunk is broken here", and then show the broken text.
- **2.54 Chunk size: try it.** I did not know where to look. "Set the size to 283: the rule looks complete, but its exception is in the next chunk." Help: start at 283 with the bad result already on screen, and explain DN.
- **2.53 Number of chunks.** Why minus the overlap on top? Help: "the first chunk takes 300, each next chunk brings only 250 new: 300 + 250 + 250 + 200".
- **2.69 BM25.** The scores have no path. Help: one line "late: ..., fee: ... , together 0.71" or say that Python calculates.
- **2.82 RRF.** Why 60? Help: one sentence, "60 is the usual number; it keeps place 1 from being much stronger than place 2".
- **2.99 Precision.** Q1 is perfect for me and has 0.33. Help: "only one chunk is right, so 1 of 3 is the best possible here".
- **2.100 MRR.** Help: "MRR looks at the whole list, not only at the first three", because Q3 gets 0.25 beside three zeros.
- **2.29 and 2.30 Prompt caching.** "keeps its work on the beginning of a request". Help: say "it saves the part it already read"; show that `{now}` becomes "09:14:05" and changes in each request.
- **2.72 How an embedding model learns.** From dots (2.71) to arrows in a circle without a word. Help: "a vector can be drawn as a dot or as an arrow".
- **2.84 Hybrid does not help.** Three pictures in one slide. Help: only the table, with places 1 to 7, because I cannot see why 0.0164 is place 7.
- **2.86 Bi-encoder and cross-encoder.** The table is OK, the names are words only. Help: "encoder = a model that reads a text and gives numbers; bi = two readings, cross = one reading of both".
- **2.120 RAG triad.** Help: one example with a question, two chunks and an answer of three sentences, and mark the sentence without support.

## 2. Words

Used before they are explained:

- **embedding**: 2.41, 2.42, 2.50, 2.58; properly explained only at 2.71. At 2.41 there is one sentence, not enough for me.
- **similarity score**: 2.58; cosine similarity is at 2.74.
- **chunk**: 2.04 and 2.47, then 2.41 has one sentence; 2.49 uses it before the slide "Chunk" 2.50.
- **RAG, fine-tuning, retrieval, grounded**: 2.04, three acts early. "RAG" is not written in full before 2.40, also not at the act title 2.33.
- **turn**: 2.08, never explained.
- **DN**: 2.51, 2.54, 2.58, 2.103; only "receives the grade DN" in 2.54, never what it means.
- **log**: 2.68, 2.69. Never.
- **hybrid search** ("use both"): 2.78 lab, explained 2.81. **Measuring**: 2.78 lab, explained 2.97 and 2.98.
- **test questions** (26 at 2.39, 20 at 2.70 and 2.79): the set is explained at 2.97. That 26 = 20 + 6 also only there.
- **provider** 2.29, **open models** 2.38, **e-petition** 2.12, **probation** 2.50 and 2.88, **prerequisite** 2.89, **permissions** 2.91, **abstain** 2.97, **claims** 2.120, **cumulative** and **chair** 2.119, **encoder** 2.86, **hypothetical** 2.90, **HNSW** 2.92, **parameters** 2.72: not explained.

One word, two meanings:

- **window**: "context window" (all the model can read, 2.06) and "sliding window" (the last turns, 2.09).
- **index**: store of text and numbers (2.41), and inverted index = word table (2.67).
- **hit**: a shared word (2.67, 2.69 "Hits, just counted") and "the right chunk is in the first k" (2.98).
- **found**: the search found a chunk (2.55), and the field `found` that the model sets (2.108, 2.113).
- **retrieved**: in the code `retrieved: 2026-12-26` = the day we read the web page (2.61, 2.118), but retrieval = the search.
- **score**: number of shared words, BM25 8.18, cosine 0.81, RRF points, relevance score, faithfulness score. At 2.113 "score 0.63 or more" should say which one.
- **summary**: summary memory, and the slides "Summary: ...". On 2.17 both.
- **model**: LLM, embedding model, re-ranker. 2.58 "A model gives each pair a similarity score": which one?
- **source**: the web page (2.61 `source` = https...), and the id of the chunk (2.40, 2.42 "Its source is load-registrar.1").

Two or more words for one thing:

- **chunk / rule / section** (2.65 "43 chunks, one rule in each", 2.73 "43 rules", 2.108 "section"), and **document** for the same in 2.67 and 2.69.
- **refusal / abstain / not found / "I do not know" / say no** (2.04, 2.97, 2.108, 2.113).
- **keyword search / by words / BM25 / sparse**, and **semantic search / by meaning / embeddings / dense** (2.73, 2.79, 2.81, 2.83).
- **minimum load / minimum number of credits / at least 13 credit hours / register for 13**.
- **weights / parameters / the numbers inside the model** (2.34, 2.72).
- **place / rank** (2.82, 2.100); **threshold / limit / the line** (2.58, 2.113, 2.114).
- **outdated / old / not valid / removed**; **source / citation / id**.

Numbers that do not agree for me:

- **43 or 41 rules.** 2.61 says two are outdated, "so the search looks at 41". But 2.65, 2.73, 2.75, 2.77 and 2.101 search 43. In 2.81 and 2.83 the second result by meaning is load-bulletin.1, which is the OLD rule (2.116, 2.118).
- **Four rules**: 236 tokens for the whole request (2.22), 600 tokens for the rules alone (2.23), 234 tokens (2.39).
- **Threshold**: 0.63 (2.113), 0.70 (2.114), 0.68 and 0.55 (2.115). Which one do we use? It is not said that these are experiments.
- **Chunk size** in tokens (2.51: 200 to 500), then in characters (2.52: 300). That is a very different size.

## 3. Jumps and order

- **2.77 -> 2.78 -> 2.79.** The lab asks me to measure (part 4) and use both searches (part 5). Hybrid is taught at 2.81 to 2.84 and measuring at 2.97 to 2.98, after the lab. And 2.79 is the result of the lab.
- **2.58 before 2.71.** Semantic chunking needs similarity and embeddings. It should come after embeddings, or have one sentence: "a model can give a number for how similar two sentences are, we see how after the break".
- **2.43 -> 2.44.** From a clear table to a table of things I do not know.
- **2.67 -> 2.68.** From a simple word table to a log formula in one step.
- **2.71 -> 2.75.** Dots, arrows in a circle, map, angle, Python: five pictures of one idea, five slides. I was tired at 2.75. For me 2.71, 2.74, 2.73, 2.76 and then 2.72 would be easier.
- **2.85 -> 2.92.** Eight new techniques, one after another, without a rest: re-ranking, bi/cross-encoder, LLM re-ranking, rewriting, multi-query, decomposition, HyDE, vector database, HNSW. Act 5 is 31 slides and I lost the line. The pipeline picture with "you are here" (like 2.65) would help at 2.81, 2.85, 2.88 and 2.91. A quick check in the middle too.
- **2.61 and 2.116.** We filter old rules in Act 4, then in Act 7 the old rule wins. I thought it was already repaired. One sentence is missing: "before we had this filter...".
- **2.25 -> 2.26.** Two slides that seem to say the same, and the last bullet says they are different.
- **2.21, 2.55, 2.112.** Same student with 6 credits three times. The third time is good (all checks yes), but say "you know this student".

## 4. Pictures I could not read or understand

- **2.73 map.** Small pale dots; names lie on the line and on dots ("confirming", "how many credits" cut on the left). The black ring is hidden behind the "?". A long line goes to a rule about repeating a course, past many nearer dots; only the smallest grey text explains it. The right rule (green) is second and the first one is wrong for the question.
- **2.92 HNSW.** The text says 8 points are green. I count 10 green dots, because 9 and 13 are there twice. 5, 10 and 14 are green without an arrow. Why jump over the question to 13 and come back?
- **2.114 threshold.** The orange text "6 questions without one" stands under the GREEN dots, far from the orange dots. "Without one": one what? The green dot with black ring at 0.65 is not explained. The Arabic example says "للكوب", that is "for the cup" for me. I cannot understand the question.
- **2.56 recursive chunking.** The numbers do not add up (141 + 23 = 164, not 166; 93 + 47 = 140, not 141). I think spaces and empty lines are the reason, but it is not said.
- **2.54 chunk size.** Long small text, underlined in two colours, and "What the model gets" is cut with [...], so I do not see what the model really gets.
- **2.72 circles.** Three arrows before and three after, and the heads cover each other on the right.
- **2.84.** Bars on the left, table on the right, they are about different things.
- **2.98 to 2.100 letters.** Good after one minute. White, dark, grey, green border, green letters, dashed line: five signs, and only "the dark ones are right" is written.
- **2.87.** Two lists in different order. I had to compare id by id.
- **2.115.** The green column head is a MISTAKE ("Answers, but should refuse"). Green was "right" the whole day. The same in other tables where red is not bad (2.43, 2.89).

## 5. The five best slides

- **2.21** Same question, one more rule, "Yes" becomes "No". I understood the whole day from this slide.
- **2.40** RAG in three boxes with one real example. The long name became simple.
- **2.66** Counting words, and "the" wins against "minimum". Funny and I see it at once.
- **2.76** 12 hours and 13 hours get 0.94. Now I know that similar is not the same as true.
- **2.122** All the boxes together with the three ways to an honest "no". I know every box.

(Also very good: 2.07, 2.49, 2.80, 2.96, 2.121.)
