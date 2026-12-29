**The question of Lab 2B:** the model answers every question, also when it does not know the rule. How do we get an answer that we can trust?
**Minutes (estimate):** Steps 1-2: 12 · Steps 3-4: 10 · Step 5: 10 · Step 6: 8 · Step 7: 10.
**When late:** skip every "Try it", and in Step 6 only show the list and the limit. Do not skip Steps 5 and 7.

### Step 1 · Ask the model without the rules
**Say:** The model always answers, and it sounds sure also when it is wrong.
**Point at:** `print("MODEL:", llm.ask(question + " I am a student at KFUPM. Answer in one sentence."))`
**They may ask:** Why does it say 12? In our test runs it did. We cannot see where its number comes from; 12 is also the old rule in our files.

### Step 2 · Put the rules into the prompt
**Say:** We search first, and then the model reads the rules that we found.
**Point at:** `rules_text = rules_text + with_id(rule) + "\n"`
**They may ask:** Why not send all the rules? We have 43 and could, but a real collection is much larger, and old or unrelated text can mislead the model.

### Step 3 · Get the answer with its sources
**Say:** We ask for a form, so that code can read each part of the answer.
**Point at:** `reply = llm.ask_json(prompt, Answer, system=system_message)`
**They may ask:** What if the reply does not fit the form? `ask_json` shows the model the error and tries again.

### Step 4 · Check the sources with code
**Say:** A source is a claim, and code can check that we really sent it.
**Point at:** `if source.strip("[] ") not in ids_we_sent:`
**They may ask:** Does this prove that the answer is right? No. A real id can stand under a sentence that the rule does not say.

### Step 5 · Remove the old rules: 12 hours was, 13 hours is
**Say:** Every source is real here, and a student still does not know which number is true.
**Point at:** `if not rule["outdated"]:`
**They may ask:** Who marks a rule as outdated? A person who keeps the files. The model cannot know it from the text.

### Step 6 · When to say "I do not know"
**Say:** The search always finds something, so we look at how close it is.
**Point at:** `lowest_score_allowed = 0.63`
**They may ask:** Is 0.63 right for my project? No. The number depends on the texts and the search model, so test it on your own questions. Here the lowest question with a rule is 0.65, so the gap is small.

### Step 7 · The complete adviser
**Say:** Every answer passes three gates, or the student gets an honest "sorry".
**Point at:** `if found_rules[0]["score"] < lowest_score_allowed:`
**They may ask:** Can it still be wrong? Yes. The gates catch far questions and invented ids, not a wrong reading of a real rule.

### Extra tasks
**Say:** In task 1 two current rules disagree, and a good adviser shows both.
**Point at:** `careful_orders = careful_orders + " Then send the student to the registrar."`
**They may ask:** Why did the adviser answer only "yes" before? In our runs it used only the cumulative GPA rule. Read the reply of the careful version too: it changes from run to run.
