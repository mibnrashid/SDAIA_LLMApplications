# The whole course, second reading: how the five days fit together

Read: all 516 slides with notes, and the glossary. The days fit well. All references to another day name the right day, and the times, the deadlines, the prices and the main test numbers agree. All slide titles in the glossary exist. No notes of a core slide need a deeper slide of another day.

Kinds: 1 used before it is explained · 2 one word with two meanings, or explained twice · 3 a wrong reference, promise or number · 5 glossary. There is nothing of kind 4.

**Done on 28 December 2026.** All 32 are repaired, also the figure of 5.08, and the same wrong promise about the form in Lab 1B.

## Findings, worst first (32)

| No. | Kind | What is wrong | Where | Repair |
|---|---|---|---|---|
| 1 | 1 | **Repo** and **README** stand in the project deadlines, and no slide says what they are. A beginner cannot do the only task with a deadline on Monday night. | 2.124 screen: "your repo exists, and its README has the problem and 5 example inputs"<br>3.116 screen: "the notebook is in your repo"<br>1.124 notes: "The README needs them tomorrow night anyway" | X2 (explained on 2.124), X1 (1.119 and 1.124 do not use the word before), XG (new entry) |
| 2 | 3 | Sunday promises something that Tuesday does not do. The form chooses the path (routing). The model chooses the tool. | 1.108 notes: "on Tuesday the same form decides which tool the assistant uses"<br>3.52 screen: "Here a form with the field `intent` decides, and then a normal `if`"<br>3.14 notes: "the model chooses the function and fills in the course" | X1 |
| 3 | 2 | Two numberings and two meanings of **gate**. The threshold is Gate 1 on Monday and "the second gate" on Tuesday. On Monday a gate can be the model, on Tuesday it is always code. | 2.110 screen: "Gate 2 is the prompt: the model reads the chunks and may set `found` to false"<br>3.51 notes: "You know the second gate from yesterday"<br>3.51 notes: "None of these gates needs a model" | X3 |
| 4 | 3 | Sunday says that the model is careful with today's date. Tuesday shows that it invents the date. | 1.42 notes: "Seats, weather and today's date sound live, and training taught the model to be careful there"<br>3.08 screen: "We asked four times for today's date and got "May 19, 2024" four times" | X1, X3 |
| 5 | 2 | **Prompt injection**: on Sunday an instruction in the data, on Wednesday any text from others, also a false fact without an instruction. Nobody says that the word got wider. | 1.77 screen: "it can follow an instruction that stands in the data"<br>4.48 screen: "text that somebody else wrote changes what the model does"<br>4.52 screen: "They give no orders to the model" | X4 (4.52) |
| 6 | 2 | **Host** has three meanings: a company, the app, the name in a web address. | 1.112 screen: "a company (the **host**) runs it"<br>3.90 notes: "The notebook is the host"<br>4.69 screen: "only the host name counts" | X3, X4 |
| 7 | 2 | Sunday: the provider enforces the schema, only allowed tokens can come. Tuesday: strict mode is on and the value is outside the form in 4 of 4 tries. The link between the two is missing, so it looks like a contradiction. The new name "strict mode" is constrained decoding again. | 1.99 screen (deeper): "Our `llm.ask_json` uses it with Gemini"<br>1.98 screen: "The model can only pick from the rest"<br>3.18 notes: "the model still sent a value outside the form in 4 of 4 tries" | X3 |
| 8 | 3 | Wednesday speaks about temperature 0 as if it worked on our model. | 1.41 screen (deeper): "Some models ignore these settings, also our Gemini 3.5 Flash-Lite"<br>4.15 notes: "It gets smaller, but the providers do not promise the same answer" | X4 |
| 9 | 3 | Thursday says that only the prompt changed between 160 and 164. Wednesday says that prompt and search changed together, and makes a lesson of it. | 4.18 screen (deeper): "Here we changed two things together, so we cannot say which of them helped"<br>5.20 notes: "with the first prompt and with the clear prompt" | X5 (5.20 and 5.08). By hand: the figure of 5.08, see below |
| 10 | 3 | Two values for the size of the test set. Sunday asks for more than the task of Wednesday. | 1.83 notes: "collect 20 to 50 real messages"<br>4.09 notes: "Your project needs at least 15 cases, and 20 are better"<br>4.124 screen: "write at least 15 with the right answer" | X1 |
| 11 | 3 | The 20 questions of Monday night are never used again. Wednesday starts the test cases from zero, and does not say that 26 of its 56 cases are Monday's golden questions (checked in the two data files). | 2.124 screen: "write 20 questions, 5 of them without an answer in your documents"<br>4.09 notes: "All cases together are the test set, here 56"<br>4.124 notes: "The wrong answers that you collected last night are your first cases" | X2, X4 (4.09, 4.124) |
| 12 | 3 | A promise without a clear answer. The answer is on 4.67, but the slide does not say so. | 3.27 notes: "On Wednesday we count how often such a line fails"<br>4.67 notes: "the last sentence of our prompt did not help either" | X4 |
| 13 | 3 | A promise that is not kept: false notes in the memory of an agent do not come on Wednesday. | 3.80 notes (deeper): "Notes should take facts only from places that you trust, and we come back to this tomorrow" | X3 (promises only what comes) |
| 14 | 3 | A promise that is not picked up. Tuesday speaks about a dangerous pair, Wednesday about three things. | 3.103 notes: "The danger is the pair, and we come back to it tomorrow"<br>4.60 notes: "Each of the three is useful, and most apps have one or two" | X4 |
| 15 | 3 | The homework of Sunday is never asked for. | 1.124 screen: "Bring one answer that is wrong"<br>2.35 notes: "This was the extra task for last night. Who asked a model, and which number did you get?" | X2 |
| 16 | 2 | **Top-k** and **score** change their meaning from tokens to chunks. | 1.40 screen (deeper): "**Top-k** keeps the k most likely tokens"<br>2.63 notes: "The letter k is only a name for how many you take" | X2 |
| 17 | 2 | **Parameters** are numbers inside the model on Sunday, and inputs of a function on Tuesday. | 1.12 screen: "What it learned is stored in its **parameters**. These are numbers"<br>3.18 screen: "its parameters (the inputs) as a JSON schema" | X3, XG (Tool schema) |
| 18 | 2 | **Vector**: one for each token on Sunday, one for a whole text on Monday. | 1.30 screen (deeper): "A **vector** is a list of numbers. The token id is a row number in a large table"<br>2.69 screen: "An **embedding** is a list of numbers (a **vector**) that a model calculates for a text" | X2 |
| 19 | 2 | **Evaluator** (or checker) and **judge** (or grader) are the same kind of call. The slides do not connect them. | 3.56 screen: "the other checks the text with one clear question (the evaluator)"<br>4.32 screen: "In Lab 4A and in many texts the judge is called a **grader**" | X4 |
| 20 | 3 | A thousand questions cost 21 cents on Monday and 74 cents on Wednesday. Both are right, and the reason is not given. | 2.39 screen: "$0.07 for 1,000 questions"<br>2.39 notes: "The output costs the same in both ways, about 14 cents for 1,000 questions"<br>4.91 notes: "So a thousand questions cost 74 cents" | X4 |
| 21 | 3 | A university costs about $29 a day on Sunday and about $30 a month on Wednesday. Both are right, but the numbers of questions are very different (three a day, four a month). | 1.60 notes: "so 28.80 dollars a day"<br>4.92 screen (deeper): "40,000 × $0.00074 = about $30" | X4 |
| 22 | 2 | **Context window** is defined again as new, with the same picture of the desk. | 1.45 notes: "Think of the window as the desk in front of the model"<br>2.06 notes: "We need this word all day, so let us be exact"<br>2.06 notes: "Think of a desk" | X2 |
| 23 | 2 | **Stateless** is defined again as new. | 1.57 screen: "**Stateless** means that the model keeps nothing between two calls"<br>2.07 screen: "A model is **stateless**: it keeps nothing after a call" | X2 |
| 24 | 2 | **Error analysis** is presented as new on Wednesday. | 2.101 notes: "**Error analysis** means that you open each miss, write down the reason, and count the reasons"<br>4.24 notes: "Read the three columns from left to right" | X4 |
| 25 | 2 | **Jitter** has two definitions: a small change of the wait, and a wait that is chosen freely between 0 and the limit. | 1.63 screen (deeper): "**Jitter** changes each wait a little at random"<br>4.100 screen (deeper): "**Jitter** picks a random time between 0 and this wait" | X4, XG |
| 26 | 2 | **Thinking tokens** are called reasoning tokens on Wednesday. | 1.114 screen: "writes hidden **thinking tokens** before the visible answer"<br>4.90 screen (deeper): "the model first writes hidden reasoning tokens" | X4 |
| 27 | 2 | **Session** is the login data on Tuesday and one conversation on 4.61. | 3.39 screen (deeper): "the data that the app keeps for one logged-in user"<br>4.61 screen (deeper): "at most two of these three in one session"<br>4.71 notes (deeper): "It must come from the session on the server" | X4 (4.61, 4.71) |
| 28 | 2 | **Typed output** in the grading table is a new name for structured output. | 1.89 screen: "**Structured output** means that the model answers in a fixed form"<br>5.06, figure `sixty`: "Prompt and typed output" | X5 |
| 29 | 3 | The same system message is quoted with other words. | 2.125 notes: "you are the assistant of the registration desk"<br>3.07 notes (deeper): "It only says "you are the registration assistant"" | X2 |
| 30 | 2 | The **knowledge cutoff** of Sunday is not named where Monday needs it. | 1.42 screen: "The **knowledge cutoff** is the date where the training data ends"<br>2.34 notes: "Yesterday we said that a model learns from a huge amount of text" | X2 |
| 31 | 2 | **Log** is defined on two days, and Wednesday names only the trace as known. | 3.06 screen: "a **log**, the file in which a program writes down what it did"<br>4.111 notes: "On Tuesday you read a trace" | X4 |
| 32 | 5 | The glossary sends **Deployment** to a slide that does not define it. | glossary: "Deployment \| The app runs on a computer where other people can use it at any time. \| What runs where: browser, server, provider"<br>4.105 screen: "**Deployment** means: the app runs on a computer where other people can use it at any time" | XG |

## By hand, outside the slides

The figure `readme` in `tools/figs/day5.py` (slide 5.08) says "1. first prompt", "2. clear prompt" and "3. friendlier prompt". Finding 9 is true there too. Better: "1. first version", "2. clear version (new prompt, three rules)" and "3. friendly version". After this, look at the picture, because the second line is longer.

## Replacements

X1 to X5 belong to `content/slides-day1.md` to `content/slides-day5.md`, and XG belongs to `content/glossary.md`. Tested on a copy: each old text is in its file exactly once, also when all are applied in order. After that, `tools/check_slides.py` says OK for all five days and the glossary still builds. No title changes.

```python
X1 = [
    # 1.42
    ("Seats, weather and today's date sound live, and training taught the model to be careful there.",
     "Free seats sound live, and training taught the model to be careful there. It is not always careful: on Tuesday you see how it invents today's date."),
    # 1.83
    ("For your project, collect 20 to 50 real messages, the difficult ones too, and let a person write the right answers.",
     "For your project, collect real messages, the difficult ones too, and let a person write the right answers. On Wednesday night you need at least 15 of them, and 20 to 50 are better."),
    # 1.108
    ("on Tuesday the same form decides which tool the assistant uses.",
     "on Tuesday the same form decides which path a message takes."),
    # 1.119
    ("write ten realistic examples yourself and say so in the README.",
     "write ten realistic examples yourself and say so in the description of your project."),
    # 1.124
    ("The README needs them tomorrow night anyway.",
     "Tomorrow night you need them for the first page of your project."),
]

X2 = [
    # 2.06
    ("[CORE] We need this word all day, so let us be exact.",
     "[CORE] You know the context window and the picture of the desk from yesterday. We need both all day, so we look at them once more."),
    ("Think of a desk: the model can read only the papers that lie on it.",
     "The model can read only the papers that lie on the desk."),
    # 2.07
    ("A model is **stateless**: it keeps nothing after a call.",
     "You know from Sunday that a model is **stateless**: it keeps nothing after a call."),
    # 2.34
    ("Yesterday we said that a model learns from a huge amount of text.",
     "Yesterday we said that a model learns from a huge amount of text, and that this text ends at the knowledge cutoff."),
    # 2.35
    ("Who asked a model, and which number did you get?",
     "Who asked a model, and which number did you get? You also looked for one wrong answer about your city or your work. Let two people read theirs."),
    # 2.63
    ("The letter k is only a name for how many you take.",
     "The letter k is only a name for how many you take. On Sunday the model gave scores to tokens, and top-k was a setting that kept the best tokens. Here the search gives scores to chunks, and top-k keeps the best chunks."),
    # 2.69
    ("Think of a map of a city.",
     "On Sunday each token had a vector inside the LLM. Here one vector stands for a whole text. Think of a map of a city."),
    # 2.124
    ("your repo exists, and its README has the problem and 5 example inputs",
     "your **repo** (a project folder on GitHub) exists. Its **README** (the text on its first page) has the problem and 5 example inputs"),
    ("The README needs two things, the problem in a few sentences",
     "Repo is short for repository. GitHub is a website that keeps the files of a project and their old versions, and an account is free. The project page shows each click. The README needs two things, the problem in a few sentences"),
    ("The other lines prepare tomorrow night, when the first version must work.",
     "The documents prepare tomorrow night, when the first version must work. The questions become your test cases on Wednesday."),
    # 2.125
    ("The system message had one line, you are the assistant of the registration desk, and",
     "The system message had one friendly line, you are the registration assistant, and"),
]

X3 = [
    # 3.08
    ("and it did not say that it was guessing.",
     "and it did not say that it was guessing. On Sunday the same model was careful about the free seats and said that it has no access to live systems. You cannot count on that."),
    # 3.18
    ("Cover the left side with your hand and ask: could you use this tool? That is the position of the model.",
     "Cover the left side with your hand and ask: could you use this tool? That is the position of the model. The word parameters has another meaning than on Sunday. There it meant the numbers inside the model, and here it means the inputs of a function."),
    ("In strict mode the provider allows only tokens that fit the form,",
     "Strict mode is the constrained decoding of Sunday, now for the inputs of a tool: the provider allows only tokens that fit the form,"),
    ("So the check in our code stays.",
     "On Sunday we used an enforced schema for a normal reply. For tool calls, this address does not enforce it. So the check in our code stays."),
    # 3.51
    ('You know the second gate from yesterday, it is the line below which we say "not found".',
     'The second gate in this picture is the threshold from yesterday, the score below which we say "not found". Yesterday it was called Gate 1, and Gate 2 was the model. Today a gate is always code.'),
    # 3.80
    ("Notes should take facts only from places that you trust, and we come back to this tomorrow.",
     "Notes should take facts only from places that you trust. Tomorrow we look at attacks that come in with a text from outside."),
    # 3.90
    ("[CORE] Take our lab as the example.",
     "[CORE] On Sunday a host was a company that runs an open-weight model. In MCP the word has another meaning: the host is the app. Take our lab as the example."),
]

X4 = [
    # 4.09
    ("[CORE] All cases together are the test set, here 56.",
     "[CORE] You know the word test set from Sunday. Here it has 56 cases. The 26 golden questions of Monday are among them, and now each one also says what must be true of the answer."),
    ("the chat of the shop, the wrong answers from last night, without names.",
     "the chat of the shop, the questions that you wrote on Monday night, the wrong answers from last night, all without names."),
    # 4.15
    ("It gets smaller, but the providers do not promise the same answer.",
     "Our model ignores this setting. With a model that uses it, the variation gets smaller, but the providers do not promise the same answer."),
    # 4.24
    ("[CORE] Read the three columns from left to right,",
     "[CORE] On Monday you did an error analysis for the search. Now we do it for the whole app. Read the three columns from left to right,"),
    # 4.32
    ("[CORE] It is a normal request, with a form like the ones from Sunday.",
     "[CORE] It is a normal request, with a form like the ones from Sunday. The evaluator of yesterday was a call of the same kind. It sent a text back for a repair, and a judge only gives a verdict for our test."),
    # 4.52
    ("[CORE] Read the left column aloud in a friendly voice,",
     "[CORE] On Sunday the injection was an instruction inside the data. This page shows that a false fact is enough. Read the left column aloud in a friendly voice,"),
    # 4.60
    ("At the bottom is the way in which the data reaches them.",
     "At the bottom is the way in which the data reaches them. Yesterday you saw a dangerous pair, read_file and send_email. These are the private data and the way out. The text from outside is the third part."),
    # 4.61
    ("an agent has at most two of these three in one session, or",
     "an agent has at most two of these three in one session (here: one conversation), or"),
    # 4.67
    ("For the parking fine there is no other page.",
     "For the parking fine there is no other page. Yesterday I promised to count how often a line in the prompt fails. This line failed in 24 of 24 answers."),
    # 4.69
    ("Now the dot. Anybody can buy a name",
     "Now the dot. The host is here the name of the computer in a web address, and it has nothing to do with the host of yesterday. Anybody can buy a name"),
    # 4.71
    ("It must come from the session on the server.",
     "It must come from the session, the data that the server keeps for one logged-in user."),
    # 4.90
    ("the model first writes hidden reasoning tokens.",
     "the model first writes hidden thinking tokens."),
    # 4.91
    ("So a thousand questions cost 74 cents.",
     "So a thousand questions cost 74 cents. On Monday we counted about 21 cents for a thousand questions, with only the rules and the answers. That was simple RAG, with one call and no tools."),
    # 4.92
    ("[DEEPER] The 10,000 students and the 4 questions are my guess, so let them put in their own numbers.",
     "[DEEPER] The 10,000 students and the 4 questions are my guess, so let them put in their own numbers. On Sunday we took 8,000 students with three questions a day, and that was about $29 a day. How often people ask decides the bill."),
    # 4.100
    ("[DEEPER] Backoff means: wait longer after each failure.",
     "[DEEPER] Backoff means: wait longer after each failure. A slide of Sunday shows it too. There jitter changed each wait only a little. Here it chooses the whole wait at random, and this is a second common form."),
    # 4.111
    ("On Tuesday you read a trace. It shows every step of one request,",
     "You know the words log and trace from Tuesday. A trace shows every step of one request,"),
    # 4.124
    ("The wrong answers that you collected last night are your first cases.",
     "The wrong answers that you collected last night are your first cases, and the questions that you wrote on Monday night are the next ones."),
]

X5 = [
    # 5.06
    ("Each team goes through the five lines and marks what is missing.",
     "Typed output is the structured output of Sunday, the form that your code reads. Each team goes through the five lines and marks what is missing."),
    # 5.08
    ("Read the line with the third version:",
     "In version 2 we changed the prompt and the search together, so we do not know which one helped. Say that in a README too. Read the line with the third version:"),
    # 5.20
    ("three runs each, with the first prompt and with the clear prompt.",
     "three runs each, with the first version and with the clear version of the app. The clear version had a longer prompt and three rules from the search in place of one."),
]
XG = [
    ("Faithfulness | The share of the statements in an answer that the chunks support. | Evaluating the answer: faithfulness and relevance",
     "Faithfulness | The share of the statements in an answer that the chunks support. | Evaluating the answer: faithfulness and relevance\nRepo (repository) | The folder of a project on GitHub, with its old versions. The README is the text on its first page. | Tonight"),
    ("Tool schema | What the model knows about a tool: name, description and the form of the inputs. | The tool schema",
     "Tool schema | What the model knows about a tool: name, description and the form of the inputs, which are called parameters. | The tool schema"),
    ("Jitter | A random part in each wait, so that not everybody comes back at the same moment. | Retries: backoff with jitter",
     "Jitter | A random change of each wait, so that not everybody comes back at the same moment. It can be small, or the whole wait is random. | Retries: backoff with jitter"),
    ("Deployment | The app runs on a computer where other people can use it at any time. | What runs where: browser, server, provider",
     "Deployment | The app runs on a computer where other people can use it at any time. | Deployment"),
]
```
