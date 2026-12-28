# Day 2 · revision log

112 slides, three passes, 33 slides changed. Slide numbers did not move. "Before" is the text of the first version (commit "Labs 1A and 1B with results").

## Pass 1 · Is it true, and is it worth a slide?

Decided while the slides were written, because the labs gave another result than the outline expected:

| Slide | The outline or the usual story | What our run showed, and the slide says |
|---|---|---|
| 2.24, 2.102 | With both rules in the window the assistant answers 12 | It gives both numbers, five times of five |
| 2.29 | Reused tokens cost a tenth | That is the list price. We sent the same 10,000 tokens four times and no reuse was reported to us. Both are said |
| 2.71 | Meaning search fails on order numbers | It found 19 of 20, and the one it missed is shown |
| 2.75 | Merging two searches helps | It lost one question of 20 |
| 2.88 | Bad cuts lower the score | Still 20 of 20. The slide is about what the number does not see |
| 2.106 | 26 of 26 | 26 in the first run, 25 in the second. Both are on the slide |

Repaired in the pass:

| Slide | Before | After |
|---|---|---|
| 2.09 | Title "Ask it about things nobody published". We only know that we found no source | "Ask it for exact facts", and the notes say that we could not find a source |
| 2.14 | One jump to "100 times more" and "for text the model mostly ignores", which we had not shown | Three sizes in a picture, the ten and the hundred called guesses in the notes |
| 2.21 | Notes: the first message leaves "around the sixth turn" | It is the ninth turn. Counted in the visual |
| 2.26 | "Every trick you will read about is one of these four" | "Most tricks with a new name are one of these four" |
| 2.44 | "Most bad answers start here, long before the model" and "decides more than the choice of model does" | We never measured that. Now: "From a web page to 43 pieces that make sense alone" |
| 2.103 | "Every answer about the load is right again" | "All our test questions about the load were right" |

## Pass 2 · Does it sound like a person?

| Slide | Before | After |
|---|---|---|
| 2.11 | "Training teaches a style, not this week's rules" | "The day a rule changes", drawn: what you do on that day in each case |
| 2.13 | "Be honest with them here, because many courses are not" | "Many courses skip this slide. For our 41 short rules, pasting everything works" |
| 2.14 | "The point is the last line" | Do the last sum on the board together |
| 2.23 | "Are the new models better?" with three cards of claims | One picture: 41 lines about credit hours, one of them is the answer |
| 2.44 | "the least glamorous part of the whole week" | "This act is about scissors, and nobody finds it exciting" |
| 2.55 | "In Act 7 it is the hero of the day" | "In Act 7 we will need it" |
| 2.58 | "thanks to" | "with the help of" |
| 2.62 | "No single number means anything to a person" | "Nobody can read them. Only the distance between two lists is useful" |
| 2.75 | "On our questions, merging made it worse" | "On our questions, merging lost" |
| 2.80 | Three quotes in a row | Four different kinds of question, one of which cannot be answered |
| 2.85 | One sentence with three parts about what hit@3 hides | A question, "Why a second number?", and the two searches |
| 2.88 | "a number for every change, and your eyes on ten pieces" | "After every change, run the number, and then read ten pieces yourself" |
| 2.97 | "Use both gates, because each one catches what the other lets through" | Three questions walk through the picture |
| 2.99 | Two cards with the costs of each mistake | A line between two prices, and each team puts its project on it |
| 2.102 | "That is not a design, that is luck" | "Nobody chose three or six for that reason" |

## Pass 3 · Does the picture teach?

| Slide | What was wrong | What changed |
|---|---|---|
| 2.11, 2.14, 2.23, 2.52, 2.86, 2.99 | Text or a table | Drawn |
| 2.30, 2.36, 2.39, 2.54, 2.55, 2.65, 2.83, 2.95, 2.103 | Code lines ran into one another | One line each, with a short comment beside it that says why |
| 2.54 | `"\n## "` was coloured as a comment | Fixed in the builder, for every deck |
| 2.21, 2.50 | The moving picture was too tall in a slide, so its text was small | Drawn again in slide shape |

`(cut first)` is in the Notes of 10 slides: 2.12, 2.23, 2.25, 2.46, 2.48, 2.79, 2.87, 2.99, 2.100, 2.104.

---

# Day 2 · rework of 28 December 2026

A new deck in a new order: 125 slides, 96 core. The numbers above belong to the old deck. Each round had three fresh readers who looked at every slide as an image: the weakest student (screen only), the teacher at the front, and an engineer who calculated the numbers again. Their full notes are in `day2-student-1.md`, `day2-teacher-1.md`, `day2-engineer-1.md` and the three files with `-2`.

## Round 1

| Slide (number of that version) | What was wrong | What changed |
|---|---|---|
| 2.42 | "All chunks", but with the two old rules the answer is 12 | "Valid", and the notes say that Act 7 shows the other case |
| 2.112 | The title said the source does not support the answer. It does, the exception is missing | Now "A chunk without its exception" in Act 4 |
| 2.69 | A repeated word counts "1.9 times" | 1.7 times, calculated again |
| 2.91 | "A list is enough up to 100,000" | A Python list for 43 chunks, a NumPy array up to about 100,000 |
| Core path | 14 core slides needed a deeper slide | Marks changed, three slides removed, 128 to 125 |

## Round 2

| Slide | What was wrong | What changed |
|---|---|---|
| 2.116 | The two real replies stood under another question | The question of the run: GPA 3.1, last 28 credits 2.7 |
| 2.23 notes | The price counted answer tokens as input | $315 in and up to $375 out |
| 2.14 | Structured memory "very small cost" | "A small call per message" |
| 2.86 | The question on the slide was not the tested one | The tested question |
| 2.75 | 0.94 for the pair 12 and 13 | 0.95, run again |
| 2.29, 2.30 | A cache never expired | "Deleted after minutes or hours" |
| Nine slides | An answer of the adviser without the course line | `Demo: yes`, in the footer |
| Place of Lab 2A | 20 empty minutes after lunch, 40 full ones after the lab | Lab 2A moved to 2.90 |

Not tested: the timing with a real class.
