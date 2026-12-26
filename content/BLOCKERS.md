# Open points

- [x] Models tested with real keys on 26 Dec 2026, 23:09 (`content/model-check.md`). `google`, `claude` and embeddings pass every check.
- [ ] **Gemma is overloaded at Google tonight.** `gemma-4-31b-it` and `gemma-4-26b-a4b-it` answered 503 or took 24 to 60 seconds. Lab 1A uses Gemma for the temperature demo, so that step gets a saved run as a fallback. Try `python tools/check_models.py gemma` in the morning.
- [ ] `groq`: **NOT RUN**, there is no `GROQ_API_KEY` in `.env`.
- [x] Names list installed in the real Supabase project and checked on 26 Dec 2026. The class code is set; Musa has it (never write it in this public repo).
- [x] KFUPM numbers confirmed by Musa: minimum 13, graduating maximum 21. The old 12 and 20 stay in the data as outdated sections.
- [ ] **Rule texts are rewritten** from KFUPM pages read on 26 Dec 2026. Musa should skim `data/kfupm/rules/`.
- [ ] `local` (Ollama) is not tested.

## Not pushed yet

GitHub is blocked on this wifi (26 Dec 2026, night). Every stage is committed on the laptop and `git push` is tried each time.
**Before class:** connect to another network (phone hotspot) and run `git push`. The students' notebooks download `labs/llm.py` from GitHub, and the site is served from there, so nothing works for them until this is done.

## Check after push

These need GitHub, so tonight they were tested with the local file only.

- [ ] The first cell of every notebook downloads `labs/llm.py` with `wget`.
- [ ] The names list, the tests, the project form and the results page against the **real** database. Supabase is also blocked on this wifi, so tonight they were tested in Chrome with a small fake server (`python tools/check_names.py`, 30 of 30 checks). On another network: open the pre-test, type the class code, add a test name, send, then look at the results page and remove the name in the Names tab.
- [ ] Four links on the resources page did not open on this wifi: openai-python on GitHub, docs.ollama.com, modelcontextprotocol.io, genai.owasp.org.
