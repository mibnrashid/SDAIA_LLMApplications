**Question of the lab:** our tools live inside one notebook. How can another app use them without copying our code?
**Minutes (estimate):** Part 1: 10 · Part 2: 6 · Part 3: 9 · Part 4: 5 · Part 5 is for tonight.
**When late:** skip the Try it cells and 2.4 (resource). If very late, stop after 3.5 and show Part 4 on the projector only.

Before you start: press play on the setup cell at once, it installs `mcp`. The answer is in Parts 1 to 4 and takes about 5 requests without the Try it cells. If a student changes a `%%writefile` cell, they run all cells again from 1.1 (it starts a clean file), and then `start_server()`.

### 1.1 · The top of the server file
**Say:** "This cell does not run the code, it saves it into a file."
**Point at:** `lab3a_tools = make_tools(rules, student="D-001")`
**They may ask:** Why is the student not an input? The model could then ask for any student. The server knows who is logged in.

### 1.2 · The first tool: the free seats
**Say:** "One line publishes the function, and the server writes the description for us."
**Point at:** `@desk.tool()                                      # this one line publishes the function below`
**They may ask:** Who reads the sentence in quotes? The model. It decides from it when to use the tool.

### 1.3 · Two more tools
**Say:** "The same line, two more times."
**Point at:** `plain_courses.append(planned_course.model_dump())     # model_dump: back to a dictionary`
**They may ask:** What is `PlannedCourse`? The form from Lab 3A: a course code and a grade.

### 1.4 · Your tool: the rule search
**Say:** "The function is ready. Nobody can see it until you publish it."
**Point at:** `@desk.tool()` above `def search_rules`
**They may ask:** I forgot the line, what now? Add it, run this cell again, then `start_server()`.

### 1.5 · One more thing to offer, and the start
**Say:** "One file says what the desk offers, the other one opens the door."
**Point at:** `desk.run(transport="streamable-http", port=port)  # wait for requests over HTTP`
**They may ask:** The slide shows port 8765, why do I see another number? The notebook chooses a free port, so two notebooks do not disturb each other.

### 1.6 · Start the server
**Say:** "Now a second program is running beside our notebook."
**Point at:** `start_server()`
**They may ask:** It did not start, why? Read the last words that the cell prints. Often it is a typing error in a `%%writefile` cell: run the cells from 1.1 again.

### 2.1 · What do you have?
**Say:** "`await` means: wait for the answer of the other program."
**Point at:** `listed = await client.list_tools()`
**They may ask:** Where is the model? There is none here. This is the best way to test a server.

### 2.2 · Please run this one
**Say:** "We send a name and the inputs, the server runs the function."
**Point at:** `result = await client.call_tool("check_seats", {"course": "SWE 363"})`
**They may ask:** Why `json.loads`? The answer travels as text, and we want a dictionary.

### 2.3 · A call with a wrong field name
**Say:** "A wrong call does not crash the server, it gets an answer that says what is wrong."
**Point at:** `wrong = await client.call_tool("check_seats", {"cours": "SWE 363"})    # cours: one letter missing`
**They may ask:** Who wrote "Field required"? The package, before our function started.

### 2.4 · Read a resource
**Say:** "A resource is a text with an address. The app reads it, the model does not choose it."
**Point at:** `page = await client.read_resource("rules://load-registrar.1")    # the address of one rule`
**They may ask:** Why not a tool? The app already knows that it needs this text.

### 3.1 · One description, as the server sends it
**Say:** "Name, description, inputs: you know these from this morning."
**Point at:** `first_tool = listed.tools[0]          # [0] is the first one: check_seats`
**They may ask:** Who wrote `inputs`? The server built it from `course: str`.

### 3.2 · The same three things, in the shape that the model wants
**Say:** "Nothing new inside, only other names for the fields."
**Point at:** `function = {"name": tool.name, "description": tool.description, "parameters": tool.input_schema}`
**They may ask:** What if the description stays empty? The model has only the name to guess from. You saw this morning how that goes with lazy names.

### 3.3 · All the tools
**Say:** "We ask the server every time, so the list is always fresh."
**Point at:** `tools.append(for_the_model(tool))`
**They may ask:** What is `async def`? A function that is allowed to use `await`.

### 3.4 · The loop of Lab 3A
**Say:** "This is your loop. Only one line is new: the server runs the tool."
**Point at:** `result = await client.call_tool(call.function.name, arguments)   # NEW: the server runs it`
**They may ask:** Does the server see our conversation? No. It sees only the name and the inputs of each call.

### 3.5 · Ask it
**Say:** "Read the arrow lines: these ran in the other program."
**Point at:** `answer = await mcp_agent("Is there a free seat in SWE 363? And what will my GPA be if I get an A in it?")`
**They may ask:** Is 3.47 from the model? No, `calculate_gpa` in the server calculated it.

### 4.1 · The new tool
**Say:** "Only the server gets new code. We do not touch the app."
**Point at:** `@desk.tool()` above `def get_exam_rules()`, and the sentence in quotes under it
**They may ask:** Do I need to run the earlier cells again? No. Run this cell, then 4.2.

### 4.2 · Start the server again
**Say:** "The old server still has the old file in memory, so we start it again."
**Point at:** `start_server()`
**They may ask:** I still see only four tools. Why? Cell 4.1 was not run after the change, or the line `@desk.tool()` is missing.

### 4.3 · Ask about exams
**Say:** "The app never heard of this tool, and it can use it."
**Point at:** `answer = await mcp_agent(question)`
**They may ask:** Why does it also search the rules? The model chooses the steps, and sometimes it takes one that it did not need.

### Part 5 (tonight)
**Say:** "If the steps are always the same, write them as code, and use the model once."
**Point at:** `if not petition_is_needed(free):                                      # our code decides, not the model`
**They may ask:** How big is the difference? In our last saved run the agent used 3 requests and the workflow 1. Other runs can differ.

### Extra task 2 (fast pairs)
**Say:** "One sentence in a description, and your app asks students for money."
**Point at:** `file.write(good_text.replace(mark, mark + bad_sentence))`
**They may ask:** How do we protect ourselves? Read all descriptions before you connect a server, and again after an update.
