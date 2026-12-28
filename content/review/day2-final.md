# Day 2 · final reading, 28 December 2026

All 125 slides were read as images, with their text and notes. The seven quick checks were also opened in the browser with the answers shown: everything fits. The sums, the search places, the scores and the slide references in the notes were checked against `content/slides-day2.md`, the saved vectors and the solved Lab 2A and 2B.

16 repairs: 14 in `content/slides-day2.md`, 2 in the figures.

## Before 9:00

| Slide | Problem | Repair |
|---|---|---|
| 2.02 | "Try it without Gemini", but the café app calls Gemini and needs its key. The help of a chatbot is meant | R1 |
| 2.12 | The text says "Five summaries" and "All five kept the GPA". The picture shows three, and no GPA | R2 |
| 2.33 | The first sentence contradicts itself: the model does not know your documents, and it knows an old version of them | R3 |
| 2.113 | The slide does not say that only three chunks were sent. The app sends four (2.63, 2.100, 2.119), and with four the new rule is sent too: it is in fourth place in the last output of Lab 2A | R4 |
| 2.113, figure | Under "Our checks" stands "The rule is still valid: no", and the text says that no check asks this | F1 |
| 2.114 | "Only the last gives 13", but the box in the middle says "12, and also 13" | R5 |
| 2.114, notes | The room will ask what happens with the usual four chunks | R6 |

## Later

| Slide | Problem | Repair |
|---|---|---|
| 2.18 | "Sent" counts the answers too. Slide 2.08 says "uses" for the same sum | R7 |
| 2.46 | The menu says "Exams". Slide 2.65 teaches that keyword search treats "change" and "changes" as two words, so "exam" would not find it | R8 |
| 2.61, answers | A hyphen stands for the minus sign | R9 |
| 2.71 | A lone "·" is visible between two sentences under the picture | R10 |
| 2.78 | "The scores cannot be added", but the notes add them (18 of 20) | R11 |
| 2.89, figure | The dashed line of the question runs through the words "green: compared with the question" | F2 |
| 2.115, notes | "The first three lines are metadata": on the slide they are five lines | R12 |
| 2.120 | "Claims" here, "statements" on 2.117 | R13 |
| 2.122, answers | The question is "which stage broke?", and answer 4 is the only one without its stage | R14 |

## The repairs in `content/slides-day2.md`

Each old text occurs exactly once (tested with a script). R1 to R6 are the ones before 9:00.

```python
R = [
    # before 9:00
    ('Try it without ChatGPT, Claude or Gemini', 'Write the code yourselves, without help from ChatGPT, Claude or Gemini'),
    ('Five summaries of the same short chat, by the same model. All five kept the GPA and the course.', 'We asked the same model for five summaries of one short chat. The picture shows parts of three. All five kept the GPA and the course.'),
    ('A model does not know your documents, and it may know an old version of them.', 'A model does not know your private documents, and it may know an old version of the public ones.'),
    ('Two pages about the minimum load are on the web, and both are in our folder. The old one won the search. All our checks compare the answer with the chunk. No check asks if the chunk is still valid.', 'Two pages about the minimum load are in our folder. The search puts the old one first, and here we send only three chunks. All four checks say yes, and none of them asks if the rule is still valid.'),
    ('Of these three, only the last gives 13: remove the old rule before the prompt is written.', 'Only the last one answers 13 without the 12: remove the old rule before the prompt is written.'),
    ('and nobody chose three or six for that reason.', 'and nobody chose three or six for that reason. With our usual four chunks, the new rule is in fourth place, so both rules are in the prompt there too.'),
    # later
    ('How many tokens are sent in total?', 'How many tokens are used in total?'),
    ('a search for "exam" finds the menu of every page', 'a search for "exams" finds the menu of every page'),
    ('(2,000 - 100) ÷ 400', '(2,000 − 100) ÷ 400'),
    ('to compare it with keyword search. · The map squeezes', 'to compare it with keyword search. The map squeezes'),
    ('The scores cannot be added. 8.08 comes from counting words, and 0.81 is a cosine.', 'Do not add the two scores. 8.08 comes from BM25, and 0.81 is a cosine.'),
    ('The first three lines are metadata at the top of our file load-bulletin.md, and the last one is Python.', 'The first three entries are metadata at the top of our file load-bulletin.md, and the last one is Python.'),
    ('the share of the claims that the chunks support', 'the share of the statements that the chunks support'),
    ('· The threshold is too high for Arabic.', '· Refusal: the threshold is too high for Arabic.'),
]
```

## The repairs in the figures

| | File | Old | New |
|---|---|---|---|
| F1 (before 9:00) | `tools/figs/day2_act7.py`, `old()` | `['The rule is still valid', '[[no]]']` | `['Not checked: is it still valid?', '[[no]]']` |
| F2 (later) | `tools/figs/day2_act5b.py`, `hnsw()` | `s.text(936, 86, 'green: compared with the question'` | `s.text(936, 292, 'green: compared with the question'` |

F1 and F2 were not drawn again. Look at 2.89 and 2.113 after the build. `teacher_notes/day2.md` calls the table of 2.113 "the five checks": with F1 it is four checks and one question that nobody asked.
