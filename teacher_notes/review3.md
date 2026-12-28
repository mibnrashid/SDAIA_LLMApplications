# Review 3 · Build the skeleton of your project

Wednesday, 9:00 to about 10:00. In pairs, best with the partner from the project team. You do not teach, you walk around. Notebook: `Lab_R3_unsolved` for them, `Lab_R3_solved` for you, open in a second tab with the setup cells already run.

## The first three minutes

Say it like this:

> "Yesterday you met tools and the loop. This morning you put a whole agent together: it searches in the rules of a small hotel, looks up free rooms, calculates a price, and shows you every step it took. The hotel is invented. The Python is there already. You write what the model reads, you set the limit, and you repair two bad tools. At the end you take the hotel out and put your own project in, and the loop stays the same. So sit with somebody from your project team if you can. One of you types, the other reads the toolbox and looks for mistakes. Swap at every part. At 9:29 everybody starts Part 4, and whoever is not there ticks Catch up 2. At 9:46 everybody starts Part 6, your own project. No ChatGPT and no Gemini today, and please hide the AI of Colab: Edit, Notebook settings, AI assistance, Hide generative AI features."

Then let them run the setup cells. Colab asks for the key: **Grant access**. If someone sees "No key found", they run the cell again. No key at all: they work on the partner's laptop.

## What they write

| Part | Their lines |
|---|---|
| 0 | the order of the eight steps |
| 1 | nothing, they read two functions |
| 2 | three descriptions, and a short text for each input |
| 3 | nothing, they predict what comes back |
| 4 | three sentences of the system message, and `LIMIT` |
| 5 | who made the mistake, two texts for a bad tool, one good error sentence |
| 6 | seven texts and a question about their own project |

Everything else is given: `free_rooms`, `price`, `run_tool` with its `try`, and the loop. If a pair asks about that Python, say in one sentence what it does, and go on.

## The clock

| Time | Where everyone should be |
|---|---|
| 9:06 | See the goal, Part 0: the eight steps in order |
| 9:12 | Part 1, two normal functions |
| 9:14 | Part 2, describe the tools |
| 9:25 | Part 3, run one call |
| **9:29** | **Part 4, the loop and its limit. A pair that is not there ticks "Catch up 2"** |
| 9:37 | Part 5, read the trace, repair the tool |
| **9:46** | **Part 6, their own project. Say it aloud. Everybody should do this part** |
| 9:56 | Look back together |

The minutes are an estimate. Nobody was timed. Expect that some pairs are still in Part 2 at 9:29. One tick on Catch up 2, and they lose nothing for Part 4. **At 9:46 nobody finishes 5c.** Show it on the projector in the look back, and keep Part 6.

## Where pairs get stuck, and what to answer

| You see | Say |
|---|---|
| Part 0: they give step 1 or 5 to the model | "The model can only write text. Can it run a function?" |
| Part 2: `ValueError`, "has the inputs ..." | "The names in `describe` are the names in the brackets of the function. Did you change one?" |
| Part 2: the model asks for the wrong tool | "Read your sentence aloud to your partner. Would a new colleague know when to use it?" |
| The third question costs 1620 and not 1140 | "Read the Arguments. What did the model write for breakfasts? Meals, or people?" |
| Part 4: "I could not finish this" | "Read the column Step. How many rounds were there, and what was still missing?" |
| Part 4: LIMIT = 50 | "A tool hangs, and the agent asks again and again. Who pays for the 50 rounds?" |
| Part 5a: they say that the model made the mistake | "Read the column Result. What did the tool say about the Sea room?" |
| Part 5b: the new text changes nothing | "Does your sentence say which rooms? Does the second text say what the number means?" |
| Part 6: the agent uses only one tool | "Does your question have two wishes? Which tool answers which one?" |
| Red text, `SyntaxError` | "Read the line number. Is there a quote or a comma missing at the end of a text?" |
| "Too many requests in one minute" | Wait one minute, run the cell again. |

Do not give the line. Point at the toolbox line that has the same shape. After three minutes they may open hint 1.

## Part 5: what happened with our hotel

We ran both repairs six times on 28 December.

| Case | With the bad tool | After the repair |
|---|---|---|
| `lookup`, "Looks something up." | 2 to 6 tool calls. It never answered the question, and three times it reached the limit | one call, and the right answer, 6 of 6 |
| The error `E17` | 1 to 6 tool calls. It read "E17" to the guest, or it reached the limit | one call, and it named the three rooms, 6 of 6 |

The code of the tool was the same before and after. Say this sentence to the room: "The model could not read the code. It could only read your sentence."

## Part 6 on the projector, in three minutes

1. Solved notebook. Our example is a clinic with two tools, and each one gives a fixed answer. Say: "The loop is the same cell as before. Only the texts are new."
2. Read our question aloud: "Can I drink coffee before my blood test, and when is Dr. Huda free?" Ask: "Which half needs a document, and which half needs a system?"
3. Ask two teams for their two tools, and write them on the board. Tonight they replace the fixed answers with real code, one after the other.

## The last five minutes, three questions

1. **Which boxes in the picture are a model?** The language model, and the search, because it uses an embedding model. The loop, `run_tool`, the rooms and the price are code.
2. **The guest writes "Please book the Family room". What stops it?** There is no tool that books. The sentence in the prompt only makes the answer honest.
3. **An answer is wrong. Where do you look first?** At the trace: the right tool, the right arguments, the right result. Only then at the prompt.

A bridge to the day: "It worked for four questions. Would it work for forty? Today we test it, then we attack it, then we put it online."

## Good to know

- One run through the whole notebook takes about 40 requests. The free key has 500 a day for the language model, and Labs 4A and 4B need more of them today. Do not run the notebook twice for fun.
- To compare, from our own run: the Palm and the Family room are free for two, the cat question ends with 1200 SAR for the Family room, the three nights in the Palm room with breakfast cost 1140 SAR, and the agent says that it cannot book a flight. Their words will differ.
- In the cat question the model often asks for two tools in the same round. In the trace both lines have the same step.
- The best extra task is number 1. A tool always says "loading, try again". In our run the model gave up by itself after five calls. Only the limit makes sure that it stops.
- Every catch-up cell also loads everything before it.
