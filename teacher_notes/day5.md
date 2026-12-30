# Day 5 · Show it · notes for Musa

Slides: `slides/day5.html`, 24 of them (press **P** for the notes). No labs. Today you mostly listen, watch the clock and write points.

---

## Your hour before class

| Time | Do this |
|---|---|
| 8:00 – 8:10 | **Open the exam**: `python tools/open_exam.py` in the project folder, on a network where GitHub works. Wait a minute, open the exam page from the site, and check that you see question 1. Until you do this, the page says "Not open yet". |
| 8:10 – 8:25 | Read `content/exam-private.md`: all 30 questions with the answers and one line why. It exists only on your laptop. |
| 8:25 – 8:35 | Open the results page, type your password, and look at the project table. Which teams have no repository link? Visit those first. |
| 8:35 – 8:45 | Look into two or three repositories, so that you know what to ask. |
| 8:45 – 8:55 | Print or draw the points sheet (below), one line for each team. Cut eight paper numbers. |
| 8:55 – 9:00 | Open slide 5.01. Write the end time of the exam on the board when it starts. |

**If the site does not work:** the exam also runs from your disk (`assessment/exam.html`). In the worst case show the questions from `content/exam-private.md` on paper **without the key**, and collect letters on paper.

---

## The clock

| Time | What | Slides |
|---|---|---|
| the first hour | Exam, a full hour from the start. Leave 5.04 on the screen | 5.01 to 5.04 |
| until 10:25 | Break. Results page, **Questions that most people missed** | |
| 10:25 – 10:30 | Explain the two worst questions, three minutes in total | |
| 10:30 – 11:45 | Teams work, you visit each one, about ten minutes. Leave 5.06 on the screen | 5.05 to 5.08 |
| 11:45 – 12:00 | How to present, the questions that you will ask, links in | 5.09 to 5.13 |
| 12:00 – 1:00 | Lunch. First team connects its laptop. Check that all links are on the results page | |
| 1:00 – 2:30 | Presentations, 11 minutes for each place | 5.14 to 5.17 |
| 2:30 – 2:45 | Post-test | 5.18 |
| 2:45 – 3:00 | The week, where to go next, goodbye | 5.19 to 5.24 |

If you are late after the presentations: show 5.19, 5.21 and 5.24, and leave the others.

---

## In the exam

- Everybody submits once. If a laptop breaks, open the page on another one and start again with the same name. The results page shows the latest one.
- "Saved on this device" under the name means that the result is not sent yet. The student opens the site again when the internet is back. **Copy results** is the backup: name, score and the 30 letters.
- Students see their score at once, and no right answers. If somebody asks, say that you explain the two hardest ones after the break.
- Walk through the room. Only the exam page is open, in one window.
- Take the exam off the site afterwards if you want to use it again: `python tools/open_exam.py --close`. The old version stays in the history of the repository.

---

## Visiting a team, ten minutes

1. "Who uses your agent? Send it one message." (1 minute)
2. "Which tools did it call? Open their descriptions." (3)
3. "Search for something in your documents. Is the first chunk the right one?" (2)
4. "Ask something that it cannot know. What does it say?" (1)
5. Say one thing that is good, and one thing to do before lunch. Write it down, and look for it at 1:00. (3)

A team with nothing running: open the starter notebook and go through its five steps with a very small agent. One page of text in `documents`, one tool of their own that looks up a value in a Python dictionary, and the five test prompts at the end. Each finished step gets its own points.

---

## Points sheet

One line for each team. Write the numbers in the three minutes of questions.

| Team | Use case 10 | Prompt, schema 15 | Knowledge 15 | Tools, agent 15 | Test prompts 5 | Clear 3 | Demo 3 | How it works 2 | Answers 2 |
|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | |

**Use case, 10:** who uses it 3 · what it does for them 3 · its steps in 4 to 6 lines 4.
**System prompt and output schema, 15:** the six parts of the prompt 9 · one output schema, and the final answer fits it 6.
**Knowledge, 15:** clean text in chunks 5 · embeddings and an index 5 · a search that finds the right chunk 5.
**Tools and agent, 15:** `search_documents` 4 · one tool of their own that works 5 · clear names, descriptions and inputs 3 · a loop with a limit 3.
**Test prompts, 5:** one point for each prompt with its output and the tools that were called.

These splits are a suggestion, change them if you like. What is fixed is the total of each part, because students can see it on the project page.

**Final grade:** project 60 + presentation 10 + exam score out of 30.

---

## Questions that you may get at the end

- *Which model should I use next year?* The one that passes your cases and costs least. Run them again.
- *Do I have to learn how to train models?* For most applications, no. Learn it if you like it, the free course on slide 5.22 is a good start.
- *Is my key still free?* The free plan has limits and they can change. Look at the page of the provider.

## Before you close

Thank the ones who helped others, by name. Save the results: open the results page, choose **This run**, and press **Download CSV** on the same day.
