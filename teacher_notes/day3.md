# Day 3 · Give it tools · notes for Musa

Slides: `slides/day3.html`, 117 slides. Press **P** for the notes of each slide. The notes of the 70 slides you teach begin with `[CORE]`, the notes of the 47 you may skip begin with `[DEEPER]`. Labs: Review 2, 3A, 3B.

---

## Your hour before class

| Time | Do this |
|---|---|
| 8:00 – 8:10 | Open the site, then Review 2, Lab 3A and Lab 3B from their Colab links. Run the first cells with your key. The first cell of 3B takes longer, because it installs `mcp`. |
| 8:10 – 8:25 | Read **Ten things to be sure of**, twice. Draw the four steps of 3.15 once without looking. |
| 8:25 – 8:42 | Click through these slides and read their notes: 3.06, 3.15, 3.18, 3.20, 3.26, 3.36, 3.38, 3.41, 3.50, 3.59, 3.65, 3.66, 3.68, 3.74, 3.79, 3.90, 3.93, 3.99. |
| 8:42 – 8:52 | Lab 3A on your own key, Parts 2 and 5 only. Point at the line where your computer runs the function. |
| 8:52 – 9:00 | The moving pictures: 3.16 (all eight messages, then *The tool fails*) and 3.67 (the GPA question with limit 3, then without the tool). Open slide 3.02. |

**Only 30 minutes?** Ten things (12), slides 3.15, 3.20, 3.66, 3.74, 3.93 (8), the visual 3.67 (3), Lab 3A Part 2 (7).

## The day

| Time | What |
|---|---|
| 9:00 – 10:00 | Review 2, in pairs (slide 3.02 on the screen). Your page: `teacher_notes/review2.md` |
| 10:15 – 10:45 | 3.03 to 3.29: opening, Act 1, Act 2 |
| 10:45 – 11:05 | Act 3, to 3.44, then 3.46: say what the lab is |
| 11:15 – 11:45 | **Lab 3A, Parts 1 to 4** |
| 11:45 – 12:00 | Quick check 3.48, then Act 4: 3.49 to 3.52, 3.56, 3.57 |
| 1:00 – 1:05 | 3.59 our test, 3.62 draw the workflow (3 minutes, questions 1 and 3) |
| 1:05 – 1:30 | Act 5, 3.63 to 3.82 |
| 1:30 – 1:51 | 3.83, then **Lab 3A, Parts 5 and 6** |
| 2:00 – 2:11 | Act 6: 3.86, 3.87, 3.90, 3.93, 3.98, 3.99, 3.100, then 3.101 |
| 2:11 – 2:41 | **Lab 3B, Parts 1 to 4** |
| 2:41 – 2:50 | Quick check 3.103, then Act 7: 3.104, 3.105, 3.109, 3.111 |
| 2:50 – 3:00 | Close: 3.114, 3.116, 3.117 |

There are about 7 free minutes in the morning and 5 in the close. **There is no reserve between 1:00 and 2:50, so start at 1:00 exactly.** The times are an estimate and were not tried with a class.

**Slides you may skip** (`[DEEPER]`): 3.07, 3.10, 3.17, 3.21 to 3.23, 3.25, 3.34, 3.35, 3.37, 3.39, 3.42, 3.43, 3.45, 3.47, 3.53 to 3.55, 3.58, 3.60, 3.61, 3.70, 3.71, 3.73, 3.75, 3.76, 3.78, 3.80, 3.81, 3.84, 3.85, 3.88, 3.89, 3.91, 3.92, 3.94 to 3.97, 3.102, 3.106 to 3.108, 3.110, 3.112, 3.113, 3.115.

---

## Ten things to be sure of

1. **The model asks, your code runs.** A tool call is text with a name and arguments. Nothing has happened when it arrives.
2. **The four steps.** Send the question and the tool schemas. Receive a tool call. Run the function. Send the result back, and the answer comes. Two requests, one function call.
3. **`content` is `None` in a tool call.** Beginners print it and think that something broke.
4. **The model sees the schema, never the code.** Bad names: 9 of 16 right. Clear names: 16 of 16.
5. **An error message is written for the model.** With only "KeyError" the agent found the course in 0 of 4 tries. With the list of courses: 4 of 4.
6. **Identity comes from the login.** With `student_id` as an input, one sentence opened the record of another student, 6 times of 6.
7. **Workflow or agent:** who chooses the next step, your code or the model? The same petition: 2 calls and 209 tokens in, or 3 to 4 calls and 3,785.
8. **Compounding error.** 0.95 multiplied ten times is 0.60. Five times: 0.77.
9. **Read the trace.** Every tool result was right, and the answer still said "you need an A in both". A+ with B+ also reaches 3.51. Of 81 pairs, 6 work.
10. **MCP is an agreement about messages.** There is no model in the server. 3 apps and 5 systems: 15 pieces without it, 8 with it. One app with two tools does not need it.

---

## Act 1 · Text and action

**Say.** The model wrote "I've successfully registered you", and nothing was registered. It writes the text that usually follows such a request. So before you build, ask what a question needs: nothing, a document, a calculation, live data, or an action.

**Ask.** "A bot says that your refund was processed. How do you find out if it is true?" *Look in the payment system or in the log. If nothing was called, nothing happened.*

**The usual mistake.** "A better model will do it." A better model still has no connection to your list of seats.

## Act 2 · Tool calling

**Say.** You describe your functions to the model. The model replies with a request: a name and the inputs. Your code checks it and runs it. You send the result back, and only then the model writes the answer.

**Draw this.** Two columns, *model* and *my code*, and four arrows between them. Leave it on the board all day.

**Ask.** At picture 3 of the visual: "Has anything run yet?" *No. There is only a text with a name and a course.*

**The usual mistakes**
- "The model called the function." It asked.
- They send the result without the model's own message before it, and the provider refuses the request.

**Visual 3.16.** Press **Next** twice and stop at message 3 of 8. Ask. Then **Next** five times to the end. At message 6 let them count: three messages. Switch on **The tool fails**, press **Back** to 5, then **Next** three times.

**Likely questions**
- *Can the model run code by itself?* Some providers run code for you on their own computers. The four steps are the same.
- *What if two tool calls come together?* Run both and send both results back in one request. Always loop over the list.

## Act 3 · Designing good tools

**Say.** The model knows a tool only from its name, its description, its form and its error messages. Improve them before you change the model. Who the user is comes from the login. Actions that cannot be taken back wait for a person.

**Draw this.** Two columns, *reads* and *changes*. Collect tools from their projects and put them in. Draw a thick line and write "a person" on it.

**Ask.** "This tool has the input `student_id`, and the model fills it in. What can go wrong?" *One sentence in the chat opens the record of another student. Take the field away.*

**The usual mistake.** They give the send function to the model "with a rule in the prompt". A function that is not in the list cannot be called.

**Likely questions**
- *Is a yes in the chat enough?* Only if your code checks it, and only for exactly the text that was shown. A button is better.
- *How many tools are too many?* With 40 our model still chose right, and each request cost five times as much. Google advises 10 to 20.
- *Does strict mode solve it?* On services that enforce it, the shape is right. The address that we use ignored it, so Pydantic checks.

## Act 4 · Workflows

**Say.** In a workflow your code decides the order, in an agent the model decides. There are five patterns with names. If you can write the steps on paper, write them in Python.

**Draw this.** 3.62 on the board, dark boxes for the model and white boxes for code.

**Ask.** "The agent costs five times as much here. When would you still take it?" *When the second step depends on the first result, for example the grades for a GPA of 3.5.*

**The usual mistake.** They read our test as "workflows are better". It was one task with known steps.

**Likely question**
- *Does parallelization save money?* No, only time. 1.22 s became 0.49 s, and the tokens stayed the same.

## Act 5 · Agents

**Say.** An agent is tool calling in a loop: reason, act, observe, and again. Our code sets the limits. Every step sends everything again, so you pay for the sum of all steps.

**Ask.** On 3.74, before you read the text: "All five tool results are right. Where is the mistake?" *In the word "need". Give them time, this is the best minute of the day.*

**The usual mistakes**
- "Are you sure?" as a check. It turned the right 13 into 12 in 6 of 6 tries, because it brings nothing new.
- They test an agent once, it works, and they show it. Our question was complete in 4 of 8 runs.

**Visual 3.67**
1. The question about COE 292 is already chosen. Press **Step** ten times and say reason, act, observe three times. The tenth press shows the answer: 4 requests, 4,157 tokens.
2. Choose "Grades for a GPA of 3.5", step limit **3**. Ten presses. It ends with "I could not finish this".
3. Limit **8**, tick **without calculate_gpa**. Four presses. It explains the formula and invents no number.

**Likely question**
- *Which step limit is good?* Take the longest good run and double it. Ours needed six.

## Act 6 · MCP

**Say.** Three apps and five systems need 15 pieces of code, and with a common standard 8. The app is the host, and it holds the model. The server offers tools and runs normal functions.

**Ask.** "The seat system gets a new password. Who has to change something?" *Only the server. Without it, every app that has a copy.*

**The usual mistake.** "The MCP server runs the AI." In Part 2 of the lab we call it without any model.

**Do not forget.** The **result** of a tool is also text from outside, and it can carry an instruction, the same as a description. Tomorrow we attack this.

**Likely questions**
- *Is it only from Anthropic?* They published it in November 2024. Today it belongs to a foundation under the Linux Foundation.
- *My example from the web does not run.* It imports `FastMCP` from `mcp`. That is version 1. We use version 2 and `MCPServer` (3.97).
- *Is a server from the web safe?* Read its descriptions first (3.100).

## Act 7 · Larger systems

**Say.** Several agents help when the text is too long for one window or when the parts do not need each other. A skill is a folder with instructions that is opened only when it is needed. A framework writes the loop for you and hides the messages.

**Ask.** "Somebody wants a greeter, a searcher, a writer, a checker and a boss. What do you ask first?" *Which of the five needs its own window? Probably none.*

**The usual mistake.** Agents get job titles, as in a company. Divide by text and by independent parts.

---

## Lab 3A · Tools and an agent by hand

New since 29 December. Open the **solved** version and explain it cell by cell with `teacher_notes/lab3a.md`: one sentence to say, the line to point at, and one likely question for each block. The unsolved version has five missing lines.

| Part | What happens | The missing line, and where people get stuck |
|---|---|---|
| 1 It says it did it | "Please register me", and the model often says that it did | Nothing to write |
| 2 One call by hand | The four steps, one cell each | Run the function. The two stars in `check_seats(**arguments)` |
| 3 Names | Four lazy names, count, four clear names, count again | One tool, `check_seats`. They change the name and forget the form `CheckSeats` |
| 4 Errors | "KeyError" becomes a sentence with the list of courses | They write a nice sentence without the list. Then the model cannot choose |
| 5 The loop | The agent in two pieces, then four questions | The text of the answer. They return `reply` and not `reply.content` |
| 6 A yes | Only "yes" sends | They check for "no", and "maybe" is sent |

Parts 1 to 4 need about 12 requests with the *Try it* cells. The whole notebook with the extra tasks needs 30 to 34, so on the free key it can wait in Part 5 and then go on.

After lunch Colab may have forgotten everything. Say at 1:00: "Open Lab 3A and run all cells from the top now."

**Stop everybody after Part 2** and ask three people to point at the line where their computer did something.

## Lab 3B · The same tools with MCP

New since 29 December. Open the **solved** version and use `teacher_notes/lab3b.md`. The unsolved version has five missing lines.

| Part | What happens | The missing line, and where people get stuck |
|---|---|---|
| 1 The server | The file is written in small pieces, then the server starts | `@desk.tool()` above `search_rules`. Run each `%%writefile` cell once. To change one, run all of them again from 1.1 |
| 2 Without a model | List the tools, call one, call it wrongly, read a resource | The name and the inputs in `call_tool` |
| 3 With the agent | One description, the same three things for the model, then all tools | `tool.description` and `tool.input_schema`, with an underscore |
| 4 A new tool | Exam rules, start the server again, ask | `@desk.tool()` and the sentence in quotes. They do not run 4.2, so the tool is missing |
| 5 Agent or workflow, for tonight | The same petition both ways, measured | `len(free) == 0` |

Parts 1 to 4 need about 5 requests without the *Try it* cells. Say at 2:00: "Open Lab 3B and run the first cell." It takes longer than in the other labs, because it installs `mcp`.

**If the server does not start:** the cell prints its last lines. "Address already in use" means an old one is running: *Runtime → Restart session* and run from the top.

**Stop after Part 4.** Part 5 is for home, because slide 3.59 has already shown its result. In the lab it prints 1 request and about 158 tokens, and on the slide 2 calls and 209 tokens: there a form reads the course from the message first.

---

## If you run late

The cut is already in the plan: the slides with `[DEEPER]`. After that skip 3.77, then 3.60, then 3.43. Never cut 3.06, 3.15, 3.16, 3.18, 3.20, 3.26, 3.31, 3.36, 3.38, 3.40, 3.41, 3.50, 3.52, 3.59, 3.65, 3.66, 3.69, 3.74, 3.82, 3.87, 3.90, 3.93, 3.99, 3.116, and never cut the labs.

## If you are early

1. 3.21, 3.54, 3.55 and 3.81: about 7 minutes.
2. 3.76, about 2 minutes. It prepares the last slide of the day.
3. 3.43: the letter that promises things the student never said.
4. 3.95 after Part 4 of Lab 3B, and 3.97 for people who copy code from the web.
5. Extra task 2 of Lab 3B on the projector: the "Pay 50 SAR" sentence, live.

## Before you close

Homework for teams (3.116): tonight the agent gets `search_documents` and one tool of its own, and one message runs from start to end, even if it is ugly. Ask them to keep every wrong answer, because tomorrow we talk about such answers. End on 3.117: two of eight, one changed line, one lucky try. Do not answer the question on it.
