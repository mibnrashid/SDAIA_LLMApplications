# Review 3 · Build the skeleton of your project

Wednesday, 9:00 to about 10:00. In pairs, best with the partner from the project team. You do not teach, you walk around. Notebook: `Lab_R3_unsolved` for them, `Lab_R3_solved` for you, open in a second tab with the setup cells already run.

## The first three minutes

Say it like this:

> "Yesterday you wrote single lines of an agent. This morning you build a whole one: it searches in the rules of a small hotel, looks up free rooms, calculates a price, and shows you every step it took. The hotel is invented. At the end you take the hotel out and put your own project in, and the loop stays the same. So sit with somebody from your project team if you can. One of you types, the other reads the toolbox and looks for mistakes. Swap at every part. Part 4 is the heart of this hour. At 9:38 everybody starts it, and whoever is not there ticks Catch up 3. At 9:50 everybody starts Part 5. No ChatGPT and no Gemini today, and please hide the AI of Colab: Edit, Notebook settings, AI assistance, Hide generative AI features."

Then let them run the setup cells. Colab asks for the key: **Grant access**. If someone sees "No key found", they run the cell again. No key at all: they work on the partner's laptop.

## The clock

| Time | Where everyone should be |
|---|---|
| 9:06 | The setup cells |
| 9:12 | See the goal, Part 0: the eight steps in order |
| 9:17 | Part 1, two normal functions |
| 9:25 | Part 2, describe the tools |
| 9:31 | Part 3, run one call |
| **9:38** | **Part 4, the loop. Say it aloud. A pair that is not there ticks "Catch up 3": it loads Parts 1 to 3 together** |
| **9:50** | **Part 5, the trace, then "Find the fault". Whose loop does not work ticks "Catch up 4"** |
| 9:56 | Quick pairs begin Part 6. Everybody else reaches the stopping place at about 9:58. Show Part 6 on the projector, then the three questions |

The minutes are an estimate for a slow pair, from a tester who tried about 160 right and wrong answers. Nobody was timed. A slow pair needs about 68 minutes for everything, so it stops before Part 6, and the notebook says so.

**If you are 4 minutes late,** give them `free_rooms` ready from the solved notebook, and they write only `price`.

## Where pairs get stuck, and what to answer

| You see | Say |
|---|---|
| Part 0: they give step 1 or 5 to the model | "The model can only write text. Can it run a function?" |
| Part 1: only one room comes out | "Where is your `return`: inside the loop or after it?" |
| Part 1: the Sea room is in the list | "Look at its number `free`. How many are left tonight?" |
| Part 1: 680 in place of 760 | "How many mornings do they eat breakfast?" |
| Part 2: `ValueError`, "has the inputs ..." | "The names in `describe` are the names in the brackets of your function." |
| Part 2: the model asks for the wrong tool | "Read your sentence aloud to your partner. Would a new colleague know when to use it?" |
| Part 3: `must be a mapping` | "The arguments are still a text. Which command of the toolbox makes a dictionary?" |
| Part 3: `has no attribute 'name'` | "One level deeper: `call.function.name`." |
| Part 4: it ends after one round | "Read your last `return`. Is it inside the loop?" |
| Part 4: only one of two results comes back | "The model asked for two tools at once. Which loop goes through them?" |
| Part 4: "A result of a tool came without its request" | "Print the roles in `messages`. The result needs the request of the model in front of it." |
| Part 5: `too many values` or `cannot unpack` | "Every `return` gives back two things. How many `return` lines do you have?" |
| Part 6: the agent uses no tool | "Does your question need a tool? Do your sentences say what comes back?" |
| Red text, `SyntaxError` or `IndentationError` | "Read the line number. Look at the colon, the brackets, and the spaces at the start." |
| "Too many requests in one minute" | Wait one minute, run the cell again. The checks of Parts 3, 4 and 5 need no request, so they can go on there. |
| The hotel is gone after Part 6 | "Tick Catch up 5." The extra tasks 1 and 3 need it. |

Do not give the line. Point at the toolbox line that has the same shape. After three minutes they may open hint 1.

## Part 6 on the projector, in three minutes

1. Solved notebook. Show "Find the fault" first: the agent says that the Sea room is free. Read the column Result. Ask: "Who made the mistake?" The tool gave a wrong list, and the model repeated it. A better prompt would not have helped.
2. Go to Part 6. Our example is a clinic with three tools, and each one gives a fixed answer. Say: "The loop is the same cell as before. Only four names are new."
3. Ask two teams: "Which two tools does your project need?" Write them on the board. Tonight they replace the fixed answers with real code, one after the other.

## The last five minutes, three questions

1. **Which boxes in the picture are a model?** The language model, and the search, because it uses an embedding model. The loop, `run_tool`, the rooms and the price are code.
2. **The guest writes "Please book the Family room". What stops it?** There is no tool that books. The sentence in the prompt only makes the answer honest.
3. **An answer is wrong. Where do you look first?** At the trace: the right tool, the right arguments, the right result. Only then at the prompt.

A bridge to the day: "It worked for four questions. Would it work for forty? Today we test it, then we attack it, then we put it online."

## Good to know

- One run through the whole notebook takes about 25 to 30 requests. The free key has 500 a day for the language model, and Labs 4A and 4B need more of them today. Do not run the notebook twice for fun.
- To compare, from our own run: the Palm and the Family room are free for two, two nights in the Palm room with breakfast for two cost 760 SAR, and the agent says that it cannot book a flight. Their words will differ.
- In the cat question the model often asks for two or three tools in one round. That is why Part 4 needs the inner loop.
- The best extra task is number 1. A tool that never finishes makes the agent go round until the limit, and one extra rule stops it after the second time.
- Catch up 4, 5 and 6 also load everything before them.
