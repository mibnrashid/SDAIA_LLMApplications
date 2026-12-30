# Outline: Building Applications on Large Language Models

SDAIA Academy · Sun 27 – Thu 31 December 2026 · Instructor: Musa Ibn Rashid

Approved by Musa on 26 Dec 2026. Slides expand these bullets; they do not replace them. Each bullet is about one to three slides.

**The story in one line:** a model is fluent but unreliable, so each day adds what it is missing.

| Day | Title | The model's problem | What we add |
|---|---|---|---|
| 1 | Talk to the model | Fluent, but unpredictable | The right model, a prompt that holds, output with a fixed shape |
| 2 | Give it knowledge | It does not know your documents and forgets the last message | Context, memory, search, citations |
| 3 | Give it tools | It can only write text | Tools, workflows, agents, MCP |
| 4 | Prove it, protect it, ship it | It worked once on your laptop | Tests, attacks and defences, cost, a running app |
| 5 | Show it | | Exam, project time, presentations |

**The running case:** an adviser for KFUPM students. It answers from the real rules, calculates a GPA, checks seats, writes a petition for approval, and refuses to show someone else's grades. The rules are real and rewritten in our words; students and seats are invented. Data and its limits: `data/kfupm/README.md`.

Use the case for the thread and the labs. Use **other** examples too (a clinic, a shop, a bank, a travel desk), so nobody thinks this only works for universities.

Tags: **[F]** everyone can follow · **[C]** the climb · **[T]** hard for the strongest student · **[LIVE]** has a moving visual, see `03-visuals.md`.

---

## Day 1 · Talk to the model (about 105 slides)

Opening (about 10): title, about me, introductions, pre-test, what the course is, five days as one story, today's acts, goals, project, grading.

### Act 1 · What are we building? [F] (~10)
- Generative AI, LLM, LLM application, RAG, agentic AI: five names people mix up. Draw them inside each other, then give one example product for each.
- What an LLM application is: normal software with one unusual part inside.
- A demo and a product: what the demo hides (wrong answers, cost, slow replies, attacks, change).
- Meet the case: five student messages and what each one needs.
- The map of the week: which day fixes which problem.

### Act 2 · How an LLM works [F→C] (~18)
- One job: predict the next token, then do it again.
- Tokens: not words. Show real splits. The same sentence in Arabic and English, counted.
- **[LIVE] next-token:** scores, odds, temperature. Worked: scores 2, 1, 0 give 67%, 24%, 9% at temperature 1, 87%, 12%, 2% at 0.5, and 51%, 31%, 19% at 2.
- Trained once, then frozen: training data, cutoff date, why it does not know today's seats.
- Hallucination: the same mechanism as a right answer. Nothing in the loop checks the truth.
- The context window: everything the model can see, and nothing else.
- What it is good at, what it is bad at (exact arithmetic, counting, fresh facts, your private data).

### Act 3 · Choosing a model [C] (~14)
- Closed model behind an API, open model you can download: control, cost, privacy, effort.
- Size, speed, price, context: you cannot have all four.
- Reasoning models: they write hidden steps first. Better on hard problems, slower and dearer on easy ones. The thinking-level setting.
- Reading a price list. Worked: 1,500 tokens in and 300 out at $0.30 and $2.50 per million is $0.0012 a request, $1.20 per 1,000.
- Leaderboards help you make a shortlist. Your own 10 questions make the decision.
- What we use this week and why (`04-labs-and-models.md`). Free tier = Google may use your text, so no private data.

### Act 4 · The first call [F→C] (~14)
- What is sent, what comes back: a request drawn as an envelope.
- Roles: system, user, assistant. Who writes each one.
- The settings: temperature, thinking level, max tokens. What each changes, and which models ignore temperature.
- Why the reply stopped: finished, or cut off.
- The API remembers nothing. Two calls in a row prove it (this opens Day 2).
- Things go wrong: 401, 429, 500, timeout. Wait and retry the ones that can pass next time.
- Keys are passwords: Colab Secrets, never in a notebook.
- **Lab 1A starts here.**

### Act 5 · Prompts that hold [C] (~18)
- A weak prompt and its five different answers.
- The parts: role, task, context, rules, format. Build one prompt up, one part per slide, showing the output each time.
- Separate instructions from data with clear marks.
- Examples in the prompt (few-shot): one good example beats a paragraph. Cover the edge cases, not the easy ones.
- Step by step: when it helps, and why reasoning models need it less.
- "Do not" rules and why "do this instead" works better.
- A prompt is code: a file, a version, a test. Run both versions on the same 10 messages and count.
- What prompting cannot fix: missing knowledge, missing abilities.

### Act 6 · Output your code can use [C→T] (~20)
- Free text breaks software: three answers to the same question, three formats.
- JSON in two slides for people who never saw it.
- A schema: the form the model must fill in. Fields, types, allowed values, optional fields.
- **[LIVE] schema-gate:** a message turns into fields; break a rule and watch it stop at the gate.
- Pydantic: the same form in Python, read line by line.
- Two ways to get it: ask nicely in the prompt, or let the provider enforce it.
- The right shape can still be the wrong answer. `"credits": 18` is valid when the student wrote 21.
- Give the model a way out: `other`, `null`. Without it, it invents.
- Validate, repair, stop: show the model its own error, at most twice, then send it to a person.
- Measuring it: valid rate and correct rate are two numbers. Worked on 30 messages.
- **Lab 1B starts here.**

Close (~4): the day in five lines, quick quiz, tonight's work, tomorrow's problem: "ask it the minimum load at KFUPM: does it know it is 13?".

---

## Day 2 · Give it knowledge (about 105 slides)

Opening (~5): warm-up questions, recap, today's acts and goals.

### Act 1 · It does not know your rules [F] (~10)
- Ask about the minimum load with no documents: confident and wrong.
- Three ways to give it knowledge: paste everything, search first (RAG), fine-tune. What each changes, costs and is for.
- Fine-tuning teaches behaviour, not facts. When it is the right choice.
- When pasting everything is fine: small, stable documents.

### Act 2 · Context engineering [C] (~15)
- Prompt engineering is how you word it. Context engineering is what you put in the window at all.
- What fills the window: instructions, examples, tools, history, documents, the question, room for the answer.
- **[LIVE] context-window:** add turns and documents, watch what is pushed out.
- More is not better: the middle gets lost, old text contradicts new text, cost grows.
- Four moves: write it down outside, select, compress, isolate.
- Order: stable things first, the question last. Why this also makes caching work.

### Act 3 · Memory [C] (~12)
- The model has no memory. The chat app sends the whole conversation again each time.
- Worked: 200 new tokens a turn, 10 turns, 11,000 tokens sent in total.
- Keep the last turns, summarise the rest, keep facts as data (`gpa: 3.4`).
- What each one loses. A trimmed chat that forgets the course name.
- Memory between sessions, one store per student, and what you should never store.

### Act 4 · Preparing the documents [C] (~13)
- RAG in one picture: prepare once, answer many times.
- From page to clean text: menus, tables, scanned pages.
- Chunking: cut where the meaning ends. **[LIVE] chunker** on a real rule file.
- Too big, too small, overlap. A rule cut away from its exception.
- What travels with each piece: id, title, source, date.

### Act 5 · Finding the right piece [C→T] (~20)
- Keyword search: strong on course codes and names, blind to other words with the same meaning.
- Embeddings: text as a position. Near means similar. **[LIVE] meaning-map.**
- Cosine similarity, one small worked example.
- Arabic question, English rules: why embeddings can cross languages, and why you must test it.
- Hybrid: merge two ranked lists. Worked with RRF (k = 60): first and fourth place = 0.0320, second and second = 0.0323, so the steady one wins. **[LIVE] rank-merge.**
- Reranking: fetch 20 quickly, reorder carefully, keep 4.
- Rewriting the question: "and in summer?" means nothing alone.

### Act 6 · Is the search any good? [T] (~10)
- Measure search alone, before the model writes a word.
- A test question = question + the section that answers it.
- Hit rate and MRR. Worked: right section at place 1, 3, missing, 2 gives hit@3 = 3/4 and MRR = 0.46.
- Read every miss and name its cause.

### Act 7 · Answers you can trust [T] (~16)
- The grounded prompt: answer only from these sections, cite the id.
- A citation is a claim. Code checks that the id exists and was in the context.
- Saying "I don't know": from the search score, and from the model. **[LIVE] refuse-line.**
- Two kinds of mistake: answering when it should not, refusing when it should not.
- An old page is worse than no page. The Bulletin still says the minimum is 12; the rule today is 13. The search finds both, and the model quotes the wrong one with a perfect citation.
- The fix is in the data, not the prompt: mark old sections, filter them out, and decide who keeps the documents up to date. When two current sources disagree, show both and send the student to the registrar.

Close (~4).

---

## Day 3 · Give it tools (about 100 slides)

Opening (~5).

### Act 1 · Text and action [F] (~7)
- "Your petition was submitted." Nothing was submitted.
- Four things a tool adds: fresh data, exact calculation, private data, actions.

### Act 2 · Tool calling [C] (~18)
- The model asks. Your code runs. The most misunderstood idea of the week.
- The four steps, with the real messages. **[LIVE] tool-call:** step through them.
- Reading a tool call field by field.
- The model may ask for no tool, one, or several.
- Doing it by hand once in code, line by line.
- Keep the model's whole turn when you answer it (some models attach a signature and return an error without it).

### Act 3 · Designing good tools [C→T] (~15)
- The description is a prompt. Bad name, wrong tool.
- Narrow inputs, clear units, allowed values.
- Check the arguments: right type, and allowed for this student.
- Errors that help: "no course SWE 999, did you mean SWE 363?"
- Read tools and write tools. Prepare, show, approve, then do.
- Never trust an id the model wrote. The logged-in student comes from your app.
- Too many tools confuse the choice.

### Act 4 · Workflows [C] (~12)
- Chain, route, run in parallel, write then check. One picture and one real product each.
- Routing the five student messages.
- Why most products need a workflow, not an agent.

### Act 5 · Agents [T] (~18)
- The loop: reason, act, observe, repeat (ReAct). **[LIVE] agent-loop** on a question that needs three tools.
- Stopping: finished, step limit, money limit, repeated action.
- Small errors grow: 95% per step is 60% after ten steps.
- Reading a trace: find the step where it went wrong.
- RAG as a tool: the agent decides when to search.
- Workflow or agent? The questions to ask, and six cases to decide.

### Act 6 · MCP [T] (~12)
- 3 apps and 5 tools: 15 connections, or 8 pieces. **[LIVE] mcp-wiring.**
- Host, client, server. What a server offers: tools, resources, prompts.
- One call, step by step. There is no AI inside MCP.
- The server in code: `MCPServer` and `@mcp.tool()`.
- Local and remote servers. When plain functions are enough.
- The risk: someone else's server writes text your model will read.

### Act 7 · Larger systems [C] (~8)
- Several agents: splitting context, and what it costs. When one agent is better.
- Skills: instructions loaded only when needed.
- Frameworks: what they save you, what they hide. One comparison slide.

Close (~5).

---

## Day 4 · Prove it, protect it, ship it (about 100 slides)

Opening (~5).

### Act 1 · Does it work? [C] (~18)
- "It looked right" is not a test. The same question, five runs.
- A test case: input, what must be true, how to check. Start with 20 real ones.
- Checks with code first: valid, right field, right citation, right tool, refused.
- Compare before and after one change, same cases. Fix one, break two.
- Score by group: answerable, outdated rule nearby, unanswerable, Arabic. **[LIVE] before-after.**
- Failures become new cases.

### Act 2 · When code cannot judge [T] (~10)
- A model as grader: one question, yes or no, with a reason.
- Check the grader against people first. Worked: 30 answers, 26 agree.
- Graders like long answers and their own style.
- Judging agents: right result, right tools, reasonable number of steps. Run it several times.

### Act 3 · Attacks [C→T] (~14)
- Instructions and data arrive as one stream of text. **[LIVE] one-stream.**
- Direct injection: the user types it.
- Indirect injection: it is waiting inside a document. The poisoned page from our own data folder.
- What it can cost: leaked records, wrong promises, actions nobody asked for.
- The dangerous mix: private data + text from strangers + a way to send things out.

### Act 4 · Defences [T] (~14)
- No prompt stops this. Limit what a fooled model can do.
- Permissions in code, checks on the way in and out, approval for actions, separating read from act.
- Personal data: do not send it, do not log it.
- Test the defence, and test that honest users still get through.

### Act 5 · Cost and speed [C] (~14)
- Where the time goes, where the money goes. **[LIVE] request-timeline.**
- Streaming changes the feeling, not the time.
- Caching: the same question, the same beginning of a prompt.
- Small model first, big model when needed.
- Timeout, retry with waiting, second provider.

### Act 6 · Shipping it [C] (~13)
- From notebook to app: what moves where.
- A log line for every request: question, sections, tools, tokens, seconds, result. No personal data.
- A small web app, read line by line.
- What the user should see: it is an AI, its sources, its limits, how to reach a person.
- Watching it after launch. Prompts and models change: rerun the tests.
- The checklist before launch.

Close (~5): the whole week on one picture, tomorrow's exam and presentations.

---

## Day 5 · Show it (41 slides)

| Real time | What |
|---|---|
| 9:00 – 9:20 | Revision: the whole system in seven pictures |
| 9:30 – 10:30 | Theory exam: 30 questions on Days 1 to 3, mostly Days 1 and 2, one hour, closed book, on the site |
| 10:45 – 11:05 | Other ways to build an agent, eight pictures |
| 11:05 – 12:00 | Project session. Musa visits every team; checklist slide on screen |
| 12:00 – 1:00 | Lunch |
| 1:00 – 2:30 | Presentations: about 8 teams × (7 min + 3 min questions) |
| 2:30 – 2:50 | Post-test |
| 2:50 – 3:00 | The week in one picture, where to go next, goodbye |

Slides: revision in pictures, exam rules, other kinds of agents, project checklist, presentation order and rubric, post-test, recap, going further.

---

## What we left out, on purpose

- Training a model from zero, transformer maths, attention formulas.
- Fine-tuning as a lab. We teach when to choose it.
- Agreement statistics (kappa) for graders.
- Automatic prompt optimisation.
- LangGraph-style frameworks beyond one comparison slide.
- Reading scanned pages, except as an extra task in Lab 2A.
