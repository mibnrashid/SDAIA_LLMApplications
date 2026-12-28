# Plan

Everything about time, grading, project, tests and site. Topics are in `00-outline.md`.

## Who is in the room

About 20 adults with mixed backgrounds. The weakest can read and edit a Python script but not write one from nothing. Never assume a term is known. Plain words first, then the name.

## Daily clock (Days 1–4)

Students see 9:00 to 3:00 on every page. **Never write 9:15 on anything a student can open.**

| Block | Real time | Minutes |
|---|---|---|
| B1 | 9:15 – 10:05 | 50 |
| B2 | 10:15 – 11:05 | 50 |
| B3 | 11:15 – 12:00 | 45 |
| Lunch | 12:00 – 1:00 | |
| B4 | 1:00 – 1:50 | 50 |
| B5 | 2:00 – 2:50 | 50 |
| Close | 2:50 – 3:00 | 10 |

The first block of Days 2, 3 and 4 is a **review lab**: in pairs, the students build something small with the ideas of the day before. Musa walks around and does not teach. It ends at about 10:00.

| Day | B1 | B2 | B3 | B4 | B5 |
|---|---|---|---|---|---|
| 1 | Welcome, introductions (20), pre-test (15), Act 1 | Act 2 | Act 3, **Lab 1A** starts (get a key before lunch) | Act 4, finish 1A | Act 5, **Lab 1B**, Act 6 |
| 2 | **Review 1** | Acts 1 and 2 | Acts 3 and 4 | Act 5, **Lab 2A** | Acts 6 and 7, **Lab 2B** starts |
| 3 | **Review 2** | Act 1, Act 2 | Act 3, **Lab 3A** starts | Act 4, Act 5, finish 3A | Act 6, **Lab 3B** starts, Act 7 |
| 4 | **Review 3** | Act 1, **Lab 4A** starts | Act 2, Act 3 | Act 4, **Lab 4B** starts | Act 5, Act 6, finish 4B |

Every slide is tagged `[CORE]` or `[DEEPER]` in **Notes only**, never on screen. The core path of a day is about 70 slides and tells the whole story alone. The deeper slides fill the time when he is fast.

## Grading (100)

Project 60 · Presentation 10 · Theory exam 30. Everyone in a team gets the same project mark.

## Project: an LLM application for a problem your team chooses

Teams of 2–3. One GitHub repo with a Colab notebook (or a small app) and a README. Not the KFUPM adviser: their own idea.

| Part (60) | Points | Full marks looks like |
|---|---|---|
| Problem and data | 8 | Who it helps, 5 real example inputs, where the data comes from |
| Prompt and typed output | 12 | A schema that is used by the code, two prompt versions compared on the same inputs |
| Knowledge or tools | 15 | RAG with citations, **or** at least two tools. One done well beats both done badly |
| Evaluation | 15 | At least 15 test cases, results **before and after** one change, and three failures explained |
| Repo and honesty | 10 | Runs from top to bottom, README, limits, one attack tried and what happened |

Presentation (10): clear problem 3 · working demo 3 · results and one failure 2 · answers 2. Seven minutes and three minutes of questions.

| Deadline | What |
|---|---|
| Sunday night | Team and idea submitted on the site |
| Monday night | Repo exists, README has the problem and 5 example inputs |
| Tuesday night | First working version |
| Wednesday night | Test cases and first results |
| Thursday 1:00 | Final repo link submitted |

AI tools are allowed. Every number and every failure must come from their own runs, and any team member can be asked to explain any line.

## Tests

| Test | When | Questions | Covers |
|---|---|---|---|
| Pre-test | Day 1 B1 | 20, not graded | All four days |
| Theory exam | Day 5 9:15 | 30, one hour, closed book | Days 1–4, about 7–8 each |
| Post-test | Day 5 2:30 | 20, not graded | Same ideas and **same difficulty** as the pre-test, item by item |

Rules, learned the hard way in the CV course (see its last commits):
- Test understanding: what happens if, which fix, read this output, small calculation. No dates, no product names, no "what does X stand for", no API parameter names.
- Four options of similar length. The right one is the longest in at most 30% of items.
- Letters spread evenly and irregularly. Wording from the slides. One line of explanation each.
- Each post-test item is the same type as its pre-test twin: if one needs a calculation, so does the other.

## Site

Same look as the CV course: home, slides, labs, visuals, tests, project, resources, results (hidden, password).
- "Activities" is now called **Visuals**. No scores, no teams, no timers. See `03-visuals.md`.
- Works from disk and from GitHub Pages. Plain HTML, CSS, JavaScript. No CDN, no web fonts.
- Everything in English. Arabic appears only as example data (student messages, token counts), inside an element with `lang="ar" dir="rtl"`.
- Links outside are allowed only to GitHub, Colab, and on the key-setup and resources pages.

## Names on every form

One shared list replaces typing a name. Database side is ready and tested: `content/supabase-names.sql`.
- First visit: "Class code" once, remembered in the browser.
- Then a searchable dropdown of names. If the name is missing, the same box offers **Add "Sara Omar"**. Use what the server returns, because it may correct the spelling to one already on the list.
- The choice is remembered and already filled in on the pre-test, exam, post-test and project form. A small "Not you? Change" link stays visible.
- Project form: choose 2–3 names for the team from the same list.
- If the internet or the database is down, fall back to a normal text box. A test must never be blocked by this.
- Results page (password) gets a **Names** tab: set the class code, paste names separated by commas, remove, merge two spellings, see who has not submitted each test.
- Same Supabase project as the CV course. `COURSE = 'llm'`, `COHORT = '2026-12-27'` in `assets/store.js` keep the two apart.

## Revision sheets for Musa

`teacher_notes/dayN.md`, one per day. He taught a GenAI course in August, so this is a refresh, not a first lesson. **He has one hour before class**, so the file opens with that hour planned minute by minute: what to read, which slides to look at, which lab cells to run. Mark what is **new since August** (typed repair, context engineering, outdated documents, MCP version 2, graders) and spend the words there. The first part must work alone in 30 minutes if he is late.
- Each act: the idea in plain words, why it matters, the one example to draw, what students get wrong, two likely questions with answers.
- Each lab: what happens in each part, where people get stuck, how to unblock them.
- Complete sentences he can say aloud. Start with a list of the 10 things to be sure of before 9:00.
