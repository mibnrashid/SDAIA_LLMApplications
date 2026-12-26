# Open points

- [x] Models tested with real keys on 26 Dec 2026, 23:09 (`content/model-check.md`). `google`, `claude` and embeddings pass every check.
- [ ] **Gemma is overloaded at Google tonight.** `gemma-4-31b-it` and `gemma-4-26b-a4b-it` answered 503 or took 24 to 60 seconds. Lab 1A uses Gemma for the temperature demo, so that step gets a saved run as a fallback. Try `python tools/check_models.py gemma` in the morning.
- [ ] `groq`: **NOT RUN**, there is no `GROQ_API_KEY` in `.env`.
- [x] Names list installed in the real Supabase project and checked on 26 Dec 2026. The class code is set; Musa has it (never write it in this public repo).
- [x] KFUPM numbers confirmed by Musa: minimum 13, graduating maximum 21. The old 12 and 20 stay in the data as outdated sections.
- [ ] **Rule texts are rewritten** from KFUPM pages read on 26 Dec 2026. Musa should skim `data/kfupm/rules/`.
- [ ] `local` (Ollama) is not tested.
