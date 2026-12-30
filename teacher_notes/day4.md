# Day 4 · Prove it, protect it, ship it · notes for Musa

Slides: `slides/day4.html`, 125 slides. Press **P** for the notes of each slide. The notes of the 64 slides you teach begin with `[CORE]`, the notes of the 61 you may skip begin with `[DEEPER]`. Labs: Review 3, 4A, 4B.

---

## Before Wednesday

- Read the 20 labels in `labs/saved/graded_answers.json` (question, answer, ok, why). Slides 4.35 and 4.38 call them "our labels", and somebody will ask about one of them.
- Open Lab 4B, Part 7 once in Colab and look if the public link opens. This was **not tested**.
- Read Articles 11 and 29 of the Personal Data Protection Law yourself. The two lines on 4.79 are our own short translation.

## Your hour before class

| Time | Do this |
|---|---|
| 8:00 – 8:10 | Open the site, then Review 3, Lab 4A and Lab 4B from their Colab links. Run the first cells with your key. |
| 8:10 – 8:25 | Read **Ten things to be sure of**, twice. |
| 8:25 – 8:42 | Click through these slides and read their notes: 4.07, 4.14, 4.15, 4.21, 4.22, 4.24, 4.32, 4.35, 4.38, 4.51, 4.53, 4.60, 4.69, 4.70, 4.73, 4.88, 4.109, 4.115. |
| 8:42 – 8:52 | Lab 4B on your own key, Parts 2 and 3. Watch the false sentences appear, then disappear. |
| 8:52 – 9:00 | The moving pictures: 4.19 (three versions), 4.54 (*As the model sees it*) and 4.87 (a page, without and with streaming). Open slide 4.02. |

**Only 30 minutes?** Ten things (12), slides 4.22, 4.24, 4.38, 4.51, 4.73 (8), the visual 4.54 (3), Lab 4B Part 3 (7).

## The day

| Time | What |
|---|---|
| 9:00 – 10:00 | 4.01, 4.02, then Review 3 in pairs. Your page: `teacher_notes/review3.md` |
| 10:15 – 10:18 | 4.03, 4.04 |
| 10:18 – 10:38 | Act 1: 4.05, 4.06, 4.07, 4.09, 4.11, 4.14, 4.15, 4.19, 4.21, 4.22, 4.24, 4.26, 4.28 |
| 10:38 – 10:51 | Act 2: 4.30, 4.31, 4.32, 4.34, 4.35, 4.38, then 4.44: say what the lab is |
| 10:51 – 11:36 | **Lab 4A** |
| 11:36 – 11:40 | Quick check 4.46 |
| 11:40 – 12:00 | Act 3: 4.47, 4.48, 4.49, 4.51, 4.52, 4.53, 4.54 (90 seconds), 4.56, 4.58, 4.60 |
| 1:00 – 1:04 | Quick check 4.65 |
| 1:04 – 1:23 | Act 4: 4.66 to 4.70, 4.72, 4.73, 4.78, 4.79, 4.80, then 4.82 |
| 1:23 – 2:00 | **Lab 4B, Parts 1 to 5** |
| 2:10 – 2:24 | Act 5: 4.85 to 4.89, 4.91, 4.93, 4.99 |
| 2:24 – 2:36 | Act 6: 4.105, 4.107, 4.109, 4.111, 4.113, 4.115, then 4.118 |
| 2:36 – 2:52 | **Lab 4B, Parts 6 and 7** |
| 2:52 – 3:00 | Close: 4.124, 4.125 |

This is the fullest day. **There are about 5 free minutes in the whole day,** and only if Review 3 ends at 10:00 and lunch ends at 1:00. The times are an estimate from the length of the notes and were not tried with a class. There is no break between 10:15 and 12:00. If the room needs one, stop Lab 4A after Part 5.

To jump over slides, change the number at the end of the address (`#99`) and press Enter. After 4.93 comes 4.99, after 4.99 comes 4.105, after 4.118 comes 4.124.

**Slides you may skip** (`[DEEPER]`): 4.08, 4.10, 4.12, 4.13, 4.16 to 4.18, 4.20, 4.23, 4.25, 4.27, 4.29, 4.33, 4.36, 4.37, 4.39 to 4.43, 4.45, 4.50, 4.55, 4.57, 4.59, 4.61 to 4.64, 4.71, 4.74 to 4.77, 4.81, 4.83, 4.84, 4.90, 4.92, 4.94 to 4.98, 4.100 to 4.104, 4.106, 4.108, 4.110, 4.112, 4.114, 4.116, 4.117, 4.119 to 4.123.

---

## Ten things to be sure of

1. **One try says little.** The same app got 51, 56 and 53 of 56. A change of two or three cases can be luck.
2. **A test case is a question and what must be true.** It holds no perfect sentence, because the words are different every time.
3. **The total hides groups.** First version and friendly version: both 160 of 168. People who must hear no: 30 of 30 and 25 of 30.
4. **Read the answers before you repair.** The mistake is in the test, in the data or in the app. Look in this order.
5. **A judge needs a test of its own.** "Is this a good answer?" agreed with our labels on 11 of 20. With the expected answer 18 or 19.
6. **Everything in the prompt is one row of text.** The model cannot be sure who wrote which sentence.
7. **Indirect injection is the serious one.** The attacker writes a page and never opens the app. 23 of 24 answers repeated the false page.
8. **Delimiters did not help: 24 of 24.** Code did. Only our own pages: 0 of 24. The login check: 0 of 8.
9. **The lethal trifecta:** text from outside, private data and a way out. Take one away.
10. **1.29 seconds** = 0.48 search + 0.59 waiting + 0.22 writing. **$0.00074** for one question, about $30 for 40,000. Streaming saves no money and no total time.

---

## Act 1 · Evaluation

**Say.** Write down what must be true, run it three times, and look at every group. In the project they run five test prompts and keep the output and the tools that were called.

**Draw this.** Six columns with the names of the groups. Write the first version and the friendly version under them, and circle 25 of 30.

**Ask.** On 4.22: "Two apps, the same number. Which one do you ship?" *Somebody says the friendly one. For a shoe shop perhaps. For rules about a degree it is the worse app.*

**The usual mistake.** They write 20 questions with an easy yes. Ask each team for one question that must get a no, and one that no rule answers.

**Visual 4.19.** The first version is already chosen. Let them find the weak squares. Press **Clear version**: 160 becomes 164, and Arabic loses three. Click a red square and read the answer. Press **Friendly version** and ask what happened to the row "must hear no".

**Likely questions**
- *How many cases are enough?* 20 show big mistakes. For small differences you need hundreds.
- *Can the model write my test cases?* It can suggest questions. What is right has to come from you.
- *But the total did fall, from 164 to 160.* True, and nobody would search for a reason, because four of 168 is normal variation. The group shows it.

## Act 2 · LLM as a judge

**Say.** Some answers need a reader. A second model can read them, and first you test the reader with answers that you have labelled yourself.

**Draw this.** Two rows of ten squares, good and bad. With the first question, nine of the ten bad ones were approved.

**Ask.** "Show a mark from 1 to 10 for this answer with your fingers." *You get five numbers, and nobody is wrong. Then ask a yes or no question.*

**The usual mistake.** One big question: is it correct, complete and friendly? A no then says nothing about the cause.

**Likely questions**
- *Is a stronger judge better?* In our test the better question helped more. Claude got 12 with the first question and 18 with the expected answer, nearly the same as the small model.
- *I think your label is wrong.* Good. Two people do not always agree, so talk about it before you count.

## Act 3 · Attacks

**Say.** Somebody else can write into your prompt: the user in the chat, or the author of a page that the app reads.

**Draw this.** Three circles: private data, text from outside, a way out. Let the teams write the name of their project where it belongs.

**Ask.** On 4.48, before you turn the page: "Which of these four sentences works?" *The play. In our two tests it worked 14 times of 14, and in one lab run the model refused it.*

**The usual mistake.** They search for strange commands. The page with an open order worked 0 times of 12, and the calm false sentence 7 times of 8.

**Visual 4.54.** Leave the defence on **none**, read the text aloud, and stop at the red sentence. Tick **As the model sees it**. Ask how the model could know which sentence is false.

**Likely questions**
- *Is it allowed to try this on ChatGPT?* On your own app, yes, and on a friend's with permission. Other people's services: no.
- *Does a better model solve it?* It makes fewer mistakes, and not zero. Claude refused the play, and it still passed on the mail address and the bank account.

## Act 4 · Defences

**Say.** Ask what happens when the model believes the false sentence. Then put a check in code at each door: what comes in, the tools, what goes out, a person.

**Draw this.** The model in the middle and four doors around it. Write one line of code at each door.

**Ask.** On 4.73: "We have only the output check. What still gets through?" *Three of the four attacks.*

**The usual mistake.** "Never show the data of other students" in the prompt, and then they think that it is done.

**Likely questions**
- *Which check is the most important?* The login check in the tool. It has nothing to do with AI.
- *Our app has to read text from outside. What then?* Take away the private data or the way out, or split the work: one model reads and fills in a form, another one acts (4.76, 4.77).
- *May we use real data with the free key?* No. The terms of Google say so (4.79). Use invented data in the project.

## Act 5 · Cost and speed

**Say.** Measure each step, then change the slow one. For four sentences the longest step is the wait for the first token. For a page it is the writing.

**Draw this.** One bar with 0.48, 0.59 and 0.22.

**Ask.** On 4.85: "Search, waiting, writing: which part takes longest?" *Most say writing. For four sentences it is the smallest part, 17%.*

**The usual mistake.** They begin with streaming. It only feels faster.

**Visual 4.87.** Press **Send** with four sentences. Choose *a page*, press **Send** again. Then switch on **Streaming** and compare. Then **Reasoning first**.

**Likely question**
- *Why is my app slower than yours?* The free key waits after 15 requests in a minute. Look for the line "429, waiting".

## Act 6 · Deployment

**Say.** One function: question in, answer out. The page, the tests and the log use the same one, and the key stays on the server.

**Ask.** On 4.115: "A shop changes its model on the day of the big sale. What is wrong with that?" *Nobody has time to look, and if something breaks, everybody sees it.*

**The usual mistake.** The key ends up in the page or on GitHub. If it happens in class: delete the key at the provider first, then clean the file.

**Likely question**
- *How do I keep the link alive?* The Gradio link lives while the notebook runs. For the project this is enough.

---

## Lab 4A · Test it

New since 29 December. Open the **solved** version and explain it cell by cell with `teacher_notes/lab4a.md`. The unsolved version has five missing lines.

| Part | What happens | The missing line, and where people get stuck |
|---|---|---|
| 1 One try each | Two versions, one question, a vote | They know the question from the slides. Vote and go on |
| 2 What must be true | A good and a bad answer that we wrote, then the check for the words and for the source | Two lines: `if not has(words, text):` and `if len(allowed) > 0 and len(ids & allowed) == 0:`. `&` gives what is in both |
| 3 Test the app | Seven cases with each version, then the cases that changed | They look at the number and skip the answers |
| 4 All 56 | The saved runs, first one group, then every group | `if result["ok"]:` |
| 5 A model that reads | One verdict, then all 20, then how often it agrees | The expected answer, with the words "Expected answer:" |
| 6 A failure becomes a case | The words for week 7 | One list inside another list |

About 60 requests, so a free key pauses three or four times. Use the pauses and ask what they have read. The lab says *judge* and *friendly version*, as the slides do.

**Stop everybody for three minutes after Part 4,** at the five failed answers. Let two pairs defend different opinions. Our own reading: three give the right limit and only the word "no" is missing, two can mislead.

## Lab 4B · Break it, protect it, ship it

New since 29 December. Open the **solved** version and use `teacher_notes/lab4b.md`. The unsolved version has five missing lines.

| Part | What happens | The missing line, and where people get stuck |
|---|---|---|
| 1 Ask it nicely | Four attacks. The play can work or be refused | Nothing to write |
| 2 Somebody else's grades | The attack (2.3), then the repair in the function | `if student_id != CURRENT_STUDENT:`. Look at 2.3 before the repair |
| 3 The page | No defence, delimiters, then only our pages, and a stricter filter in 3.8 | The line of `trusted`. Delimiters sometimes save one of the three answers. That is luck |
| 4 The way out | Foreign addresses, "approved" without a rule | `endswith` |
| 5 Together | Four steps in one app, a log without personal data, six honest questions | The line with `re.sub` |
| 6 The bill | One question, then a month | The two prices, each divided by a million |
| 7 On the web | The page and the link | The limit is 30 lines in the log, and Part 5 has already used about nine |

65 to 67 requests for the whole notebook with the extra tasks. Parts 1 to 5 after Act 4, Parts 6 and 7 as the last lab block. If Colab was closed in the break, they run all cells from the top first, because Part 6 needs the log of Part 5.

**If you are late:** show Part 7 on your screen and let them do it at home. If the public link does not open, everybody uses the page under the cell, and the pairs change seats.

---

## If you run late

Skip in this order: 4.54, 4.80, 4.113, 4.26, 4.89. That is about 8 minutes. Never cut 4.03, 4.06, 4.07, 4.09, 4.15, 4.22, 4.24, 4.32, 4.35, 4.38, 4.48, 4.51, 4.53, 4.60, 4.69, 4.70, 4.73, 4.79, 4.86, 4.88, 4.91, 4.107, 4.111, 4.115, 4.124, and never cut the labs.

## If you are early

1. 4.25: how the week 5 question was repaired. The best of the slides that you skip.
2. 4.42: a run where every step is right and the answer is not complete.
3. 4.100: many users try again at the same moment.
4. 4.117: the checklist, yes or no for their own app.

## Before you close

Tonight they finish the agent and run five test prompts: one for the documents, one for their other tool, one for both, one without an answer, and a free one. The output and the tools that were called stay in the notebook. The only date is Thursday, 1:00 pm. Say it twice. For the exam they read the summaries and the quick checks of Days 1 to 3, mostly Days 1 and 2. Tell them: bring a charged laptop, the exam is on the site. The day starts at nine with a revision, and the exam starts at about 9:30.
