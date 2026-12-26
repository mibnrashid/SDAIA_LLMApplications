# Build prompts

Two messages. The first builds the Day 1 deck and **stops** so Musa can check it. The second builds everything else while he sleeps. Stages 1 to 10 below are what those messages refer to.

## Message 1: paste this first

```
Read CLAUDE.md and everything in content/, then do Stage 1 and Stage 2 of content/prompts.md. Stop after Stage 2, push, and tell me in a short message what to open and what you want me to check.
```

## Message 2: paste this after checking Day 1

```
Day 1 slides are approved, with these changes: [write them here, or "none"]. Apply them, note anything that is a general lesson in content/02-slide-style.md, then do Stage 3 to Stage 10 of content/prompts.md in order without stopping to ask me anything, because I am asleep. If something is blocked, write it in content/BLOCKERS.md and go on. Commit and push after every stage.
```

If it stops halfway: `Continue from the first unfinished stage in content/PROGRESS.md.`

---

## Stage 1 · Set up (10 minutes)

1. Get the reference course next to this folder if it is not there: `git clone https://github.com/mibnrashid/SDAIA_ComputerVision ../SDAIA_ComputerVision`. **Read only.** Never commit or push in it. `../SDAIA_AppliedGenerativeAI` has Musa's GenAI course and Hussain's decks (`resources/slides/`), also read only.
2. Check git: author is Musa, no Claude lines in commits (see CLAUDE.md). Make sure `git push` works.
3. `pip install openai pydantic nbformat pytest`, then `python -m pytest labs/test_llm.py -q`. All pass.
4. If `.env` has keys, run `python tools/check_models.py`. If a check fails, fix `labs/llm.py` and add a test. If there are no keys, say so at the end and go on.
5. Start `content/PROGRESS.md` with one line per stage and update it from now on.

## Stage 2 · Day 1 slides ← Musa checks this

1. Read the CV slides named in `02-slide-style.md`, and look at them as images, so you know the target.
2. Read Hussain's Day 1 deck and Musa's GenAI Day 1 for good explanations and examples. Use ideas, not copied text.
3. Write `content/slides-day1.md` from the outline: about 105 slides, with full Notes.
4. Draw the figures. Build the two visuals this deck needs, `tokens` and `schema-gate`. `next-token` is done.
5. Build `slides/day1.html`, run the checks, look at **every** slide as an image, fix, repeat.
6. Give Musa a contact sheet: `content/review/day1.png`, all slides in small, 6 per row, split into parts if needed.
7. Commit, push, **stop**.

## Stage 3 · Site, names list, pre-test

1. All pages from `01-plan.md` in the CV course look: home with five day cards, labs, visuals, tests, project, resources, results. Remove every trace of the CV course.
2. The names list on all forms and the Names tab on the results page, using `content/supabase-names.sql`. Test with a small fake server: new name, existing name with other spelling, wrong code, no internet.
3. `setup/index.html`: how to get the free Google key and put it in Colab Secrets, step by step, for someone who has never seen an API key. Include what each common error means, and a warning not to set up billing or share the key.
4. Pre-test (20). The post-test comes in Stage 9, but plan its twin questions now.

## Stage 4 · Labs 1A and 1B, notes for Day 1

Write the lab sources, build, and run the solved versions with real keys as described in `04-labs-and-models.md`. Put the real numbers on the Day 1 slides. Write `teacher_notes/day1.md`.

**After this stage tomorrow morning is safe. Push and check that the files are on GitHub before going on.**

## Stage 5 · Day 2: slides, visuals, labs 2A and 2B, notes
## Stage 6 · Day 3: slides, visuals, labs 3A and 3B, notes
## Stage 7 · Day 4: slides, visuals, labs 4A and 4B, notes

For each day, in this order: labs first (so the slides can use real results), then slides, then visuals, then notes. Same quality as Day 1. Do not get shorter as the days go on.

## Stage 8 · Day 5 slides, project page

About 20 slides. The project page has the brief, rubric, deadlines, 10 example ideas from different fields, the repo template and the submission form with names from the list.

## Stage 9 · Theory exam and post-test

Written after the slides, so the wording matches. Rules in `01-plan.md`. Print the letter balance and the longest-answer check.

## Stage 10 · Full check

1. Every tool in `tools/` that checks something passes. Adapt `qa.py` to this course.
2. Open every page in a real browser, click everything, no console messages. Projector size 1280×720 and a phone size.
3. PDFs of the five decks in `slides_pdf/`, with still pictures in place of the visuals.
4. Read all Day 1–4 slides once more as a beginner. Fix whatever needs knowledge that was not taught yet.
5. Search the site for: Computer Vision, 9:15, "Claude" outside the model pages, broken links, invented numbers.
6. Write `content/RUN-BEFORE-CLASS.md`: at most 10 lines, only things Musa must do himself, in order.
7. Final message: what is ready, what was **not** tested, what Musa must do before 9:00.
