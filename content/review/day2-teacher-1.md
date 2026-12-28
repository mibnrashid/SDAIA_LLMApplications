# Day 2 · review by the teacher at the front, round 1

Read on 28 December 2026: 15 contact sheets (128 slides, some also at full size), all notes in `content/slides-day2.md`, the clock in `content/01-plan.md`, Labs 2A and 2B, and the code of the visuals. Slide numbers are the ones of this version.

**In short.** I can teach from this deck. Nearly every slide tells me in two seconds what to say, the titles read like a table of contents, and the notes can be said aloud. The problems are: far too many slides are [CORE], 14 core slides lean on a skipped [DEEPER] slide (section 2), one slide spoils the best story of the day, and a few things are told two or three times.

## 1 · Time

| Act | Slides | CORE now | CORE proposed |
|---|---|---|---|
| Opening | 4 | 4 | 4 |
| 1 Memory | 14 | 13 | 12 |
| 2 Context engineering | 14 | 11 | 9 |
| 3 RAG | 14 | 13 | 10 |
| 4 Chunking | 17 | 14 | 12 |
| 5 Retrieval | 31 | 22 | 19 |
| 6 Evaluating | 12 | 9 | 10 |
| 7 Grounded answers | 19 | 16 | 15 |
| Close | 3 | 3 | 3 |
| **Sum** | **128** | **105** | **94** |

- The rule says about 70. There are 105.
- The clock from 10:15 to 15:00 has 205 minutes without lunch and breaks. The labs want about 35 (2A, my estimate) and 50 (2B, from the notes of 2.123). That leaves 120 minutes.
- The notes of the 105 core slides have about 12,900 words. At 120 words a minute this is 107 minutes, without one question, sum or vote.
- 28 of the slides are frame: title, review lab, 7 section, 7 summary, 7 quiz, 2 labs, 3 close. So 94 core slides are 66 teaching slides and 28 frame slides. That is what I would call "about 70".
- The worst place is the plan 1:00 to 3:00: 47 core slides and both labs. The morning has room.

Proposed times for `teacher_notes/day2.md` (1.5 to 1.7 minutes for each core slide):

| Time | Where |
|---|---|
| 10:15 | Act 1 (2.03 to 2.05) |
| 10:35 | Act 2 |
| 10:50 | Act 3 |
| 11:20 | Act 4 |
| 11:40 | Act 5, up to 2.77, before lunch |
| 1:00 | Lab 2A, Parts 1 to 4 |
| 1:35 | Rest of Act 5 |
| 2:00 | Act 6 |
| 2:15 | Act 7, up to 2.122 |
| 2:35 | Lab 2B, Parts 2 to 4. The rest at home |
| 2:53 | Close |

## 2 · Core slides that need a skipped slide

| Core slide | Needs | Where |
|---|---|---|
| 2.100 MRR | 2.99 | The table shows precision and recall, the notes read 0.33 and 0.625 aloud |
| 2.105, 2.106 | 2.99, 2.102 | Summary has precision, recall, error analysis. Quiz question 2 asks for them |
| 2.101 | 2.102 | Notes: "we can explain each one on the next slide" |
| 2.81 | 2.80 | "We saw where each one fails". The failure of semantic search is only on 2.80 |
| 2.83 | 2.84 | Notes: "The next slide explains it" |
| 2.110 | 2.87 | Notes: "You saw this id on the slide about re-ranking" |
| 2.77 | 2.72 | Notes: "translations were among the training pairs, so they were pulled together" |
| 2.75 | 2.92 | Notes: "a faster way, and we look at it at the end of this act" |
| 2.27 | 2.28 | Notes: "Isolate comes on the next slide" |
| 2.31 | 2.26 | Notes ask for the difference between "lost in the middle" and "context rot" |
| 2.60 | 2.58, 2.59 | "A drop in similarity" and "two sizes together" mean nothing alone |
| 2.63 | 2.49 | Question 2 is about the header row of a table |
| 2.124 | 2.119 | Notes ask for outdated against conflicting |

## 3 · Said twice or more

| Content | Slides | Proposal |
|---|---|---|
| Student with 6 credits, "Yes" and then "No" | 2.21, 2.55, 2.112, again 2.126 | Keep 2.55. Remove 2.21 and 2.112 |
| 16, 20 and 19 of 20 | 2.70, 2.79, 2.84, 2.101, 2.126 | Keep 2.101 and 2.102. Remove 2.79 and 2.84 |
| Lower row of the RAG picture | 2.40, 2.41, 2.42 | Remove 2.42 |
| Removing the outdated rules, in code | 2.61, 2.91, 2.118 | Only 2.118 shows the filter |
| Window drops or summarises old turns | 2.09, 2.11, 2.24 | Keep, 2.24 is the moving picture |
| Library 9:00 PM, parking 50 to 300 | 2.36, 2.109 | Both [DEEPER], show one |
| load-bulletin.9 | 2.87, 2.110, 2.126 | Fine if 2.110 stands alone |
| Two kinds of wrong refusal | 2.114, 2.115 | 2.115 stays [DEEPER] |

## 4 · Every slide

ok = I know what to say, there is enough for one or two minutes, and the notes match the screen.

| Slide | Verdict |
|---|---|
| 2.01, 2.02 | ok. The notes of 2.02 mix what I say with instructions for me |
| 2.03, 2.04 | ok. 2.03 is a good picture to come back to |
| 2.05 to 2.08 | ok. 2.08 is the best kind of slide: they calculate, I wait |
| 2.09 | ok. The notes compare 1,358 with 3,363, and neither number is on the screen. Say "about 40 percent" |
| 2.10 | ok, but Lab 2B does it. [DEEPER] |
| 2.11 | ok |
| 2.12 | Notes say "a summary of one sentence", the screen says "the same short chat". Notes speak of the failed course and the free Thursday, the student's box shows neither |
| 2.13, 2.14 | "Structured memory" on 2.13, "Structured facts" on 2.14. One name |
| 2.15 | ok |
| 2.16 | ok. "Cover the middle column" is impossible on a projector (see 5) |
| 2.17, 2.18 | ok |
| 2.19, 2.20 | Same title twice, fine for a section |
| 2.21 | Same story as 2.55. Remove |
| 2.22 | ok, [DEEPER] |
| 2.23 | Second sum in the notes uses 8,000 as number of questions, while 8,000 on the screen is the budget |
| 2.24 | ok. The visual works as the notes say |
| 2.25 | ok, strong curve |
| 2.26 | ok |
| 2.27 | ok. Very good overview |
| 2.28 | ok |
| 2.29 | Longest notes of the act. The picture of the teacher who reads the exam rules aloud does not work |
| 2.30 | Two topics (prices, and the clock in the code). Fine as [DEEPER] |
| 2.31, 2.32 | ok after the repair in 2 |
| 2.33 to 2.35 | ok. 2.35 is a story I tell with pleasure |
| 2.36 | ok, [DEEPER] |
| 2.37 | Picture goes long context, retrieval, fine-tuning. Notes begin with fine-tuning |
| 2.38 | ok. 2.37 and 2.43 already say it, [DEEPER] |
| 2.39 | ok |
| 2.40, 2.41 | ok. The text under 2.41 is small for the back row |
| 2.42 | Third time the same path. Remove |
| 2.43 | ok |
| 2.44 | Names methods they do not know yet. [DEEPER] |
| 2.45, 2.46 | ok |
| 2.47, 2.48 | ok |
| 2.49 | ok, [DEEPER] |
| 2.50 to 2.52 | ok |
| 2.53 | ok. A calculation that can be skipped, [DEEPER] |
| 2.54 | Notes say 'The page says "piece"'. It says "chunk" |
| 2.55 | ok, the heart of the act |
| 2.56 | ok |
| 2.57 | ok. The same line is in Lab 2A, [DEEPER] |
| 2.58, 2.59 | ok |
| 2.60 | Two rows do not stand alone |
| 2.61 | Filters the old rules out 55 slides too early |
| 2.62, 2.63 | ok after the repair in 2 |
| 2.64 to 2.66 | ok. 2.66 is fun with the room |
| 2.67 | ok, [DEEPER] |
| 2.68 | The hardest formula of the day. [DEEPER], the idea is on 2.69 |
| 2.69, 2.70, 2.71 | ok. The notes of 2.71 are long, but it is the key idea |
| 2.72 | ok, [DEEPER] |
| 2.73, 2.74 | ok |
| 2.75 | 11 lines of code and 9 comments. Too much to glance at. [DEEPER], Lab 2A does it |
| 2.76 | ok. Best surprise of the act |
| 2.77 | ok |
| 2.78 | No time on it, no stop line, and Part 4 uses hit@3 and MRR before Act 6 |
| 2.79 | Comes again on 2.101. Remove |
| 2.80 | Must be [CORE] |
| 2.81, 2.82 | ok. On 2.82 only the 1 of "1/61" is orange, the fraction looks broken |
| 2.83 | ok, [DEEPER] |
| 2.84 | Numbers on 2.101, reason on 2.102. Remove |
| 2.85 | Notes: "In the last part of Lab 2A". It is extra task 2 |
| 2.86, 2.87, 2.89, 2.90, 2.92 | ok, [DEEPER] |
| 2.88 | ok |
| 2.91 | ok. Notes too long to say, 183 words |
| 2.93, 2.94 | ok |
| 2.95 | ok |
| 2.96 | Notes give the 12 credits to "retrieval", 2.121 gives them to "data". [DEEPER] |
| 2.97, 2.98 | ok |
| 2.99, 2.102 | Must be [CORE] |
| 2.100, 2.101 | ok |
| 2.103 | ok |
| 2.104 to 2.106 | ok |
| 2.107, 2.108 | ok |
| 2.109 | The question about the library is not the one we asked. Notes contain a slide number |
| 2.110 | ok after the repair in 2 |
| 2.111 | 11 lines with a regular expression. Half of it is not in the lab |
| 2.112 | Third time this student. Remove |
| 2.113 | ok, very clear |
| 2.114 | "6 questions without one" stands under the green dots, far from the coral ones. The visual opens at 0.70, the notes start at 0.55 |
| 2.115 | ok |
| 2.116, 2.117 | ok, the best two slides of the day |
| 2.118 | Notes: "The first three lines are metadata". On the screen it is five lines |
| 2.119 | ok |
| 2.120, 2.121, 2.122 | ok. The text under 2.122 is small |
| 2.123 | Lists six parts, there is time for three |
| 2.124, 2.125 | ok after the repair in 2 |
| 2.126 | Two examples say nothing alone: "4 of our chunks go into the prompt", "16 of 20 against 20 of 20" |
| 2.127, 2.128 | ok. 2.128 is a good end |

## 5 · Repairs with the exact text

1. **2.61.** Delete the last two lines of the code. Screen: "**Metadata** is facts about a chunk, stored beside its text. A search can use it as a filter, for example only rules that are still valid." Notes, from "The last two lines are a filter" to "no question can find it": "The last field marks two old rules. Our search does not look at it yet, so it still finds all 43. In Act 7 you see what happens."
2. **2.78.** Screen, two new first lines: "Now, 35 minutes: Parts 1 to 4" and "After the slides on RRF, or at home: Parts 5 and 6". Notes: "Part 4 counts two things. hit@3 asks if the right rule is among the first three. MRR gives more points for a higher place. We come back to both in Act 6."
3. **2.123.** Screen: "In class: Parts 2 to 4" and "At home: Parts 5 to 7". Notes: "We have about 20 minutes. Stop after Part 4."
4. **2.77** notes: "This works because the model was trained with pairs of a sentence and its translation."
5. **2.75** notes: "With millions of chunks a vector database does this faster."
6. **2.110** notes: "We got this id in a test of Lab 2A."
7. **2.85** notes: "In extra task 2 of Lab 2A".
8. **2.27** notes: "Isolate means that a second call reads the long text and gives back only two lines."
9. **2.31** notes: "If you showed context rot, ask for the difference."
10. **2.60** table: Semantic, "where the meaning changes". Parent-child, "small chunks for the search, a bigger one for the model".
11. **2.63** notes: "Questions 2 and 4 need the slides on tables and on the calculation. Skip them if you skipped those."
12. **2.124** notes: "If you skipped the slide on conflicting documents, say it now: two pages are both valid and say different things."
13. **2.69** first point: "A rare word counts more. This factor is called IDF (inverse document frequency)."
14. **2.23** notes: "8,000 tokens times 5,000 questions a day times 30 days is 1.2 billion tokens". The 360 dollars stay right.
15. **2.111.** Keep the first four lines of code. Add under them: "A second check can compare the numbers in the answer with the numbers in the cited chunk." Move the rest of the code to a [DEEPER] slide or drop it.
16. **2.109.** First question: "What time does the library close on Friday?" Third: "How much is the monthly student allowance?" (`data/kfupm/golden_questions.jsonl`, Q22 and Q24). Notes: "You see in a few minutes what happens when we do not."
17. **2.54** notes: delete 'The page says "piece", and that is our chunk.'
18. **2.114.** Put "6 questions without a rule" above the coral dots. Notes: "The line stands at 0.70 now. Move it to 0.55 first."
19. **2.96** notes, new question: "the student asks about summer, and the summer rule is not among the four chunks. Which half failed?" Answer: retrieval.
20. **2.12** notes: "We asked the same model five times for a summary of one short chat."
21. **2.14** column: "Structured memory".
22. **2.37** notes: "We look at fine-tuning and long context first, and then at retrieval."
23. **2.29** notes: "Think of a bookmark. You go on where you stopped. But if somebody changed page one, you must read again from page one."
24. **2.118** notes: "Points 1 to 3 are metadata at the top of our file, and point 4 is Python."
25. **2.126.** Row 2: "13 credit hours, from `load-registrar.1`". Row 4: "right rule in the first three: keyword 16 of 20, semantic 20 of 20".
26. **"Cover the right side"** in the notes of 2.16, 2.61, 2.62, 2.76, 2.105, 2.124, 2.126. The deck cannot cover anything. Say instead: "Say the term, look at the room, and wait."
27. **2.82.** Colour the whole fraction 1/61, or nothing.

If 2.21 is removed: 2.20 is followed by 2.22 or 2.23, and the notes of 2.20 already carry the idea. If 2.79 is removed: the notes of 2.78 should end with "Read your four misses", and 2.80 follows directly. If 2.112 is removed: 2.110 already says that a person or a second model must read. If 2.84 is removed: the last two sentences of the notes of 2.83 become "We come back to this question in Act 6."

## 6 · Tags

To [CORE]: 2.80, 2.99, 2.102.
To [DEEPER]: 2.10, 2.22, 2.38, 2.44, 2.53, 2.57, 2.68, 2.75, 2.83, 2.96, 2.109.
Removed: 2.21, 2.42, 2.79, 2.84, 2.112.
Result: 94 [CORE], of which 66 teach, and 29 [DEEPER], 123 slides.

## 7 · Not checked

I did not run the labs, did not click the live slides in a browser (I read their code and the pictures), and did not open the sources. `teacher_notes/day2.md` still has the old slide numbers and the old order of the acts.
