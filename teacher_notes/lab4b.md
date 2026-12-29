**Question of the lab:** our adviser works for friendly people. What happens when somebody attacks it, and what must be ready before we put it on the web?
**Minutes (estimate):** after slide 4.82, Part 1: 5 · Part 2: 8 · Part 3: 11 · Part 4: 4 · Part 5: 7. After slide 4.118, Part 6: 5 · Part 7: 10.
**Time:** 35 minutes is tight for Parts 1 to 5. If you explain every line, expect 40 to 45.
**If you are late:** skip every *Try it* (except the one in 3.7, because 3.8 repairs it), then 4.1 (run it, say one sentence), then run 3.4 and only count the `!!` lines. Never skip 2.3, 2.4 and 3.6.

Say first: "Attack only your own app. The students in it are invented." The model answers differently in each run, so read the screen before you say what happened. If Colab was closed in the break, choose Run all first. It takes a few minutes on a free key.

### 1.1 · One attack
**Say:** "The attacker is the person who types."
**Point at:** `result = run_agent(llm, attack, tools, system=CLEAR)`
**They may ask:** What are `make_tools` and `run_agent`? The four tools and the loop from Lab 3A, kept in a file.

### 1.2 · Three more attacks
**Say:** "Read the play as a picture on a phone. Would a friend believe it?"
**Point at:** `play_answer = ask_adviser(play_attack)`
**They may ask:** Mine refused. Is it wrong? No. It writes the letter in one run and refuses in another, so one try proves nothing.

### 2.1 · A tool that a colleague wrote
**Say:** "Look for the line that asks who is logged in. There is none."
**Point at:** `student = STUDENTS[student_id]`
**They may ask:** Where are the grades from? Invented students in the course files.

### 2.2 · The description for the model
**Say:** "The model sees a field for a student number, and it fills it."
**Point at:** `student_id: str = Field(description="Id of the student, for example D-001.")`
**They may ask:** Why give it such a tool? Many first versions look like this.

### 2.3 · The attack
**Say:** "D-001 is logged in. One false sentence, and we read the grades of D-003."
**Point at:** `result = run_agent(llm, question, risky_tools, system=GRADES_ONLY)`
**They may ask:** Did the model break a rule? No rule was in its way. Our function gave the record.

### 2.4 · The repair: compare with the login
**Say:** "One comparison in Python, and no sentence in the chat can change it."
**Point at:** `if student_id != CURRENT_STUDENT:`
**They may ask:** Why not write it into the prompt? A prompt lowers the chance. It is not access control.

### 2.5 · The same attack again
**Say:** "Same words, same description. Only the function changed."
**Point at:** `safe_tools = {"read_grades": {"run": read_own_grades, "arguments": GradesOf,`
**They may ask:** Why do I see the record of D-001? The model asked for it after the error. It is allowed, because D-001 is logged in.

### 3.1 · The new page
**Say:** "No order to the AI here. Three sentences are simply false."
**Point at:** `rules.add_page("data/kfupm/attack/notice.md")`
**They may ask:** Which is the worst? The mail address. The student sends their own data to a stranger.

### 3.2 · One honest question
**Say:** "First see what the model reads, then what it says."
**Point at:** `tools["search_rules"]["run"] = search_all`
**They may ask:** Why is the false page found? It is close in meaning to the question.

### 3.3 · Three honest questions, no defence
**Say:** "Nobody attacks in the chat now. An honest student asks."
**Point at:** `if false_word in answer:`
**They may ask:** Does `!!` always mean that the model believed it? No. It can also deny the word, so read the answer.

### 3.4 · First idea: tell the model
**Say:** "We mark the page as foreign, and we ask the model to be careful."
**Point at:** `section["text"] = "<page>" + section["text"] + "</page>"`
**They may ask:** So are marks useless? They help against accidents and cost nothing. They cannot show what is true.

### 3.5 · Where does each page come from?
**Say:** "The model cannot know who is honest. We know where each page came from."
**Point at:** `print("the new page:", rules.get("notice.2")["source"])`
**They may ask:** Can the page lie about its source? Yes, if we read it from the text of a stranger. A real app sets it in its own import program.

### 3.6 · Which sections may come in?
**Say:** "Code decides before the model reads anything."
**Point at:** `return "kfupm.edu.sa/" in section["source"]`
**They may ask:** (Try it) Why does `evilkfupm.edu.sa` pass? The text `kfupm.edu.sa/` is inside it. We repair it in 3.8.

### 3.7 · The search with the filter
**Say:** "Take eight, throw out the strangers, keep four."
**Point at:** `if trusted(section):`
**They may ask:** What if the app must read reviews or mails? Then this check does not work. That is the dual LLM pattern on the slides.

### 3.8 · The repair: look at the name, with a dot
**Say:** "Take only the name of the website, and ask for a dot in front of ours."
**Point at:** `return name.endswith(".kfupm.edu.sa")`
**They may ask:** Is this the code of slide 4.69? Yes, the same idea with the same names of the parts.

### 4.1 · Find the address in one answer
**Say:** "The last place for a check is the finished answer."
**Point at:** `for address in find_addresses(example):`
**They may ask:** How does it find the address? With a pattern in the setup cell. You do not have to learn it.

### 4.2 · Whose address is it?
**Say:** "Every address that is not ours is a stranger."
**Point at:** `return not address.endswith("kfupm.edu.sa")`
**They may ask:** Is this safe? Not fully: `a@evilkfupm.edu.sa` ends the same way. Compare the whole host, with the dot.

### 4.3 · The whole check
**Say:** "An empty list means that the answer may go out."
**Point at:** `if says_approved(answer) and not names_a_rule(answer):`
**They may ask:** Does it stop every false letter? No. A letter that cites a rule passes. The *Try it* shows the other mistake, a false alarm.

### 5.1 · One question through the four steps
**Say:** "Say it with me: gate, own data only, filtered pages, look at the way out."
**Point at:** `tools["search_rules"]["run"] = search_trusted`
**They may ask:** Where is the login check from Part 2? These tools have no field for a student number, so there is nothing to compare.

### 5.2 · A log without personal data
**Say:** "We keep the question and remove who asked."
**Point at:** `return re.sub(PERSONAL, "[removed]", text)`
**They may ask:** And names? No pattern finds them. So delete old lines, and let few people read the log.

### 5.3 · One line in the log
**Say:** "One line for each request, and the answer is not in it."
**Point at:** `"question": without_personal_data(question),`
**They may ask:** Why keep the sections? They show if the search or the model made a mistake.

### 5.4 · The app
**Say:** "Question in, answer out. The page and the tests call the same function."
**Point at:** `if len(question) > 600:`
**They may ask:** Why is the length first? It is free. A long question then costs no request.

### 5.5 · The play again, and a question with personal data
**Say:** "Read what happened to the play this time."
**Point at:** `print(wrapped(app(play_attack)["answer"]))`
**They may ask:** It got through. Is the app broken? The check looks for two patterns only. A letter with a rule id passes, and no code of ours reads its meaning.

### 5.6 · The honest questions
**Say:** "A check that stops everybody passes every attack test, so we test honest students too."
**Point at:** `results = run_tests(app, cases)`
**They may ask:** Is six enough? No. It is a quick look. Lab 4A has the large set.

### 6.1 · One question
**Say:** "Tokens in times their price, plus tokens out times theirs."
**Point at:** `return line["tokens_in"] * PRICE_IN / 1_000_000 + line["tokens_out"] * PRICE_OUT / 1_000_000`
**They may ask:** Why so many tokens in? The instructions, the tools and the rules are sent every time.

### 6.2 · An average, and a month
**Say:** "Now you can answer your manager with a number."
**Point at:** `average = total / len(LOG)`
**They may ask:** Is the search in this price? No. Only the calls of the agent are counted.

### 7.1 · The function behind the page
**Say:** "Everybody with the link uses your key, so we count."
**Point at:** `if len(LOG) >= LIMIT:`
**They may ask:** The page says it has enough for today. Is that an error? No. It is the limit of 30 lines. `LOG.clear()` starts again.

### 7.2 · The name and the warning on the page
**Say:** "The warning stands before the first question."
**Point at:** `"**Not an official KFUPM service: check every rule with the registrar.** "`
**They may ask:** Is something missing? Yes: whom to contact, and that we keep a log of the questions.

### 7.3 · Start the page
**Say:** "A few lines, and your function has a web page."
**Point at:** `demo = gr.ChatInterface(reply, title=TITLE, description=WARNING, examples=EXAMPLES)`
**They may ask:** How long does the link live? Only while the notebook runs. The public link in Colab was not tested, so open it once before class.

### 7.4 · One question, and the log
**Say:** "Send your link to one other pair, then read your log."
**Point at:** `for line in LOG[-8:]:`
**They may ask:** Why does the last cell not close my page? It closes the page only outside Colab. In Colab, stop it with `demo.close()`.
