# Day 2, round 2: the weakest student reads the deck

Reader: second year, basic Python, English is the second language, missed details of Day 1. I saw only the 125 slide pictures. "Words only" means: I can repeat the sentence, but I cannot explain it. Moving visuals were seen as still pictures in their start position.

## Every slide

### Opening and Act 1

1 | Title, Day 2 is about giving the app knowledge | OK
2 | First we do Review 1, a café chat app, in pairs | OK. "the toolbox" is not explained here
3 | Map of the day: our own documents must go into the context window | OK. Good map
4 | Seven topics and what I can do after each | "RAG", "fine-tuning", "chunking" and "Retrieval" are only names here. Fine for a plan
5 | Act 1 starts, my code decides what the model sees again | OK
6 | The context window is all the text of one request, with the answer too | OK
7 | The model forgets, so my code sends all old messages again | OK. Good picture
8 | A growing chat costs more and more tokens | I can follow turns 1, 2 and 10. I do not know how to get 55 and 210 without adding every number. The slide gives no short way
9 | Sliding window sends only the last turns, old facts are lost | OK. "window" now has two meanings: context window and sliding window
10 | Code: keep the full list, send only the last five messages | OK. I needed a moment for "5 messages = two full turns and the new question"
11 | Old turns become a short summary written by a model | OK
12 | A summary can change "do not want" into "must avoid" | OK. Cards are 1, 3 and 5 but the text says "in two of them". I had to think that 3 and 5 are the two
13 | Keep important facts in named fields | OK
14 | Table that compares four memory ways | OK. "It loses: nothing, until the window is full" is good
15 | Long-term memory is a database, and the login opens the record | OK. Good picture
16 | What to save and what not to save | OK
17 | Summary of Act 1 | OK
18 | Quick check | Question 2 needs 1 + 2 + ... + 30, see slide 8

### Act 2

19 | Act 2: what goes into the window | OK
20 | Choose the text for every request | "43 rules" and "4 rules": which rules? Nobody said yet what this app is or where the rules are from
21 | One more rule in the window turns a wrong yes into a right no | The idea is OK and strong. "[load-registrar.1]" is a strange name that nobody explains. The university adviser starts here without an introduction
22 | Most of the request is written by our code | OK. The picture is in characters, the total is in tokens (884 characters, 236 tokens), so I tried to add them and could not
23 | Plan the tokens: answer first, then fixed parts, the rest for the chat | OK as a calculation. "four long chunks 600": the word chunk is explained only on 41 and 48
24 | A tool that fills the window until the first turn falls out | OK. The picture has space for more, the instruction is small and grey
25 | Facts in the middle of a long text are used worst | OK. "no documents: 56.1%": I wondered how it can answer with no documents. The axis starts at 50%, so the fall looks like a fall to zero
26 | More text makes the model less reliable, similar text is worse | Mostly OK. The question of the example is not written, so I guess why "at least 13" is green and "at least 12" is red
27 | Four moves: write, select, compress, isolate | OK. "Isolate" is clear only after 28
28 | A second call reads the long contract and gives back a short answer | The idea is OK. "about 16,000" is not calculated. I think 15,000 + 10 × 100, but the slide does not say it
29 | The same beginning of a request is cheaper the second time | OK. I do not know why the minimum is "often 1,024 or 4,096"
30 | Caching costs about one fifth, a clock in the first line breaks it | Too much on one slide: four calculations, prices and two code boxes. 550,000, 495,000 and 50,000 appear without the multiplication. Code and story are good
31 | Summary of Act 2 | OK
32 | Quick check, which move | OK, I could answer all

### Act 3

33 | Act 3: why RAG | OK
34 | What the model learned is in its weights, and I cannot edit it | OK. "Parametric knowledge" is words only, I would just say "knowledge from training"
35 | Two models give the old number 12, today it is 13 | OK. Very clear
36 | If the model does not know, it invents | OK
37 | Three ways: paste all, find some, train | OK. Good picture
38 | Fine-tuning is for behaviour, not for facts that change | OK
39 | Pasting everything works for a few pages but costs more later | Now "41 valid rules", before it was 43. Nobody says here that two are old. "all 26 test questions" are not introduced before 96. And all answers were right, so I asked: why do we need RAG for 41 rules?
40 | RAG: find text, add it to the prompt, write | OK. Best definition of the day
41 | Indexing phase once, query phase for every question | Many boxes but OK. "Index" is only "text + numbers". It is not defined in a sentence
42 | When to use each of the three | OK
43 | Summary | OK
44 | Quick check | Number 4 has two possible answers, see below

### Act 4

45 | Act 4: clean and cut documents | OK
46 | Turn a page into clean text | OK
47 | A table without the header row gives wrong answers | OK. Good test
48 | A chunk is one piece that we store, find and send | OK
49 | Chunks can be too small or too big | OK. DN is explained inside a table cell, good that it is there
50 | Cut every N characters and repeat the end | Mostly OK. "a sentence of up to 50 characters is always whole in one chunk": words only, I do not see why
51 | How many chunks | I can copy the formula, I cannot explain it. Why do we subtract the overlap from the length? Step 1 (0, 250, 500, 750) I do understand
52 | A tool to try size and overlap | The start picture shows one chunk and no cut, so the problem is not visible. I must first set exactly 283. Much small text
53 | If only the rule is found and not the exception, the answer is wrong | OK. But it is almost the same example as 21
54 | Cut at big borders first, then at smaller ones, then join | Hard. 141 becomes 93 + 47 = 140, one character is gone. 166 = 141 + 23 + 2 is explained only in the last line. Picture, four steps and a box together are too much
55 | Cut at the headings of the file | The idea is OK. `split("---", 2)[1:]` is words only: I do not see the file, so I do not know what `---` is
56 | Cut where the meaning changes | The definition says "sentences", but the picture shows titles of rules. The scores need Act 5. Green and amber alternate, amber looks like "bad", but it is only another group
57 | Find a small chunk, send the big one around it | OK. Good picture
58 | Table of five ways to cut | OK, but a lot of words
59 | Facts beside the chunk: id, source, date | OK. "outdated" has the number 5 and is clear
60 | Summary | OK
61 | Quick check | OK

### Act 5

62 | Act 5: find the right chunks | OK
63 | Score every chunk, take the k best | OK. "Our adviser" is used as if I know it. "The two old rules are still among them, until Act 7": here I understand 43 and 41, too late
64 | Counting equal words lets the wrong rule win | OK. "credits" and "credit" are not a match, the slide does not say it here (65 says it for "change")
65 | A table from word to documents | OK. "Index" now has a second meaning: before it was "text + numbers". "documents" here are rules
66 | Rare words count more | I can copy, not explain. "A logarithm makes this a small number": from 2 of 43 to 2.87 is not shown, and my calculator gives another number (log of 43/2 is 3.07). Also 3 × 0.33 is 0.99, written 1.0
67 | BM25 is a better counting | I understand the three bullets. 0.71, 0.25 and 0.48 come from nowhere, and "1.7 times" too. "4, first" in a table cell confused me
68 | When keyword search finds and when not | OK. Good table. "second honors" I do not know
69 | An embedding is a list of numbers for a meaning | OK
70 | Training pulls pairs together | Before and after are clear. "the error is high, and the model's parameters change a little": words only. "parameters" here, "weights" on 34
71 | A map of the rules, near means similar | The two nearest dots are hidden behind the question mark, and the long line goes to a dot far away. "Nearest" with a long line looks wrong. The explanation is in small grey text. The labels lie on dots and on the line
72 | Cosine similarity, step by step | I can calculate it. The picture says "small angle: 0.96". Is 0.96 the angle? A bigger number is a smaller angle. I do not know why multiply and add gives an angle
73 | The same in Python | OK, because the numbers 24 and 25 are the same as before. `zip` I had to remember
74 | The whole search in Python | `key=near` is words only. What is inside VECTORS, a dict or a list? `[0]` after embed is not explained
75 | A high score is the same topic, not the same truth | OK. Very good slide. The slide before says a right angle gives 0, here "nothing in common" is 0.51. It says so but not why
76 | An Arabic question finds an English rule | OK
77 | Search by meaning is weak with order numbers | OK
78 | Use both searches and join | OK. But BM25 still puts waitlist.1 first (8.18 against 8.08), after slide 67 said BM25 repairs the fault. "sparse" and "dense" are only names
79 | RRF gives points by place | I can calculate it. "The 60 makes sure that one first place does not decide alone": words only. What happens with 1 in place of 60?
80 | Watch the two lists join | OK. A big empty space in the middle until I press Merge
81 | Hybrid can be worse | OK, but I am lost about what to do: we learned hybrid on three slides, and it is worse than semantic here
82 | Lab 2A | OK
83 | A second model sorts the 20 candidates again | OK. Good picture
84 | Bi-encoder and cross-encoder | OK, "encoder" itself is not explained
85 | An LLM can invent an id when it sorts | The question is not on the slide. "The right rule for a graduating student" is overload-registrar.1 here, but on 21 the rule for the graduating student was load-registrar.2, and that one goes down from 4 to 7. Lists of ids say nothing to me
86 | Complete the question before the search | OK. Again only ids, I must believe that load-bulletin.4 is right
87 | Several versions of a question, or two questions from one | OK
88 | Search with an invented answer | OK. Clear steps
89 | A database for vectors with filters | Mostly OK. The small table "2" and "4" needs a minute. NumPy is not explained
90 | HNSW jumps first and then makes small steps | The jumps are OK. I do not know why 5, 10 and 14 are green although no arrow goes there. In a real case the points are not on a line. Words only
91 | Simple and advanced RAG | OK. "Advanced" uses hybrid, but in our app hybrid was worse
92 | Summary | OK
93 | Quick check | OK, I could answer

### Act 6

94 | Act 6: measure the search | OK
95 | Either the search or the writing fails | OK. Very useful
96 | A list of questions with the right ids | OK. "abstain" is a new word. Later it is "refuse" and `found = false`
97 | hit@k: is a right chunk in the first k | OK. I had to find that white letters are the right ones, "The dark ones are right" is the last line of the box
98 | Precision and recall | I can calculate both. The table is small. OK after the second reading
99 | MRR is the average of 1 ÷ place | OK. The table now has four result columns, the headings are small
100 | Semantic search wins on our questions | OK. BM25 has MRR 0.59 and simple counting 0.58, so why did we learn BM25? No comment
101 | Read every mistake and find the reason | OK. "voted" is a new picture word
102 | A hit can still be a bad chunk | Hard. If they cut every 300 characters, how does the chunk have the id change-major.2? "ncil" and "At" are clear only in the last text
103 | How to write my question set | OK
104 | Summary | OK
105 | Quick check | Question 3 is not taught

### Act 7

106 | Act 7: answer from the chunks | OK
107 | The answer may use only the sent text | OK. "section" is another word for chunk, the slide says so, thank you
108 | Three checks for a source id | OK
109 | The check in Python | OK in the numbers. `c.strip("[] ")` and `set(cited) - sent` need help
110 | Two places where the app can say no | OK. The line is 0.63 here
111 | Move the line and see two mistakes | The line is 0.70 here, 0.63 on 110, and 0.55 and 0.70 on 112. Which one do we use? "coop" I do not know
112 | Two kinds of mistakes | OK. "threshold at 0.55: 6 of 6 questions without a rule": the verb is missing, I had to think: 6 are answered
113 | A real source can be old | OK. Strong example. Here I finally learn that bulletin is the old page and registrar the new one. But on 116 load-bulletin.2 is "valid today"
114 | Three tries, only removing the old rule works | OK. Good picture
115 | Mark old rules and filter them | The box mixes a file header and one line of Python, and it is not marked. "in everything" what is everything?
116 | Two valid pages say different things | Hard. "cumulative" GPA is not explained, and I need to know "chair" and "e-petition". I understand only that both must be named
117 | Three scores for an answer | Faithfulness OK. "context relevance" is about the chunks, two words again. It sounds the same as precision
118 | Table of failures and repairs | Useful but nine rows of small text. Row 1 says hybrid search, but in our test hybrid was worse
119 | The complete app | OK. Good picture. This is the first time I see the whole app
120 | Lab 2B | OK
121 | Summary | OK. Faithfulness is "claims" here, "statements" on 117
122 | Quick check | Number 4 is hard
123 | The day in six lines | OK. "A citation is a claim": words only
124 | Homework | OK
125 | Tomorrow the model gets tools | OK. Good end

## (a) The ten worst problems

1. **The app and its rule names are never introduced (20, 21, 63, 78, 80, 85, 86, 113).** Words: "43 rules", "Our adviser", "load-registrar.1", "load-bulletin.4", "overload-registrar.3". No slide says: this app answers questions about university rules, it has 17 files, the name before the point is the file, the number is the rule, "registrar" and "bulletin" are two web pages. I learn it by guessing, on 113. Slides 85 and 86 show only ids, so I cannot judge if the order is better.
2. **BM25 repairs the fault, but the wrong rule still wins (64, 67, 78, 80, 100).** Words: "it repairs three faults of plain counting", then "1. waitlist.1 8.18" before "2. load-registrar.1 8.08" for the same question. On 100 the MRR is 0.58 for counting and 0.59 for BM25. No slide explains it.
3. **Is hybrid search good or not? (78 to 81, 91, 100, 101, 118).** Words: "hybrid (RRF) 19 of 20", "use semantic search alone here", but then "Not found, but the rule exists: hybrid search" and advanced RAG has "keyword and semantic search together". I do not know what to do in my project.
4. **TF-IDF and BM25 numbers fall from the sky (66, 67).** Words: "A logarithm makes this a small number: IDF is 2.87", "BM25 0.71", "about 1.7 times as much as once". I cannot calculate one of them, and log(43 ÷ 2) gives 3.07.
5. **"small angle: 0.96" (72).** 0.96 is the similarity, not the angle. A bigger angle gives a smaller number, and this label teaches the opposite.
6. **The threshold has different values (110, 111, 112).** Words: "score 0.63 or more?", then "The line 0.70", then "threshold at 0.55". Nobody says which is ours and why.
7. **The graduating student has two right rules (21, 53, 85).** On 21 and 53 the right one is load-registrar.2. On 85: "The right rule for a graduating student moved from place 2 to place 1", but this is overload-registrar.1, and load-registrar.2 falls to place 7. The question is missing on the slide.
8. **Formulas that I can copy but not explain (8, 51, 79, 28).** Words: "= 200 × 55", "(length − overlap) ÷ (size − overlap), rounded up", "The 60 makes sure that one first place does not decide alone", "With a separate call it is about 16,000".
9. **Many words for one thing, one word for two things.** chunk, rule, section, document, text (64 to 109); "Index" of text and numbers and "inverted index" (41, 65); weights and parameters (34, 70); abstain, refuse, "found = false" (96, 107, 110); statements and claims (117, 121); 43 rules and "41 valid rules" (20, 39).
10. **Pictures with too much or the wrong start (54, 52, 71, 90, 30).** 54: "93, cut at a space" and "47" are 140, not 141, and there are three things on the slide. 52 starts with "1 chunk. Nothing is cut". 71 hides the two nearest dots behind the question mark. 90 has green points 5, 10 and 14 without an arrow. 30 has four calculations, a price list and two code boxes.

## (b) Quick checks, only from the screens

**2.18**
1. In turn 9 the bot sees only the last 3 turns, so the allergy is lost and it can give a recipe with nuts. Better: keep it in a field.
2. 100 × (1 + 2 + ... + 30) = 100 × 465 = 46,500. I added the numbers one by one, the slides give no short way.
3. It was saved with a date, it is old, so ask the user if it is still right.
4. For my project: the budget of the user, in a structured memory field. OK.

**2.32**
1. Write. 2. Select. 3. Compress. 4. Isolate. 5. Beside the question, so the beginning stays the same.

**2.44**
1. Long context, one page.
2. RAG.
3. Fine-tuning, a narrow task with many solved examples.
4. NOT SURE. The menu is short (long context), but the table on 42 says "many or changing documents" for RAG. I would paste it.
5. A good prompt with examples first.

**2.61**
1. "In this case": which case? The sentence before it or the heading is missing. Cut by structure, or use parent-child.
2. The header row.
3. The search finds it badly because the topics are mixed, and we pay for text that we do not need. Maybe also over the limit of the embedding model.
4. (2,000 − 100) ÷ (500 − 100) = 4.75, so 5. I copied the formula.
5. My project: I wrote them, I would cut at the headings.

**2.93**
1. Keyword. 2. Semantic. 3. The metadata filter (name and year).
4. 3rd in both: 1/63 + 1/63 = 0.0317. 1st in one: 1/61 = 0.0164. The first one wins.

**2.105**
1. hit@3 = 3 ÷ 5 = 0.6. MRR = (1 + 1 + 0.2 + 0.5 + 0) ÷ 5 = 0.54.
2. hit@3 = 1, precision@3 = 0.33, recall@3 = 0.5.
3. COULD NOT ANSWER with a reason. I guess A, because the model gets all three chunks and the place is less important. No slide says which metric is for which case.
4. Read the chunks of this question. If the right chunk is there, the writing is wrong. If not, add the question to the set. I put this together from 95, 102 and 103.

**2.122**
1. Ranking: re-rank or send more.
2. Generation: a stricter prompt.
3. Data: the old rule, mark it and filter it.
4. NOT SURE. I think the refusal threshold is too high for Arabic, because the Arabic dot on 111 is at 0.65. But it can also be the embedding model that is not multilingual. The table on 118 has no line for it.

## (c) What RAG is and how the app of today works

RAG means that my program first searches for text that fits the question, puts this text into the prompt, and the model writes the answer from it. Before anyone asks, we clean the documents, cut them into chunks, make a list of numbers (an embedding) for each chunk and save everything. When a student asks, the app makes the question complete, removes the old rules, and takes the four chunks that are nearest to the question. If the best score is too low, or the model says `found = false`, or the source id was not one of the chunks we sent, the student sees "I cannot find this in the rules I have". If everything is good, the student gets the answer with the id of the rule, and we test the search with a list of questions where we know the right rule.
