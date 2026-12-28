# Day 3, engineer review 1 (28 December 2026)

I looked at all 117 slides as pictures, read all notes, read the quiz answers, both solved labs, `labs/agent.py`, `labs/llm.py`, `labs/saved/agent_traces.json`, `labs/saved/petitions.json` and `tools/save_traces.py`. Code was run in a temporary folder with mcp 2.4.1, openai 3.76.1 and pydantic 2.14.4. No model was called.

"CALC" is my own calculation. "RUN" is code that I ran offline.

## 1. Errors, worst first

### 1.1 · Slide 3.93, An MCP server in Python (screen and notes)

- **Says:** "Return a problem as `{"error": "..."}`, as in Act 3. If the function raises a normal error, the model reads only 'Error executing tool check_seats'." Notes: "so we return the error as a dictionary".
- **True:** The second sentence is right. The advice in the first one is what the SDK documentation tells you not to do: "Never `return` an error message from a tool", because a returned text has `is_error=False` and looks as if the tool worked. The right way is `raise ToolError("...")`. The model then reads the text, and `is_error` is `True`. The MCP specification says the same: business errors go back with `isError: true`. It also conflicts with the notes of 3.92, which teach the `is_error` mark.
- **Source:** https://py.sdk.modelcontextprotocol.io/v2/servers/handling-errors/ · https://modelcontextprotocol.io/specification/2026-07-28/server/tools (Error Handling) · RUN: `raise ValueError("secret text")` gives `Error executing tool check_seats`; `raise ToolError("tool error text")` gives `is_error=True` and `Error executing tool check_seats: tool error text`.
- **Replace the caption with:** "Report a problem with `raise ToolError("There is no course ICS 381. We have: ...")`. The model reads this text, and the result is marked as an error. After a normal `raise`, it reads only "Error executing tool check_seats"."
- **Replace in the notes** "In a server, a normal raise hides that text for safety, so we return the error as a dictionary." **with:** "In a server, a normal raise hides its text for safety. For a text that the model should read, raise ToolError, with `from mcp.server.mcpserver.exceptions import ToolError`. Our lab server still returns a dictionary with the word error. The model can read it, but the result is not marked as an error."
- Table row in 3.97, "the model reads only 'Error executing tool ...'": correct. Add if there is room: "`raise ToolError(...)`: the model reads your text".

### 1.2 · Slide 3.81, Agentic RAG (figure and notes)

- **Says:** Figure "two real runs": check_seats → search_rules "closed section petition COE 292" → draft_petition. Notes: "it looked at the seats first. Both sections were full, so only then it needed a rule, and it searched for 'closed section petition COE 292'."
- **True:** In the saved run with these search words the agent asked for the seats and the search **in the same reply**, before it knew that the sections were full. This run has three tools and only three requests (685, 1,028, 1,165 tokens). The first step adds 343 tokens. Arguments and results are about 87 tokens for the seats, 205 for the rules, 104 for the draft (counted with an OpenAI tokenizer). Only seats and rules together (292) fit into the 343, and only the draft fits into the last 137. So this run does not show the idea of the slide. The other saved run does: four requests, 685, 919, 1,180, 1,373, one tool each, search words "closed section petition seats".
- **Source:** `labs/saved/agent_traces.json`, the first two runs; CALC.
- **Replace in the figure:** `"closed section\npetition COE 292"` with `"closed section\npetition seats"`.
- **Replace in the notes:** "and it searched for "closed section petition COE 292"" with "and it searched for "closed section petition seats"". The rest of the notes is then true. It is also the run of 3.67 and 3.111.

### 1.3 · Slide 3.53, Routing in Python (notes)

- **Says:** 1,000 messages, 600 simple. "An agent for all of them costs $1.51 ... The form for all of them costs about $0.17, and the agent for the other 400 costs $0.61. Together that is $0.77, about half."
- **True:** $1.51 is the price of 1,000 **petitions**. A simple message is much cheaper with the agent too: 3.24 says $0.28 for 1,000 times "thanks a lot!". With the course's own numbers the agent for all costs 0.6 × 0.28 + 0.4 × 1.51 = $0.77. That is the same as the router. So the saving is not real. Also, $0.17 for the form has no record. The recorded 27 calls of Lab 1B (987 tokens in, 981 out) give about $0.10 for 1,000 calls.
- **Source:** CALC from 3.24, 3.60 and `content/lab-runs.csv` (1B).
- **Replace with:** "Now a small calculation with example numbers. We get 1,000 messages. 600 are like "thanks a lot!" and 400 are petitions. The agent for all of them costs 600 × $0.00028 + 400 × $0.00151 = $0.77. The form for all of them costs about $0.10, and the agent for the 400 costs $0.61, together $0.71. So the price is nearly the same here, because a short question is cheap for the agent too. The gain of the router is another one: you know which path a message takes, and you can test it. The money is saved when a path needs no agent at all, as our petition desk: $0.29 in place of $1.51."

### 1.4 · Slides 3.18, 3.25, 3.35 (screen), and 3.34, 3.35 (notes): "our provider did not enforce it"

- **Says:** 3.18 "In **strict mode** some providers also enforce it. Our provider did not". 3.35 "Only our own Pydantic check guarantees it."
- **True:** The test is right for the setting `strict` through the OpenAI-compatible address. But it reads as if Google cannot enforce a tool schema. Google documents a tool-choice mode `validated` in its own interface: "Model ensures function schema adherence", and "enforces schema adherence while decoding". Google's page about the OpenAI-compatible address does not mention `strict` at all. On services that enforce strict mode (OpenAI, Anthropic), the list of allowed values is guaranteed by the provider, so "only our own check" is too strong. I could not check whether `validated` can be reached through the compatible address.
- **Source:** https://aistudio.google.com/docs/function-calling · https://aistudio.google.com/docs/openai · https://platform.claude.com/docs/en/agents-and-tools/tool-use/strict-tool-use · https://developers.openai.com/api/docs/guides/function-calling
- **Replace 3.18, second bullet:** "The schema guides the model. In **strict mode** some providers also enforce it. The address that we use ignored this setting, so Python checks the inputs."
- **Replace 3.35, bullets:** "Our list of grades has no A-, and the model can still write it. The setting `strict` asks the provider to enforce the schema. The address that we use accepted the setting and ignored it." · "Here a list of allowed values only guides the model. The guarantee is our own Pydantic check."
- **Add to the notes of 3.35:** "Google has its own mode for this, called validated, in its own interface. We use the address that speaks the format of OpenAI, and there our setting had no effect."
- **3.47, Enum:** "a list of allowed values. In our setup only our own check guarantees it".

### 1.5 · Slide 3.94, An MCP client in Python (code and caption)

- **Says:** `text = r.content[0].text`, then `llm.tool_result(call, text)`. "the messages look as before".
- **True, three points:**
  1. `llm.tool_result` runs `json.dumps` on its input, and `text` is already JSON. So the message holds JSON inside a JSON text: `"{\"title\":\"x\", ...}"`. The model can read it, but it is not the message of Act 2.
  2. `content` is a list. A tool that returns a Python list sends one text block for each item, and `content[0]` keeps only the first. A tool that returns an empty list gives `content == []`, and the line stops with IndexError. The lab avoids this because its server wraps the rules in a dictionary.
  3. If the model answers without a tool, `reply.tool_calls` is `None`, and the `for` line stops with TypeError. The same is true for 3.20.
- **Source:** RUN, all three. `labs/llm.py`, `tool_result`. Lab 3B, cell 12, has points 1 and 2 too.
- **Replace the last two code lines with:**
  `        text = "\n".join(b.text for b in r.content)` "all text parts of the result" ·
  `        messages.append({"role": "tool", "tool_call_id": call.id,` · `                         "content": text})`
  If there is no room, keep the code and change the caption to: "This is one step of the agent loop, for a reply that has a tool call. It reads one text block, so our tools return one dictionary and never a list."
- **Add to the notes of 3.20:** "This code expects a tool call. If the model answers with text, tool_calls is None and the for line stops. The loop in Act 5 asks first."

### 1.6 · Slide 3.70, Setting the limits (notes)

- **Says:** "Our longest run had six requests, and we allowed eight."
- **True:** The eight saved runs had a limit of **10** (`tools/save_traces.py`, `max_steps=10`). And there is a longer run that students can see: the printed output of the solved Lab 3A asks the same question with a limit of 8, uses all eight requests and 10,934 tokens in, and ends with "I could not finish this in the steps I have".
- **Source:** `tools/save_traces.py`, line 25; `notebooks/Lab_3A_solved.ipynb`, cell 29; CALC 655 + 982 + 1,217 + 1,318 + 1,520 + 1,625 + 1,726 + 1,891 = 10,934.
- **Replace with:** "The step limit works in the same way. The longest of these eight runs had six requests, and the limit was ten. In the lab the limit is eight. In the run that is printed in the solved notebook, the agent needed more than eight and stopped with the honest sentence. You will see both."

### 1.7 · Slide 3.78, Planning (screen and notes)

- **Says:** "It did not help with our GPA question: 2 of 8 answers complete with a plan, 4 of 8 without."
- **True:** The two sides had different limits. Without a plan the limit was 10 steps (`tools/save_traces.py`), with a plan it was 6 (`content/lab-results.md`). Two of the eight runs with a plan were cut by this limit, so they could not finish. 2 of 8 against 4 of 8 is also too few to say more than "we saw no gain".
- **Replace the bullet with:** "In our small test with the GPA question it brought no gain: 2 of 8 answers complete with a plan, 4 of 8 without."
- **Add to the notes:** "Be fair: the runs with a plan had a limit of six steps, the others of ten, and two runs with a plan reached the limit."

### 1.8 · Slide 3.57, The five workflow patterns compared (table and notes)

- **Says:** Prompt chaining, model calls: "one for each step". Notes: "A chain has as many calls as steps."
- **True:** Not in this deck. 3.51 shows a chain with four steps and three model calls, because the search is code. 3.58 calls the petition desk a chain, and it has one model call (two with the form).
- **Replace the cell with:** "one for each step that uses a model". **Notes:** "A chain has as many calls as steps that use a model."

## 2. Imprecise statements

| Slide | Says | True | Source or calculation | Replacement |
|---|---|---|---|---|
| 3.76, 3.77, notes of 3.75 and 3.77 | "both solutions", "the two solutions"; beside it "the six that work" and "two of the six solutions" | One word, two meanings. Six ordered pairs reach 3.5. "Both" means the two cheapest combinations, and one of them exists in two orders (A+ with B+, B+ with A+) | CALC: A+A+ 3.58, A+A and AA+ 3.55, AA, A+B+ and B+A+ 3.51 | 3.76: "4 of 8 answers name both ways to just reach 3.5: A with A, and A+ with B+." 3.77, last row: "Answers with both cheapest ways". Keep "pairs" for the six. Notes of 3.75: "it found two of the six pairs" |
| 3.74 | "In step 4 another pair reaches 3.50, so 'need' is wrong." | Step 4 is A+ with A. That is better than A in both, so a student can say "A in both is still the minimum". The clear counterexample is A+ with B+, which the agent did not try | CALC 3.55 and 3.51 | "In step 4 another pair reaches 3.50, so "need" is too strong. The next slide shows a pair that it never tried." |
| 3.96 | Remote server, login: "needed for each request" | Login is optional in the standard. If a server uses it, every request must carry the access token | https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization ("Authorization is OPTIONAL") | "for private data: an access token in each request" |
| 3.96 | Local server, login: "none, only you use it" | There is no login between app and server. But a local server that talks to a web service needs a key, which it takes from the environment | the same page: stdio should "retrieve credentials from the environment" | "none between app and server. Its own keys come from your computer" |
| 3.95 | "So a new tool in the server reaches every app". Notes: "The usual mistake is to save the list of tools once in the app" | True for our app, which asks for each question. Since 2026-07-28 the server must send a time (`ttlMs`) for which an app may keep the list, so another app can see the tool a little later | https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching | "Our app asks for the list of tools at the start of each question, so it finds the new tool at once, and **nobody changes the app**. This is a real run of Lab 3B." Notes: "The usual mistake is to keep the list for ever. The server says how long an app may keep it." |
| 3.40, notes | "The usual mistake is one tool called manage_booking with the actions show and cancel." | Good safety advice. But a source of this act says something close to the opposite: Anthropic advises to group related operations into one tool with an `action` parameter. A student who reads the source will ask | https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools | Add: "Anthropic advises to join related actions into one tool, because fewer tools are easier to choose from. Do that among read tools, or among write tools. Do not mix the two." |
| 3.66, notes | "if finish_reason is "length", there is no tool call and the text was cut" | The cut can also hit a tool call, and then its JSON is broken | A tool call is written token by token (3.25). RUN: with broken JSON, `labs/agent.py` stops with JSONDecodeError in the line `steps.append(... json.loads(arguments ...))`, although `use_tool` handled the error | "if finish_reason is "length", the reply was cut. The text is not a finished answer, and a tool call can have broken JSON." Repair in `agent.py`: put the `json.loads` for `steps` into a try, and keep the raw text if it fails |
| 3.45 | "Google advises at most 10 to 20 active tools" | Right. The same page now also says what to do above about 20 to 30: let the model search the tools | https://aistudio.google.com/docs/function-calling | see missing idea 1 |
| 3.108, notes | "260 set-ups ... December 2025" | 260, +80.8% and -70.0% are in the present abstract, version 3 of 8 April 2026. The first version is from December 2025. Doubt: I remember 180 set-ups in version 1, not checked | https://arxiv.org/abs/2512.08296 | "Source: Kim and others, Towards a Science of Scaling Agent Systems, December 2025, version of April 2026." |

## 3. Missing ideas

1. **Tool search.** With many tools, the model gets a search tool first and loads only the schemas that it needs. OpenAI, Google and Anthropic all document it now. Slide 3.45, notes, after "which is called routing": "Many services now also offer **tool search**: the model looks for a tool by its description, and only then its schema is loaded." Sources: https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool · https://developers.openai.com/api/docs/guides/function-calling · https://aistudio.google.com/docs/function-calling
2. **Tool results are text from strangers too.** Slide 3.99 speaks only about descriptions. Add to its notes: "The same trick works in a tool **result**: a web page, an email or a file that a tool reads can hold instructions. We attack this tomorrow." Source: the warning on https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls
3. **A time limit and a size limit for each tool.** `use_tool` in 3.26 catches a function that fails, but not one that hangs or returns 50 pages. Add to the notes of 3.26: "A real tool also needs a time limit, and a maximum length for its result, because the result goes into every later request." Source: the MCP tools page, "Implement timeouts for tool calls".
4. **The model writes a program that calls the tools** (programmatic tool calling). Python loops over the calls, and only the final result enters the window. It is the general form of 3.77. Add to its notes: "Some services go one step further: the model writes a small program that calls your tools in a loop, in a protected place, and it reads only the result." Source: https://platform.claude.com/docs/en/agents-and-tools/tool-use/programmatic-tool-calling

## 4. Recalculated or checked, and right

- **Prices and tokens:** 3.10 (3.42, 3.47, 3.51) · 3.24 (1,675; $0.00050; $0.00027; $0.77; $0.28 for 1,000 thank-yous) · 3.45 (2,173; 60 for each tool; $0.16; $0.82; factor 5) · 3.60 ($1.136; $0.378; $0.063; $0.225; $1.51; $0.29; factor 5.3; 18 times the tokens) · 3.68 (7,792; 4.3; $0.0023; 5,700 and 17,150 in the notes) · 3.70 (17,674; $0.006; 28,800; 230.4 million; $69) · 3.107 · 3.110 ($1.65 and $9.00 too) · 3.111 (4,157). Prices $0.30 and $2.50 for gemini-3.5-flash-lite are on https://aistudio.google.com/docs/pricing today.
- **Probabilities:** 3.54 (0.972 and 0.352) · 3.72 (0.90, 0.86, 0.77, 0.60, 0.35, 99.5%) · 3.73 (0.74, 0.77, 0.90, 0.988, 0.89) · 3.76 (0.17) · 3.115 (0.73).
- **Against `content/lab-results.md`:** 3.06, 3.07, 3.08, 3.09, 3.21 (error text), 3.22, 3.23, 3.25, 3.32, 3.38, 3.43, 3.45, 3.54, 3.56, 3.59, 3.60, 3.77, 3.79, 3.99, 3.114, 3.117. The numbers agree.
- **Against the saved files:** all eight rows of 3.76 and who says "need"; the table of 3.74; the six green pairs and four rings of 3.75; 3.65; the right side of 3.36; 3.111; 3.43 (ten "fully committed", ten graduation, four delay, one financial aid, 25 to 32 words); GPA 1.6 of D-003; seats of SWE 363, COE 292 and PHYS 101; 28 students in section 02; 27 of 30 forms right.
- **Code:** 3.26 with a wrong name, a missing field, broken JSON and a failing function · 3.42 · the date and the 31st of February in 3.33 · the server of 3.93 (on another port) · `list_tools`, `call_tool`, the ValidationError without `json.loads` · the ModuleNotFoundError for `mcp.server.fastmcp`.
- **MCP:** version 2026-07-28, before it 2025-11-25; stateless, no opening exchange and no session; stdio and Streamable HTTP; tools for the model; each client talks to exactly one server; servers should not see the whole conversation; annotations such as "read only" are not proof; `port` moved to `run()`; mcp 2.0.0 was uploaded to PyPI on 28 July 2026, the same day; the separate package `fastmcp` is alive (4.2.11, 22 December 2026); MCP belongs to the Agentic AI Foundation under the Linux Foundation since December 2025.
- **Other sources:** OpenAI five steps, fewer than 20 functions, intern test, `parallel_tool_calls` · Anthropic at least 3 to 4 sentences, and a 400 error for forced tool calls on the large new models · Google 10 to 20 tools · Anthropic workflow and agent, gate, sectioning and voting, stopping conditions, compounding errors, 19 December 2024 · multi-agent 4 times, 15 times, 90.2%, 13 June 2025 · Huang and others, Table 3 (95.5, 91.5, 89.0; 1, 3, 5 calls) · MCPTox, 20 models, 72.8% · postmark-mcp, 15 clean versions, The Register of 29 September 2025 · skills, about 100 tokens, three levels · OpenAI handoffs, whole history and `transfer_to_...`.

## 5. Not checked, or no record

- **Results on the slides that are in no results file:** 3.36, left side (ICS 415, 485, SWE 415, ICS 474, six requests) · 3.37, the whole chain of hints · 3.35, "a plain A in 2 of 4" and "the fourth try failed for another reason" (the file has only A- in 1 of 4 and 4 of 4) · 3.78 notes, "three of the eight plans had only two lines". They can be true. Add them to `content/lab-results.md` if the runs exist, or say "from memory" in the notes.
- **3.68 notes, "short prompts like ours are not cached":** probable. Google's caching page gives 4,096 tokens for the Gemini 3 models that it lists, but it does not list 3.5 Flash-Lite. The price page says that this model has implicit caching.
- **3.21, thought signatures:** Google's page has a new form and no longer describes the error 400. The error text on the slide is our own recorded result, so it stands for our address.
- **Not opened:** Plan-and-Solve, ReAct, Reflexion, τ-bench, Cognition, OWASP, Stripe, AWS, Invariant Labs, the LangChain page, and the dates October and December 2025 for skills. I know of nothing that contradicts the slides.
- No model was called, so no measurement was repeated.
