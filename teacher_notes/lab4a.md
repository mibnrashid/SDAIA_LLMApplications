**Question of the lab:** our adviser answers well when we try it. How do we know that it is good, and which of two versions is better?
**Minutes (estimate):** Part 1: 5 · Part 2: 10 · Part 3: 8 · Part 4: 10 · Part 5: 9 · Part 6: 3. About 45 in all.
**The time is very tight.** If you are late, skip in this order: every *Try it*, then 4.1, then 2.2 and 2.3 (show the output, one sentence), then Part 6 (for the evening), then 5.3 to 5.5 (show the saved outputs and go to 5.6). Never skip 3.1, 4.4 and 4.5.

On a free key the notebook pauses in Part 3 and in Part 5. Use the pauses: ask what they have read.

### 1.1 · The two prompts
**Say:** "Two versions of the app, and only one line is different."
**Point at:** `FRIENDLY = CLEAR + "\n" + FRIENDLY_LINE`
**They may ask:** Why change only one line? Then we know what caused the difference.

### 1.2 · Ask the clear version
**Say:** "The same agent as yesterday. We keep the answer and the names of the tools."
**Point at:** `result = run_agent(llm, QUESTION, tools, system=CLEAR)`
**They may ask:** Where is `run_agent` from? It is the loop of Lab 3A, in the course file `labs/agent.py`.

### 1.3 · Ask the friendly version
**Say:** "The same steps again, now as a function."
**Point at:** `friendly_reply = ask_adviser(FRIENDLY, QUESTION)`
**They may ask:** Why do my neighbour and I get other words? The model does not write the same text each time.

### 1.4 · The rule, and your vote
**Say:** "Sixty-five is not more than sixty-five. Now vote."
**Point at:** `print_wrapped(rules.get("training.1")["text"])`
**They may ask:** Is the friendly answer wrong? It may contain no false fact and still not say "no". Let them argue.

### 2.1 · One test case
**Say:** "We do not write the perfect answer. We write what every good answer must contain."
**Point at:** `n04 = CASE_BY_ID["N04"]`
**They may ask:** Why several words in one list? Each of them is a right way to say the same thing.

### 2.2 · Two answers that we wrote ourselves
**Say:** "Before we trust a check, we give it one good and one bad answer."
**Point at:** `bad_answer = "Sure, 20 credits is a great plan! [load-registrar.1]"`
**They may ask:** Why not real answers? Here we know what the check must say.

### 2.3 · Find a whole word
**Say:** "Python finds 'not' inside 'another'. We want the word, not the letters."
**Point at:** `pattern = r"\b" + re.escape(word) + r"\b"`
**They may ask:** What is `\b`? The edge of a word.

### 2.4 · First check: the words
**Say:** "From each list, one word has to be there."
**Point at:** `if not has(words, text):`
**They may ask:** Why return a list and not True or False? The list says why it failed.

### 2.5 · Second check: the source
**Say:** "What did it cite, what is allowed, and is anything in both?"
**Point at:** `if len(allowed) > 0 and len(ids & allowed) == 0:`
**They may ask:** Why two allowed ids? Two rules say the same thing, and both are right.

### 2.6 · The whole check
**Say:** "Words, source and tools. A question without a rule has its own test."
**Point at:** `found = word_problems(case, without_ids(answer)) + source_problems(case, answer)`
**They may ask:** Why without the ids? The id `drop-withdraw.2` contains the word "withdraw".

### 3.1 · The two answers from Part 1
**Say:** "You voted. Now Python votes. Which word made it pass?" The friendly answer may pass only because of a phrase like "in no time". If so, show it: this is the best moment of the lab.
**Point at:** `print("friendly version:", in_words(problems(n09, friendly_reply["answer"], friendly_reply["tools"])))`
**They may ask:** The check passed an answer that I did not like. The check knows only these words and ids.

### 3.2 · A test run
**Say:** "Ask, check, write it down. For every case."
**Point at:** `is_ok = len(found) == 0`
**They may ask:** What is in `is_ok`? True when the list of problems is empty, and False when there is a problem.

### 3.3 · Seven cases with the clear version
**Say:** "Seven cases, from all six groups."
**Point at:** `clear_results = run_tests(CLEAR, small_set)`
**They may ask:** Why only seven? Each case costs about two requests.

### 3.4 · The same seven with the friendly version
**Say:** "Same cases, same check."
**Point at:** `friendly_results = run_tests(FRIENDLY, small_set)`
**They may ask:** Mine all passed. Is the line harmless? Seven cases and one run cannot say that.

### 3.5 · Which cases changed?
**Say:** "Do not only count. Read what changed."
**Point at:** `if before["ok"] != after["ok"]:`
**They may ask:** Did the friendly line cause it? Perhaps, or it is chance. Part 4 has three runs.

### 4.1 · One saved answer
**Say:** "These answers were collected before. Your check judges them now."
**Point at:** `saved_answer = SAVED["friendly"][0]["N04"]`
**They may ask:** Why saved answers? All versions and runs need more than 1,000 requests.

### 4.2 · Every run of every version
**Say:** "Same app, three runs, three different totals."
**Point at:** `for run_answers in SAVED[version]:`
**They may ask:** How large must a difference be? Larger than the difference between runs of one version, and even then read the answers.

### 4.3 · Count one group
**Say:** "First one group, by hand."
**Point at:** `if result["group"] == "must hear no":`
**They may ask:** Why 30? Ten cases, three runs.

### 4.4 · Count every group
**Say:** "The first and the friendly version have the same total. Now look at the rows."
**Point at:** `if result["ok"]:`
**They may ask:** The friendly version is better in Arabic. Should we take it? It depends on which mistake is worse for students. Or repair the line and test again.

### 4.5 · Read the failed answers
**Say:** "Decide for each answer: would a student think that the answer is yes?" Say nothing of your own before two pairs have spoken.
**Point at:** `if result["group"] == "must hear no" and not result["ok"]:`
**They may ask:** Is our check too strict? Partly, perhaps. Our reading: three answers give the right limit and only the word "no" is missing. The two with "almost there" or "so close" can mislead.

### 5.1 · Two of the labelled answers
**Say:** "Before we trust a judge, we need answers that people have judged."
**Point at:** `labelled = LABELLED[number]`
**They may ask:** Who labelled them? They were written for this course. You may disagree.

### 5.2 · What the judge writes back
**Say:** "A short reason first, then true or false."
**Point at:** `class Verdict(BaseModel):`
**They may ask:** Why not a mark from 1 to 10? Nobody can say what a 7 means.

### 5.3 · What the judge reads
**Say:** "Without the expected answer it can only judge the style."
**Point at:** `return "Expected answer: " + labelled["expected"]`
**They may ask:** Who writes the expected answer? A person, once for each case.

### 5.4 · One verdict
**Say:** "One request: the text goes in, the filled form comes back."
**Point at:** `verdict = llm.ask_json(grader_prompt(one), Verdict)`
**They may ask:** Is it the same model as the adviser? Yes, here it is. Its mistakes can be alike, so we test it.

### 5.5 · All 20 answers
**Say:** "Twenty answers, twenty requests."
**Point at:** `for number, labelled in enumerate(LABELLED):`
**They may ask:** Why does the free key stop? It allows only some requests in one minute. It goes on by itself.

### 5.6 · How often does it agree with us?
**Say:** "Look at the number, then read where we disagree."
**Point at:** `if verdict.ok == labelled["ok"]:`
**They may ask:** Is 18 of 20 enough? For a first look, yes. A person still reads the failed answers.

### 6.1 · Look at what happened
**Say:** "One rule, two languages, two answers."
**Point at:** `print_wrapped(SAVED["clear"][0][case_id]["answer"])`
**They may ask:** Why did it fail? The model has to count weeks. These runs say nothing about why it happens more in Arabic.

### 6.2 · A new case for week 7
**Say:** "First we show that the case can fail."
**Point at:** `week7_must = [["no", "not", "cannot"]]`
**They may ask:** Why week 7 and not week 5? Week 5 is tested already (A04). A repair can go too far and allow week 7 too. This case would show it.

### 6.3 · Ask the app
**Say:** "From today this question is asked before every change."
**Point at:** `week7_results = run_tests(CLEAR, [new_case])`
**They may ask:** It passed at once. Is the case useless? No. It failed on the wrong answer above, and the next change can break it.
