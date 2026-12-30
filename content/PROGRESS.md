# Progress

- [x] Stage 1 · Set up
- [x] Stage 2 · Day 1 slides, with 3 revision passes
- [x] Stage 3 · Site, names list, pre-test
- [x] Stage 4 · Labs 1A and 1B, Day 1 notes
- [x] Stage 5 · Day 2: labs, slides, visuals, 3 passes, notes
- [x] Stage 6 · Day 3: labs, slides, visuals, 3 passes, notes
- [x] Stage 7 · Day 4: labs, slides, visuals, 3 passes, notes
- [x] Stage 8 · Day 5 slides, project page
- [x] Stage 9 · Theory exam and post-test
- [x] Stage 10 · Read the whole course again
- [x] Stage 11 · Full check

## Rework (28 December 2026)

The order and the rules are in `content/rework.md` (only on this laptop). Work happens on the branch `rework` and is merged into `main` when a stage is finished and checked. No push to that day's deck, labs, `assets/` or the home page from 9:00 to 15:00 on teaching days.

- [x] Stage 0 · New rules, clean start
- [x] Stage 1 · Review lab 1
- [x] Stage 2 · Day 2 slides (125 slides, 96 core, two review rounds)
- [x] Stage 3 · Day 1 slides (125 slides, 88 core, two review rounds)
- [x] Stage 4 · Project page, finished example, starter notebook
- [x] Stage 5 · Day 3 slides (117 slides, 70 core, one review round), review lab 2
- [x] Stage 6 · Day 4 slides (125 slides, 64 core, one review round), review lab 3
- [x] Stage 7 · Exam, post-test, glossary, resources, Day 5
- [x] Stage 8 · Read everything once more. The reading across the days is in `content/review/whole-course-2.md`: 32 points, all repaired

### After Stage 8

- [x] The three review labs are lighter (28 December, asked by Musa): the Python is given, pairs write about 15 lines about the topic of the day. Every solved notebook has its outputs saved.

### The labs again (29 December, asked by Musa)

Musa closed Labs 2A and 2B in class: too many topics mixed, no clear goal, dense code. Now the **solved** version is the main product, because Musa explains it on the projector. The standard is in `tools/nb/STORY.md`, and `tools/check_notebooks.py` checks it. Each lab was read by two fresh readers (one as the teacher, one as the weakest student) and repaired.

- [x] Review 2: the text no longer says that 2A and 2B were done
- [x] 2A, 2B, 2C, 3A, 3B new, with a teacher page each
- [x] 4A and 4B new, with a teacher page each. Every part number is the same
- **Do not rebuild Review 2.** Musa changed three lines of `Lab_R2_unsolved.ipynb` in Colab on 29 December at 9:15 (`MARK`, `K` and `LINE` are now `TODO`). His version is right. `tools/nb/labr2.py` now has the same three lines.
- [x] The decks of Days 2, 3, 4 and 5 with their PDFs, the starter notebook and the teacher notes name the new labs (built in the morning, pushed after 15:00)

Where each old part went:

| Old part | Now |
|---|---|
| 2A: reading a rule, cutting by section, word search, embeddings, cosine, search by meaning, the Arabic question, the search function | 2A, Steps 1 to 8 |
| 2A: golden questions, hit@3, MRR, BM25, RRF | 2C, Steps 1 to 6 |
| 2A: cutting by size measured, reranking | 2C, extra tasks 2 and 3 (2A shows cutting by size on one text) |
| 2B: the model without rules, the prompt, the form with sources, the check of the sources, old rule 12 and new rule 13, the line 0.63, the adviser | 2B, Steps 1 to 7 |
| 2B: follow-up question, remembered facts, the count on six questions | 2C, Steps 7 to 9. The extra task "Forget on purpose" is extra task 4 of 2C |
| 4A, 4B: all parts, results and four extra tasks each | the same part numbers. In the notebooks the second version is now called "friendly" (before: "warm") |
| 3A, 3B: all parts and extra tasks | the same part numbers. The four steps of a tool call are four small cells, the start of the MCP server is in the setup cell |
| Catch-up cells and check cells | gone, as asked. Each missing line has a hint that says what you see when it is right |

### Decisions

- **Day 2 begins with memory, then context, then RAG.** The class has just built a chat that remembers in Review 1. RAG begins at about 10:50.
- **Lab 2A stands after the vector database (2.90),** so that the 20 minutes after lunch are full and the time after the lab is lighter.
- **The disclaimer of the adviser stands in the footer** (`Demo: yes`). It is on every slide with an answer of the adviser and takes no room.
- **The glossary names slides by their title.** `tools/build_resources.py` looks up the number, so a moved slide cannot break it.
- **Small claims on Day 2 slides were run again** on 28 December 2026. What did not repeat is said in the notes (2.12, 2.36). The numbers are in `content/lab-results.md`.
- **Project, new on 30 December:** every team builds one agent in five steps. See "The new project" below.
- **Day 4 has 64 core slides.** The first cut had 72, and a counting of the notes showed that they do not fit beside three labs.
- **No new visual for attention.** Day 1 was already taught, and slides 1.29 to 1.33 show it in pictures.
- **What the exam asks is never written into a file of this repository,** because students can read it.
- **The example and the starter are built from one list of cells** (`tools/build_project_nb.py`), so they cannot drift apart. `tools/build_project.py` stops when a sentence that the page quotes is not in the saved run of the example.

## 31 December, night: the last morning

- [x] Day 5 deck: 41 slides. Part 1 (5.03 to 5.10) is the whole system in seven pictures, Part 2 (5.13 to 5.21) is eight pictures of other agents. 5.37 shows the week as one picture. Drawings in `tools/figs/day5.py`, class `Big`
- [x] Theory exam: Days 1 to 3, mostly Days 1 and 2 (12 / 12 / 6), because Day 4 was not taught. It starts at about 9:30, and only Musa opens it
- [x] The time and the coverage changed on the exam page, home page, project page, slides 4.124, 4.125, 5.02 and 5.11, and in the plan files

## 30 December: the new project

Musa's message in the chat decides. The rules are in `content/project-brief.md`, and `content/01-plan.md` says the same in short.

- [x] Page, form and results page: five steps, 60 points, one date (Thursday 1:00 pm). The form asks for member names, no team name. The results page makes one team of submissions that share a member
- [x] Starter notebook (`project/starter.ipynb`), saved without outputs, not run
- [x] Finished example (`project/example/`), the desk agent of Olive House, one saved run with the real model
- [x] Slides that name the project: Day 5 (now 5.22 to 5.30, 5.33, 5.37, 5.40, 5.41) and single sentences in Days 1 to 4
- [x] Teacher notes, and the points sheet in `teacher_notes/day5.md`
- [ ] Open points stand in `content/BLOCKERS.md`
