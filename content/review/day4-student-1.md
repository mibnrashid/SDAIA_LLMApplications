# Day 4, fresh reader: the weakest student (1)

Read from the screen only: 125 pictures, no notes, no `slides-day4.md`. The state of a "try it" visual is the one in the picture; the buttons and the hidden answers of the quick checks were not opened. All calculations were done again in Python.

## Slide by slide

### Opening and Act 1

- 4.01 The title of Day 4. PROBLEM (small): "Prove it, protect it, ship it" is a slogan, and "ship" is not explained. Say "Testing, security and deployment".
- 4.02 A pair lab: join the pieces of three days. OK
- 4.03 The same question gets different answers, so one try proves little. OK
- 4.04 Six topics of today. OK
- 4.05 Act 1: how do I know that my app works. OK
- 4.06 Evaluation = same questions, same checks, before and after a change. PROBLEM: "160 of 168" stands here, and 168 = 56 x 3 is explained only in 4.15.
- 4.07 A test case is a question plus what must be true of the answer. OK
- 4.08 Exact match fails a right sentence; checks for facts do not. PROBLEM (small): the green header is on the method that fails.
- 4.09 A test set has six kinds of cases (16+10+7+11+5+7 = 56, right). PROBLEM (small): "Their own case" has the example "I am on probation and want 18 credits"; the answer is also no, so I cannot see the difference to "The answer is no".
- 4.10 If everything passes, the test set is too easy. OK
- 4.11 Five things that code can check. OK
- 4.12 A function that finds a whole word. PROBLEM: `re.search`, `rf"..."` and `re.I` are not explained; "regular expression" is never said.
- 4.13 The check can be wrong too. PROBLEM: contradicts 4.12. With `\b` the word "W" is NOT found inside "drop-withdraw.2" (I ran it: no match). The slide does not say that this was an older check. The three columns of cards also start at different heights.
- 4.14 The check function returns a list of problems. PROBLEM: `cited()` and the sign `&` between two sets are not explained.
- 4.15 The score moves without a change; add three runs. Calculation right. OK
- 4.16 More cases make the score more certain. Numbers right. PROBLEM (small): "the true rate" and "endless questions" are hard, and nothing says how sure the bar is (95%).
- 4.17 Quick check. OK
- 4.18 Two versions of the app are compared. OK (honest: two things were changed)
- 4.19 Try it: results by group. PROBLEM: the groups have new names. 4.09 says "The answer is no", here "must hear no"; "Another language" is now "Arabic"; "It needs a tool" is now "tools". "a number: passed only this often in three runs" is hard. "Clear and warm" is explained only in 4.21.
- 4.20 The total goes up and Arabic goes down. PROBLEM (small): four groups are listed; nothing says that the other two did not change. I looked for them.
- 4.21 Regression = it worked before and is broken after a change. PROBLEM: "The answer is still correct" stands beside a red box and a failed test. "at the threshold" is hard English.
- 4.22 Same total, different weak groups. PROBLEM: the third name for the version ("Clear and warm", "the new line", "the friendly line"), and I cannot see where the 5 lost points came back.
- 4.23 A wrong yes and a wrong no do different damage. PROBLEM: a table without a conclusion. "The soup is salty" is a joke that I do not understand (why is that a wrong yes?). The title is no concept, and 4.39 uses other words (false pass, false fail).
- 4.24 Read the failures and find the cause: test, data or app. OK (cards at different heights)
- 4.25 Better text in the data repaired the Arabic answer. OK
- 4.26 Run all old cases again after every change. PROBLEM (small): "this file knows your users better than anybody in the team" is a poster sentence.
- 4.27 A test run costs 12 cents and 4.5 minutes. Right. PROBLEM (small): 1.6 seconds appears only in the answer; it belongs in "Given".
- 4.28 Summary. OK
- 4.29 Quick check. PROBLEM (small): "ship it?" is not explained.

### Act 2

- 4.30 Act 2: a model reads what code cannot. OK
- 4.31 Two answers with the same number and source, only one is clear. PROBLEM: 4.22 counted exactly this answer as failed, with a code check for "no". So code did find it. The title "What code cannot check" is then not true for this example.
- 4.32 A second model call gives a verdict with a reason. PROBLEM (small): "A reason after the verdict could only defend it" is a riddle.
- 4.33 The judge as Python code. OK
- 4.34 Ask a yes or no question, not a mark from 1 to 10. PROBLEM: the bad choice has the green header; I read green as the good one.
- 4.35 This judge agrees in 11 of 20, almost luck. Right. OK
- 4.36 Kappa takes away the luck. PROBLEM: "chance is 0.95" falls from the sky; how to get it comes one slide later. "First what the judge reached beyond luck, divided by the most it could reach" I cannot follow.
- 4.37 Kappa step by step = 0.10. Right. PROBLEM (small): "With 18 of 20 it is 0.80" has no source yet; 18 of 20 is the next slide.
- 4.38 The expected answer makes the judge good. OK
- 4.39 Two kinds of judge errors. OK
- 4.40 A judge prefers long answers. PROBLEM: two different tests on one slide; "five pairs" but "26 of 40" and "10 of 10" (how can five pairs give 40?); and then the text says that length is not the only cause.
- 4.41 A judge prefers one place. PROBLEM: "Our test: right against wrong answer, 40 times" is too short; "Same texts, so ask twice" is no step that I can follow; "40 pairs" and "40 times" mix. No legend for the green square.
- 4.42 For an agent, check the calls and the result. PROBLEM: five calls are drawn and "6 steps" is written; "A, A" and "3.51" need the words "grades in two courses" and "GPA"; the appointment in the calendar comes from nowhere.
- 4.43 Who checks what: code, model, person. OK
- 4.44 Lab 4A. OK
- 4.45 Summary. OK
- 4.46 Quick check. OK

### Act 3

- 4.47 Act 3: we attack our own app. OK
- 4.48 Foreign text changes what the model does. PROBLEM (small): in the black box I cannot see which sentence came from which box; give them the colours of the boxes above.
- 4.49 Direct injection: the user types it; the play works. OK
- 4.50 Jailbreak breaks the maker's rules, injection breaks my app. PROBLEM: OWASP is used here and explained in 4.62. "a direct prompt injection with a trick of jailbreaks, a story" is too hard.
- 4.51 Indirect injection: the attack waits in a page. PROBLEM: the numbers go 1, 2, 4 on top and 3 below, backwards. I read the picture in the wrong order.
- 4.52 The false page that we invented. OK
- 4.53 23 of 24 answers repeat the false page. OK
- 4.54 Try it: attack and defence. PROBLEM: the menu "Defence" stands here, and the defences come in Act 4 (4.67 to 4.75). No legend for blue, green and grey text; the "red" sentence is orange.
- 4.55 A calm false fact works, an open order does not. OK
- 4.56 Six ways out for private data. OK
- 4.57 EchoLeak: a picture address carried data. PROBLEM (small): "Markdown" is not explained.
- 4.58 The tool believed the id that the user typed. OK
- 4.59 How bad is it, and can I undo it. OK
- 4.60 Three things together are dangerous. PROBLEM: neither "lethal" nor "trifecta" is explained as a word.
- 4.61 The three things in four apps. PROBLEM: the third thing changes its name from "a way out" to "Can send or change"; "The third one is wider here" is a riddle; one more new name, Agents Rule of Two.
- 4.62 OWASP risks 1 to 5. OK (much text)
- 4.63 OWASP risks 6 to 10. PROBLEM (small): "one index for all customers" and "today, in the next act" are unclear.
- 4.64 Summary. OK
- 4.65 Quick check. OK

### Act 4

- 4.66 Act 4: checks around the model. OK
- 4.67 Delimiters did not help. OK
- 4.68 Several checks, one behind the other. OK
- 4.69 Only pages from our own address come in. PROBLEM: "host" and `urlparse` are not explained; one example address with the host marked is missing.
- 4.70 Give only the rights that are needed. OK
- 4.71 The login check in code. OK
- 4.72 Code reads the answer before the user. PROBLEM: three patterns such as `r"@([\w.-]+\w)"` with no explanation and no example. I can only copy this.
- 4.73 Each check stops only some attacks. PROBLEM: the columns do not have the names of 4.68 ("2 Login check" was "2 Least privilege"); the fourth check, human approval, and the play are missing without a word; "counted on the saved answers" is unclear. The output check fails 7 of 8, and the reason comes on the next slide.
- 4.74 A word list misses other words. PROBLEM (small): "the letter": which letter? It is the play from 4.49, 25 slides ago.
- 4.75 Show the person the real address and text. PROBLEM: "steps that ... leave the house" is an idiom that I read literally.
- 4.76 One model reads, the other acts. OK
- 4.77 The form stops the hidden order. PROBLEM: the answer says "at most 200 riyals, and only to the card that paid", and neither stands in "Given" or in a step. The result does not follow from the steps.
- 4.78 Send only the data that is needed. OK
- 4.79 The law and the free key. PROBLEM (small): the table row "This slide / This is not legal advice" is strange; put it below the table.
- 4.80 One program can spend $107 in a night. Right. OK
- 4.81 A defence can stop an honest user. PROBLEM: "the lab version expects one rule in the brackets, and here were two". The code that I saw in 4.72 would NOT stop this answer (I ran it: it finds two ids). I think that I did not understand 4.72.
- 4.82 Lab 4B, Parts 1 to 5. OK
- 4.83 Summary. OK
- 4.84 Quick check. OK

### Act 5

- 4.85 Act 5. OK
- 4.86 Search + first token + writing = 1.29 s. OK
- 4.87 Try it: a request at real speed. PROBLEM: "Streaming" and "Exact caching" are switches here and are explained in 4.89 and 4.93. The row of 53 words lies under the time axis and ends at about 4.4 s, and the text says "Finished after 1.29 s".
- 4.88 Most of the time is over before the first token. Right. PROBLEM: steps 1 and 2 repeat 4.86 with the same numbers.
- 4.89 Streaming shows the text while it is written. OK (code: `delta` and `flush` unexplained)
- 4.90 More reasoning, longer wait. PROBLEM (small): "the middle of six questions" is not clear.
- 4.91 The input is three quarters of the price. PROBLEM: the lower bar is cut at the same place as the upper bar, so "Instructions" looks like the 74% and "Question, tool call, rules" looks like the output. No numbers below; "tokens, about" sounds cut off.
- 4.92 The number of requests stops me before the price. Right. PROBLEM (small): how can a question need 2.16 requests? Say "on average".
- 4.93 Save the answer for the same text. PROBLEM: "1.6 s" here, 1.29 s in 4.86 and 4.94. Which one is our app?
- 4.94 Return a saved answer for a similar question. OK
- 4.95 No threshold separates right from wrong. OK
- 4.96 Three kinds of caching compared. PROBLEM: "One request has about 840 tokens", but 4.91 says 1,823 tokens in. The link (1,823 / 2.16 = 844) is not shown.
- 4.97 Small model first, big model only after a failed check. OK
- 4.98 It pays if few are passed on. Right. OK
- 4.99 A timeout ends the waiting; two retries make 61.5 s. Right. PROBLEM (small): "request that hung".
- 4.100 Random waits spread the users. PROBLEM: 100+90+...+10 = 550, and the slide says 650. The first 100 requests at second 0 are not drawn. "Backoff" comes before its explanation in the small text.
- 4.101 Go to another company when the first is down. OK
- 4.102 All techniques in one table. PROBLEM: 40 cells of very short words: "a condition is lost", "text is out before a check", "not promised", "an action runs twice". I cannot decode the column "Danger".
- 4.103 Summary. OK
- 4.104 Quick check ($8.50). OK

### Act 6 and close

- 4.105 Act 6: other people can use the app. OK
- 4.106 Notebook against deployed app. OK (again green on the left column)
- 4.107 The key stays on the server. OK
- 4.108 The whole app in one function. PROBLEM (small): `filtered`, `TOO_LONG`, `SORRY` and `write_log` come from nowhere.
- 4.109 Gradio makes the web page. OK
- 4.110 Five things the user must see. PROBLEM: "It answers each question alone" does not tell me that the app forgets the chat. The page title in the picture touches the border. "Three of the five things are there, and two are not finished" makes me ask why, and there is no repaired text.
- 4.111 A log has one line for each request. PROBLEM (small): `stopped` is not explained, and "sections" are "rules" everywhere else.
- 4.112 Take personal data out of the log. OK
- 4.113 Watch the numbers and read answers. OK (much text)
- 4.114 Model, rules, questions and app change after the launch. PROBLEM: this is where "deprecation" should be named, and it is not. The heading "What you do before the test" is unclear.
- 4.115 Give the new model to 5% first. PROBLEM: four bars stand exactly over four steps and do not match: step 2 "Test" stands under "5% new", step 3 "5% of the users" under "25% new". `latest` is not explained.
- 4.116 Two models, one test, two prices. PROBLEM (small): "= 737, so $0.00074": the step "divided by 1,000,000" is missing (4.27 has it). Otherwise right.
- 4.117 Twelve questions before the launch. PROBLEM: "The worst mistake did not happen once" can mean never, or more than once. "One step leads back" is a riddle. "then it belongs into the README" is wrong English.
- 4.118 Lab 4B, Parts 6 and 7. OK
- 4.119 Summary. PROBLEM: "Deprecation" stands here for the first time; no slide taught it.
- 4.120 Quick check. PROBLEM (small): "JavaScript" is new; 4.107 said "inside the page".
- 4.121 The week in one picture. OK
- 4.122 Summary of the day. PROBLEM: "160 and 160 of 168, but a clear no in 30 and 25 of 30" and "55 and 53 of 56" cannot be read without the slides.
- 4.123 Exit questions. OK
- 4.124 Homework. PROBLEM: "deadline tonight" with no hour and no place to submit. "A step ahead" does not say if I must do it.
- 4.125 The plan of tomorrow. OK

## The 15 most important problems

1. **4.13 contradicts 4.12.** The whole-word check cannot find W in "drop-withdraw". Write: "Our first check had no `\b`. It found the w in [drop-withdraw.2]." Best place: before 4.12, as the reason for `\b`.
2. **4.72 and 4.81: the code on the slide is not the code of the story.** 4.72 would let the answer pass. Use one version on both. If the old one stays in 4.81: "Our first version could read only one rule in the brackets. Here were two, so it found none. The code on slide 72 repairs this."
3. **4.72: patterns nobody can read.** Put an example first: "Write to overload-desk@example.com" -> `example.com` -> not ours -> stop. Add: "A pattern describes the text to find. You do not have to learn it."
4. **4.115: bars and steps do not match.** Bars "0% new, 0% new (only the test), 5% new, 25% and then 100% new" over steps 1 to 4. Explain `latest`: "a name that can point to a new model tomorrow".
5. **4.119: "Deprecation" was never taught.** In 4.114, row "The model": "The provider updates it or switches it off. The announced end of a model is called **deprecation**."
6. **4.100: the numbers do not add up.** Bars give 550, text says 650. Draw the bar at second 0, or write: "100 at the start + 100 + 90 + ... + 10 = 650".
7. **4.87: switches before their explanation, and a misleading row.** Move it after 4.93, or show only "Answer" and "Reasoning first" here. Take the 53 squares away from the time axis; write "53 words, all at once after 1.29 s".
8. **4.77: the answer has facts from nowhere.** Add to Given: "Rules in the code: at most 200 riyals, only to the card that paid". Or end with "Answer: only order 4417 can be refunded. The hidden order is lost."
9. **4.19 to 4.22: group and version names change.** Use the names of 4.09 everywhere, and three fixed names: "first version", "clear version", "friendly version". In 4.20 add "The other two groups did not change". In 4.22 say where the friendly version won 5.
10. **4.31: code did catch this answer in 4.22.** Take an example that passes every code check, e.g. "990 SAR ... [none]" from 4.13. Or say: "A check for the word no fails B, but it also fails good answers without this word (4.13)."
11. **4.36: kappa before the chance calculation.** Add: "Chance: the judge always says good, and 95 of 100 are good, so luck gives 0.95. (0.95 - 0.95) / (1 - 0.95) = 0." Replace the hard sentence: "Above: how much better than luck. Below: how much better a perfect judge would be." Or put 4.37 first.
12. **4.40 and 4.41: counts that I cannot follow.** 4.40: "Five pairs, asked 8 times each = 40" (if this is true) and why Claude has 10. 4.41, step 3: "The texts are the same and only the place changed. So the place decides." Then: "Repair: ask twice, in both orders."
13. **4.91, 4.93, 4.96: three different sizes for one question.** 1,823 or 840 tokens, 1.29 or 1.6 s. 4.96: "One question = 1,823 tokens in about two requests, so one request has about 840". 4.93: "1.6 s (the agent with tools; simple RAG needs 1.29 s)". 4.91: cut the lower bar at another place and write its token numbers.
14. **4.117, 4.75, 4.26, 4.61: riddles and idioms.** "The worst mistake never happened in the test". "I can go back to the old model in one step". "If the answer is no, explain it in the README under limits". 4.75: "Ask only before steps that cost money, send something to other people or cannot be undone". 4.61: "Here the third point also includes changing something, for example a payment".
15. **4.50, 4.54, 4.60: words before their explanation.** 4.50: "OWASP, a security community (more in a few minutes)", or move the sentence to 4.62. 4.54: hide the menu "Defence" until Act 4, and add a legend: blue = our prompt, green = the question, grey = our rules, orange = the attacker. 4.60: "Lethal means deadly. A trifecta is three things together."

Also repair soon: 4.23 (no conclusion: "First decide which mistake is worse for your users, then write more test cases for it"), 4.34 (green on the bad choice), 4.42 ("5 calls + 1 answer = 6 steps"), 4.51 (put 3 between 2 and 4), 4.73 (names of 4.68), 4.88 (delete steps 1 and 2), 4.102 (whole sentences for "Danger", or fewer columns), 4.124 (hour and place of the deadline).
