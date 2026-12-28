# Review 1 · Build a small app

Monday, 9:00 to about 10:00. In pairs. You do not teach, you walk around. Notebook: `Lab_R1_unsolved` for them, `Lab_R1_solved` for you, open in a second tab with the setup cells already run.

## The first three minutes

Say it like this:

> "Yesterday you saw every piece of an app, one at a time. This morning you put them together yourselves. In one hour you have an assistant for a café: it chats, it takes an order, and Python works out the bill. You work in twos. One of you types, the other reads the toolbox and looks for mistakes. Swap at every part. The toolbox always shows the command with another example, so read it first and then change it. No ChatGPT and no Gemini today, and please hide the AI of Colab: Edit, Notebook settings, AI assistance, Hide generative AI features. You will be slower, and you will remember it."

Then let them run the setup cells. Colab asks for the key: **Grant access**. If someone sees "No key found", they run the cell again. No key at all: they work on the partner's laptop.

## The clock

| Time | Where everyone should be |
|---|---|
| 9:05 | Part 0, sorting the eight steps |
| 9:10 | Part 1 |
| 9:20 | Part 2 |
| **9:30** | **Part 3. If a pair is still in Part 2, they open "Catch up 2", tick the box, run it, and go on** |
| 9:40 | Part 4 |
| 9:48 | Part 5 |
| 9:58 | Look back together |

Slow pairs stop after Part 4. They have a working app, and that is the aim.

## Where pairs get stuck, and what to answer

| You see | Say |
|---|---|
| Part 1: `ask` prints `None` | "Your function does the work and keeps the result. Which word gives something back?" (`return`) |
| Part 1: `name 'client' is not defined` | "The toolbox calls it `geo`. We need the name `client`, above the function." |
| Part 2: the name is forgotten | "What do you send, only the last message or the whole list? And did you add the reply to the list too?" |
| Part 2: it sells a pizza | "Print `messages[0]`. Does the model see the menu, and is your rule a clear sentence?" Often the `f` before the quotes is missing. |
| Part 3: the bill is too small | "Where is your `return`: inside the loop or after it?" |
| Part 3: `Item` accepts a pizza | "You wrote `str`, so every word is allowed. How did the book form allow only three words?" |
| Part 4: every message becomes an order, or none | "Print the decision before the `if`." |
| Part 5: a broken order still reaches the screen | "The check must come first. If it fails, Python never reaches the next line." |
| Red text, `IndentationError` | "The lines inside a function start with four spaces. Mark them and press Tab." |
| "Too many requests in one minute" | Wait one minute, run the cell again. |

Do not give the line. Point at the toolbox line that has the same shape. After three minutes they may open hint 1.

## Part 5 on the projector, in two minutes

1. Solved notebook, Part 5a. Run the cell with the three broken replies. Ask: "Which of these would nobody notice?" The third one: the total looks normal, and the pizza is free.
2. Say: "The person who wrote this screen never saw our prompt. They know one thing: the order has `items`, each with a `name` and a `quantity`. That is the contract."
3. Run 5b. The customer sees a polite sentence, and the developer sees the exact field.
4. Run 5c: a real sentence goes all the way to the card.

The broken replies are written by us. With an enforced schema the model rarely breaks the shape. The check stays because models, prompts and forms change.

## The last five minutes, three questions

1. **Which boxes in the picture are the model?** Three: the decision, the filling of the form, the chat. The rest is code you can read and test.
2. **Why does Python work out the bill?** The model is good at finding out what somebody wants. A sum must be right every time, and code does that for free.
3. **The customer says 2 lattes and the form says 20. Does the contract catch it?** No. 20 is allowed. The form checks the shape and the limits, not the meaning. For that you show the order to the customer and ask "is this right?".

If there is time: "After an order, the customer asks: what did I order?" The chat does not know, because the order never went into the list of messages. That is the first question of Act 1 today: what is in the memory?

## Good to know

- It takes about 20 requests for one pair. The free key has 500 a day.
- The two replies you can compare with, from our own run: "I'm sorry, Sara, but we don't serve pizza here! Would you like a fresh croissant or a warm cookie instead?" and "Your name is Sara! Would you like to order a delicious latte or a cup of tea to go with it?" Theirs will have other words.
- "The usual please" is the best extra task: without a way out, the form is filled with a guess, one latte.
