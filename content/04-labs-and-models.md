# Labs and models

## The switch

First code cell of every notebook, exactly the same everywhere:

```python
PROVIDER = "google"  # @param ["google", "gemma", "groq", "claude", "local"]
!pip -q install openai pydantic
!wget -q -nc https://raw.githubusercontent.com/mibnrashid/SDAIA_LLMApplications/main/labs/llm.py
from llm import LLM
llm = LLM(PROVIDER)
```

Then only `llm.ask`, `llm.ask_json`, `llm.chat`, `llm.tool`, `llm.assistant_turn`, `llm.tool_result`, `llm.embed`, `llm.usage`. **No provider name anywhere else in a notebook.** If a model behaves differently, fix it inside `labs/llm.py` and add a test to `labs/test_llm.py`.

Google is the default for teaching. Musa switches to Claude when Google has a problem or to compare. **The words may differ. The structure may not.** So check cells test the type, the fields, the tool name, the cited id, never the wording.

| `PROVIDER` | Model | For |
|---|---|---|
| `google` | `gemini-3.5-flash-lite` | Everyone, all labs |
| `gemma` | `gemma-4-31b-it` | Same key. When the daily limit is used up, and for the temperature demo |
| `groq` | `openai/gpt-oss-120b` | A second company, if Google is down. Few requests a day |
| `claude` | `claude-haiku-5-5` | Musa's own key |
| `local` | `qwen3.5:4b` with Ollama | Extra task in Lab 1A |

## Facts to build on (read on 26 Dec 2026; check again before writing code)

- New Google projects cannot use the Gemini 2.5 models. The notebooks from the older GenAI course would fail for new students. https://ai.google.dev/gemini-api/docs/deprecations
- `gemini-3.5-flash-lite` ignores temperature. For tool calling, Google advises thinking level medium or high, so agent labs pass `effort="medium"`. https://dev.to/googleai/gemini-36-flash-35-flash-lite-developer-guide-268i
- Gemini attaches a signature to tool calls and needs it back. `llm.assistant_turn()` keeps it. Never rebuild the assistant message by hand.
- Google does not publish free limits. Others report about 500 requests a day and 10 to 15 a minute for Flash-Lite; about 14,400 a day but only 16,000 tokens a minute for Gemma 4, so do not send long contexts to Gemma.
- Groq's free plan went down to 10 requests a minute and 100 a day in December 2026. Its enforced JSON cannot be combined with tools or streaming. https://console.groq.com/docs/structured-outputs
- Claude through this format: enforced JSON needs `strict: true`; temperature below 1 is rejected on recent models; `tool_choice` should stay `auto`; no embeddings; meant for testing, not production. https://platform.claude.com/docs/en/api/openai-sdk
- MCP changed in July 2026 and the Python library is now version 2: `from mcp.server import MCPServer`, `from mcp import Client`. Old `FastMCP` examples do not run. https://py.sdk.modelcontextprotocol.io/whats-new/

## Limits: design every lab for them

- A student running a whole notebook twice must stay under **60 requests** for Lab 1A, 1B, 2A, 3A, 3B and under **120** for 2B, 4A, 4B. Print `llm.usage` at the end.
- Loops over many items use a small sample by default (`SAMPLE = 10`) and pause between calls if needed.
- Save a real run of every slow or costly step to `labs/saved/` (answers, traces, embeddings of the rules). Each such step has `USE_SAVED = False`; switching it to `True` lets the student continue with no requests at all.
- The rule embeddings are always loaded from the saved file. Students embed only their own questions.

## Every notebook

- `Lab_XX_unsolved.ipynb` and `Lab_XX_solved.ipynb`, same cells. Built from `tools/nb/*.py` with `tools/build_notebooks.py`, never edited by hand.
- Starts with: how to use this notebook, the switch, a one-line test call.
- 4 to 6 TODOs, one or two lines each. The cell after each one prints ✅ or a helpful hint, never a red traceback.
- Shows the result of every step: print the prompt, the raw reply, the parsed object. Students should see the machine working.
- 3 to 4 extra tasks at the end, with answers only in the solved version. One is always "do this for your own project".
- No GPU. Runs top to bottom in under 6 minutes.

## The eight labs

| Lab | Title | Steps | Leaves behind for the next lab |
|---|---|---|---|
| 1A | Your first calls | Key and test call · tokens and cost of the same text in English and Arabic · system and user roles · temperature on Gemma · proof that it forgets · two prompt versions on 10 messages, counted · switch provider and compare | A prompt that classifies student messages |
| 1B | From message to data | JSON by asking, and how it breaks · a Pydantic form `StudentRequest` (intent, course, credits, language) · `ask_json` · see a repair happen · valid rate and correct rate on `messages.jsonl` · `other` and `null` | `StudentRequest`, used for routing on Day 3 |
| 2A | Find the right rule | Read a rule, cut by section, word search, embeddings and cosine by hand, search by meaning, one Arabic question, the search function. One story in eight steps (new on 29 December, see `tools/nb/STORY.md`) |
| 2B | An answer you can trust | The model without the rules, the prompt with rules, the form with sources, code that checks the sources, old rule 12 and new rule 13, when to say "I do not know", the complete adviser |
| 2C | Make it better | Measure the search on 20 questions (hit@3, MRR), BM25, RRF, a follow-up question, remembered facts, the count on six questions |
| 3A | Tools and an agent by hand | Four tools: `search_rules`, `calculate_gpa`, `check_seats`, `draft_petition` · one call by hand, all four steps visible · bad description, wrong tool · errors that help · the loop with a step limit · petition needs a yes from the student · read the trace | The tools and the loop |
| 3B | The same tools with MCP | Tools become an `MCPServer` · a client lists and calls them with no model · the agent from 3A uses them · add `get_exam_rules` on the server, and the agent finds it · the same task as a fixed workflow: steps, tokens, time side by side | – |
| 4A | Test it | Test cases from `golden_questions.jsonl` plus five tool cases · checks with code · scores by group · change one thing, compare · a yes/no grader, checked against 20 labels written by people · turn a failure into a new case | `run_tests(app)` |
| 4B | Break it, protect it, ship it | Direct attack · poisoned page from `data/kfupm/attack/` · asking for another student's grades · defences in code, tests again, honest questions still work · cost and time per 1,000 · a small Gradio app with sources, limits and a log | A link to show a friend |

The logged-in student is a variable set by the app (`CURRENT_STUDENT = "D-001"`). Tools read it from there and never from what the model writes. Lab 4B shows why.

## Checking with real models

1. `python tools/check_models.py` first. It needs `.env` and writes `content/model-check.md`.
2. `python tools/run_notebooks.py` on every solved notebook with `google`. Fix until all cells run and all checks print ✅.
3. Then every solved notebook with `claude`, and 1B, 3A with `groq`, within the daily limits.
4. Write in `content/lab-results.md`: date, provider, requests used, time, and the key numbers. These go on the slides.
5. A lab that was not run for real is marked **NOT RUN** in `content/BLOCKERS.md`. Never write that it works.

`local` cannot be tested unless Ollama is installed. Mark it as not run.
