# Review 2 · Build a small RAG app

Tuesday, 9:00 to about 10:00. In pairs. You do not teach, you walk around. Notebook: `Lab_R2_unsolved` for them, `Lab_R2_solved` for you, open in a second tab with the setup cells already run.

## The first three minutes

Say it like this:

> "Yesterday you saw the pieces of RAG in the slides. This morning you build with them for the first time: from a page of rules to an answer with its source. The page is from a gym, and the gym is invented, so the model cannot know it. The Python is there already. You make the decisions that make a RAG app good or bad: where to cut, how many chunks, what the prompt says, and when the app says no. That is about 15 lines. You work in twos. One of you types, the other reads the toolbox and looks for mistakes. Swap at every part. At 9:33 everybody starts Part 5, and whoever is not there ticks Catch up 4. No ChatGPT and no Gemini today, and please hide the AI of Colab: Edit, Notebook settings, AI assistance, Hide generative AI features."

Then let them run the setup cells. Colab asks for the key: **Grant access**. If someone sees "No key found", they run the cell again. No key at all: they work on the partner's laptop.

## What they write

| Part | Their lines |
|---|---|
| 0 | the order of the eight steps |
| 1 | the mark where the page is cut |
| 2 | the request for the vectors, and the vectors of the chunks |
| 3 | the same page with a bad cut, and its vectors |
| 4 | the number `K` |
| 5 | three sentences of the prompt, three fields of the form, the text with rules and question, the request |
| 6 | the refusal line |

Everything else is given: `cut`, `cosine`, `search`, the sorting, the loops, the cards. If a pair asks about that Python, say in one sentence what the function does, and go on.

## The clock

| Time | Where everyone should be |
|---|---|
| 9:06 | Part 0, the eight steps in order |
| 9:11 | Part 1, where to cut |
| 9:15 | Part 2, vectors |
| 9:21 | Part 3, good chunks and bad chunks |
| 9:28 | Part 4, how many chunks |
| **9:33** | **Part 5. Say it aloud. A pair that is not there ticks "Catch up 4": it loads Parts 1 to 4 together** |
| 9:46 | Part 6a, the refusal line |
| 9:52 | 6b and 6c with you on the projector. Quick pairs do them alone |
| 9:56 | Look back together |

The minutes are an estimate. Nobody was timed. Expect that some pairs are still in Part 3 or 4 at 9:33. That is fine: one tick on Catch up 4, and they lose nothing for Part 5. Part 5 has the most lines, so give it the full 13 minutes. **If you are late,** stop after 6a.

## Where pairs get stuck, and what to answer

| You see | Say |
|---|---|
| `(one of your lines is still missing)` | "Look for the word TODO in your cells. Which one is left?" |
| Part 1: 24 chunks | "Read the second chunk aloud. Which rule is it?" |
| Part 2: 1 vector in place of 3 | "Did you send the word texts, or the list `texts`? Look at the quotes." |
| Part 3: "the bad ones also found the right rule" | "Yes, for the brother. Now read only that chunk. What is the number of the rule?" |
| Part 4: K = 12 | "Right for a gym. What does it cost with ten thousand pages?" |
| Part 5: the rules do not reach the model | "Is there an `f` in front of the quotes?" |
| Part 5: it answers about the pool | "Read your prompt aloud. Does it say what to do when the answer is not there?" |
| Part 6: they want to stop all five questions | "Try 0.73. Who goes home without an answer now?" |
| Red text, `SyntaxError` or `IndentationError` | "Read the line number. Look at the quotes, the colon, and the spaces at the start." |
| "Too many requests in one minute" | Wait one minute, run the cell again. |

Do not give the line. Point at the toolbox line that has the same shape. After three minutes they may open hint 1.

## What happened with our gym

- **Bad chunks.** For "My daughter is 11. Can she lift weights?" the bad cut finds only the heading "Rule 11: Children", without the rule. For the brother it finds the right text, and the number of the rule is gone, so there is no source.
- **How many.** "Can I bring a friend on Friday morning?" needs rule 3 and rule 1. Rule 1 comes only in fifth place. With 3 chunks our app said yes and forgot that the gym opens at 14:00 on Friday.
- **The refusal line.** Good questions have 0.65 and more. The pool has 0.60 and the sauna 0.61. But "How much is a membership?" has 0.64, and "Is the gym crowded in the evening?" has 0.72, more than most good questions. No line can stop that one. The prompt does it, with `found`.

## Part 6 on the projector, in three minutes

1. Solved notebook, 6b. Let the room predict, then run the cell with the three wrong answers. Ask: "Which of these can Python find?" The first card says that rule 44 is undefined. The second names a rule about weights. The third looks right, and the price is wrong: 300 in place of 30.
2. Run the next cell. The first two become a polite refusal, because their rules were never sent.
3. The third one still gets through. Ask: "Who can find it?" The member can, because the original rule stands under the answer.
4. Run 6c. For each of the three questions, ask which gate decided: the line for the pool, the prompt for the crowded gym, and none for the friend.

We wrote the three wrong answers ourselves. With twelve short rules the model rarely makes these mistakes.

## The last five minutes, three questions

1. **Which boxes in the picture are a model?** Three of them: the vectors of the chunks, the vector of the question, and the answer. The rest is code you can read and test.
2. **The gym opens a pool and adds rule 13. What must run again?** Cutting and embedding, for the page. The model and the prompt stay as they are.
3. **The right rule is not among the chunks that you send. Can a better prompt repair the answer?** No. The model never sees the rule, so the search comes first.

A bridge to the day: "Your app reads. It cannot look up a free seat, and it cannot do anything. Today it gets tools."

## Good to know

- One run through the whole notebook takes about 60 requests, most of them for embeddings. The free key has 500 a day for the language model, and only about 15 of these requests go there.
- To compare, from our own run: the brother may come as a guest (rule 3), the three weeks are rule 4, the bag is rule 6, and for the pool `found` is false. Their words will differ.
- The best extra task is number 3. The search is right and the source is right, and in one of our tests the small model still wrote that 15 is at least 16. In the saved run its answers are right. No gate finds such a mistake.
- Every catch-up cell also loads everything before it.
