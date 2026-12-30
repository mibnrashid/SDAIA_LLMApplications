# Open points

- [ ] **New project starter (30 December): NOT RUN.** It is checked as valid Python only. It has the same cells as the example, with places to fill in.
- [ ] **New project example in Colab, and on the free key: NOT RUN.** On the laptop it ran from top to bottom with the paid key, and that run is saved in it.
- [ ] **New project form and results page with the real database: NOT TESTED.** They were tested in the browser with invented rows only.
- [ ] **Lab 4A still names the old project rule** ("You need at least 15 cases of your own", its last part). The labs were not to be touched on 30 December.
- [ ] **Review lab 1 inside Colab with a real key: NOT RUN.** On the laptop the solved version ran three times with the real model. Musa opens it once in Colab before class.
- [ ] **Review labs 2 and 3 inside Colab with a real key: NOT RUN.** On the laptop both solved versions ran with the real model without an error.
- [ ] **Token numbers while streaming through Google** (`include_usage`, slide 4.89): **NOT RUN.** The code ran against a small test server.
- [ ] **PDPL Articles 11 and 29** (slide 4.79) are our own short translation. Musa reads them himself.
- [ ] **Days 3 and 4 with a class: NOT TESTED.** The clock of Day 4 has about 5 free minutes.
- [ ] **Day 2 with a class: NOT TESTED.** The times in `teacher_notes/day2.md` are an estimate, the morning is full.
- [x] Models tested with real keys on 26 Dec 2026, 23:09 (`content/model-check.md`). `google`, `claude` and embeddings pass every check.
- [ ] **Gemma is overloaded at Google tonight.** `gemma-4-31b-it` and `gemma-4-26b-a4b-it` answered 503 or took 24 to 60 seconds. Lab 1A uses Gemma for the temperature demo, so that step uses a saved run (made at 00:26, `labs/saved/temperature_gemma.json`) when Gemma does not answer. Try `python tools/check_models.py gemma` in the morning.
- [ ] **The free Google key is used up until 11:00 on Sunday** (500 requests a day, our tests used them). Until then `llm.py` moves to the paid key by itself, so your demos work and cost a fraction of a cent. Students have their own keys and are not affected.
- [ ] Lab 1A on the free key alone: **NOT RUN to the end** (it stopped in the middle because of that limit). Lab 1B ran completely on the free key. After 11:00: `python tools/run_notebooks.py 1A --free`.
- [ ] `groq`: **NOT RUN** (planned for 1B and 3A), there is no `GROQ_API_KEY` in `.env`.
- [x] Names list installed in the real Supabase project and checked on 26 Dec 2026. The class code is set; Musa has it (never write it in this public repo).
- [x] KFUPM numbers confirmed by Musa: minimum 13, graduating maximum 21. The old 12 and 20 stay in the data as outdated sections.
- [ ] **Rule texts are rewritten** from KFUPM pages read on 26 Dec 2026. Musa should skim `data/kfupm/rules/`.
- [ ] `local` (Ollama) is not tested.
- [ ] **Before Wednesday: read the 20 labels** in `labs/saved/graded_answers.json` (question, answer, ok, why). They were written while preparing the course, and slides 4.35 and 4.38 call them "our labels". If you change one, run `python tools/run_notebooks.py 4A --save`.
- [ ] **Thursday, before 9:00: open the exam** with `python tools/open_exam.py`. The 30 questions are only on Musa's laptop (`tools/assess/exam.py`, and `content/exam-private.md` with the answers), because this repository is public. Before that, read them once and change what you like. After a change: `python tools/build_assessments.py`.

## Not pushed yet

GitHub is blocked on this wifi (26 Dec 2026, night). Every stage is committed on the laptop and `git push` is tried each time.
**Before class:** connect to another network (phone hotspot) and run `git push`. The students' notebooks download `labs/llm.py` from GitHub, and the site is served from there, so nothing works for them until this is done.

## Check after push

These need GitHub, so tonight they were tested with the local file only.

- [ ] Lab 3B starts a small server inside Colab (`desk_server.py`, port 8765). Tested on this laptop only. Run its Part 1 once in Colab.
- [ ] Lab 4B, Part 7: the public Gradio link (`share=True`) in Colab. On the laptop the page works in Chrome.
- [ ] The first cells of every notebook download `labs/llm.py`, `labs/rules.py`, `labs/agent.py`, `labs/testing.py`, the rules and the saved files. Open Lab 1A from the site in Colab and run the first three cells.
- [ ] The names list, the tests, the project form and the results page against the **real** database. Supabase is also blocked on this wifi, so tonight they were tested in Chrome with a small fake server (`python tools/check_names.py`, 31 of 31 checks). On another network: open the pre-test, type the class code, add a test name, send, then look at the results page and remove the name in the Names tab.
- [ ] Four links on the resources page did not open on this wifi: openai-python on GitHub, docs.ollama.com, modelcontextprotocol.io, genai.owasp.org.
- [ ] GitHub Pages: whether it is switched on for this repository was **not checked**. See line 2 of `content/RUN-BEFORE-CLASS.md`.
- [ ] Colab itself: no notebook was opened in Colab. All eight ran from top to bottom on this laptop (Python 3.14).
