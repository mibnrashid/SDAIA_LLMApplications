# Building Applications on Large Language Models

A five-day course by Musa Ibn Rashid, SDAIA Academy, 27–31 December 2026. You are building the slides, labs, visuals, tests and site. He teaches Day 1 on Sunday 27 December at 9:00.

Start with `content/PROGRESS.md` (where we are, section "Rework") and `content/rework.md` (on the laptop only; it wins over every older file).

| File | Decides |
|---|---|
| `content/00-outline.md` | Topics and order. Approved |
| `content/01-plan.md` | Clock, grading, project, tests, site, names list |
| `content/02-slide-style.md` | How slides are written. New rules since 28 December |
| `content/03-visuals.md` | Moving visuals. **They replace the old activities. No games** |
| `content/05-revision.md` | The three fresh readers after every deck. Not optional |
| `content/04-labs-and-models.md` | The model switch, the labs, limits, real testing |
| `data/kfupm/README.md` | The case data: what is real and what is invented |

If two files disagree, the one higher in this list wins. If Musa says something in the chat, that wins over all of them, and you update the file.

## Commits are Musa's

- Author and committer: `Musa Ibn Rashid <m.ibnrashid@gmail.com>`. Set it for this repo: `git config user.name "Musa Ibn Rashid"` and `git config user.email "m.ibnrashid@gmail.com"`.
- **Never** add `Co-Authored-By`, "Generated with Claude", a session link, or any mention of an AI assistant to a commit message or pull request. `.claude/settings.json` switches it off; check with `git log -1 --format=full` after your first commit.
- Short plain messages that say what changed: `Day 2: hybrid search slides and rank-merge visual`.
- Work on the branch `rework`. Merge into `main` and push when a stage is finished and checked. From 9:00 to 15:00 on teaching days, push nothing that changes that day's deck, its labs, `assets/` or the home page. Never force-push.

## Keys

- Keys are in `.env`, which git ignores. **Never** print a key, put it in a notebook, a commit, a log or a saved output. Before each commit run `git status` and `git diff --cached`, and check that `.env` is not staged and nothing looks like a key. You are not allowed to open `.env` yourself; the Python tools read it.
- Two Google keys: `GEMINI_API_KEY` is a free account and always goes first; `GEMINI_API_KEY_PAID` has about £9 of credit and `llm.py` moves to it only when the free key fails or runs out. **Spend at most £2 of it for the whole rework**, with the models already in `llm.py` only, and write the estimated spend in `content/lab-results.md`. The rest is Musa's backup for teaching.
- Students have only a free key. Run Labs 1A and 1B at least once on the free key alone, and note the requests used.
- Do not turn on billing anywhere. Musa's Claude key costs him money: use `claude-haiku-5-5` only, and stop and note it if a job would need more than about 1,000 requests.

## Honesty

- Never invent a result, a price, a limit or a quote. If it was not run, write **NOT RUN** in `content/BLOCKERS.md`.
- Look at what you built. Slides, visuals and pages are checked as images, not only by scripts.
- Check current documentation before writing code for `openai`, `mcp`, `gradio` or any model. They changed a lot this year.
- KFUPM rules: use only the text in `data/kfupm/rules/`. Do not add rules from memory. Wherever the adviser appears, show: "Course demo. Not an official KFUPM service. Check every rule with the registrar."
- Never use real student data.

## Working style

- Work through all stages without stopping. Musa is asleep and will not answer. If your context gets full, continue from `content/PROGRESS.md`, which you keep exact.
- The website theme is the Computer Vision course theme: `theme.css`, `site.css`, `deck.css` and `deck.js` are the same files. Do not redesign it.
- When something needs doing (install, run, test, fix), do it yourself. Leave Musa only what truly needs his password, his key or his decision.
- Subagents are welcome for theory checks, for writing single acts and for fresh reviews. You are the editor: you plan, write the first act of a day, merge, and have the final word.
- Windows laptop, folder inside OneDrive: use `python`, write files as UTF-8 with `\n`, and quote paths, because they contain spaces.
- English everywhere. Arabic only as example data with `lang="ar" dir="rtl"`.
- The instructor is "Musa Ibn Rashid": Software Engineering (AI Focus), KFUPM · KAUST AI Training Graduate · AI Instructor, SDAIA Academy. Never call him a student.
- Students see 9:00 as the start. Never write 9:15 where students can open it.
