# Day 5 · Show it

Slides for Thursday 31 December 2026. Format and rules: `content/02-slide-style.md`.
Every answer and number is from the runs of this week, saved in `labs/saved/`. The students in the examples are invented.

## Exam

### 5.01 · Title
Type: title
Screen: SDAIA ACADEMY · Building Applications on Large Language Models · Day 5: Show it · 27 to 31 December 2026 · Instructor: Musa Ibn Rashid
Notes: Good morning. No new topics today. First you show what you know, then you show what you built. Ask everybody to open the laptop, connect the charger, and open the course site now, so that any problem with the internet appears before the exam and not in it. Check that the Theory exam link is there. If it is not, reload the page once.

### 5.02 · Today
Type: table
Screen: When · What | 9:00 · theory exam, one hour | after the exam · last work on the projects, I visit every team | 12:00 · lunch | 1:00 · the final link is submitted before 1:00, and the presentations start | 2:30 · one last test, without marks | by 3:00 · the week in one picture, and goodbye
Notes: Read it once. The line that matters is one o'clock: the final link of the repository has to be on the project page before the first team starts. Teams that present late may not improve the repository while the others speak, that would not be fair. If the exam starts a few minutes late, everybody still gets the full hour.

### 5.03 · Theory exam: 30 questions, one hour
Type: activity
Screen: Theory exam · Days 1 to 4, seven or eight questions for each day · Closed book: only the exam page is open, no notes, no phone, no AI · Check your name before you start, you can submit only once · You can jump between the questions. An empty answer counts as wrong, so guess · The work is saved on your computer after each click
Notes: Read the five points aloud, then let them open the page together. If somebody has no internet, the page still works once it is loaded, and it sends the result later. Walk through the room during the hour. Write the end time on the board. After you submit, stay quiet and leave the room if you like, the others are still working. You see your score at once, but not which answers were wrong, because we talk about that together.

### 5.04 · Finished early?
Type: list
Screen: Close the laptop, quietly · Do not talk about the questions in the room · Take a break until the hour is over · Then sit with your team
Notes: Leave this slide on the screen for the whole hour, with the end time on the board beside it. The first people finish after about half an hour. After the exam give everybody ten minutes outside. In this break open the results page and look for the questions that most people missed. Take the worst two and explain them in three minutes when they come back.

## Your project

### 5.05 · The last hours of your project
Type: section
Screen: 01 · The last hours of your project · Until lunch you finish your agent and your repository. These slides show what gives points.
Notes: From now until lunch the teams work and you walk. Plan about ten minutes for each team. Start with the teams that were not running last night, because they need the most help. Say that a small thing which is finished gets more points than a large thing that is nearly finished.

### 5.06 · Project grading: 60 points
Type: diagram
Screen: fig:sixty · Say yes to a line only if you can open the file and point at it
Notes: Leave this slide on the screen while the teams work. The five lines are the five steps of the project page. Each team goes through them and marks what is missing. Point at the three green numbers: the prompt with the schema, the knowledge, and the tools are 15 points each, so a missing one costs a quarter of the project. When you visit a team, ask them to open the cell for one line of your choice. If they start to explain and nothing opens, that line is not done yet.

### 5.07 · What to finish first
Type: table
Screen: Missing · Start here | It does not run from top to bottom · Runtime, "Restart session and run all", then repair the first red cell | The search finds the wrong chunk · give each topic its own title, and run Step 3 again | The agent does not call your tool · does its description say what comes back? | The answer is free text · send the output schema in the loop, as in the starter notebook | No test prompts · run five: documents, your other tool, both, no answer, free
Notes: The order is on purpose. A notebook that stops in the middle costs points in every other part, so that comes first. Then the search, because a wrong chunk gives a wrong answer and no prompt can repair it. For the tool, the function is nearly always fine and the description is not. The model reads only the name, the description and the inputs. Then test it with a question that only this tool can answer. The test prompts come last. They take ten minutes when the agent works, and their output has to be saved in the notebook.

### 5.08 · Example README
Type: diagram
Screen: fig:readme · The finished example on the project page. A few lines are enough
Notes: This is the README of the finished example, the desk agent of Olive House. It says what the agent does, which tools it has, who is in the team, and how to run it. That is all we ask for. On the right you see what is in the repository: the notebook with its outputs, the documents, and this file. No key is in any of them. If your data is invented, say it, as they do in the last line. Teams that have no README yet can write it in five minutes now.

### 5.09 · What breaks a live demo
Type: table
Screen: What can happen · What you do about it | "429, waiting" in the middle of the demo · do not run the whole notebook again at 12:55. The free key allows 15 requests a minute | The room has no internet · a recording of the screen, on the laptop and not in the cloud | Colab was asleep and forgot everything · run all cells when the team before you begins | The answer is wrong today · keep the last good output in the notebook, and talk about it
Notes: Each of these has happened to somebody. The limit belongs to the project of the key, so two people of a team who use the same key also share the 15 requests. The checked limit is from 26 December 2026 and it can change. The last line is the most important one: a wrong answer on the stage is not a disaster if you can say why it happens.

### 5.10 · Presentation: seven minutes
Type: diagram
Screen: fig:seven · Most of the time is for the demo and for how the agent works
Notes: One minute for the use case: who uses the agent, and what it does for them. Three minutes demo with two messages. Two and a half for how the agent works: the system prompt, the output schema, the documents and the tools, and only the parts that are special in your project. Half a minute for what you would do with another week. I stop you at seven minutes, so practise once with a clock. Slides are allowed and not needed.

### 5.11 · A clear demo and an unclear demo
Type: compare
Screen: Say first, then press · "This guest asks for a rule and for a free room. The agent has to call both tools." · Then you run it, and everybody can check | Press, and hope · Nobody knows what should come out: "So this is our agent, and you can type something, and it answers, as you can see"
Notes: Ask the room why the first one is stronger, before you say it. The audience knows what a right result looks like before it appears, so they can judge. It also makes you choose the example with care. Take two messages: one that shows what the agent is for, and one that needs both tools or has no answer. Show the tool calls too, because they prove that it is an agent. The demo is three of the ten points.

### 5.12 · Questions after the presentation
Type: quiz
Screen: Why did the agent call this tool, and not the other one? · What does your agent say when no document has the answer? · What happens when the model gives you something that your schema does not allow? · Choose any line in this cell. What does it do?
Notes: These are the real questions, so nobody is surprised. For the last one I point at the line and at the person. Everybody in the team has to be able to answer, also about code that came from an AI tool. If you find a line now that nobody can explain, look it up or delete it. Let the teams ask each other for five minutes before lunch.

### 5.13 · Before you go to lunch
Type: list
Screen: Open the link of your repository in a private window of the browser, where you are not logged in. Can you see it? · Search the repository for your key. Search the saved outputs too · Open the notebook on GitHub. Are the outputs there? Are the documents and the README there too? · Submit the project form before 1:00 pm, one person for the team · Copy the recording to the laptop that you present with
Notes: The private window finds the most common problem: the repository is still private, and I see an error page. If a key is in there, delete the key at the provider first and then clean the file, because the old commit still shows it. The form can be sent as often as you like, only the last one counts. Look at the project page together and check that every team is on your results page before you eat.

## Presentations

### 5.14 · Presentations
Type: section
Screen: 02 · Presentations · Seven minutes, then three for questions
Notes: The first team connects its laptop during lunch, and each next team during the questions of the one before. Give one person the clock: a sign at six minutes, stop at seven. Applause after each team. Write your points directly after each presentation, because after eight teams you do not remember the second one.

### 5.15 · Order of the presentations
Type: diagram
Screen: fig:slots · Draw a number, and write your team beside the time
Notes: Put the numbers on paper into a cup before lunch and let each team draw one. Write the names on the board beside the times. Each place is eleven minutes: seven, three, and one to change the laptop. With fewer than eight teams everybody gets a little more time for questions. If a team is not ready, it moves to the end once.

### 5.16 · Presentation grading: 10 points
Type: table
Screen: Part · Points · Full marks | The use case is clear · 3 · I know who uses the agent, and what it does for them | The demo works · 3 · two messages, and we see the tools that were called. A recording is fine | How the agent works · 2 · its prompt, its schema, its documents and its tools | Answers · 2 · any member can explain any line
Notes: Leave this on the screen while the first team gets ready. Say that the listeners know now what to look for as well. A recording instead of a live demo costs nothing if you say that it is one. What costs points is a demo that nobody can check, because the tool calls are hidden.

### 5.17 · While you listen
Type: list
Screen: Write one question. The best ones start with "What happens if ..." · Write one thing that you would take for your own app · After each team, two people from the room ask first, then I ask
Notes: This keeps the room awake for ninety minutes and gives each team something to take home. Collect the papers and give them to the teams at the end. If nobody asks, take the question that is always good: what happens if I send it a message in Arabic?

## Last test and goodbye

### 5.18 · Post-test, without marks
Type: activity
Screen: Post-test · 20 questions, 15 minutes, no marks · The same ideas as on Sunday, with other examples · Afterwards you see both of your scores, and the reason for each answer
Notes: Say again that it does not count for the grade. It measures the course. Use the same laptop and browser as on Sunday if you can, because the page compares the two scores on the device. Give them the full fifteen minutes. When most people are done, ask who has more points than on Sunday, and ask one person which question they would have missed four days ago.

### 5.19 · Three questions, before and now
Type: diagram
Screen: fig:then-now · The same model all week · We added a form, documents, tools and checks in code
Demo: yes
Notes: Six real answers of the same small model. The first pair is from Sunday evening, 12 was the number that everybody had at home. The second is from Tuesday morning, before it had tools. In the third the app was already good, then somebody from outside wrote a page, and one line of code took that page out again. Let three people read one line each. We never changed the model. If you remember one picture of this week, take this one.

### 5.20 · Summary of the week
Type: table
Screen: Day · What went wrong · What we added · What we counted | Sunday · every reply had another shape · a clear prompt and a form · 26, then 30 of 30 messages sorted right | Monday · 12 credits, an old rule · search, and a source · 16, then 20 of 20 rules found | Tuesday · "successfully registered" · tools that your code runs · 9, then 16 of 16 right tools | Wednesday · it worked once · 56 test cases · 160, then 164 of 168 answers right | Today · nobody else has tried your agent · your demo · five test prompts
Notes: Cover the last column and let the room say what each number was. On Sunday 30 were the messages that we sorted, before and after we wrote the prompt again. 20 were the questions for the search in Lab 2C. 16 were the tool choices, before and after we changed the names. 168 were the 56 test cases, three runs each, with the first version and with the clear version of the app. The clear version had a longer prompt and three rules from the search in place of one. For the last line let each team say which of its five test prompts surprised them most.

### 5.21 · What stays true, and what to look up again
Type: compare
Screen: Keep this · Test cases with facts that must be true · Rights are checked in code · Every answer shows its source · A person says yes before something is sent or paid | Look this up again · the best model, and its price · the free limits · names of functions in a library · how long a text may be
Notes: Models and prices will change before the summer. Our own notebooks already use library versions that are different from most examples on the web. If you see a slide of this course in two years, trust the left side and check the right side. When a new model comes out, you know what to do: one word in the first cell, run the cases, look at the groups.

### 5.22 · Where to go next
Type: table
Screen: You want to · Start with | see how others build agents · "Building effective agents", an article by Anthropic | train or change an open model · the free LLM course of Hugging Face | protect an app for real users · the OWASP Top 10 for LLM applications | run a model without the internet · Ollama, on your own laptop | read everything again · our site. It stays online, with the labs and the solutions
Notes: All links are on the resources page. Do not start with all of them. Take the one that your project needs next. The second line is the part that we left out on purpose, because most applications do not need it. If you want to try it, the course of Hugging Face is free and starts slowly.

### 5.23 · Next week
Type: list
Screen: Give your app to one person who really has the problem · Watch, and do not help · Read twenty lines of the log · Write three new test cases from what went wrong
Notes: This is worth more than another feature. The first real person will ask something that is not in your five test prompts, usually in the first minute. Everything that they need to continue is in the notebooks. If one team wants to go on with its project, write down their names now and offer them a call in January, if you have the time.

### 5.24 · Thank you
Type: rule
Screen: You built an agent this week, with your own documents and your own tool. The slides, the labs and the solutions stay on the course site.
Notes: Thank them for the week, and thank the people by name who helped others in the labs. Ask for one word from each person about the week, it takes two minutes. Give back the papers with the questions from the presentations. Remind them to delete the API keys that they do not need any more. Take a photo together if everybody agrees.

Total slides: 24
