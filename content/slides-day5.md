# Day 5 · Show it

Slides for Thursday 31 December 2026. Format and rules: `content/02-slide-style.md`.
Every answer and number is from the runs of this week, saved in `labs/saved/`. The messages and answers in the revision are from the saved run of `project/example/project.ipynb`. The students in the examples are invented.

## Welcome

### 5.01 · Title
Type: title
Screen: SDAIA ACADEMY · Building Applications on Large Language Models · Day 5: Show it · 27 to 31 December 2026 · Instructor: Musa Ibn Rashid
Notes: Good morning. First we put the whole week together in one picture. Then you show what you know, and after lunch you show what you built. Ask everybody to open the laptop, connect the charger, and open the course site now, so that any problem with the internet appears before the exam and not in it. The exam itself opens at about 9:20.

### 5.02 · Today
Type: table
Screen: When · What | 9:00 · revision: the whole system in pictures | about 9:30 · theory exam, one hour | after the exam · other kinds of agents | then · last work on the projects, I visit every team | 12:00 · lunch | 1:00 · the final link is submitted before 1:00, and the presentations start | 2:30 · one last test, without marks | by 3:00 · the week in one picture, and goodbye
Notes: Read it once. The line that matters is one o'clock: the final link of the repository has to be on the project page before the first team starts. Teams that present late may not improve the repository while the others speak, that would not be fair. If the exam starts a few minutes late, everybody still gets the full hour.

## The whole system

### 5.03 · The whole system
Type: section
Screen: 01 · The whole system · Everything from this week in one picture. Then we open each part and look inside.
Notes: You learned the parts one after the other. Now we put them together, because in the exam and in your project they always work together. We look at one big picture, then we go into each part, and at the end we send one real message through all of them. This takes about 20 minutes. Close the laptops and look at the screen.

### 5.04 · An LLM application with tools
Type: diagram
Screen: fig:s5-system · The model decides, your code does the work, and the app gets an answer in a fixed form.
Notes: Start at the left with the message and follow the arrows with your finger. The message goes to the model together with the system prompt. The model can answer at once, or it asks for a tool, and there are two kinds here: the search in your documents and your own function. The tool result goes back to the model, and at the end it writes JSON for the app. Ask the class: which of these boxes are Python, and which one is the model? Only the dark box is the model, everything else is your code or your text.

### 5.05 · Prompt engineering: the six blocks
Type: diagram
Screen: fig:s5-prompt · The six blocks go into the system message, and the code sends them with every request.
Notes: Look at the small picture on top first: we are in the green box, the system prompt. Then read the stack from top to bottom, one line for each block. The lines are from the finished example, the desk agent of Olive House. The message of the tenant is not in the stack, because it changes each time. Ask: which block do you take out first if the prompt has to be shorter, and what gets worse then? Often it is the examples, and then the answers follow the pattern less well.

### 5.06 · Model and JSON output
Type: diagram
Screen: fig:s5-json · The schema gives the shape. Pydantic checks it before your app uses the answer.
Notes: Begin at the left: the prompt and the message go into the model. The JSON schema above tells it which fields the reply must have, and the yellow card is a real reply from the example. Then Pydantic checks it. A valid reply goes on to the app, and an invalid one goes back to the model with the error message. The way back is from Sunday. The finished project example does not have it, and a team can add it. Ask: what would happen in your app without the schema? Each reply could have another shape, and your code would not find the answer in it.

### 5.07 · Search in documents: RAG
Type: diagram
Screen: fig:s5-rag · Both lanes meet at the index: the first one fills it, and the second one searches in it.
Notes: There are two lanes, so read them one after the other. The upper lane runs once, before anybody asks: the handbook is cleaned, cut into 12 chunks, and each chunk becomes numbers. The lower lane runs for each question. The question becomes numbers too, the search compares them with the index, and the three best chunks go to the model. Here the agent searched for "water leak emergency", and the answer names handbook.1 as its source. Ask: in which lane does the model write something? Only at the end of the lower one. The upper lane needs an embedding model and Python.

### 5.08 · The four steps of a tool call
Type: diagram
Screen: fig:s5-tools · The model only writes what it wants. The function runs in your code.
Notes: The left column is the model and the right column is your Python. Follow the numbers: your code sends the message with the tool descriptions, the model replies with a tool call, your code runs the function, and the result goes back. Only then the model writes the answer. This is a real run about the kitchen tap in flat 14. Ask: how many requests to the model were that? Two, one before the function and one after it.

### 5.09 · The agent loop
Type: diagram
Screen: fig:s5-loop · Reason, act, observe, and then again, until one of the two exits is reached.
Notes: Start at the dark box and go around once: the model reasons, your code acts, the model observes the result. Then it begins again with one more result in the messages. Now point at the two exits. On the right the model asks for no tool, so the answer is ready. On the left the limit is reached, six steps in the example, and the user reads that a person will help. Ask: who decides at each exit that the loop ends? On the right it is the model, and on the left it is your code.

### 5.10 · One message through the whole system
Type: diagram
Screen: fig:s5-message · A real run of the finished example, the desk agent of Olive House.
Notes: Read the message aloud and then follow the six numbers. The tenant asks two things: how long a repair can take, and when somebody comes. So the model asks for both tools, the handbook for the first part and the repair list for flat 8 for the second part. Both results go back, and the answer has one sentence for each. Look at the last two fields: the source is handbook.5, and nobody at the desk has to do anything. Ask: where in your own project is number 3, and which tools stand there? After this slide give them a short break of five minutes, and open the exam.

## Exam

### 5.11 · Theory exam: 30 questions, one hour
Type: activity
Screen: Theory exam · Days 1 to 3, mostly Days 1 and 2 · Closed book: only the exam page is open, no notes, no phone, no AI · Check your name before you start, you can submit only once · You can jump between the questions. An empty answer counts as wrong, so guess · The work is saved on your computer after each click
Notes: Read the five points aloud, then let them open the page together. If somebody has no internet, the page still works once it is loaded, and it sends the result later. Walk through the room during the hour. Write the end time on the board. After you submit, stay quiet and leave the room if you like, the others are still working. You see your score at once, but not which answers were wrong, because we talk about that together.

### 5.12 · Finished early?
Type: list
Screen: Close the laptop, quietly · Do not talk about the questions in the room · Take a break until the hour is over · Then sit with your team
Notes: Leave this slide on the screen for the whole hour, with the end time on the board beside it. The first people finish after about half an hour. After the exam give everybody ten minutes outside. In this break open the results page and look for the questions that most people missed. Take the worst two and explain them in three minutes when they come back.

## Other ways to build an agent

### 5.13 · Other ways to build an agent
Type: section
Screen: 02 · Other ways to build an agent · Six kinds that you meet in products today, and how to choose one.
Notes: You know one agent now, a model with tools in a loop. Products like coding agents or voice agents look very different, and inside they have the same loop. In each picture the loop stands in the same place with the same colours, so look for what is new around it. This part takes about 20 minutes.

### 5.14 · Agentic RAG
Type: diagram
Screen: fig:a5-rag · New here: the model makes three decisions about the search.
Notes: Point at the loop in the middle first, this is what you built. Then read the three yellow boxes on the left. In simple RAG your code searches once for each question, with the words of the user. Here the model decides if it searches, with which words, and if it needs a second search, because the guest asks two things. It costs more requests, and the time is different for each question. It fails when the model skips the search and answers from memory. Ask: is the agent of your project agentic RAG? Yes, if search_documents is one of its tools. The request is an invented example. Source: docs.langchain.com/oss/python/langchain/retrieval and docs.langchain.com/oss/python/langgraph/agentic-rag, checked on 31 December 2026.

### 5.15 · Deep research agent
Type: diagram
Screen: fig:a5-research · New here: a lead agent gives parts of the work to subagents, which search at the same time.
Notes: Start with the lead agent in the middle. It writes a plan and saves it, so that the plan is still there when the context window gets full. Then it starts subagents, and each one searches the web with its own context window. The lead joins the short results and can start another round. When it has enough, a last step puts the sources into the report. Anthropic says that such a system uses about 15 times more tokens than a chat, and that it fits badly when the parts depend on each other. Ask: for which question would you pay 15 times more? The request is an invented example. Source: anthropic.com/engineering/multi-agent-research-system, checked on 31 December 2026.

### 5.16 · Coding agent
Type: diagram
Screen: fig:a5-coding · New here: the agent can test its own work, inside a sandbox.
Notes: Begin on the right, in the dashed box. The agent reads files, changes them, runs the tests, reads the error, and goes around again. The tests are the reason why this works so well: the agent sees by itself that something is wrong. The dashed box is the sandbox, a closed area that limits what the agent can change. Products do this in different ways: in Claude Code the sandbox covers only the commands, you turn it on yourself, and the file tools have their own permissions. For a risky action a person approves, that is the box on the left, and in some modes a second model checks the action instead. It fails when there are no tests, because then nothing tells the agent that it is wrong, and a text in a file or on a web page can try to give it orders. Ask: which three actions would you never allow without a question? The request is an invented example. Source: code.claude.com/docs/en/how-claude-code-works, code.claude.com/docs/en/sandboxing, code.claude.com/docs/en/permissions and code.claude.com/docs/en/permission-modes, checked on 31 December 2026.

### 5.17 · Deep agent, or agent harness
Type: diagram
Screen: fig:a5-deep · New here: helpers around the loop, for work that takes many steps.
Notes: The loop in the middle is the same again. Everything around it is called the harness, and it helps with one problem: a long job does not fit into one context window. Go around the picture: a to-do list, files for long results, skills that are loaded only when they are needed, subagents, memory, and a summary of old messages. In LangChain's Deep Agents the summary starts when 85% of the window is full. At the bottom a person approves important steps. It costs more to build and to understand, and a summary can lose a detail that you need later, so the old messages are also saved in a file. Ask: which of these helpers did you already see this week? Memory and the summary on Monday, skills and subagents on Tuesday. The request is an invented example. Source: langchain.com/blog/context-engineering-deep-agents-remember and docs.langchain.com/oss/python/deepagents/overview, checked on 31 December 2026.

### 5.18 · Computer-use agent
Type: diagram
Screen: fig:a5-computer · New here: the agent sees the screen, and it uses the mouse and the keyboard.
Notes: Start with the screen on the right. Your code takes a screenshot, and it goes to the model as a tool result. The model says where to click or what to type, and your code does it. Then a new screenshot shows what happened, and the loop goes on. This is for programs that have no other door for code. Each screenshot costs about 1,000 to 1,800 tokens with Claude, it is slow, and the model can click in the wrong place. A web page can also contain orders for the agent, so it works on a separate computer and a person confirms the important steps. Ask: would you give it your own laptop, with your mail open? The request is an invented example. Source: platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool and developers.openai.com/api/docs/guides/tools-computer-use, checked on 31 December 2026.

### 5.19 · Voice agent: chained or speech-to-speech
Type: diagram
Screen: fig:a5-voice · New here: sound goes in and sound comes out. Both kinds can call tools.
Notes: There are two lanes, and the loop is in the middle of both. In the upper lane three parts work one after the other: speech becomes text, the agent answers in text, and the text becomes speech. You can read and check the text between the steps, and you can change one part without the others. In the lower lane one model hears and speaks directly, and it can handle interruptions. There you have no text step in the middle where your code can check the answer first. Ask: which one would you take for a bank, and why? Many would take the upper one, because the bank can check each text before it is spoken. The request is an invented example. Source: developers.openai.com/api/docs/guides/voice-agents, checked on 31 December 2026. The page also lists a third kind, GPT-Live, which is not in the picture.

### 5.20 · Six kinds of agent side by side
Type: diagram
Screen: fig:a5-six · The loop in the middle is the same in all six.
Notes: Look only at the colours first: six times the same loop. The grey parts are what each kind adds. Then read the green lines, one for each picture. Let six people take one picture each and name an app where they would use it. More parts around the loop cost more tokens, more time and more work for testing, so each part needs a reason. The pictures repeat slides 5.14 to 5.19, and the sources stand there.

### 5.21 · Which one do I need?
Type: diagram
Screen: fig:a5-tree · Start at the left, and stop at the first "yes".
Notes: Read the questions from the left to the right and stop at the first yes. Sorting a message is one model call. If the steps are always the same, you write a workflow, and it is cheaper and easier to test than an agent. If the model has to choose the steps, take one agent with a few tools. Agentic RAG is in this box too: it is one agent, and search is one of its tools. Only when that is not enough, look at the other kinds on the right. Most projects in this room are one agent with tools and document search, and that is the right size. Anthropic gives the same advice: find the simplest solution, and add more only when it helps. An agent costs more, and a small mistake in one step can grow in the next ones. Ask each team: at which yes do you stop? Source: anthropic.com/engineering/building-effective-agents, checked on 31 December 2026.

## Your project

### 5.22 · The last hours of your project
Type: section
Screen: 03 · The last hours of your project · Until lunch you finish your agent and your repository. These slides show what gives points.
Notes: From now until lunch the teams work and you walk. Plan about five minutes for each team. Start with the teams that were not running last night, because they need the most help. Say that a small thing which is finished gets more points than a large thing that is nearly finished.

### 5.23 · Project grading: 60 points
Type: diagram
Screen: fig:sixty · Say yes to a line only if you can open the file and point at it
Notes: Leave this slide on the screen while the teams work. The five lines are the five steps of the project page. Each team goes through them and marks what is missing. Point at the three green numbers: the prompt with the schema, the knowledge, and the tools are 15 points each, so a missing one costs a quarter of the project. When you visit a team, ask them to open the cell for one line of your choice. If they start to explain and nothing opens, that line is not done yet.

### 5.24 · What to finish first
Type: table
Screen: Missing · Start here | It does not run from top to bottom · Runtime, "Restart session and run all", then repair the first red cell | The search finds the wrong chunk · give each topic its own title, and run Step 3 again | The agent does not call your tool · does its description say what comes back? | The answer is free text · send the output schema in the loop, as in the starter notebook | No test prompts · run five: documents, your other tool, both, no answer, free
Notes: The order is on purpose. A notebook that stops in the middle costs points in every other part, so that comes first. Then the search, because a wrong chunk gives a wrong answer and no prompt can repair it. For the tool, the function is nearly always fine and the description is not. The model reads only the name, the description and the inputs. Then test it with a question that only this tool can answer. The test prompts come last. They take ten minutes when the agent works, and their output has to be saved in the notebook.

### 5.25 · Example README
Type: diagram
Screen: fig:readme · The finished example on the project page. A few lines are enough
Notes: This is the README of the finished example, the desk agent of Olive House. It says what the agent does, which tools it has, who is in the team, and how to run it. That is all we ask for. On the right you see what is in the repository: the notebook with its outputs, the documents, and this file. No key is in any of them. If your data is invented, say it, as they do in the last line. Teams that have no README yet can write it in five minutes now.

### 5.26 · What breaks a live demo
Type: table
Screen: What can happen · What you do about it | "429, waiting" in the middle of the demo · do not run the whole notebook again at 12:55. The free key allows 15 requests a minute | The room has no internet · a recording of the screen, on the laptop and not in the cloud | Colab was asleep and forgot everything · run all cells when the team before you begins | The answer is wrong today · keep the last good output in the notebook, and talk about it
Notes: Each of these has happened to somebody. The limit belongs to the project of the key, so two people of a team who use the same key also share the 15 requests. The checked limit is from 26 December 2026 and it can change. The last line is the most important one: a wrong answer on the stage is not a disaster if you can say why it happens.

### 5.27 · Presentation: seven minutes
Type: diagram
Screen: fig:seven · Most of the time is for the demo and for how the agent works
Notes: One minute for the use case: who uses the agent, and what it does for them. Three minutes demo with two messages. Two and a half for how the agent works: the system prompt, the output schema, the documents and the tools, and only the parts that are special in your project. Half a minute for what you would do with another week. I stop you at seven minutes, so practise once with a clock. Slides are allowed and not needed.

### 5.28 · A clear demo and an unclear demo
Type: compare
Screen: Say first, then press · "This guest asks for a rule and for a free room. The agent has to call both tools." · Then you run it, and everybody can check | Press, and hope · Nobody knows what should come out: "So this is our agent, and you can type something, and it answers, as you can see"
Notes: Ask the room why the first one is stronger, before you say it. The audience knows what a right result looks like before it appears, so they can judge. It also makes you choose the example with care. Take two messages: one that shows what the agent is for, and one that needs both tools or has no answer. Show the tool calls too, because they prove that it is an agent. The demo is three of the ten points.

### 5.29 · Questions after the presentation
Type: quiz
Screen: Why did the agent call this tool, and not the other one? · What does your agent say when no document has the answer? · What happens when the model gives you something that your schema does not allow? · Choose any line in this cell. What does it do?
Notes: These are the real questions, so nobody is surprised. For the last one I point at the line and at the person. Everybody in the team has to be able to answer, also about code that came from an AI tool. If you find a line now that nobody can explain, look it up or delete it. Let the teams ask each other for five minutes before lunch.

### 5.30 · Before you go to lunch
Type: list
Screen: Open the link of your repository in a private window of the browser, where you are not logged in. Can you see it? · Search the repository for your key. Search the saved outputs too · Open the notebook on GitHub. Are the outputs there? Are the documents and the README there too? · Submit the project form before 1:00 pm, one person for the team · Copy the recording to the laptop that you present with
Notes: The private window finds the most common problem: the repository is still private, and I see an error page. If a key is in there, delete the key at the provider first and then clean the file, because the old commit still shows it. The form can be sent as often as you like, only the last one counts. Look at the project page together and check that every team is on your results page before you eat.

## Presentations

### 5.31 · Presentations
Type: section
Screen: 04 · Presentations · Seven minutes, then three for questions
Notes: The first team connects its laptop during lunch, and each next team during the questions of the one before. Give one person the clock: a sign at six minutes, stop at seven. Applause after each team. Write your points directly after each presentation, because after eight teams you do not remember the second one.

### 5.32 · Order of the presentations
Type: diagram
Screen: fig:slots · Draw a number, and write your team beside the time
Notes: Put the numbers on paper into a cup before lunch and let each team draw one. Write the names on the board beside the times. Each place is eleven minutes: seven, three, and one to change the laptop. With fewer than eight teams everybody gets a little more time for questions. If a team is not ready, it moves to the end once.

### 5.33 · Presentation grading: 10 points
Type: table
Screen: Part · Points · Full marks | The use case is clear · 3 · I know who uses the agent, and what it does for them | The demo works · 3 · two messages, and we see the tools that were called. A recording is fine | How the agent works · 2 · its prompt, its schema, its documents and its tools | Answers · 2 · any member can explain any line
Notes: Leave this on the screen while the first team gets ready. Say that the listeners know now what to look for as well. A recording instead of a live demo costs nothing if you say that it is one. What costs points is a demo that nobody can check, because the tool calls are hidden.

### 5.34 · While you listen
Type: list
Screen: Write one question. The best ones start with "What happens if ..." · Write one thing that you would take for your own app · After each team, two people from the room ask first, then I ask
Notes: This keeps the room awake for ninety minutes and gives each team something to take home. Collect the papers and give them to the teams at the end. If nobody asks, take the question that is always good: what happens if I send it a message in Arabic?

## Last test and goodbye

### 5.35 · Post-test, without marks
Type: activity
Screen: Post-test · 20 questions, 15 minutes, no marks · The same ideas as on Sunday, with other examples · Afterwards you see both of your scores, and the reason for each answer
Notes: Say again that it does not count for the grade. It measures the course. Use the same laptop and browser as on Sunday if you can, because the page compares the two scores on the device. Give them the full fifteen minutes. When most people are done, ask who has more points than on Sunday, and ask one person which question they would have missed four days ago.

### 5.36 · Three questions, before and now
Type: diagram
Screen: fig:then-now · The same model all week · We added a form, documents, tools and checks in code
Demo: yes
Notes: Six real answers of the same small model. The first pair is from Sunday evening, 12 was the number that everybody had at home. The second is from Tuesday morning, before it had tools. In the third the app was already good, then somebody from outside wrote a page, and one line of code took that page out again. Let three people read one line each. We never changed the model. If you remember one picture of this week, take this one.

### 5.37 · Summary of the week
Type: diagram
Screen: fig:s5-week · You can build every box of this picture now.
Notes: This is the picture from this morning, without the numbers. Let the class explain it: point at a box, and one person says what it does and on which day we built it. The prompt and the JSON answer are from Sunday, the search in documents is from Monday, your own tool and the loop are from Tuesday. Then ask each team which box was the hardest in its own project. Take a photo of this slide if you want one picture from the week.

### 5.38 · What stays true, and what to look up again
Type: compare
Screen: Keep this · Test cases with facts that must be true · Rights are checked in code · Every answer shows its source · A person says yes before something is sent or paid | Look this up again · the best model, and its price · the free limits · names of functions in a library · how long a text may be
Notes: Models and prices will change before the summer. Our own notebooks already use library versions that are different from most examples on the web. If you see a slide of this course in two years, trust the left side and check the right side. When a new model comes out, you know what to do: one word in the first cell, run the cases, look at the groups.

### 5.39 · Where to go next
Type: table
Screen: You want to · Start with | see how others build agents · "Building effective agents", an article by Anthropic | train or change an open model · the free LLM course of Hugging Face | protect an app for real users · the OWASP Top 10 for LLM applications | run a model without the internet · Ollama, on your own laptop | read everything again · our site. It stays online, with the labs and the solutions
Notes: All links are on the resources page. Do not start with all of them. Take the one that your project needs next. The second line is the part that we left out on purpose, because most applications do not need it. If you want to try it, the course of Hugging Face is free and starts slowly.

### 5.40 · Next week
Type: list
Screen: Give your app to one person who really has the problem · Watch, and do not help · Read twenty lines of the log · Write three new test cases from what went wrong
Notes: This is worth more than another feature. The first real person will ask something that is not in your five test prompts, usually in the first minute. Everything that they need to continue is in the notebooks. If one team wants to go on with its project, write down their names now and offer them a call in January, if you have the time.

### 5.41 · Thank you
Type: rule
Screen: You built an agent this week, with your own documents and your own tool. The slides, the labs and the solutions stay on the course site.
Notes: Thank them for the week, and thank the people by name who helped others in the labs. Ask for one word from each person about the week, it takes two minutes. Give back the papers with the questions from the presentations. Remind them to delete the API keys that they do not need any more. Take a photo together if everybody agrees.

Total slides: 41
