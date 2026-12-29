**Question of the lab:** the model says "I have registered you", and nothing happened. How does it get to really do something?
**Minutes (estimate):** before lunch, Part 1: 3 · Part 2: 12 · Part 3: 7 · Part 4: 8. After lunch, Part 5: 14 · Part 6: 6.
**If you are late:** skip every *Try it*, then 3.1 and 3.2 (run them, say one sentence), then 5.8. Never skip Part 2.

After lunch, say first: "Run all cells from the top."

### Part 1 · It says that it did it
**Say:** "We gave it no tool, so whatever it writes, nobody was registered."
**Point at:** `answer = llm.ask("Please register me in SWE 363, section 2.", system=friendly)`
**They may ask:** Why does it lie? It writes the text that usually follows such a request. It has no way to check what happened.

### 2.1 · A normal Python function
**Say:** "This is ordinary Python, with no model in it."
**Point at:** `seats_left = section["capacity"] - section["enrolled"]`
**They may ask:** Where is the data from? An invented course list in the course files.

### 2.2 · How we describe it
**Say:** "The model reads this text and never sees our code."
**Point at:** `seats_tool = llm.tool(check_seats, CheckSeats,`
**They may ask:** What is `class CheckSeats(BaseModel)`? A form. It lists the inputs and their types.

### 2.3 · Step 1: send the question and the description
**Say:** "The reply is a request, and nothing has run yet."
**Point at:** `reply = llm.chat(messages, tools=[seats_tool], effort="medium")`
**They may ask:** Why is the text `None`? The model asked for a tool instead of writing an answer.

### 2.4 · Step 2: our code runs the function
**Say:** "This is the only line where something really happens, and our computer does it."
**Point at:** `result = check_seats(**arguments)`
**They may ask:** What do the two stars do? They turn `{"course": "SWE 363"}` into `course="SWE 363"`.

### 2.5 · Step 3: put the call and the result into the messages
**Say:** "The model remembers nothing, so we send its request and our result back."
**Point at:** `messages.append(llm.tool_result(call, result))`
**They may ask:** Why the model's own turn too? A result needs the call that it belongs to.

### 2.6 · Step 4: send everything again
**Say:** "Two requests to the model, one function call by us."
**Point at:** `final = llm.chat(messages, tools=[seats_tool], effort="medium")`
**They may ask:** Can it ask for another tool now? Yes. That is why Part 5 has a loop.

### 3.1 · Four tools with lazy names
**Say:** "These are the names people write late in the evening."
**Point at:** `llm.tool(None, Anything, name="check", description="Checks information."),`
**They may ask:** Why `None`? No function runs here. We only test which tool is chosen.

### 3.2 · Which tool does the model ask for?
**Say:** "We count how often it picks the right one."
**Point at:** `return reply.tool_calls[0].function.name`
**They may ask:** Why is my number different? Three questions with one try each is a small test.

### 3.3 · Four tools with clear names
**Say:** "Same questions, same model. Only the reading material changed."
**Point at:** `clear_seats_tool = llm.tool(None, CheckSeats, name="check_seats",`
**They may ask:** Which matters more, the name or the sentence? The model reads both. Write both well.

### 4.1 · search_rules
**Say:** "This is your search from Lab 2A, now as a tool."
**Point at:** `for rule in rules.search(question, k=3):`
**They may ask:** Why only three rules? Every result is sent to the model again, and that costs tokens.

### 4.2 · check_seats
**Say:** "A programmer understands KeyError. The model cannot do much with it."
**Point at:** `print(check_seats("ICS 381"))`
**They may ask:** Why not let Python crash? A crash ends the program. A returned text lets the model try again.

### 4.3 · calculate_gpa
**Say:** "The model chooses the courses, and Python does the numbers."
**Point at:** `grades = STUDENTS[CURRENT_STUDENT]["grades"] + planned`
**They may ask:** Why is there no student number input? Then one sentence could open the record of another student.

### 4.4 · draft_petition
**Say:** "It prepares a text and sends nothing."
**Point at:** `return {"number": draft["number"], "status": "draft", "note": "Prepared, NOT sent."}`
**They may ask:** Where is the petition now? In the list `DRAFTS`, in the memory of this notebook.

### 4.5 · An error that the model can use
**Say:** "Write the error for the reader, and the reader is the model."
**Point at:** `return {"error": "There is no course " + course + ". We have: " + course_list}`
**They may ask:** And with 2,000 courses? Give back the few nearest titles, not all of them.

### 4.6 · use_tool
**Say:** "Check the name, then the inputs, and only then run."
**Point at:** `checked = FORMS[name].model_validate_json(arguments)`
**They may ask:** Can the model really ask for a tool that does not exist? Yes, it happens now and then. The first check answers it.

### 5.1 · The instructions and the list of tools
**Say:** "The agent gets rules and four tools."
**Point at:** `TOOLS = [search_tool, seats_tool, gpa_tool, petition_tool]`
**They may ask:** Is the system message enough to stop it from registering? No. It cannot register because no tool does that.

### 5.2 · When is it finished?
**Say:** "No tool call means that the text is the answer."
**Point at:** `return reply.content`
**They may ask:** Why not `reply`? `reply` is the whole message. We want its text.

### 5.3 · The agent
**Say:** "First piece: run the tools and write down the results. Second piece: think, act, observe, until there is an answer or the limit."
**Point at:** `for step in range(1, max_steps + 1):`
**They may ask:** Why not `while True`? A broken tool could keep it running for ever.

### 5.4 · A seat and a GPA
**Say:** "Read the steps before the answer."
**Point at:** `answer = agent("Is there a free seat in SWE 363? And what will my GPA be if I get an A in it?")`
**They may ask:** Why do the tokens grow? Every step sends all the messages again.

### 5.5 · A full course, a rule and a petition
**Say:** "One question, several tools, and no if in our code for it."
**Point at:** `"and prepare the petition."`
**They may ask:** Was it sent? No. It is a draft.

### 5.6 · A title instead of a code
**Say:** "If it guesses a wrong code, watch what it does after our error message."
**Point at:** `answer = agent("Any seats in Intro to AI?")`
**They may ask:** Will it always guess wrong first? No. Runs differ, and it may search first.

### 5.7 · A question with no direct tool
**Say:** "It has to try grades one pair after another."
**Point at:** `answer = agent(hard_question, max_steps=8)`
**They may ask:** Is its list complete? Often not. There are 81 pairs, and extra task 3 tries them all.

### 5.8 · A small limit
**Say:** "With a limit the student gets an honest sentence, not an endless wait."
**Point at:** `return "I could not finish this in the steps I have. Please ask the registrar."`
**They may ask:** What is a good limit? Often 6 to 10 for a desk like this.

### 6.1 · What was prepared
**Say:** "Somebody reads the draft before anything leaves."
**Point at:** `for draft in DRAFTS:`
**They may ask:** What if the list is empty? The cell prepares one, so that we can go on.

### 6.2 · Only "yes" sends
**Say:** "Everything except yes stops, and the model has no tool for sending."
**Point at:** `if student_says != "yes":`
**They may ask:** What if they press yes twice? It sends twice. Real code also checks the status.
