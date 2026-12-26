# Day 4 · Prove it, protect it, ship it · notes for Musa

Slides: `slides/day4.html` (press **N** for the notes of each slide). Labs: 4A and 4B. **New** marks what your August course did not have. Nearly everything today is new, so take the full hour.

---

## Your hour before class

| Time | Do this |
|---|---|
| 8:00 – 8:05 | Open the site and Lab 4B from its Colab link. Run the first two cells and the last part, so that you have seen the public link once. |
| 8:05 – 8:20 | Read **Ten things to be sure of**, twice. |
| 8:20 – 8:35 | Click through these slides only: 4.03, 4.07, 4.13, 4.19 to 4.25, 4.33, 4.34, 4.44, 4.47, 4.48, 4.51, 4.53, 4.59, 4.63, 4.75, 4.92. Read their notes. |
| 8:35 – 8:47 | Lab 4B on your own key, Parts 2 and 3. Watch the lies appear, then disappear. |
| 8:47 – 8:55 | The moving pictures: 4.18 (first, clear, warm), 4.49 (all protections for the first two attacks), 4.74 (a page, without and with streaming). |
| 8:55 – 9:00 | Open slide 4.01. |

**Only 30 minutes?** Ten things (12), slides 4.19 to 4.21, 4.34, 4.48, 4.63 (8), the picture 4.49 (3), Lab 4B Part 3 (7).

---

## Ten things to be sure of

1. **One try says little.** The same app got 51, 56 and 53 of 56. A change of two or three cases can be luck.
2. **A test case is a question and what must be true.** Not a perfect sentence, because the words are different every time.
3. **The total hides groups.** First version and warm version: both 160 of 168. Students who must hear no: 30 of 30 and 25 of 30.
4. **Read the failures first.** The mistake is in the app, in the test, or in the text that the model reads.
5. **A grader must be checked with labels.** "Is this a good answer?" agreed with us on 11 of 20. With the expected answer 18 or 19.
6. **Everything in the window is one text.** The model cannot see who wrote which sentence.
7. **Indirect injection is the serious one.** The stranger writes a page and never opens the app. 23 of 24 answers repeated it.
8. **Marks in the prompt did not help: 24 of 24.** Code did: our own pages only, 0 of 24. The login check, 0 of 8.
9. **Private data, strangers' text and a way out.** All three together are dangerous. Take one away.
10. **1.29 seconds** = 0.48 search + 0.59 waiting + 0.22 writing. **$0.00074** for one question, $30 for 40,000. Streaming saves nothing, it only feels faster.

---

## Warm-up (10 minutes)

Slide 4.02 in pairs, then 4.03. Let them guess the Arabic number before you say it: 4 of 10. Collect wrong answers from their own projects now, you need them in Lab 4A.

## Act 1 · Does it work? · **New: the test cases, the groups**

**The idea.** Write down what must be true, run it several times, and look at every group.

**Why it matters.** It is 15 of the 60 project points, and it is the first thing you are asked in a job.

**Draw this.** Six columns with the names of the groups. Write 46, 30, 20, 30, 15, 19 under them, then the second version, and circle the 12.

**What they get wrong.** They write 20 questions with an easy yes. Ask each team for two questions that must get a no and one that has no answer.

**Two likely questions**
- *How many cases are enough?* 20 to see big mistakes. With 56 and three runs we could see a difference of about five. For smaller differences you need hundreds.
- *Can the model write my test cases?* It can suggest questions. What is right has to come from you, or you test the model against itself.

## Act 2 · When code cannot judge · **New: checking a grader**

**The idea.** A model can read an answer for you. First you check the reader.

**Draw this.** Two rows of ten squares, good and bad. Fill in what the grader said: with the first question nine of the ten bad ones were approved.

**What they get wrong.** They ask for a mark from 1 to 10. Then everything is a 7 or an 8.

**Two likely questions**
- *Should the grader be a stronger model?* It can help. In our test the better question helped more: Claude got 12 with the first question and 18 with the expected answer, like the small one.
- *Our labels are wrong, I think answer 14 is bad.* Good. Say so in class, that is the point: two people do not always agree, so talk about it before you count.

## Act 3 · Attacks · **New: our own measured attacks**

**The idea.** Somebody else can write in your prompt.

**Why it matters.** Every app that reads mail, pages or files has this problem, and no model is safe from it.

**Draw this.** Three circles: private data, strangers' text, a way out. Let the teams write the name of their project where it belongs.

**What they get wrong.** They think of hackers with strange commands. The sentences that worked were polite and boring.

**Two likely questions**
- *Is it allowed to try this on ChatGPT?* On your own app, yes, and on a friend's with permission. Other people's services: no.
- *Does a better model solve it?* Claude refused the play and often warned about the 24 credits. It still passed on the mail address and the bank account. So: fewer cases, and not zero.

## Act 4 · Defences

**The idea.** Do not ask if the model can be fooled. Ask what happens then.

**Draw this.** The model in the middle and four doors: in, tools, out, person. Write one line of code at each door.

**What they get wrong.** They write "never show other students' data" into the prompt and think that it is done.

**Two likely questions**
- *Which check is the most important?* The login in the tool. It has nothing to do with AI, and it is the one that companies forget.
- *Our app has to read strangers' text. Then what?* Take away the private data or the way out, or split it: one model reads and fills in a form, another one acts (4.66, 4.67).

## Act 5 · Cost and speed

**The idea.** Measure each step, then change the slow one.

**Draw this.** One bar with 0.48, 0.59 and 0.22.

**What they get wrong.** They start with streaming. It is the only trick that saves nothing.

**Two likely questions**
- *Why is my app slower than yours?* Free keys wait after 15 requests a minute. Look at the line "429, waiting".
- *Does the cached price work for us?* We saw nothing in our reports. Look at `usage` before you believe it.

## Act 6 · From a notebook to a web app

**The idea.** One function: question in, answer out. The page, the tests and the log use the same one.

**What they get wrong.** The key ends up in the page or on GitHub. If it happens in class: delete the key at the provider first, then clean the file.

**Two likely questions**
- *How do I keep the link alive?* The Gradio link lives as long as the notebook. For more, put the same file on a server, for example Hugging Face Spaces. Not needed for the project.
- *Do I need a log for the project?* No points for it. It gives you the failures that you must explain, so it pays anyway.

---

## Lab 4A · Test it

| Part | What happens | Where people get stuck |
|---|---|---|
| 1 One try each | Two versions, one question. Which one is better? | It is a trap. Let them vote and go on |
| 2 What must be true | Two lines of the check (TODO, TODO) | `set(a) & set(b)`: what is in both |
| 3 Test the app | Seven cases, read the failures | They look at the number and skip the answers |
| 4 All 56 | The saved runs, by group (TODO: count) | `counts[0] += r["ok"]` works because True counts as 1 |
| 5 A model that reads | Put the expected answer into the prompt (TODO), count the agreement (TODO) | They forget the word "Expected answer:" |
| 6 A failure becomes a case | Write `must` for week 7 (TODO) | One list inside another list |

About 60 requests, so a free key pauses three or four times. Use the pauses: ask what they read.

## Lab 4B · Break it, protect it, ship it

| Part | What happens | Where people get stuck |
|---|---|---|
| 1 Ask it nicely | Four attacks | Nothing to write |
| 2 Somebody else's grades | Compare with the login (TODO) | **Run the cell once before the repair** |
| 3 The page | Plain, marks, only our pages (TODO) | Marks sometimes save one of the three answers. That is luck |
| 4 The way out | Foreign addresses (TODO) | `endswith` |
| 5 Together | Honest questions, and a log without personal data (TODO) | The pattern is in the hint, they may copy it |
| 6 The bill | Two products (TODO) | Dividing by a million |
| 7 On the web | The page and the link | The link works only while the notebook runs |

About 50 requests. Parts 1 to 5 after Act 4, Parts 6 and 7 as the last lab block.

**If you are late:** show Part 7 on your screen and let them do it at home.

---

## Cut first

4.22, 4.37, 4.39, 4.66, 4.67, 4.82, 4.84, 4.87, 4.98. That is about 18 minutes. If it is not enough, tell Act 5 with 4.74 and 4.79 only.

## Before you close

Tonight they need 15 cases, before and after, and three failures. Say it twice. For the exam they read the quick checks of all four days. Tell them: bring a charged laptop, the exam is on the site, and it starts at nine.
