# Review 2 · Build a small RAG app

Tuesday, 9:00 to about 10:00. In pairs. You do not teach, you walk around. Notebook: `Lab_R2_unsolved` for them, `Lab_R2_solved` for you, open in a second tab with the setup cells already run.

## The first three minutes

Say it like this:

> "Yesterday the frame of each notebook was ready and you wrote single lines. This morning you build the whole way yourselves: from a page of rules to an answer with its source. The page is from a gym, and the gym is invented, so the model cannot know it. You work in twos. One of you types, the other reads the toolbox and looks for mistakes. Swap at every part. The toolbox shows each command with another example, so read it first and then change it. Part 5 is the heart of this hour. At 9:38 everybody starts it, and whoever is not there ticks Catch up 4. No ChatGPT and no Gemini today, and please hide the AI of Colab: Edit, Notebook settings, AI assistance, Hide generative AI features."

Then let them run the setup cells. Colab asks for the key: **Grant access**. If someone sees "No key found", they run the cell again. No key at all: they work on the partner's laptop.

## The clock

| Time | Where everyone should be |
|---|---|
| 9:06 | Part 0, the eight steps in order |
| 9:10 | Part 1, cut the page |
| 9:16 | Part 2, vectors |
| 9:21 | Part 3, cosine |
| 9:30 | Part 4, search |
| **9:38** | **Part 5. Say it aloud. A pair that is not there ticks "Catch up 4": it loads Parts 1 to 4 together** |
| 9:51 | Quick pairs: Part 6. The others are still in Part 5, and that is fine |
| 9:55 | Part 6 on the projector, then look back together |

The minutes are an estimate for a slow pair. Nobody was timed. If the room is late, give up Part 3 and not Part 5: they worked out cosine by hand yesterday.

## Where pairs get stuck, and what to answer

| You see | Say |
|---|---|
| Part 0: the check says "only after you cut the page", and they are sure they did it | "You wrote the place of each step. We need the step itself: which number comes first?" |
| Part 1: only one chunk comes out | "Where is your `return`: inside the loop or after it?" |
| Part 1: 13 chunks | "Look at the printed list. One line is empty. Which line of the toolbox keeps only full pieces?" |
| Part 2: `embed` gives back one vector | "`data[0]` is the first one only. How did the toolbox go through a whole list of words?" |
| Part 3: the result is 24 | "That is the dot product. What are the two lengths for?" |
| Part 3: 24 again, although they divide | "Python goes from left to right. Put brackets around the two lengths." |
| Part 4: `can't multiply sequence` | "Print `embed([question])`. It is a list with one vector inside. How do you take it out?" |
| Part 4: rules 1, 2, 3 come first | "You did not sort." |
| Part 5: `GYM: None` after each answer | "The toolbox prints. A function gives something back. Which word?" |
| Part 5: it always says "I cannot find this" | "Print `messages`. Do you see the rules, or the word `rules` in curly brackets?" The `f` before the quotes is missing. |
| Part 5: it answers about the pool | "Read your instructions aloud. Do they say what to do when the answer is not there?" |
| Part 6b: a refusal and a card together | "Your second `if` begins a new question. `elif` belongs to the first one." |
| Red text, `SyntaxError` or `IndentationError` | "Read the line number. Look at the colon, the brackets, and the spaces at the start." |
| "Too many requests in one minute" | Wait one minute, run the cell again. |

Do not give the line. Point at the toolbox line that has the same shape. After three minutes they may open hint 1.

## Part 6 on the projector, in three minutes

1. Solved notebook, 6a. Run the cell with the three wrong answers. Ask: "Which of these can Python find?" The first card says that rule 44 is undefined. The second names a rule about photos. The third looks right, and the price is wrong: 300 in place of 30.
2. Run 6b. The first two become a polite refusal, because their rules were never sent. Say: "The check is one line, `a.rule not in sent`."
3. The third one still gets through. Ask: "Who can find it?" The member can, because the original rule stands under the answer.

We wrote the three wrong answers ourselves. With twelve short rules the model rarely makes these mistakes.

## The last five minutes, three questions

1. **Which boxes in the picture are a model?** Three of them: the vectors of the chunks, the vector of the question, and the answer. The rest is code you can read and test.
2. **The gym opens a pool and adds rule 13. What must run again?** `cut` and `embed`, for the page. The model and the prompt stay as they are.
3. **The right rule is not among the best three. Can a better prompt repair the answer?** No. The model never sees the rule, so the search comes first.

A bridge to the day: "Your app reads. It cannot look up a free seat, and it cannot do anything. Today it gets tools."

## Good to know

- One run through the whole notebook takes about 25 requests, most of them for embeddings. The free key has 500 a day for the language model.
- To compare, from our own run: the brother may come as a guest (rule 3), the three weeks are rule 4, the bag is rule 6, and for the pool the app says that it cannot find it. Their words will differ.
- The best extra task is number 1. The gym closes earlier, the page changes, and the old answer comes back until `chunks` and `vectors` are made again.
- Catch up 5 and 6 also load everything before them.
