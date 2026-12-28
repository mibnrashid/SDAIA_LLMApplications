# Day 1 · revision log

Built 119 slides, then three passes. 118 left: 5 cut or merged, 3 new, 40 rewritten or redrawn. Numbers below are the numbers **before** the cuts unless marked (new).

## Pass 1 · Is it true, and is it worth a slide?

| Slide | What was wrong | What changed |
|---|---|---|
| 1.05 | Said Monday to Wednesday, the labs start on Sunday | Corrected |
| 1.12 | "Three green and amber boxes", the picture has two | Corrected |
| 1.20 | Repeated the week picture from 1.06 | Cut, its idea moved to the notes of 1.18 |
| 1.24 | Title said six passes, the figure had four | New title, figure and notes: three pieces, three runs |
| 1.26, 1.27 | Said Arabic costs more. Our own counts say formal Arabic does (57 to 100%), short chat messages do not | Both rewritten with the counted sentences |
| (new) How much text is 1,000 tokens? | People had no feeling for the size | Worked from our 30 messages |
| 1.39 | One table with two header rows, 88 words | Two sides, half the words |
| 1.51 | Same calculation as 1.50 | Cut, its point moved to the notes of 1.50 |
| 1.73 | One tiny step | Merged with 1.74, both prompts on one picture |
| 1.84 | Said again what 1.77 shows | Cut |
| (new) One GPA by hand first | The room could not judge the model's GPA answers | Worked by hand before the model tries |
| 1.90 | Claimed "one or two answers change between runs". Nobody had measured it | Ran three prompts five times each on 30 messages (450 requests): 28, 26, 29, 25, 27, then 29 five times, then 30 five times. New dot figure |
| (new) Is 90% good enough? | 90% was left hanging | 40 wrong messages a day, and nothing marks them |

## Pass 2 · Does it sound like a person?

| Slide | What changed |
|---|---|
| 1.10 | Notes were two sentences, now they tell Musa what to do with the slide |
| 1.13, 1.15, 1.17, 1.34, 1.42, 1.48, 1.65, 1.91, 1.104 | Too much text, cut to what can be read from the back row |
| 1.14, 1.49, 1.58, 1.60, 1.63 | Notes all opened with "This is the ...", rewritten |
| 1.28 | Added what high thinking does with the same question |
| 1.32 | Callout shortened, "which mistake is worse" moved to the notes |
| 1.71 | Subtitle was "Not one lucky answer: ...", rewritten |
| 1.85 | "Ask for the steps, not just the result" became "Make it write the steps" |
| 1.107 | "A person is a normal ending, not a failure" rewritten |
| 1.116 | Five poster lines became a table with the example that belongs to each |
| 1.118 | Pairs were cut into six fragments, now four full sentences |

## Pass 3 · Does the picture teach?

| Slide | What was wrong | What changed |
|---|---|---|
| 1.31, 1.35, 1.42, 1.59 | Fell to the smallest font on a computer with "reduce motion" on | The cause was a transition in the theme. Fixed for every deck in `course-deck.css` |
| 1.06 | White text on light green | Dark text |
| 1.46 | "0 of 5" broke over two lines | Kept together |
| 1.60, 1.82, 1.101, 1.103 | Python lost its indentation and was small | Indentation kept, code is larger |
| 1.64 | Text touched the edge of its box | Boxes redrawn |
| 1.75 | The two stars around the label were invisible | Shown and marked |
| 1.98 | The three backticks were drawn wrongly | Shown as they come back |

`(cut first)` is in the Notes of 10 slides, `[STRETCH]` in 2.

## After Lab 1A was run (27 December)

1.66 now says the limit is 15 a minute, because the error message prints that number. New slide 1.68 shows the real bill of Lab 1A. Slides from 1.68 on moved by one; the tables above use the older numbers.

---

# Day 1 · rework of 28 December 2026

A new deck: 125 slides, 88 core. The numbers above belong to the old deck. There were two rounds, each with three fresh readers who looked at every slide as an image. Their full notes are in `day1-student-1.md`, `day1-teacher-1.md`, `day1-engineer-1.md` and the three files with `-2`. After round 2 the slide on API keys moved to 1.51, so 1.51 to 1.59 of the notes are now 1.52 to 1.60.

| Round 2 | Found | Done |
|---|---|---|
| Student, screen only | 104 clear, 15 hard, 6 where the words are known and the idea is not | All 21 repaired or explained in one more sentence |
| Teacher | 12 minutes too long, nearly all after 2:00 | Seven slides moved to `[DEEPER]`, the key is made before the break, Lab 1B has a part for class and a part for home |
| Engineer | 6 errors (prices on 1.75, softmax words, retry file, pattern of the schema, limits) | All 6 repaired |
| Visual 1.104 | It played before the room could guess | It waits for **Send** |
| Small tests | No record of the raw results | Run again on 28 December, table in `content/lab-results.md`. The letters question (1.28) and the notes of 1.77 and 1.82 changed after it |

**Not done:** no class has seen this deck. The minutes in `teacher_notes/day1.md` are an estimate.
