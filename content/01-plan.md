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

## Project: one agent for a use case that the team chooses

Changed by Musa on 30 December 2026. Teams of 2 or 3, and 4 is accepted. Each team builds **one agent** for its own use case, not the KFUPM adviser. Not a workflow, not a fixed RAG pipeline, no MCP. Document search is one of the tools of the agent.

| Step | Points (60) | What it needs |
|---|---|---|
| 1. Use case | 10 | Who uses the agent, what it does for them, its steps in 4 to 6 lines. No diagram |
| 2. Define the agent | 15 | The model. The system prompt with the six parts of Day 1 (role, task, context, rules, format, examples). One output schema for the final answer (Pydantic, turned into JSON schema), for example answer, sources, needs_person |
| 3. Prepare the knowledge | 15 | Clean and parse, chunk, embed, index. Semantic search with the Google embedding model, as in Lab 2A. No hybrid search, no reranking |
| 4. Define the tools | 15 | `search_documents` and at least one own tool, each with a name, a description and typed inputs. The agent loop with a limit, as in Lab 3A |
| 5. Test prompts | 5 | Five prompts with their output and the tools that were called: one needs the documents, one the other tool, one both, one has no answer, one is free |

Presentation (10): clear use case 3 · working demo 3 · how the agent works 2 · answers to questions 2. Seven minutes and three minutes of questions.

The only date: submit before Thursday 1:00 pm. What to submit: a public GitHub repo with the notebook (outputs saved), the documents, and a README of a few lines, with the names of the team and the link https://github.com/SDAIAAcademy at the top. No key in the repo.

The form asks for members 1 to 4 (3 and 4 are optional), a short description and the repo link. There is no team name. The results page makes one team of all submissions that share a member, and shows the latest one.

AI tools are allowed, and any team member can be asked to explain any line.

## Tests

| Test | When | Questions | Covers |
|---|---|---|---|
| Pre-test | Day 1 B1 | 20, not graded | All four days |
| Theory exam | Day 5, about 9:30 | 30, one hour, closed book | Days 1 to 3, mostly Days 1 and 2 (12 / 12 / 6). Changed on 31 December, because Day 4 was not taught |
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
- Project form: choose 2 to 4 names for the team from the same list.
- If the internet or the database is down, fall back to a normal text box. A test must never be blocked by this.
- Results page (password) gets a **Names** tab: set the class code, paste names separated by commas, remove, merge two spellings, see who has not submitted each test.
- Same Supabase project as the CV course. `COURSE = 'llm'`, `COHORT = '2026-12-27'` in `assets/store.js` keep the two apart.

## Revision sheets for Musa

`teacher_notes/dayN.md`, one per day. He taught a GenAI course in August, so this is a refresh, not a first lesson. **He has one hour before class**, so the file opens with that hour planned minute by minute: what to read, which slides to look at, which lab cells to run. Mark what is **new since August** (typed repair, context engineering, outdated documents, MCP version 2, graders) and spend the words there. The first part must work alone in 30 minutes if he is late.
- Each act: the idea in plain words, why it matters, the one example to draw, what students get wrong, two likely questions with answers.
- Each lab: what happens in each part, where people get stuck, how to unblock them.
- Complete sentences he can say aloud. Start with a list of the 10 things to be sure of before 9:00.
