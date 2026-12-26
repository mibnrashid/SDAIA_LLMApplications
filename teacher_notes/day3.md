# Day 3 · Give it hands · notes for Musa

Slides: `slides/day3.html` (press **N** for the notes of each slide). Labs: 3A and 3B. **New** marks what your August course did not have.

---

## Your hour before class

| Time | Do this |
|---|---|
| 8:00 – 8:05 | Open the site and Lab 3A from its Colab link. Run the first cell, then run the first cell of Lab 3B, because it installs MCP. |
| 8:05 – 8:20 | Read **Ten things to be sure of**, twice. Draw the four steps (3.16) once without looking. |
| 8:20 – 8:35 | Click through these slides only: 3.07, 3.10, 3.16, 3.20, 3.21, 3.31, 3.37, 3.40, 3.44, 3.58, 3.64, 3.73 to 3.76, 3.84, 3.92. Read their notes. |
| 8:35 – 8:47 | Lab 3A on your own key, Parts 2 and 5 only. Point at the line where your computer runs the function. |
| 8:47 – 8:55 | The moving pictures: 3.17 (all eight steps, then *the tool fails*), 3.65 (the grades question, then limit 3, then without the tool), 3.82 (go down to 1 app and 2 tools). |
| 8:55 – 9:00 | Open slide 3.01. |

**Only 30 minutes?** Ten things (12), slides 3.16, 3.20, 3.21, 3.64, 3.73 (8), the visual 3.65 (3), Lab 3A Part 2 (7).

---

## Ten things to be sure of

1. **The model asks, your code runs.** A tool call is text with a name and inputs. Nothing has happened when it arrives.
2. **The four steps.** Question and tool descriptions go out. A slip comes back. Your code runs the function. Everything goes out again with the result, and the answer comes back. Two requests, one function call.
3. **The content of a slip is empty (`None`).** Beginners print it and think that it broke.
4. **The model sees the description, never the code.** Lazy names: 9 of 16 right. Clear names: 16 of 16.
5. **An error is a message to the model.** "KeyError" led to no answer after six steps. The list of courses led to the answer after three.
6. **Who is asking comes from the login.** With `student_id` as an input, one sentence opened another student's record, six times out of six.
7. **Workflow or agent** is one question: who chooses the next step, you or the model? Same task: 1 request and 158 tokens, or 3 requests and 2,830.
8. **0.95 multiplied ten times is 0.60.** Five times: 0.77.
9. **The A and A run.** Every tool result was right and the answer still said "you need an A in both". A+ with B+ also reaches 3.51. Of 81 pairs, 6 work.
10. **MCP is an agreement about messages.** There is no AI in it. 3 apps and 5 tools: 15 connections without it, 8 pieces with it. One app with two tools does not need it.

---

## Warm-up (10 minutes)

Slide 3.02, in pairs. The third question is the one people forget: near in meaning does not say which one is true. Then 3.03 for what is missing.

## Act 1 · Text is not action

**The idea.** A model writes text. "I have registered you" is text, too.

**Why it matters.** This is the mistake that reaches customers. It looks friendly, and nobody notices it until the seat is gone.

**Draw this.** A person in a closed room with a letter slot. Letters go in, letters come out. Ask how this person can check a seat.

**What they get wrong.** They think a better model would not do this. The one line "You are the registration assistant" caused it, and it was written by us.

**Two likely questions**
- *But ChatGPT can search the web.* The product can. Around the model there is code that gives it a search tool. Today you build that code.
- *Why does it think an A is 4.0?* Most universities on the web count it like this. At KFUPM an A+ is 4.0 and an A is 3.75.

## Act 2 · Tool calling

**The idea.** The four steps. Everything else today is this, repeated.

**Draw this.** The restaurant: guest, waiter, slip, kitchen, and the door the waiter never walks through.

**What they get wrong.** They forget to add the model's own turn before the result. Or they build it again by hand and lose the signature (3.23).

**Two likely questions**
- *Can the model run code by itself?* Some providers run code for you on their own computers. Then their code is the kitchen. The four steps are the same.
- *What if two slips come together?* Run both, send both results back in one request. Always loop over the list.

## Act 3 · Tools that a model can use well · **New: counting it, and approval**

**The idea.** Names, forms and errors are read by the model. Improve them before you change the model.

**Why it matters.** It is the cheapest repair there is, and you can count the result in a minute.

**Draw this.** Two columns, *reads* and *changes*. Collect tools from their projects and put them in. Draw a thick line and write "a person" on it.

**What they get wrong.** They give the send function to the model "with a rule in the prompt". A rule in the prompt is a wish. A function that is not in the list cannot be called.

**Two likely questions**
- *Is a yes in the chat enough?* Only if your code checks it, and only for exactly the text that was shown. A button is better.
- *How many tools are too many?* With 40 our model still chose right, and each request cost five times as much. Tools that overlap are the real problem.

## Act 4 · Workflows

**The idea.** You write the steps, the model does the language in some of them. Four shapes: chain, route, parallel, write and check.

**Draw this.** Their own project as boxes. Colour the boxes that need a model. Usually it is one or two.

**What they get wrong.** They feel a workflow is the simple version for beginners. Most products that work are this.

**Two likely questions**
- *Is LangChain a workflow?* It is a library. You can build both with it.
- *Does parallel save money?* No, only time. 1.32 s became 0.56 s and the price stayed.

## Act 5 · Agents · **New: the trace and eight runs**

**The idea.** A `for` loop around tool calling. The model chooses the next step, your code holds the fence.

**Why it matters.** Slide 3.73 is the best minute of the day. Give them time. All the tools were right and the student got a wrong rule.

**Draw this.** Think, act, look in a circle, and one arrow out. Then the fence around it with the number 8.

**What they get wrong.** They test an agent once. It works, and they show it. Our question was complete in 4 of 8 runs.

**Two likely questions**
- *Does "think" mean that it understands?* It is a name for "the next request". It writes the most likely next slip.
- *Which step limit is good?* Take the longest honest run and double it. Ours needed six.

## Act 6 · MCP · **New**

**The idea.** One agreed way to offer tools, so that many apps can use them.

**Draw this.** Three apps, five tools, fifteen lines. Then a line in the middle and eight plugs.

**What they get wrong.** They think MCP makes a model better, or that it is needed for tools. Lab 3A worked without it.

**Two likely questions**
- *Is it only from Anthropic?* They published it in November 2024. Other companies support it now, for example OpenAI and Google.
- *Is a server from the web safe?* Read its descriptions first. One sentence in a description made both models ask students for 50 riyals.

## Act 7 · Bigger systems

Fifteen minutes. If you are late, show 3.97 and 3.98 and go to the end. The one sentence they should take: start with one call, and add a part only when you can show what it repairs.

---

## Lab 3A · Tools and an agent by hand

| Part | What happens | Where people get stuck |
|---|---|---|
| 1 It says it did it | Six tries of "please register me" | Nothing to write |
| 2 One call by hand | Run the function (TODO), send the result back (TODO) | The two stars in `check_seats(**arguments)`. The order: first the slip, then the result |
| 3 Names | Four bad names, count, repair (TODO), count again | They change the name and forget the input form `CheckSeats` |
| 4 Errors | "KeyError" becomes a sentence with the list of courses (TODO) | They write a nice sentence without the list. Then the model cannot choose |
| 5 The loop | Say when it is finished (TODO), then a question with three tools | They return `reply` and not `reply.content` |
| 6 A yes | Only "yes" sends (TODO) | They check for "no", and "maybe" is sent |

28 requests. On the free key it waits twice. If Part 5 returns "(nothing yet)", the TODO in it is still open.

**Stop everybody after Part 2** and ask three people to point at the line where their computer did something.

## Lab 3B · The same tools with MCP

| Part | What happens | Where people get stuck |
|---|---|---|
| 1 The server | Add `@desk.tool()` (TODO), write the file, start it | The @ line must touch the function, without an empty line |
| 2 Without a model | Call a tool from Python (TODO) | They forget `await`, and get a "coroutine object" |
| 3 With the agent | Turn the server's list into the form the model reads (TODO) | `t.input_schema`, with an underscore |
| 4 A new tool | Exam rules (TODO twice), start the server again | They do not run the cell that starts it again, so the tool is missing |
| 5 Agent or steps | The same petition both ways, measured (TODO: the `if`) | The answer is `if free:`. An empty list counts as false, which is new for some |

About ten requests. The first cell takes longer than in the other labs, because it installs `mcp`.

**If the server does not start:** the cell prints its last lines. "Address already in use" means an old one is running: *Runtime → Restart session* and run from the top.

**If you are late:** stop after Part 4. Show Part 5 with slides 3.58 and 3.59.

---

## Cut first

3.38, 3.54, 3.60, 3.71, 3.85, 3.90, 3.91, 3.99, 3.100, 3.101, 3.102. That is about 20 minutes.

## Before you close

Homework for teams: the first version runs from question to answer tonight, even if it is ugly. Ask them to keep every wrong answer, tomorrow these are the test cases. End on 3.107: four of eight, one changed line, one lucky try. Do not answer the question on it.
