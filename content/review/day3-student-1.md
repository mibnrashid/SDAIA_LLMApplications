# Day 3, reader 1: the weakest student

I was absent on Day 3. I saw only the 117 pictures and the quiz answers, no notes, no teacher. Slides 16, 67 and 88 move in the real deck; I saw only the first still.

OK = I could explain it to a friend. Hard = I stopped at a step. Words only = I can repeat the sentence but not explain it.

## 1. One line per slide

### Opening
1 | Title, Day 3 is about tools | OK
2 | Review lab: build a small RAG app for gym rules | OK
3 | Today the app gets tools: live seats, exact GPA, prepare a petition | OK (but what is a "petition"? see section 2)
4 | Seven topics and what I can do after each | OK

### Act 1
5 | Act 1: a model can write "done" and nothing happened | OK
6 | "I have registered you" is only text, the list of the section shows the truth | OK
7 | One friendly line in the system message made the model lie in 5 of 6 tries | OK
8 | A model alone has no live data, no private data, changes nothing, calculates badly | OK
9 | Which question needs nothing, RAG, a tool, or a tool and a person | OK
10 | The exact GPA is 3.47, and the model's 4.0 for an A gives a wrong 3.51 | OK
11 | Summary of Act 1 | OK
12 | Quiz: did it happen? | OK

### Act 2
13 | Act 2: how the model asks and my code runs | OK
14 | The model writes a request with inputs, my code runs the function | OK
15 | Four steps: send, receive, run, send back; two requests | OK
16 | The same story message by message, with a Next button | OK (the still shows only message 1 of 8)
17 | A tool is a normal Python function without AI | OK
18 | The model sees only name, description and parameters, never the code | OK
19 | The reply has content None and a tool call with id, name and arguments as text | OK
20 | The four steps in Python | Hard: `TOOLS` is "the list of tool schemas", but no slide showed me how this list is written in Python. `llm.assistant_turn` and `llm.tool_result` are new helpers and I do not see what they give back
21 | The second request carries question, tool call and result with the same id | Words only: the picture is clear, but "thought signature" is bold green like a word I must learn. I can only say "hidden thing from Google". What it is for, and "error 400", I do not know
22 | Several tool calls can come in one reply, five courses need only 2 requests | OK
23 | The setting auto, required, none, or one named tool | OK
24 | Price of one question with two tool calls | OK
25 | The model can invent a tool name or a wrong input, my code must catch it | OK (`{"planned":[]}` was strange, it is explained only on 34)
26 | Checks before the function runs | Hard: two `try` and two `except` in one function, `FORMS[name].model_validate_json(args)`, `str(err)[:300]` and `**checked.model_dump()`. I understand the five sentences on the right, not the lines
27 | What the model does and what my code does | OK
28 | Summary of Act 2 | OK
29 | Quiz: read the tool call | OK

### Act 3
30 | Act 3: names, inputs, errors, and which action needs a person | OK
31 | Good name = verb and thing; good description also says what the tool does not do | OK
32 | Clear names gave 16 of 16, unclear names 9 of 16 | OK
33 | Strict types refuse bad inputs before they do damage | OK
34 | One Pydantic class makes the schema and also checks the answer | OK
35 | The model still wrote A-, only our check stops it | OK (without strict: 1 of 4 A-, 2 of 4 A, and the fourth try?)
36 | An error text that lists what exists helps the model, "KeyError" does not | OK
37 | A wrong hint in the error message is worse than no hint | Hard: the text says the model "followed" the hints. The picture shows: hint ICS 108, next call SWE 381. Hint SWE 363, next call ICS 435. It did not follow. Also COE 292 stands in the row "The model asks for", but the model never asked for it
38 | The id must come from the login, or the model opens the grades of another student | OK
39 | The same in code: remove `student_id` from the inputs | OK
40 | Read tools may run, write tools wait for a person | OK
41 | The model prepares, the app shows, the person approves, the app sends | OK
42 | The send function is not in the tool list, and only "yes" passes | OK
43 | The draft can promise things that I never said, so I must read it | OK
44 | With a key, a second try does not pay again | OK (very good picture)
45 | 40 tools cost about 5 times the tokens of 4 tools | OK
46 | Lab 3A Parts 1 to 4 | OK
47 | Summary of Act 3 | OK
48 | Quiz: repair the tool | OK

### Act 4
49 | Act 4: now our code decides the order | OK
50 | Workflow: code chooses the next step. Agent: the model chooses | OK
51 | A chain of fixed steps with a check (gate) between them | OK
52 | First find the kind of message, then use the path for this kind | OK
53 | Routing is one form and one `if` | OK
54 | Calls at the same time: different questions, or the same question with voting | OK
55 | A model writes the list of parts, other calls do them, one call joins | OK
56 | One call writes, one call checks, and the loop has a limit | Hard: which box is the "evaluator" and which the "optimizer"? The boxes say Write and Check. And why "4 calls" after one repair? I had to find out alone: write, check, write, check
57 | Five patterns in one table | OK
58 | The petition desk as a chain with two gates | Hard: the line `[s for s in seats["sections"] if s["seats_left"] > 0]` and `free[0]['section']`. Also slide 53 gives it `message`, but here the second input is `reason`
59 | Same task: workflow 2 calls and $0.29, agent 3 to 4 calls and $1.51 | OK
60 | The price calculation for this | OK
61 | Summary of Act 4 | OK
62 | Quiz: draw the workflow | OK

### Act 5
63 | Act 5: now the model chooses, our code sets limits | OK
64 | An agent uses tools in a loop, and another result gives another step | OK
65 | Reason, act, observe, again until there is no tool call | OK
66 | The loop in about ten lines | OK (it repeats slide 20, and the numbers use the words of slide 65)
67 | Watch a real run and change the step limit | OK (the still is nearly empty, I need to press Step)
68 | Each step sends everything again, so I pay for the sum | OK
69 | Four rules that stop the loop | OK
70 | How to choose a token limit, and what happens without it | Hard: the "8,000 tokens each" of step 4. Slide 68 says one request has 680 to 1,819 tokens. 8,837 was for a whole run. Why is one request now 8,000?
71 | Stop when the same call comes a second time | Hard: `use_tool(*same)` has one star. Slide 20 explained only two stars. And `seen` is never created in the code that I see
72 | 95% right in each step is only 60% right after ten steps | OK ("independent steps and no repair" I can only repeat)
73 | Fewer steps or better steps give a better run | OK
74 | A trace shows every step of one run, and here it shows a mistake | Hard: the proof. The answer says I need A and A. The slide says step 4 is another pair: A+ and A. But A+ is better than A, so of course it works. For me "need an A in both" was still true. Only slide 75 (A+ with B+) convinced me
75 | Six pairs work, and the agent tried only four of 81 | OK (very good picture)
76 | The same question gives different runs and different answers | Hard: "both solutions". Slide 75 showed SIX green pairs. Now there are two. Which is right? And "shows its working notes" is not shown
77 | One Python tool that tries all pairs is better than many steps | OK, but "both solutions" and "the six that work" stand in the same table
78 | First write a plan, change it when a result is different | OK
79 | "Are you sure?" makes it worse, a check from outside helps | OK
80 | Write short notes in a file, so old text can leave the window | OK
81 | Search is one tool and the model decides if it searches | OK
82 | Five questions to choose one call, workflow or agent | OK
83 | Lab 3A Parts 5 and 6 | OK
84 | Summary of Act 5 | OK
85 | Quiz: call, workflow or agent | OK

### Act 6
86 | Act 6: many apps can use the same tools | OK
87 | Without a standard 15 pieces of code, with MCP 8 | Words only: "open standard" and "protocol". I can say "3 + 5 = 8", but not what the common thing is. There is no picture of the 8
88 | Add apps and systems, count the pieces | OK (with the MCP box off, the still shows only the bad case)
89 | MCP pays when there are more apps and systems, not with one app | OK
90 | Host is the app, client is the part that talks to one server, server gives the tools | Words only: "client". Is it a program, a line of code, a window? Do I write it? Why do I need two?
91 | A server can offer tools, resources and prompts | Words only: "resources". Why is a rule a resource here, when `search_rules` is a tool? I cannot say when I would choose one
92 | Client asks "what do you have", then "please run this one" | OK (this helped me most in Act 6)
93 | A server is my function with one line above it | Hard: the `@` line is never explained, nor `port` and `transport="streamable-http"` (it comes on slide 96). "Our own function, unchanged" is `find_seats`, but until now our function was `check_seats`
94 | The app gets the tools from the server and calls them there | Hard: `async with` and `await`. I never saw these words in this course and the slide does not explain them. Then `r.content[0].text`
95 | A new tool in the server appears in the app by itself | OK
96 | Local server on my computer, remote server on the web | Words only: "transport", "stdio: input and output of the program", "Streamable HTTP". Also our lab is on this computer but uses HTTP, so it does not fit in one of the two columns
97 | MCP changed in July 2026 | Words only: "opening exchange", "session", "stateless". I do not know the old one, so I cannot see the difference. For me only the new import line is useful
98 | When MCP is useful and when plain functions are enough | OK
99 | Somebody can hide an order in a tool description and the model obeys | OK
100 | Seven checks before I connect a foreign server | OK
101 | Lab 3B | OK
102 | Summary of Act 6 | OK
103 | Quiz: MCP | OK

### Act 7 and close
104 | Act 7: several agents, skills, frameworks | OK
105 | Helpers read long reports in their own window and send back short answers | OK
106 | Supervisor keeps the user, handoff gives the user to another agent | Words only: five rows of text and no picture. I mix them up when I close the slide
107 | One agent costs about 4 times a chat, several about 15 times | OK
108 | When one agent is enough | OK
109 | A skill is a folder with instructions, opened only when needed | Hard: who opens it? The model only writes text. Is there a tool that reads SKILL.md? Without this step it is magic. "Overload" is also a new word
110 | Names first costs 5,500 tokens and not 30,000 | OK
111 | A framework gives the loop ready-made but hides the messages | OK
112 | Summary of Act 7 | OK
113 | Quiz: buy or build | OK
114 | The day in seven lines | OK
115 | Four questions | OK
116 | What to do tonight | OK
117 | One good try proves nothing, tomorrow we test | OK

**Counts:** OK 98, Hard 12, Words only 7.

Hard: 20, 26, 37, 56, 58, 70, 71, 74, 76, 93, 94, 109.

Words only: 21, 87, 90, 91, 96, 97, 106.

## 2. Words used before they were explained

| Slide | Word | Where it is explained |
|---|---|---|
| 3, 9, 25 | petition | never in one sentence. On 41 I guess: a letter to ask for something, here a place in a full section |
| 7 | clerk | never |
| 9 | the chair | 41 ("chair of the department"), a chair is for me something to sit on |
| 6, 12 | log | never. 26 says "your own log file" |
| 15, 19 | arguments | 28 ("the inputs as JSON text"). On 18 the word is "parameters (the inputs)". Are they the same? |
| 20 | `TOOLS` in Python | 34 says only that `llm.tool` makes a schema from the class |
| 21 | error 400, thought signature | half, on the same slide |
| 24, 49 | "four tools" | I never see the four together. The names come by accident in a grey box on 25 |
| 25 | `planned: []` | 34 (empty list = GPA today) |
| 36, 48 | Error 500, KeyError | never |
| 39 | session | never, again on 97 |
| 52, 58 | petition desk | 58. "Lab 3B, Part 5" on 58 is a lab that comes 43 slides later |
| 69 | `agent.py` | never shown as a file |
| 72 | independent steps | never |
| 76, 117 | working notes | never |
| 79 | minimum load | never. I guess the smallest number of credits |
| 86, 87 | open standard, protocol | never |
| 93 | `@desk.tool()`, port, streamable-http | 96 only for the last one |
| 94 | `async with`, `await` | never |
| 96 | transport, stdio | in three words on the same slide |
| 97 | opening exchange, session, stateless | in three words |
| 100 | read-only key, rug pull | rug pull half, read-only key never |
| 109 | overload | half, "more than the normal load" |
| 111 | retries | never |
| 116 | repo | not today |

## 3. After each act: can I explain it?

- **Act 1: yes.** I would tell the story of "successfully registered you". No question left.
- **Act 2: yes for the idea, no for the code.** I can draw slide 15. Questions: How do I write `TOOLS`? Slide 20 always runs `check_seats`. What if the model asked for another tool? (I think 26 answers this, but nobody says it.)
- **Act 3: yes.** The best act for me: every slide has a real mistake. Question: what does the hint slide 37 really show?
- **Act 4: yes, mostly.** I can draw chain, routing and parallel from memory. The two long names I forget: orchestrator-workers and evaluator-optimizer. Question: is evaluator-optimizer the same as reflection on 79?
- **Act 5: yes for the loop and the stopping rules, half for the GPA story.** Questions: Are there two or six solutions? Why is one request 8,000 tokens on 70?
- **Act 6: no.** I can explain why (15 against 8), the messages on 92, and the danger on 99. I cannot explain what a client is, and I cannot read the client code. Questions: In my own project, which piece do I write, server or client? Do I start two programs?
- **Act 7: half.** Several agents: yes. Supervisor against handoff: only with the table open. Skill: I do not know who opens the folder. Question: a skill is only a text file, so why not RAG?

## 4. The twelve slides that most need repair, worst first

1. **94, MCP client.** Missing: what `async with` and `await` mean, in the only code of the day that has them. Suggest a line in the green box: "`await` means: wait here for the answer of the server. `async with` opens the connection and closes it at the end. The rest is slide 66, only two lines are new", and mark these two lines (`list_tools`, `call_tool`) in colour.
2. **76, Eight runs.** Missing: why there are now two solutions when slide 75 showed six. Suggest: "Six pairs work. Three of them have better grades than necessary. The lowest ones are A with A, and A+ with B+ (in either order). A complete answer names both", and a small copy of the grid with these cells marked. Show one line of "working notes".
3. **74, Traces.** Missing: a proof that I can believe, because A+ is simply better than A. Suggest: "The agent never tried A+ with B+. That gives 3.51 too, so an A in both is not needed", and an empty dashed row "A+ and B+: not tried" under the table.
4. **37, A hint that made it worse.** Missing: agreement between text and picture, because the calls do not follow the hints. Suggest changing the sentence to "every hint was wrong, and the model kept guessing", and taking COE 292 out of the row "The model asks for": put it apart with "never asked".
5. **90, Host, client, server.** Missing: what the client really is. Suggest under the picture: "The client is a few lines of code in your app (slide 94). One client for each server, like one cable for each device. In Lab 3B you write both: the server in one file, the client in the notebook" (if this is how the lab works).
6. **93, MCP server.** Missing: what the `@` line does, and why our function has a new name. Suggest: "`@desk.tool()` above a function means: put this function on the list of tools". Write `find_seats` as "the old `check_seats` of slide 17 under a new name", and explain port as "the door number of the program on this computer".
7. **70, Setting the limits.** Missing: where 8,000 tokens per request comes from. Suggest: "The list grows in every step. We take 8,000 tokens as a middle value for a long run (example)".
8. **20, The four steps in Python.** Missing: one look at `TOOLS`. Suggest one line at the top, `TOOLS = [ {name: "check_seats", description: ..., parameters: ...} ]`, with "slide 18 as a Python list", and write the step numbers 1 to 4 of slide 15 beside the lines, not a second different numbering 1 to 5.
9. **96, Local and remote.** Missing: what a transport is, and where our lab stands. Suggest: "Transport = the way the messages travel. stdio: the app starts the server and they write to each other directly, as in a terminal. HTTP: like a web page", with a small picture (one computer, two computers) and a mark "Lab 3B: one computer, but HTTP, to practise the remote way".
10. **26, Checking a tool call.** Missing: a way to read twelve lines at once. Suggest a small picture beside the code with three doors: "name exists?", "inputs fit?", "function works?", each with the error text that goes back. Put the same door numbers in the code.
11. **106, Supervisor and handoff.** Missing: a picture. Suggest two small drawings: left, user <-> supervisor <-> two helpers; right, user <-> agent A, then an arrow "over to you" and user <-> agent B.
12. **97, MCP in 2026.** Missing: a reason why a beginner needs this. Suggest a first line: "You find old examples on the web. If you see `FastMCP`, it is version 1 and does not run with our package", and move the rows about session and stateless to the notes, or say "before: like a phone call. Now: like single letters, each with everything inside".

Next in line: 109 (who opens the skill), 56 (write "evaluator" on Check and "optimizer" on Write), 87 (a picture of the 8 pieces, and a plug as comparison for "standard"), 91 (when a resource, when a tool), 71 (`seen = set()` and the one star), 58, 21.

## 5. Cut off, overlapping, too small, wrong arrows

Nothing is cut off on the slides that I saw. Small things:

- **37**: COE 292 is in the row "The model asks for", without an arrow. It looks like a fifth call that was answered with "no answer".
- **54, 55**: the three arrow heads at "Report", "2 of 3" and "Join" lie on top of each other and make a dark spot.
- **52**: the arrow heads touch the first letters of check_seats, ask_rule, write_petition and other. Between the intent and its path there is no line.
- **56**: the red line and the dashed line start under the diamond with a gap, side by side. It is not clear that both come from the "?".
- **55**: the gate "At most 5 parts?" has no "no" way. What happens with 7 parts?
- **59**: in the agent row the boxes stand so close that the arrows are only triangles between them.
- **105**: the arrow heads go into the lower edge of "Main agent". The line "reads 3 short answers: 600 tokens" is small.
- **65**: in step 3 the column "Observe (tool result)" holds the answer, but this is no tool result.
- **36**: four calls are listed, and below it says "after 6 requests".
- **71**: the lower half of the white code box is empty, while the code in it is small.
- **81**: `draft_` and `petition` are cut into two lines, and the arrow to "Answer" is very short.
- **97**: the import lines break before the last word. One can copy them wrongly.
- **88**: 15 dots are close together, and I cannot see which dot belongs to which line.
- **Quiz slides 12, 29, 48, 62 in the browser**: the green dot of the page bar is not in the row of grey dots. It lies above it, on the lower edge of the slide.
- **Too small for the back row**: text in the grey box of 16 and the message line of 67; the two code boxes on 18; the answer box on 74; numbers under the bars on 45 and 68; the small grey words in the pictures on 78, 80 and 105; the axis words on 72; the little drawings on 57; the labels on 107 and 110; the quiz answers on 48.
- **113**: the title "buy or build?" fits only question 3.
