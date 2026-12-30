# Build prompt

One message. It runs from the first stage to the last without stopping.

```
Read CLAUDE.md and every file in content/, then do Stage 1 to Stage 11 of content/prompts.md in order, without stopping and without asking me anything. I am asleep and I teach Day 1 in the morning. Stages 1 to 4 come first and must be finished, tested and pushed before anything else. After every day's deck, do the three revision passes in content/05-revision.md: I hate AI slop on my slides, so rewrite anything that sounds like it. Keep the Computer Vision course website theme. Choose the sensible option yourself, write open problems in content/BLOCKERS.md, and commit and push in my name after every stage. Do not finish early and do not make later days thinner than Day 1. You are done only when every line in content/PROGRESS.md is ticked.
```

If it stops halfway, paste: `Continue from the first unfinished stage in content/PROGRESS.md and go on to the end without stopping.`

---

## Stage 1 · Set up (10 minutes)

1. Get the reference course next to this folder if it is not there: `git clone https://github.com/mibnrashid/SDAIA_ComputerVision ../SDAIA_ComputerVision`. **Read only.** Never commit or push in it. `../SDAIA_AppliedGenerativeAI` has Musa's GenAI course and Hussain's decks (`resources/slides/`), also read only.
2. Check git: author is Musa, no Claude lines in commits (see CLAUDE.md). Make sure `git push` works.
3. `pip install openai pydantic nbformat pytest`, then `python -m pytest labs/test_llm.py -q`. All pass.
4. Run `python tools/check_models.py`. If a check fails, fix `labs/llm.py` and add a test. If a key is missing, go on with the others. If **no** key works, build the labs anyway, test them against a fake server, and mark each one **NOT RUN** in `BLOCKERS.md`.
5. Start `content/PROGRESS.md` with one line per stage and update it from now on.

## Stage 2 · Day 1 slides

1. Read the CV slides named in `02-slide-style.md`, and look at them as images, so you know the target.
2. Read Hussain's Day 1 deck and Musa's GenAI Day 1 for good explanations and examples. Use ideas, not copied text.
3. Write `content/slides-day1.md` from the outline: about 105 slides, with full Notes.
4. Draw the figures. Build the two visuals this deck needs, `tokens` and `schema-gate`. `next-token` is done.
5. Build `slides/day1.html`, run the checks, look at **every** slide as an image, fix, repeat.
6. Do the three revision passes in `05-revision.md`.
7. Commit, push, go on.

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

For each day, in this order: labs first (so the slides can use real results), then slides and visuals, then the three revision passes in `05-revision.md`, then notes. Same quality as Day 1. Do not get shorter as the days go on.

## Stage 8 · Day 5 slides, project page

About 20 slides. The project page has the five steps, the points, the one date, a starter notebook, a finished example and the submission form with names from the list. The rules are in `project-brief.md`.

## Stage 9 · Theory exam and post-test

Written after the slides, so the wording matches. Rules in `01-plan.md`. Print the letter balance and the longest-answer check.

## Stage 10 · Read the whole course again

With all five decks finished, go through `05-revision.md` once more, this time across days: the same term means the same thing everywhere, nothing is explained twice in the same way, nothing is used before it is taught, and each day starts from the problem the last one left. Then compare Day 4 with Day 1 slide by slide. If Day 4 is thinner, plainer or has fewer pictures, improve it now.

## Stage 11 · Full check

1. Every tool in `tools/` that checks something passes. Adapt `qa.py` to this course.
2. Open every page in a real browser, click everything, no console messages. Projector size 1280×720 and a phone size.
3. PDFs of the five decks in `slides_pdf/`, with still pictures in place of the visuals.
4. Put the site next to the CV site (`../SDAIA_ComputerVision/index.html`) in a browser: same theme, colours, type, spacing and page structure.
5. Search the site for: Computer Vision, 9:15, "Claude" outside the model pages, broken links, invented numbers.
6. Write `content/RUN-BEFORE-CLASS.md`: at most 10 lines, only things Musa must do himself, in order.
7. Final message: what is ready, what was **not** tested, what Musa must do before 9:00.
