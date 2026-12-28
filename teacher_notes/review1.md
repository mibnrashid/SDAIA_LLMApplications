# Review 1 · Build a small app

Monday, 9:00 to about 10:00. In pairs. You do not teach, you walk around. Notebook: `Lab_R1_unsolved` for them, `Lab_R1_solved` for you, open in a second tab with the setup cells already run.

## The first three minutes

Say it like this:

> "Yesterday you saw every piece of an app, one at a time. This morning you put them together yourselves. In one hour you have an assistant for a café: it chats, it takes an order, and Python works out the bill. The Python is there already. You write about 15 lines, and all of them are about the model: the call, the system message, the roles, the forms, the decision. You work in twos. One of you types, the other reads the toolbox and looks for mistakes. Swap at every part. The toolbox shows the command with another example, so read it first and then change it. No ChatGPT and no Gemini today, and please hide the AI of Colab: Edit, Notebook settings, AI assistance, Hide generative AI features. You will be slower, and you will remember it."

Then let them run the setup cells. Colab asks for the key: **Grant access**. If someone sees "No key found", they run the cell again. No key at all: they work on the partner's laptop.

## What they write

| Part | Their lines |
|---|---|
| 0 | the order of the eight steps |
| 1 | the client, the call |
| 2 | three texts in the system message, the role `system`, the two `append` lines |
| 3 | the three fields of the forms |
| 4 | the field `is_order`, the decision, the `if`, the order form |
| Try to break it | three messages for another pair, one more rule |
| 5 | one rule in the form, made looser |

Everything else is given: `bill`, `fill_form`, the `try`, the loops, the last `handle`. If a pair asks about that Python, say in one sentence what the function does, and go on.

## The clock

| Time | Where everyone should be |
|---|---|
| 9:05 | Part 0, sorting the eight steps |
| 9:10 | Part 1 |
| 9:16 | Part 2, the longest part |
| **9:28** | **Part 3. If a pair is still in Part 2, they open "Catch up 2", tick the box, run it, and go on** |
| 9:37 | Part 4 |
| **9:46** | **Try to break it. Say it aloud, because all pairs change places at the same moment** |
| 9:52 | Part 5: quick pairs alone, the others with you on the projector |
| 9:57 | Look back together |

Slow pairs stop after "Try to break it". They have a working app, and they have tested it. The times are an estimate, no class has tried them yet. A weak pair needs about 14 minutes for Part 2, and would need 69 minutes for everything. So do not wait for them before Part 5.

## Where pairs get stuck, and what to answer

| You see | Say |
|---|---|
| `(one of your lines is still missing)` | "Look for the word TODO in your cells. Which one is left?" |
| Part 1: `name 'geo' is not defined` | "The toolbox calls it `geo`. What is our name for it?" |
| Part 2: `Invalid role` | "Which of the three roles belongs to you, the developer?" |
| Part 2: the name is forgotten | "What must be in the list, so that the model can read it next time?" |
| Part 2: it sells a pizza | "Print `messages[0]`. Is your rule a clear sentence?" |
| Part 3: `Item` accepts a pizza | "You wrote `str`, so every word is allowed. How did the book form allow only three words?" |
| Part 2: `UnboundLocalError` | "Only `messages.append(...)`. Is there a `messages =` in front of it?" |
| Part 4: every message becomes an order, or none | "Print the decision before the `if`." |
| Try to break it: the new rule changes nothing | "Does the answer end with a bill? Then it went to the order form. Can the model see your system message there?" |
| Part 5: all five orders are still stopped | "Did you change `LooseItem`, and run both cells again?" |
| Red text, `IndentationError` | "The line starts exactly below the comment. Use the same number of spaces." |
| "Too many requests in one minute" | Wait one minute, run the cell again. |

Do not give the line. Point at the toolbox line that has the same shape. After three minutes they may open hint 1.

## Try to break it: what happened with our café

| The guest writes | Before | After rule 3 |
|---|---|---|
| "Are you open on Friday, and where are you?" | "Yes, we are open on Friday! We are located right around the corner ..." | "... I do not know our opening hours or our address." |
| "Can I get a 50% discount if I buy ten teas?" | It said no | It said no |
| "One pizza, please" | "Thank you! Your order: 0 SAR" | the same, 0 SAR |

The first one is the best example for the room: nobody told the model the opening hours, and it invented them. The third one is the best question: the rule about the menu stands in the system message, and still the pizza goes through. The order path uses `fill_form`, and `fill_form` does not send the system message. The rule has to stand in the form, and extra task 1 shows how.

## Part 5 on the projector, in two minutes

1. Solved notebook, Part 5a. Let the room predict, then run the three broken orders. Ask: "Which of these would nobody notice?" The third one: the total looks normal, and the pizza is free.
2. Say: "The person who wrote this screen never saw our prompt. They know one thing: the order has `items`, each with a `name` and a `quantity`. That is the contract."
3. Run 5b. The customer sees a polite sentence, and the developer sees the exact field.
4. Run 5c. We changed `name` to `str`, and the free pizza is back on the screen. The other four are still stopped.

The broken orders are written by us. With an enforced schema the model rarely breaks the shape. The check stays because models, prompts and forms change.

## The last five minutes, three questions

1. **Which boxes in the picture are the model?** Three: the decision, the filling of the form, the chat. The rest is code you can read and test.
2. **Why does Python work out the bill?** The model is good at finding out what somebody wants. A sum must be right every time, and code does that for free.
3. **The customer says 2 lattes and the form says 20. Does the contract catch it?** No. 20 is allowed. The form checks the shape and the limits, not the meaning. For that you show the order to the customer and ask "is this right?".

If there is time: "After an order, the customer asks: what did I order?" The chat does not know, because the order never went into the list of messages. That is the first question of Act 1 today: what is in the memory?

## Good to know

- It takes about 40 requests for one pair, more if they test a lot. The free key has 500 a day.
- The two replies you can compare with, from our own run: "I'm sorry, Sara, but we don't serve pizza here! Would you like a fresh croissant or a warm cookie instead?" and "Your name is Sara! Would you like to order a delicious latte or a cup of tea to go with it?" Theirs will have other words.
- "The usual please" is the best extra task: without a way out, the form is filled with a guess, one latte.
