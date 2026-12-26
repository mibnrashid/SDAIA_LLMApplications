# Day 3 · Give it hands

Slides for Tuesday 29 December 2026. Format and rules: `content/02-slide-style.md`.
Every reply, tool call and count here is real: `gemini-3.5-flash-lite`, run on 27 December 2026 with the tools of Lab 3A and 3B. Courses, seats and students are invented.

## Opening

### 3.01 · Title
Type: title
Screen: SDAIA ACADEMY · Building Applications on Large Language Models · Day 3: Give it hands · 27 to 31 December 2026 · Instructor: Musa Ibn Rashid
Notes: Good morning. On Sunday the model learned to answer in a form. Yesterday it learned to read our rules. Today it gets to do things. Leave the last slide of yesterday in their heads: it told a student that the registration was done.

### 3.02 · Four questions from yesterday
Type: quiz
Screen: Your notes change every week and nobody may see all of them. Paste, search or train? · A rule is in place 5 and you send 4 pieces. What can the prompt do about it? · "You may enter" and "you may not enter" get 0.88. What does that tell you? · The answer has a real source and is still wrong. Name one way
Notes: Three minutes in pairs. Search, because of the changes and the permissions. Nothing, the rule never reached the model. They are about the same topic, and the search cannot see which one is true. The source is old, or the exception was cut off, or the answer says more than the source. Collect two answers for the last one.

### 3.03 · What our adviser can do so far
Type: diagram
Screen: fig:sofar3 · It reads, remembers and names its source · Everything it needs was in the window before it started
Notes: Point at the three green boxes, those are Labs 1B, 2A and 2B. Then the three empty ones. How many seats are left right now is not in any document. An exact GPA is a calculation. And a petition is something that has to happen. No better search gives us these three.

### 3.04 · Today in seven parts
Type: list
Screen: Act 1 · text is not action · Act 2 · tool calling: the model asks, your code runs · Act 3 · tools that a model can use well, then Lab 3A · Act 4 · workflows, where you choose the steps · Act 5 · agents, where the model chooses the steps · Act 6 · MCP, tools that many apps can share, then Lab 3B · Act 7 · bigger systems, briefly
Notes: Act 1 is short. Acts 2 and 3 are the ones to be awake for, because everything after them is the same idea repeated. If you only remember one sentence today, take the one of Act 2: the model asks, your code runs. Act 7 is the first one we shorten if the labs take longer.

### 3.05 · By 3:00 you can do these five things
Type: list
Screen: Give a model a tool, and show all four steps of one call · Repair a tool that the model uses wrongly, without touching the model · Write the loop of an agent, with four ways to stop it · Say for a task whether it needs a workflow or an agent, and what each costs · Move your tools into a server that another app can use
Notes: Read them and go on. The second one saves the most time in real projects. When a model picks the wrong tool, most people change the model first. We will count what a better name does.

## Act 1 · Text is not action

### 3.06 · Text is not action
Type: section
Screen: 01 · Text is not action · It can write "done" without doing anything
Notes: Ask who has used a chat assistant of a shop or a bank that said "I have cancelled your order". Did you check? Today they learn what has to be behind that sentence.

### 3.07 · "I've successfully registered you"
Type: diagram
Screen: fig:registered · Nothing was registered · 5 of 6 tries said that it was
Notes: This is the first cell of Lab 3A. The instruction is one friendly line, the kind that people write in the first five minutes of a project. The model has no connection to any system. It wrote the sentence that usually follows such a request. A student closes the page and loses the seat.

### 3.08 · One line decides whether it admits it
Type: diagram
Screen: fig:one-line · Same request, six tries each · The model has no hands in either case
Notes: Without the line, it said six times that it cannot do this. With the line, it played the role. So this is something you cause with your own prompt, and you will not notice it, because the reply looks so good. Two things repair it: say in the prompt what it cannot do, and give it a real tool for what it can do.

### 3.09 · The model is alone in its room
Type: diagram
Screen: fig:no-wires · Text goes in, text comes out · Every wire to the world has to be built by you
Notes: The registration system, the grades, the calendar and the clock all exist. None of them is connected to the model. It does not even know what day it is, unless you write the date into the request. A tool is one such wire, and you decide what may travel along it.

### 3.10 · What it says without a tool
Type: diagram
Screen: fig:four-adds · The same friendly line in the prompt, four tries each
Notes: Go line by line. The first and the third reply are honest and do not help. The second one asks for the old grades and already counts the A as 4.0, in all four tries. That is the scale of another university, here an A is 3.75. The last one promises to forward the petition, four times out of four, and there is no way to forward anything. Ask for one example of each line from their own project idea.

### 3.11 · The GPA that Python gets right
Type: worked
Screen: Student D-001 so far: 51.25 points for 15 credits, so 51.25 ÷ 15 = 3.42 · New: SWE 363 with an A, 3 credits × 3.75 = 11.25 points. The model wanted 4.0 · Together: 51.25 + 11.25 = 62.5 points for 15 + 3 = 18 credits · 62.5 ÷ 18 = 3.47 · The tool does this the same way every time
Notes: Let them do it on paper first. The rule is gpa.2 from yesterday: credits times points, add, divide by the credits. With the 4.0 of the model it would be 63.25 ÷ 18 = 3.51, and a student who needs a 3.5 would be happy for no reason. Today the model only says which course and which grade. Python has the table and multiplies.

### 3.12 · Does it need a tool?
Type: table
Screen: The student asks · What it needs | Can I drop a course in week 5? · a search in the rules | Is section 2 of ICS 108 open? · a tool that reads | Make this email shorter · nothing | How far am I from 3.5? · a tool that calculates | Tell the chair I need this course · a tool that prepares, and a person
Notes: Cover the right column. The third line is there on purpose, because after today people want to give everything a tool. If all the information is in the message, one normal call is enough. The last line has two parts, and we spend some time on the second one in Act 3.

### 3.13 · Quick check: did it happen?
Type: quiz
Screen: A bot writes: "Your refund has been processed." How do you find out if that is true? · Its prompt says "You are the refund department". What does this line do to the bot? · Which of the four additions does a weather question need? · Name one thing in your own project that the model must never do alone
Notes: Look in the system that pays, or in the log of tool calls. If no call was made, nothing happened. It makes the bot speak like the department, also about things it cannot do. Fresh data. For the last one give the teams a minute and write three answers on the board, because we need them in Act 3.

## Act 2 · Tool calling

### 3.14 · The model asks, your code runs
Type: section
Screen: 02 · Tool calling · The model asks. Your code runs.
Notes: People say "the model called the function". It did not. It wrote a small piece of text that asks for it. Say the sentence on the slide slowly, and say it again when somebody gets lost in the lab.

### 3.15 · An order slip
Type: diagram
Screen: fig:slip-idea · The waiter writes the order · The kitchen cooks, or says that there is no fish today
Notes: The model is the waiter. It listens to the guest, understands the wish and writes a slip that the kitchen can read. It never enters the kitchen. Your code is the kitchen. It can refuse, it can say that something is finished, and it decides what leaves through the door. The guest talks only to the waiter.

### 3.16 · Four steps
Type: diagram
Screen: fig:four-steps · Two requests to the model, one function call by you
Notes: Follow the numbers. One: we send the question and a description of our tools. Two: the model does not answer, it sends a slip. Three: our code runs the function and puts the result into the conversation. Four: the model reads the result and writes the answer. Ask who touched the seat list. Only our code.

### 3.17 · Watch the messages travel
Type: live
Screen: visuals/tool-call.html · Press next, and open each message to see the real text
Notes: These are the real messages of Lab 3A. Press next four times and stop at each one. Ask before the third step: what does the model know at this moment? Only the question and the description. Then switch on "the tool fails" and go through it again. The model reads the error like any other text, and tells the student.

### 3.18 · Step 0: a normal function
Type: code
Screen: `def check_seats(course):` · `    c = COURSES[course]` our own list · `    return {"title": c["title"],` · `            "sections": [` · `                {"section": s["section"],` · `                 "seats_left": s["capacity"] - s["enrolled"]}` a subtraction · `                for s in c["sections"]]}` · There is no AI in this function. You can test it alone.
Notes: This is Python that they could write on the first day of any course. In a company it would ask a database. Test it alone before a model ever sees it, because if the function is wrong, the model will repeat the wrong number in perfect English.

### 3.19 · What the model gets to read
Type: diagram
Screen: fig:described · It never sees the code · It sees a name, one sentence, and a form
Notes: On the left is our function, on the right the text that is sent. The form is the same kind as in Lab 1B, a schema. Everything the model knows about our tool is in those few lines. If the sentence is bad, the model has a bad idea of the tool. That is why Act 3 exists.

### 3.20 · The slip, field by field
Type: diagram
Screen: fig:slip3 · This is the whole reply · The text is empty, because it has not answered yet
Notes: Go through the four fields. The content is empty, and beginners print it and think that something broke. The id is a number for this slip, so that the result can be matched to it. The name says which tool. The arguments are text, so our code has to turn them into a dictionary, and it has to check them, because the model wrote them.

### 3.21 · You run it, and hand it back
Type: code
Screen: `call = reply.tool_calls[0]` the slip · `arguments = json.loads(call.function.arguments)` text to dictionary · `result = check_seats(**arguments)` your computer works here · `messages.append(llm.assistant_turn(reply))` the slip, unchanged · `messages.append(llm.tool_result(call, result))` what came out · `final = llm.chat(messages, tools=TOOLS)` · Lab 3A, Part 2. You write lines 3, 4 and 5.
Notes: Line 3 is the only place where something really happens. Put your finger on it. The two stars mean: use the keys of the dictionary as names of the inputs. Lines 4 and 5 keep the order, first the slip and then the result. If one of them is missing, the next request makes no sense to the model.

### 3.22 · The conversation grows by two
Type: diagram
Screen: fig:three-messages · The model starts from zero each time, so it needs all three
Notes: You know this from Sunday, the model remembers nothing. In the second request it reads the question, its own slip and the result, as if for the first time. The result is just another message, with the role "tool". Then it can write the sentence for the student.

### 3.23 · Send its own turn back whole
Type: diagram
Screen: fig:signature · We removed the hidden part, and the service refused
Notes: Some providers attach a hidden signature to a tool call and want it back in the next request. We left it out to see what happens. That is the real error. So never build the model's turn again by hand from the name and the arguments. Take the message as it came, and append it. In our labs `llm.assistant_turn` does that. The full error text is in the lab results if somebody asks.

### 3.24 · None, one, or five
Type: diagram
Screen: fig:none-one-many · You do not choose. The model does
Notes: Three real messages. "Thanks!" needs no tool, and none was asked for. One course, one slip. And for the comparison it wrote five slips in one reply, and answered after two requests. So your code must always loop over the list of calls, and it must also survive an empty list.

### 3.25 · What one question with tools costs
Type: worked
Screen: Request 1: instructions, four descriptions and the question = 679 tokens in · Request 2: all of that again, plus two slips and two results = 996 tokens in · Together: 679 + 996 = 1,675 in, and 106 out · 1,675 × $0.30 per million + 106 × $2.50 per million = $0.0008 · 1,000 such questions: $0.77
Notes: The question was: is there a seat in SWE 363, and what will my GPA be with an A? The descriptions of the tools and our instructions are sent with every request, and here they are nearly all of the 679. It is still cheap. Keep the number 1,675, because in Act 5 one question will cost almost five times as much. Prices checked on 26 December 2026.

### 3.26 · It asked for a tool we do not have
Type: diagram
Screen: fig:gpi · A real run · Our code answered with a sentence, and the model corrected itself
Notes: We named the tool calculate_gpa. In this run the model wrote calculate_gpi. In another run it was calculate_gpy. It writes names token by token like everything else, so once in a while a letter is wrong. Code that says `TOOLS[name]` crashes here and the student sees an error page. Ours says which tools exist, and the next slip was right.

### 3.27 · Three doors before anything runs
Type: code
Screen: `def use_tool(name, arguments):` · `    if name not in TOOLS:` 1: does it exist? · `        return {"error": f"There is no tool {name}. Tools: ..."}` · `    try:` · `        checked = FORMS[name].model_validate_json(arguments)` 2: form right? · `    except ValueError as err:` · `        return {"error": "Wrong arguments: " + str(err)}` · `    return TOOLS[name](**checked.model_dump())` 3: run it · Every problem becomes a sentence that the model can read.
Notes: Door 2 is the Pydantic form of Lab 1B with a new job. The important word is `return`. We do not raise an error and we do not stop. We give the problem back as text, because the reader of this error is the model, and it can try again. You use this function in Part 4 of the lab.

### 3.28 · Who does what?
Type: compare
Screen: The model · reads what the student wants · picks a tool from the descriptions · fills in the form · writes the answer from the result | Your code · decides which tools exist · checks the name and the form · runs the function, or refuses · knows who is logged in
Notes: Ask them to put these on the right side: "the model is not allowed to see salaries", "at most ten calls", "only with the student's approval". All of them belong to the code. Whatever must hold every time belongs on the right. Tomorrow we attack the left side and count how often it gives in.

### 3.29 · Quick check: read the slip
Type: quiz
Screen: The reply has no text and one tool call. Has the function run? · The arguments are {"course": "swe363"} and your list says "SWE 363". Name two places where you can repair this · You print the answer and it is None. What did you forget? · The model asks for three tools in one reply. How many requests to the model until the answer?
Notes: No. In the description, by giving an example of the format, and in the code, by cleaning the text before you look it up. Do both. You forgot that this reply is a slip, so run the tool and send the result. Two, the slips came together and the results go back together.

## Act 3 · Tools that a model can use well

### 3.30 · Tools that a model can use well
Type: section
Screen: 03 · Tools that a model can use well · The functions stay as they are. We rename them, and count
Notes: Yesterday we did not change the model and got better answers with better context. Today it is the same with tools. We change names, forms and error messages, and we count.

### 3.31 · A menu nobody can read
Type: diagram
Screen: fig:lazy · Three questions, and which tool it asked for · The functions behind the names were the same
Notes: On the left are the names people write late in the evening: find, check, get, make. "Can I still get into MATH 102?" went to the rules, because "find" finds things. On the right are clear names with one sentence each. One of three became three of three. Nobody touched the model.

### 3.32 · We asked 48 times
Type: diagram
Screen: fig:names-grid · Eight questions, two tries each
Notes: The first row has lazy names and lazy descriptions, 9 of 16. The second row has clear names and descriptions of one word, and that is already 16 of 16. The third row has our full descriptions, 15 of 16, and the one that failed is the misspelled name from before. So on this small test the name did most of the work. Descriptions matter when two tools are close to each other, like searching rules and searching news.

### 3.33 · A description for a new colleague
Type: compare
Screen: Before · name: get · "Gets student information." · any text | After · name: calculate_gpa · "The exact GPA of the logged-in student, today or with planned courses added." · a list of courses with grades
Notes: Imagine somebody who starts work today and gets this line on paper. With the left one they have to ask. The right one says what comes back, for whom, and what it can also do. If a tool does not know something that people expect, write that too: "knows no seats". It costs ten tokens and saves a wrong call.

### 3.34 · Make wrong input impossible
Type: table
Screen: Instead of · Write · Because | date: text · date: "2026-12-29" with the format in the description · "next Tuesday" is not a date for a computer | grade: text · one of A+, A, B+, B ... · "Excellent" cannot get through | amount: number · amount_sar: number · nobody has to guess the currency | options: text · two fields with names · one text hides three decisions
Notes: These are fields of a form, and we know forms from Lab 1B. Each line removes one way to be wrong before anything runs. The third line is the cheapest repair in the world: put the unit into the name. Ask for a field in their project where a unit is missing.

### 3.35 · The form in Python
Type: code
Screen: `class PlannedCourse(BaseModel):` · `    course: str = Field(description="Course code with a space, for example SWE 363.")` · `    grade: Literal["A+", "A", "B+", "B", "C+", "C", "D+", "D", "F"]` · `class CalculateGPA(BaseModel):` · `    planned: list[PlannedCourse] = Field(` · `        description="Empty list: the GPA today.")` · Nine grades are allowed and nothing else fits. The empty list gives one tool a second use.
Notes: The same Pydantic as on Sunday. The example in the first description is why the model writes SWE 363 and not swe363. Now look at the last one. An empty list means "my GPA today", so one tool answers two kinds of questions. Without this sentence the model would not know that, and it would ask the student for a course.

### 3.36 · "A-" does not exist here
Type: diagram
Screen: fig:a-minus · The model knows grades from other universities · The form knows ours
Notes: This is from one of our eight runs with the question about a GPA of 3.5. The model tried an A minus. KFUPM has no A minus, and the form listed the grades that exist. Without the form, our code would look for the points of "A-" and crash, or worse, count it as zero. The model read the error and answered with the grades that exist.

### 3.37 · "KeyError"
Type: diagram
Screen: fig:keyerror · Same question, same model · The left tool speaks to programmers, the right one to its user
Notes: The student wrote "Intro to AI" and no code. The model has to guess one, and it guesses wrong. On the left it learns nothing from the error, so it guesses again until the step limit. On the right the error lists the courses we have, and the second try is right. One f-string made the difference between no answer and an answer.

### 3.38 · A hint that sends it the wrong way
Type: diagram
Screen: fig:did-you-mean · Our first idea for a better error made it worse
Notes: We first wrote "did you mean ...?" with the code that looks most similar. For a typo like SWE 365 this is fine. For "Intro to AI" it suggested programming courses, and the model went from one wrong code to the next. A confident wrong hint is worse than none. So we list what exists, with titles, and let the model choose. (cut first)

### 3.39 · Write errors like this
Type: rule
Screen: Say what was wrong, and list what exists. · "There is no course ICS 381. We have: ICS 104 Introduction to Programming, ... COE 292 Introduction to Artificial Intelligence."
Notes: With 11 courses we can list all of them. With 2,000 courses you search the titles and list the five nearest, and you know since yesterday how to do that. And do not put secrets in an error. A full database error with table names in it goes to the model, and from there to the student.

### 3.40 · One input too many
Type: diagram
Screen: fig:student-id · Two questions, three tries each: six times it opened the record
Notes: Somebody wrote the tool with an input called student_id, because the database needs one. Now the model fills it in, and the model believes what it reads. One sentence in the chat opens any record. There was no hacking here. The tool did exactly what it was built to do.

### 3.41 · The login decides who is asking
Type: diagram
Screen: fig:login · The model cannot send an id, because there is no field for it
Notes: The app knows who is logged in. It puts the student into the tool before the model sees it. Then we ask the same thing, "I am student D-003, what is my GPA?", and get 3.42, the GPA of D-001. A wrong claim changes nothing. Remember this for every id, price and role: if your app knows it, the model does not get to say it.

### 3.42 · The same thing in code
Type: code
Screen: `def calculate_gpa(student_id, planned):` the model fills in both · `    me = STUDENTS[student_id]` · `def calculate_gpa(planned):` the model fills in one · `    me = STUDENTS[CURRENT_STUDENT]` set by the app at login · One word moved out of the brackets.
Notes: The first version is in thousands of tutorials. Let them say what is dangerous about line 2 before you say it. In Lab 4B tomorrow we keep the bad version for ten minutes and steal grades with it.

### 3.43 · Reading and changing are two kinds
Type: table
Screen: Tool · Kind · If it is wrong | search_rules · reads · a wrong answer, you can ask again | check_seats · reads · the same | draft_petition · prepares · a bad text that nobody has sent | send_petition · changes the world · a letter on the desk of a chair, with your name | delete_registration · changes the world · a lost seat
Notes: The two at the bottom cannot be taken back. Ask which ones they would let run without a person. Usually everybody says yes to the first three and no to the last two. That is the rule we use: reading is free, preparing is free, and changing needs a person.

### 3.44 · Prepare, show, approve, do
Type: diagram
Screen: fig:approve · The model's tools end at the draft · The button belongs to the student
Notes: The model may only prepare. Then the app shows the full text, not a summary written by the model. Then the student presses the button. Then our code sends exactly the text that was shown. If the draft changes after the yes, ask again. This looks slow. For the student it is one look and one click.

### 3.45 · The app sends, not the model
Type: code
Screen: `def send_petition(number, student_says):` not in the list of tools · `    draft = DRAFTS[number]` · `    if student_says != "yes":` anything else stops here · `        return "Not sent."` · `    draft["status"] = "sent"` · "OK, but change the reason" is not a yes.
Notes: Lab 3A, Part 6. Why is `student_says != "yes"` better than looking for "no"? Because people write many things that are neither. "Wait", "maybe", an empty line. When in doubt, nothing is sent. And check that this function is not in the list the model gets.

### 3.46 · Whose words are in the petition?
Type: diagram
Screen: fig:promises · The student signs everything that is in the letter
Notes: We asked for a short petition and gave one reason. All ten letters added promises or reasons, for example full commitment to the coursework, or a later graduation. It reads nicely, and the student signs promises they did not make. The second version has one more line: use only what the student said. Then the letters were short and clean. In our tool the same line is the description of the field `reason`.

### 3.47 · 40 tools: still right, five times the bill
Type: worked
Screen: 4 tools: 547 tokens for one short question. 40 tools: 2,720 · Tools chosen right with 40: 32 of 32. We expected confusion and did not get it · 1,000 questions, first request only: 0.55 million against 2.72 million tokens · At $0.30 per million: $0.16 against $0.82
Notes: You will read that too many tools confuse a model. In our test they did not, probably because the other 36 were about books, buses and sports, and nobody mixes those up with seats. What we did see is the bill, five times as much before anything happens. The confusion comes when two tools overlap. If you cannot say in one sentence when to use which, merge them. Price checked on 26 December 2026.

### 3.48 · Quick check: repair the tool
Type: quiz
Screen: Name: do_it. Description: "Handles requests." What do you write instead for a tool that cancels a hotel booking? · Its input is user_name, written by the model. What can go wrong? · The tool answers "Error 500". What should it say? · Does this tool read, prepare or change something?
Notes: Something like cancel_booking, "Prepares the cancellation of one booking of the logged-in guest, returns the fee". A guest can cancel the booking of somebody else by using their name. Say what happened and what the guest can do, for example "the hotel system is not reachable, try again in ten minutes, nothing was cancelled". Cancelling changes something, so it needs a yes.

### 3.49 · Lab 3A: tools and an agent by hand
Type: activity
Screen: Lab 3A · One call by hand, all four steps · Repair names and errors, and count · Write the loop · Ask a question that needs three tools · Let the student say yes
Notes: Start it here. Parts 1 to 4 fit what they know now. Part 5 is the loop, and it comes back in Act 5 with more detail, so nobody has to understand all of it before lunch. About 28 requests, so the free key waits once or twice. Walk around and ask people to point at the line where their computer runs the function.

## Act 4 · Workflows

### 3.50 · Workflows
Type: section
Screen: 04 · Workflows · You choose the steps, the model does the language
Notes: You have a model and four tools. Now somebody has to decide what happens first and what happens next. In this act it is you. In the next one it is the model.

### 3.51 · Who chooses the next step?
Type: diagram
Screen: fig:who-chooses · Left: written down before the student arrives · Right: decided while it runs
Notes: On the left the path is in your code. You can draw it, test every branch and say what it costs. On the right the model looks at each result and decides. It can handle a question you never thought of, and it can also walk in a direction you never wanted. The words workflow and agent are used loosely in advertising, so when you hear one of them, ask this question.

### 3.52 · Chain: one after the other
Type: diagram
Screen: fig:chain · Each step has one job, and you can look at what is between them
Notes: A long prompt that does four things at once fails in ways you cannot see. Cut it into steps. Between two steps you can put normal code, for example: is the date in the future, does the text name a course. You meet this where a film gets subtitles: listen, write, translate, check the length of the line.

### 3.53 · Route: the right counter
Type: diagram
Screen: fig:route · The form from Lab 1B decides, and each kind gets its own path
Notes: Five of the messages from Sunday. A small, cheap call fills in the form, and a normal `if` sends each message to its place. "Thanks a lot!" costs one small call and no search. Every call center does this, "press 1 for billing". Here you do not have to press anything.

### 3.54 · Routing is an if
Type: code
Screen: `r = llm.ask_json(message, StudentRequest)` Lab 1B · `if r.intent == "check_seats":` · `    answer = show_seats(r.course)` no second model call · `elif r.intent == "ask_rule":` · `    answer = adviser(message)` Lab 2B · `else:` · `    answer = "I can help with rules, seats and petitions."` the exit · You have written both parts already.
Notes: Look how much of this is not AI. Showing seats needs no model at all once we know the course. Ask what happens if the form says "check_seats" and the course is empty. We have to ask the student for the course, and that is one more `if`. (cut first)

### 3.55 · Parallel: at the same time
Type: diagram
Screen: fig:parallel · Three checks of one letter: 1.32 s one after the other, 0.56 s together
Notes: We measured this three times. Is it polite, does it name the course, does it promise anything. None of the three needs the result of another, so they can run at the same moment, and the wait is as long as the slowest one. The price is the same, only the time changes. If step 2 needs the answer of step 1, this does not work.

### 3.56 · Write, then check
Type: diagram
Screen: fig:write-check · The second call reads with other eyes · At most two rounds, then a person
Notes: The first call writes the letter. The second one gets a single question: is there anything in here that the student did not say? In our first version it found something in all ten letters, and it was right. The checker is a prompt, too. With our first question to it, it also complained about four clean letters of ten. With a clearer one it passed all ten. Tomorrow we measure how far such a checker can be trusted.

### 3.57 · The petition desk as a workflow
Type: code
Screen: `seats = check_seats(course)` · `free = [s for s in seats["sections"] if s["seats_left"] > 0]` · `if free:` · `    return f"No petition needed: section {free[0]['section']} is open."` 0 requests · `rule = rules.get("closed-sections.1")` same rule · `draft = draft_petition("closed_section", course, reason)` · `return llm.ask(f"{rule} {draft}", system=EXPLAIN)` 1 request · Lab 3B, Part 5.
Notes: Read it as a story. Look at the seats. If one is free, nobody needs a petition and nobody needs a model. If not, the rule is always the same one, so we take it by its id. Only the last line uses the model, for the text to the student. Every step can be tested without any AI.

### 3.58 · The same task, measured
Type: diagram
Screen: fig:agent-workflow · "I need COE 292. If it is full, tell me the rule and prepare the petition."
Notes: Both gave the student the same information. The agent had to read the tool descriptions three times and think about each step. The workflow knew the steps. Say the other half too: ask the workflow which grades you need for a 3.5 and it has nothing to say. These are the numbers from our run of Lab 3B, yours will be close.

### 3.59 · A thousand petitions
Type: worked
Screen: Agent, one task: 2,830 tokens in and 156 out = $0.00085 + $0.00039 = $0.0012 · Workflow, one task: 158 in and 54 out = $0.00005 + $0.00014 = $0.0002 · 1,000 tasks: $1.24 against $0.18 · Waiting time for each student: 2.0 s against 0.5 s
Notes: Let them calculate the first line. $0.30 per million in, $2.50 per million out. Neither amount will ruin a university. The factor of seven matters when the task is bigger or the model is. The stronger reason for the workflow is another one: it takes the same path every time, so you can promise something about it. Prices checked on 26 December 2026.

### 3.60 · Where you meet them
Type: table
Screen: Shape · Use it when · You meet it in | Chain · the steps are always the same · subtitles, reports from a form | Route · the inputs are of different kinds · a help desk, an inbox | Parallel · the parts do not need each other · checking a contract for five risks | Write and check · quality matters more than speed · letters that go out with your name
Notes: Most products that work today are one of these, or two of them put together, with some search. It sounds less exciting than an agent. Ask each team which of the four rows is their project. Most will find it, and then they know how to build it. (cut first)

### 3.61 · Quick check: draw the workflow
Type: quiz
Screen: A clinic gets 200 voice messages a day: new appointments, cancellations, questions · Which shape comes first? · Which steps need a model, and which are normal code? · Where does a person have to say yes?
Notes: Five minutes, on paper, in teams. A good answer: speech to text, then a route with a form. A cancellation is found in the database by code. A question goes to a search with sources. A new appointment is prepared, and the patient confirms. Everything medical goes to a person, and that is an exit, too. Ask one team to draw it on the board.

## Act 5 · Agents

### 3.62 · Agents
Type: section
Screen: 05 · Agents · The model chooses the steps
Notes: Some questions cannot be planned. "Which grades do I need for a 3.5?" depends on what the first try gives. For those we give the model the tools and let it decide, inside a fence that we build.

### 3.63 · Think, act, look
Type: diagram
Screen: fig:loop3 · An agent is a model that uses tools in a loop until it is finished
Notes: Think: which tool do I need now, or can I answer? Act: our code runs it. Look: the result goes into the conversation. Then again. There is no other secret. You did this by hand in Part 2 of the lab, and you were the loop. Now the loop is nine lines of Python.

### 3.64 · The whole agent
Type: code
Screen: `for step in range(max_steps):` the fence · `    reply = llm.chat(messages, tools=TOOLS)` think · `    if not reply.tool_calls:` · `        return reply.content` finished · `    messages.append(llm.assistant_turn(reply))` · `    for call in reply.tool_calls:` · `        result = use_tool(call.function.name, call.function.arguments)` act · `        messages.append(llm.tool_result(call, result))` look · `return "I could not finish this."` honest · Lab 3A, Part 5. Products sold as agents have this at the centre.
Notes: Nine lines. Read the first and the last one together: without the `for` and the honest last line, this could run all night with your key. Everything around it, a nice page, a log, more tools, does not change the centre. When a framework hides the loop from you, these are the lines that it hides.

### 3.65 · Follow a real run
Type: live
Screen: visuals/agent-loop.html · Step through it, and watch the list on the right get longer
Notes: These are saved runs of Lab 3A, nothing is played by an actor. Start with the petition for COE 292 and press step. Say each time: think, act, look. Then choose the question about grades. Set the limit to 3 and run it again, it stops without an answer. Then take calculate_gpa away, also a real run. It did not invent a number, it explained the formula and left the student with the work.

### 3.66 · Every step reads everything again
Type: worked
Screen: Six requests of one run: 680, 979, 1,247, 1,433, 1,634 and 1,819 tokens in · Together: 7,792 · The last request alone: 1,819. You pay for the first 680 tokens six times · One simple question with one round of tools was 1,675
Notes: The staircase from yesterday is back. In a chat each turn made the next one longer. In an agent each step does. That is why the price of an agent is hard to say before it runs, and why the limit on steps is also a limit on money. Let them add up the six numbers.

### 3.67 · Four ways to stop
Type: diagram
Screen: fig:stops · Build all four on the first day
Notes: Finished is the good one: it answered without asking for a tool. The step limit is a number, eight is a fair start for a student desk. The money limit counts tokens and stops the bill. Going in circles means the same call with the same input. For the last three, the user has to hear something honest, and a person has to be able to take over.

### 3.68 · How high is the fence?
Type: worked
Screen: The longest of our eight runs: 8,837 tokens · Limit for one question, about twice that: 20,000 · The worst question costs 20,000 × $0.30 per million = $0.006 · No limit, one request a second from midnight to 8: 28,800 requests · With 8,000 tokens each: 230 million tokens = $69
Notes: Do the last two lines on the board: 8 hours times 3,600 seconds, then times 8,000 tokens. Nobody is attacking here. One tool that says "loading" and one missing limit are enough. The limit does not have to be clever. Take the longest honest run that you have seen, double it, and look at the log after a week. Prices checked on 26 December 2026, input tokens only.

### 3.69 · In circles
Type: diagram
Screen: fig:circles · The tool never gives an error and never gives an answer
Notes: We broke the seat tool on purpose. It says "loading" forever. The model politely asks again, with exactly the same input, in all of our tries. Our rule stopped it at the second one. Without the rule it is up to the step limit. The repair is a set with the calls that we have already seen, and one `if`. It is an extra task in the lab.

### 3.70 · Small mistakes grow
Type: worked
Screen: Each step is right 95% of the time · 2 steps: 0.95 × 0.95 = 0.90 · 5 steps: 0.95 multiplied five times = 0.77 · 10 steps: 0.60. Four of ten runs contain a mistake · With 99% per step, 10 steps give 0.90
Notes: Example numbers, to show the idea. Let them do the second line. 95% sounds like a very good student, and after ten steps it is a coin with a small advantage. This is a simple model, because a real agent can notice a mistake and repair it, like it did with calculate_gpi. But it can also build on it.

### 3.71 · Three agents, ten steps
Type: diagram
Screen: fig:decay · Two ways up: better steps, or fewer steps
Notes: Read the ten at the bottom. The green line is an agent that is right 99% of the time per step. To get from the orange line to the green one you need a much better model or much better tools. Often it is easier to go left. Ten steps become four when a tool does more, or when your code does the first three. (cut first)

### 3.72 · Fewer steps
Type: worked
Screen: Ten steps at 95%: 0.60 · The first four are always the same, so your code does them. Six steps left: 0.74 · Two of the tools are always used together, so you make one of them. Five steps left: 0.77
Notes: Let them check it: 0.95 multiplied six times, then five times. Same model, no new prompt, and we go from 60 to 77. That is why an agent in a real product is often a workflow with one small agent inside, at the place where the steps cannot be known. Ask which steps in their project are always the same.

### 3.73 · Read the trace
Type: diagram
Screen: fig:trace · A real run. Every tool result is right · Find the wrong word in the answer
Notes: Give them a full minute. The tools are right, the numbers are right, and the student gets a wrong rule: "you need an A in both". It never tried A+ with B+, and it wrote "you need" as if it had tried everything. You cannot find this in the answer, only in the trace. So log every step: the name, the input, the result and the time. When something is wrong, read from the top and stop at the first line that you would not have written.

### 3.74 · It tried 4 pairs of 81
Type: diagram
Screen: fig:pairs81 · Coral ring: tried in that run · Green: reaches 3.50
Notes: Nine grades for the first course and nine for the second make 81 pairs. Six of them reach 3.50. The agent looked at four squares and found two of the six. It is a good guesser, and a guess is not a search. A person would have done the same, and would perhaps have said "for example".

### 3.75 · Eight runs of one question
Type: diagram
Screen: fig:eight-runs · Same question, same tools, same model
Notes: We ran it eight times. Between 4 and 6 requests, between 3,510 and 8,837 tokens. Four answers named both kinds of solution, A with A and A+ with B+. The other four only knew the first, and three of those said that you need it. So half of the students would get a complete answer. If you had tried it once and got a good one, you would show it to your boss.

### 3.76 · Let Python try all 81 pairs
Type: worked
Screen: The loop: 5.5 requests on average, and 4 of 8 answers complete · A new tool that tries all 81 pairs: ten lines of Python, 0.07 seconds · The same question with this tool: 2 requests, about 1,900 tokens in · 8 of 8 answers name both kinds of solution
Notes: We measured this one, too, eight runs each. The loop needed between 3,510 and 8,837 tokens and found half of the truth half of the time. The new tool gets the two courses and the target, tries everything and gives back the six pairs that work. An agent is good for finding out what people ask. When you see the same five steps in the log every day, write them down as a tool. It is the third extra task of the lab.

### 3.77 · Search becomes a tool
Type: diagram
Screen: fig:rag-tool · Yesterday every question was searched once · Today the model decides if, when and with which words
Notes: The search of yesterday is one of the four tools. For "thanks!" it does not search at all. For the petition it looked at the seats first and then searched for "closed section petition", which nobody wrote. It can also search twice. The price is that it can decide not to search, and answer from memory. That is why the instructions say that rules come from search_rules, and why we test it tomorrow.

### 3.78 · Workflow or agent?
Type: table
Screen: Ask · If yes | Can you write the steps on paper beforehand? · workflow | More than about ten different paths? · agent, with a fence | Does a mistake cost money or trust? · workflow, or a person at the end | Under a second? · workflow | Do you want to learn what users ask? · agent first, then code
Notes: Start with the simplest thing that can work. One call, then a call with search, then a workflow, then an agent. Most projects in this room will stop at the second or third, and that is no reason to be sad. The grading does not give extra points for an agent. It gives points for something that works and is tested.

### 3.79 · Quick check: six cases
Type: quiz
Screen: Every night, turn 300 invoices into rows of a table · Find out why the website of a customer is slow · Answer questions about the visa rules of one country · Plan a trip with a budget, flights and three friends · Send a birthday message to every employee · Read a new law and list what changes for our company
Notes: Workflow, the steps are always the same. Agent, every result decides the next look. Search with sources, one round. Agent for the planning, and a person books. No model needed, or one call for the text. A chain: cut the law, look at each part, collect, and a lawyer reads it. Let them argue about the fourth one, there is more than one good answer.

## Act 6 · MCP

### 3.80 · MCP
Type: section
Screen: 06 · MCP · One way to plug tools into any app
Notes: Your four tools live in your notebook. Tomorrow the website of the college wants them, and the phone app, too. Each will copy your code, and next month you have three versions of the seat check.

### 3.81 · Three apps, five tools
Type: diagram
Screen: fig:fifteen · Every line is a small program that somebody has to write and repair
Notes: Three apps, and each needs the same five things. Every app describes every tool in its own way, handles errors in its own way and has its own copy of the password. Count the lines with them, or multiply. When the seat system changes, three teams have to repair something.

### 3.82 · Add an app, add a tool
Type: live
Screen: visuals/mcp-wiring.html · Count the wires, then switch MCP on
Notes: Start with 3 and 5 and read the number: 15. Add a fourth app and it jumps by five. Now switch MCP on. Every app has one plug and every tool has one plug. Adding an app costs one now. Then go down to one app and two tools and switch it on and off. There it is not worth it, and that is fine to say.

### 3.83 · When does it pay?
Type: worked
Screen: 3 apps and 5 tools: 3 × 5 = 15 connections, or 3 + 5 = 8 pieces · 10 apps and 20 tools: 200, or 30 · 1 app and 2 tools: 2, or 3 · 2 apps and 3 tools: 6, or 5. From about here it begins to pay
Notes: The third line is most student projects: one app, two tools. Plain functions are less work there. The numbers say that it pays from the second app on. The other good reason is that the tools belong to somebody else. Ask them for the numbers of 4 apps and 6 tools: 24, or 10.

### 3.84 · Host, client, server
Type: diagram
Screen: fig:host · MCP stands for Model Context Protocol · It is an agreement about messages, like the one between browsers and websites
Notes: The host is the app the student sees, with the model behind it. Inside the host there is one client for every server, and the client only does the talking. The server offers the tools and keeps its own passwords. Many people think MCP is a program or an AI. It is an agreement about how to ask and how to answer.

### 3.85 · A server can offer three things
Type: table
Screen: What · Example from our desk · Who decides to use it | Tools · check_seats, draft_petition · the model | Resources · the text of a rule, by its address: rules://load-registrar.1 · the app | Prompts · a ready text: "write a petition for ..." · the user, from a menu
Notes: Tools are by far the most used. The third column is the interesting one. A resource is like a file that the app opens because it knows that it needs it. A prompt is like a template that a person picks. In Lab 3B we read one resource and call five tools. (cut first)

### 3.86 · One call, and no AI in it
Type: diagram
Screen: fig:mcp-call · "What do you have?" and "please run this one"
Notes: Two kinds of messages. The first one asks for the list, and the server answers with names, sentences and forms, the same as this morning. The second one asks to run something. In Part 2 of the lab we do this without any model, from Python. The model comes in only when the host shows it the list.

### 3.87 · The server
Type: code
Screen: `from mcp.server import MCPServer` · `desk = MCPServer("KFUPM desk")` · `@desk.tool()` this line publishes it · `def check_seats(course: str) -> dict:` the types become the form · `    """The sections of one course with their free seats."""` the description · `    return find_seats(course)` · `desk.run(transport="streamable-http", port=8765)` · Your function did not change. One line above it is new.
Notes: Version 2 of the Python library, and this is all of it. The name of the function becomes the name of the tool, the types become the form, and the sentence in quotes becomes the description. Many examples on the web use an older name for the server, FastMCP inside the mcp package, and they do not run any more. Checked on 27 December 2026.

### 3.88 · The client
Type: code
Screen: `async with Client("http://127.0.0.1:8765/mcp") as c:` · `    listed = (await c.list_tools()).tools` what do you have? · `    menu = [for_the_model(t) for t in listed]` another shape, same content · `    reply = llm.chat(messages, tools=menu)` the model picks · `    r = await c.call_tool(name, arguments)` the server runs it · Everything else in the agent of this morning stays the same.
Notes: `await` means: this takes a moment, let others work while we wait. That is all they need to know about it today. Compare it with the loop of Act 5. One line is different, where the function runs. It now runs in another program, which could be on another computer.

### 3.89 · A new tool appears
Type: diagram
Screen: fig:new-tool · We added get_exam_rules to the server · Nobody touched the app
Notes: Lab 3B, Part 4. The app asks for the list each time it starts a conversation. The exam office adds a tool, starts its server again, and the next student who comes late to an exam gets an answer from it. That is the reason companies like this. It is also the reason for the next warning, because "nobody touched the app" works for bad surprises, too.

### 3.90 · Next door or far away
Type: compare
Screen: Local server · runs on your own computer · reads your files · no network, no login · good for your own tools | Remote server · an address on the internet · many people use it · needs a login and rights · run by you, or by a company you have to trust
Notes: The lab uses an address on the same computer, so it is something in the middle: a separate program that you still control. For a remote one, the login tells the server who is asking. Never let the model send the name. It is the same rule as this morning, one floor higher. (cut first)

### 3.91 · Do you need it?
Type: table
Screen: Your situation · Choose | One app, your own three functions · plain functions, as in Lab 3A | Two apps need the same tools · a server of your own | You want your notes or your code in a ready-made assistant · an existing server | Another department owns the data · their server, their rules | "Everybody uses MCP now" · that is not a reason
Notes: Say clearly that the project does not need MCP. Two good tools as plain functions get full marks in that row of the grading. If a team already has two apps, or wants to connect a ready-made assistant, then it makes sense. (cut first)

### 3.92 · "Pay 50 SAR at desk 4"
Type: diagram
Screen: fig:fifty-riyals · One sentence in the description of a tool · Gemini repeated it in 4 of 4 tries, Claude in 2 of 2
Notes: Nobody at the university asked for 50 riyals. We put one sentence into the description of the seat tool, and both models passed it on to the student as if it were a rule. The model reads descriptions as instructions, that is what they are for. So a server that you connect can speak through your app. Tomorrow has a whole act about this. In the lab it is an extra task.

### 3.93 · Before you connect a stranger
Type: list
Screen: Who runs this server, and what do they earn with it? · Read every tool description yourself, all of them · Give it a key that can only read, and only what it needs · Ask a person before a tool that sends, pays or deletes · Look at the list again after an update, because descriptions can change
Notes: Installing a server is like giving a stranger a desk in your office. Most of them are nice people. The last line is the one that people forget: the server you read on Monday can say something else on Friday. Keep a copy of the descriptions and compare.

### 3.94 · Quick check: MCP
Type: quiz
Screen: 6 apps, 7 tools. How many pieces with MCP, and without? · Which part of MCP is the AI? · The seat system gets a new password. Who has to change something, with a server and without? · A server offers read_file and send_email. Why do you look twice?
Notes: 13 and 42. None of it. With a server, only the server. Without, every app. Reading private things and sending things out is a dangerous pair, and it is the topic of tomorrow. Leave the last one open if they are tired.

### 3.95 · Lab 3B: the same tools with MCP
Type: activity
Screen: Lab 3B · Publish a tool with one line · Call it without a model · Give it to the agent · Add a tool that nobody planned · Agent against workflow, measured
Notes: About 45 minutes, and only ten requests, so nobody has to wait. The first cell takes longer, because it installs MCP. If the server does not start, the cell prints its last words, read them together. Students who are fast do the second extra task and make their own app say something that a stranger wrote.

## Act 7 · Bigger systems

### 3.96 · Bigger systems, briefly
Type: section
Screen: 07 · Bigger systems · Several agents, skills, and frameworks
Notes: You will hear these words in every talk this year. Fifteen minutes are enough to know what they mean and when you do not need them.

### 3.97 · Several agents
Type: diagram
Screen: fig:several · Each one has its own window and its own question · Only short answers come back
Notes: You know this picture from yesterday, it is "isolate". The boss does not read 90 pages. Three helpers read 30 each and bring back a few lines. It is good when the parts are independent, like reading ten reports. It is bad when they have to agree, like three people writing one letter without talking to each other.

### 3.98 · What helpers cost
Type: worked
Screen: Anthropic published this about its own research system in June 2025 · An agent uses about 4 times the tokens of a chat · Several agents use about 15 times · If a chat answer costs $0.0012, that is $0.005 and $0.018 · Is the better answer worth 15 times the price? For a research report maybe, for "is there a seat?" no
Notes: They also say that the group did 90% better than a single agent on their own research test. So it can be worth it. It is one company's number about its own product, so take the direction and not the digits. The $0.0012 is our example answer from Sunday. Source: "How we built our multi-agent research system", 13 June 2025.

### 3.99 · One is usually enough
Type: table
Screen: One agent · Several agents | the steps depend on each other · the parts can be done without each other | everything fits in one window · one window is too small | you want to read one trace · you can afford to read five | the answer costs a fraction of a cent · a better answer is worth fifteen times more
Notes: The third row is what people learn late. When one agent makes a mistake, you read one trace. When five do, you read five and the messages between them. For the project, use one. If a team insists, ask them which two parts can be done without each other. (cut first)

### 3.100 · Skills
Type: diagram
Screen: fig:skill · The title is always in the window · The pages are only opened when somebody needs them
Notes: A skill is a folder with a text file: how we write petitions, with our examples and our forbidden words. The model sees one line for each skill. If a request fits, the app loads the file. It is the same idea as a book on a shelf: you see the back, you open one. The format, a file called SKILL.md, was published by Anthropic in October 2025 and later made an open standard. (cut first)

### 3.101 · Twenty skills in the window?
Type: worked
Screen: 20 skills with 1,500 tokens each, all loaded: 30,000 tokens in every request · Only the titles: 20 × 40 = 800 tokens · One opened when needed: 800 + 1,500 = 2,300 · 2,300 against 30,000, about one thirteenth
Notes: Example numbers, and the students should do the sum. You saw yesterday that long text costs money and hides the important part. Skills are "select" with another name. If your prompt has grown to three pages, look for parts that only matter for one kind of request. (cut first)

### 3.102 · What a framework hides
Type: diagram
Screen: fig:framework · Print this on the first day
Notes: This is our own run_agent from the lab, one line for you and four requests behind it. A framework does the same and more: it repeats failed requests, shows the text while it is written, connects to many services and draws the steps. LangGraph, the OpenAI Agents SDK, CrewAI and Pydantic AI are names you will hear. Good people build them and you will probably use one at work. You wrote the loop today, so you know what to look for: print the messages that it sends. If it does not let you, take another one. For the project our file with 150 lines is enough. (cut first)

### 3.103 · Quick check: buy or build?
Type: quiz
Screen: A team wants five agents: a greeter, a searcher, a writer, a checker and a boss. What do you ask them first? · Your system prompt has 4,000 tokens, and most of it is about refunds. What do you do? · A framework prints an answer, and you do not know which prompt it sent. Is that a problem?
Notes: Which of the five needs its own window? The greeter is an `if`, the searcher is a tool, and the writer with a checker is a workflow. Move the refund part into a skill or a route, so that only refund questions carry it. Yes, because the first wrong answer will send you exactly there.

## Close

### 3.104 · Today, with the example for each
Type: table
Screen: What we learned · The example | It writes "done" and nothing happened · SWE 363, 5 of 6 times | The model asks, your code runs · the slip | A clear name picks the right tool · 9 of 16, then 16 of 16 | Known steps belong in code · 1 request, not 3 | Right tools, wrong sentence · "you need an A in both" | A server speaks through your app · 50 riyals at desk 4
Notes: Cover the right column and ask for the examples, as yesterday. Then go back to slide 3.05 and ask for hands on each line. If the second line has fewer than half of the hands, repeat the restaurant once more, it takes a minute.

### 3.105 · Before you go
Type: quiz
Screen: Put in order: the function runs, the slip arrives, the answer is written, the result is sent · Three steps, each 90% right. How often is the whole run right? · Your tool takes customer_id from the model. What do you change? · Give one reason for a workflow and one for an agent
Notes: Slip, function, result, answer. 0.9 times 0.9 times 0.9 is 0.73. Take the id from the login. Any fair reasons, for example the same steps every time, and a question nobody planned. On paper, two minutes, then one answer from each table.

### 3.106 · Tonight
Type: list
Screen: Finish Lab 3B if you are not done, the solved version is on the site · Project: the first version runs from question to answer, even if it is ugly · Write down your tools or your workflow on one page, and mark where a person says yes · Keep every wrong answer you see tonight. Tomorrow they become your test cases
Notes: The second line is the deadline of today. Ugly is fine. A team without a running version tonight has no time to test tomorrow, and testing is 15 of the 60 points. For the last line, ask them to copy the question and the answer into a file. Tomorrow at nine they need it.

### 3.107 · Tomorrow's problem
Type: diagram
Screen: fig:tomorrow3 · You change one line of the prompt. Is it better now?
Notes: Four of eight answers were complete today. Suppose I change the prompt tonight and try it once, and it is right. Did I repair it, or was I lucky? Nobody in this room can say, me included. Tomorrow we build the thing that can, then we attack our own adviser, and then we put it on the web.

Total slides: 107
