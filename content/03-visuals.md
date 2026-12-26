# Visuals (these replace the old activities)

## Musa's note, in his words

> the old way we made them whether in gen ai or cv course it was lame really like no point, we want something like visual changing etc that actually can make the picture of the theory closer to there mind not something far fetched

So: **no games.** No points, timers, teams, best scores, quizzes, card guessing, or stories around the idea. A visual is a picture of the theory itself that changes when you touch it.

## The test

Cover the text. Move one control. If a student can say what changed and why, it works. If they need instructions, or they are thinking about winning, start again.

## Rules

- One idea, one to three controls, and an effect visible at once (under 200 ms).
- It shows the **real mechanism**: the numbers are calculated in the page by the same rule the slide teaches, or come from a file made by running the real thing. If numbers are made up for easy arithmetic, a small line says "example scores".
- The control changes something the slide just named. Same words as the slide.
- It has a before and an after, so the teacher can go back and forth while talking.
- Things **move** from the old state to the new one, so the eye follows. Respect reduced motion.
- One sentence under the picture says what you are looking at now. It changes with the picture.
- Readable from the back of the room: text at least 17 px inside a 1100-wide drawing.
- Works offline, by keyboard, and with a projector's washed-out colours. Never colour alone.
- Shown inside a slide (`Type: live`) and also as its own page. `?embed` hides the header.
- Save one still picture per visual to `visuals/still/<name>.png` for the PDF, in its most telling state.

**The standard is `visuals/next-token.html`.** Read it first and match its quality and structure (`assets/visual.css`). Build fewer if needed, but none below it.

## The list

| Day | File | What you see | What you change | What becomes clear |
|---|---|---|---|---|
| 1 | `next-token` ✅ done | Bars for five next words, and dots for real picks | Temperature; pick 1 or 20 | Temperature reshapes odds; same input, different output |
| 1 | `tokens` | One sentence cut into coloured pieces, English above, Arabic below, with a count and a cost | Choose a sentence | Text is billed in pieces, and languages differ. Precompute the splits with a real tokenizer and say which one |
| 1 | `schema-gate` | A student message on the left, a form in the middle, a gate on the right. Fields fly into place; a bad one stops at the gate, turns red and shows its error; the repaired one passes | Choose a message; loosen or tighten a rule | What a schema catches, and what it cannot (a valid but wrong number goes through) |
| 2 | `context-window` | A tall box filling with blocks sized by tokens: instructions, history, documents, question | Add a turn, add documents, switch between "drop oldest" and "summarise" | Why it forgets, and what each strategy loses. The dropped block that held the course name falls out visibly |
| 2 | `chunker` | A real rule file with cut lines through it. The rule and its exception are marked | Chunk size, overlap, cut by size or by heading | A cut between a rule and its exception makes a wrong answer |
| 2 | `meaning-map` | The rule sections as points; a question lands among them and lines go to its nearest three | Choose a question, in English or Arabic; switch keyword and meaning | Near means similar; where keyword search misses. Use real embeddings reduced to 2D, and draw neighbours by the **real** similarity, with a line saying the map is flattened |
| 2 | `rank-merge` | Two ranked lists slide together into one, with the sum next to each item | Choose a question | How two lists become one, and why the steady result wins |
| 2 | `refuse-line` | Dots for answerable and unanswerable questions along the search score, and one vertical line | Drag the line | The two mistakes trade against each other; there is no perfect line. Use real scores from Lab 2B |
| 3 | `tool-call` | Four lanes: student, app, model, tool. The real message travels between them and opens to show its JSON | Next and back; switch to "tool fails" | The model never runs the tool |
| 3 | `agent-loop` | The growing list of messages beside the loop think, act, look | Step; remove a tool; change the step limit | Every step makes the context longer; without a limit it can go in circles. Replay a real trace from Lab 3A |
| 3 | `mcp-wiring` | Apps on the left, tools on the right, wires between | Add an app, add a tool, switch MCP on | 3 × 5 = 15 wires become 3 + 5 = 8 |
| 4 | `before-after` | A grid of test cases, green or red, in groups | Switch between version A and B | The total goes up while one group gets worse. Real results from Lab 4A |
| 4 | `one-stream` | System text, user text and a document poured into one line of tokens; the hidden instruction glows | Turn on each defence: marks, permissions, approval | Marks alone do not stop it. The permission check in code does |
| 4 | `request-timeline` | One request as a bar: search, waiting, writing | Streaming, cache, smaller model, shorter answer | Which change saves time and which only feels faster |

If a real result is not available yet, build the visual with clearly labelled example data and leave a line in `content/BLOCKERS.md`.
