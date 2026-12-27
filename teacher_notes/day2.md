# Day 2 · Give it knowledge · notes for Musa

Slides: `slides/day2.html` (press **P** for the notes of each slide). Labs: 2A and 2B. **New** marks what your August course did not have.

---

## Your hour before class

| Time | Do this |
|---|---|
| 8:00 – 8:05 | Open the site and Lab 2A from its Colab link. Check on the results page who submitted a team and an idea last night. |
| 8:05 – 8:20 | Read **Ten things to be sure of**, twice. Do the sums of 2.34, 2.64 and 2.73 once on paper. |
| 8:20 – 8:35 | Click through these slides only: 2.07, 2.18, 2.24, 2.35, 2.51, 2.58, 2.67, 2.73, 2.75, 2.92, 2.97, 2.101 to 2.103. Read their notes. |
| 8:35 – 8:47 | Lab 2B on your own key, only Parts 2 to 4. See the 12 with its perfect source yourself, then the 13. |
| 8:47 – 8:55 | The moving pictures: 2.21 (add nine turns, then *summarise*), 2.50 (size down until the exception falls out), 2.63 (words, then meaning), 2.74, 2.98. |
| 8:55 – 9:00 | Open slide 2.01. Write yesterday's class code on the board again for those who missed it. |

**Only 30 minutes?** Ten things (12), the sums of 2.64 and 2.73 (5), slides 2.18, 2.51, 2.67, 2.101 to 2.103 (6), Lab 2B Part 4 (7).

---

## Ten things to be sure of

1. **12 was true once.** The public Bulletin page still shows 12, the registrar's page says 13. The model did not invent it, it read the old page.
2. **Paste, search, train.** Pasting works for a few pages: all 41 rules pasted answered 26 of 26. Searching is for piles that do not fit, cost too much, change often or are not for everyone. Training changes how a model behaves. It is the wrong tool for a fact that changes.
3. **More text can make the answer worse.** In a published test GPT-3.5 did worse with the answer in the middle of 20 documents than with no documents.
4. **A chat of ten turns with 200 new tokens each sends 11,000 tokens.** 200 × 55. Twenty turns send 42,000.
5. **A piece must make sense alone.** Cut the rule from its exception and the model says "yes, 13" to a graduating student with 6 credits left. Three times out of three, with a correct source.
6. **An embedding is a position.** Near means "used in a similar way". "You may" and "you may not" are at 0.88. So near does not mean true.
7. **Cosine of [3, 4] and [4, 3]:** 24 ÷ (5 × 5) = 0.96.
8. **RRF:** 1 ÷ (60 + place), added over the lists. First and fourth: 0.0320. Second and second: 0.0323.
9. **hit@3 and MRR.** Places 1, 3, missing, 2 give 75% and 0.46.
10. **A perfect citation can support an old rule.** The repair is in the data: mark the section as outdated and filter it before the model sees it.

---

## Warm-up (10 minutes)

Slide 2.02, in pairs. The fourth question is the important one, because people still think a valid form is a correct one. Then 2.03 to say where we are.

## Act 1 · It does not know your rules

**The idea.** The model knows what was on the public web some time ago. It does not know your documents, and it does not tell you so.

**Why it matters.** This is the reason that most company projects with LLMs are search projects.

**Draw this.** A front desk with a new employee. Three ways to help: the whole rule book on the desk, the right page on the desk, six months of training and no book. Ask which one still works on the day a rule changes.

**What they get wrong.** They think training means "uploading documents". Tell them what you must do on the day a number changes.

**Two likely questions**
- *Can I not just upload my PDF to a chat site?* For yourself, yes. In a product you need the source of each answer, permissions, and a test. Those are today.
- *Is fine-tuning dead?* No. For one narrow job with thousands of solved examples it makes a small cheap model good enough. Try a schema and three examples first.

## Act 2 · Context engineering · **New as a topic of its own**

**The idea.** Same model, same prompt, different answer, because something else was in the window. You choose what goes in, what stays out, and the order.

**Why it matters.** When a reply is strange, print the whole request. In most cases the reason is there.

**Draw this.** A tall box, the window. Fill it from the top: instructions, tools, rules, old messages, question. Ask which part grows by itself.

**What they get wrong.** "The window has a million tokens, so I send everything." Two answers: the bill of slide 2.25 and the picture of slide 2.22.

**Two likely questions**
- *How do I know what the model paid attention to?* You do not see it directly. Take a piece out, ask again, compare.
- *Is this only a new name for prompt engineering?* The prompt is one of the pieces. Today we keep it the same and change the others.

**Sources, if somebody asks.** "Lost in the Middle", Liu and others, 2024. "Context Rot", Chroma, July 2025. The claim about caching is from the price list of 26 December 2026, and our own four repeats did not show a saving.

## Act 3 · Memory

**The idea.** The model has none. Four ways to give it one: send everything, send the end, send a summary, send facts as data.

**Draw this.** The staircase for 1 to 10, and the sum 55. Then ask for 20 turns before showing the answer.

**What they get wrong.** They use only a summary. Read slide 2.38 aloud: "I do not want ICS 353" became "must avoid". A wish turned into a rule.

**Two likely questions**
- *How does ChatGPT remember me?* The product stores notes about you and puts them into the window. The model itself is not changed by your chat.
- *Where do I store it in my project?* A dictionary is enough for a demo. A table with a user id for anything real.

## Act 4 · Preparing the documents

**The idea.** Cut where the author cut. A piece must be small enough to find and complete enough to understand alone.

**Draw this.** One rule and its exception as two lines of text, then a scissor line between them. "Which of the two pieces will the search find?"

**What they get wrong.** They look for the best number of tokens. There is none. Print five pieces and read them.

**Two likely questions**
- *What about PDFs with tables?* Repeat the column names in every piece, or write each row as a sentence. Then check ten pages by hand.
- *Should an LLM do the cutting?* It can, for messy text. It costs a call for each page, and somebody still has to read samples.

## Act 5 · Finding the right piece

**The idea.** Word search finds the same letters. Meaning search finds text that is used in a similar way. Each fails where the other works.

**Draw this.** The two arrows [3, 4] and [4, 3] on squared paper. They almost lie on each other. Then [−4, 3].

**What they get wrong**
- They read 0.6 as "60% right". Even unrelated sentences get 0.5 with this model.
- They add the two scores. 8.18 and 0.81 are different scales.
- They believe that merging always helps. On our questions it lost one. Say that this surprised us.

**Two likely questions**
- *Which vector database should I use?* For 43 rules, a list. For the project, a list.
- *Does it work for Arabic?* Both Arabic questions of our test were found. Two questions are not much, so put your own Arabic questions into your test.

## Act 6 · Is the search any good?

**The idea.** Measure the search alone, before the model writes. Then read every miss.

**Draw this.** The four boxes of slide 2.82: found or not, written well or not.

**What they get wrong.** They write the test questions with the words of the documents. Then every search looks perfect.

**Two likely questions**
- *How many questions are enough?* Twenty for a class project. With twenty, one question is 5 points, so a small difference can be luck.
- *Our search has 100%. Are we done?* Read slide 2.88 with them. Ours had 100% with a rule cut in the middle of a word.

## Act 7 · Answers you can trust

**The idea.** Write only from the pieces, name them, let code check the names, and say "I cannot find this" when nothing fits. And keep the old rules out.

**Draw this.** The chain of checks on slide 2.101 with a tick at each, and at the end the wrong number 12.

**What they get wrong.** They try to repair the old rule with a better prompt. Nothing in the text says which rule is old.

**Two likely questions**
- *Why not tell the model to prefer the newest date?* It works only when both rules are in the window and both have a date. With three sections, only the old one was there.
- *What if two valid rules disagree?* Show both and send the student to the office. That is real, slide 2.105.

---

## Lab 2A · Build the search

| Part | What happens | Where people get stuck |
|---|---|---|
| 1 Cut | 17 files become 43 rules (TODO: the split) | They forget `[1:]`, so the title of the file becomes a piece |
| 2 By words | Count shared words (TODO), then BM25, ready made | `set(...) & set(...)`. Show it once on the board with two short lists |
| 3 By meaning | Three sentences, then cosine (TODO: the last line) | They divide by one length only |
| 4 Measure | hit@3 for 20 questions (TODO) | `p` is `None` when the rule is missing |
| 5 Merge | RRF (TODO), and it gets worse | They think they made a mistake. They did not |

Only about five requests, so nobody will hit the limit. If somebody's numbers are not 16, 20 and 19, the cut in Part 1 is the first place to look.

**Stop everybody after Part 4** and ask for the four missed questions. Let them say why, before you show 2.87.

## Lab 2B · Answers with sources

| Part | What happens | Where people get stuck |
|---|---|---|
| 1 Without rules | 12 again | Nothing to write |
| 2 With rules | Ids and titles in front of each rule (TODO) | Quotes inside an f-string: the outer ones are single, the inner ones double |
| 3 Check the source | Catch `load-bulletin.9` (TODO) | A list with a condition is new for some. Write it as a loop first |
| 4 The old rule | 12 with a real source, then 12 and 13, then the filter (TODO) and 13 | They think their code is broken. That is the lesson, so let them say what happened |
| 5 The line | Choose a number (TODO) | They take 0.7, and good questions are refused |
| 6 A chat | Rewrite the follow-up question (TODO), keep the GPA as data | They forget to send the conversation |
| 7 Count | Six questions | 5 or 6 of 6. Not everybody gets the same |

21 requests for one run. Part 7 can say *429, waiting* on the free key. It goes on by itself.

**If you are late:** stop after Part 5. Parts 6 and 7 can be done at home, and the function for Day 3 is ready in `rules.py`.

---

## Cut first

2.12, 2.23, 2.25, 2.46, 2.48, 2.79, 2.87, 2.99, 2.100, 2.104. That is about 20 minutes.

## Before you close

Homework for teams: ten short documents, twenty questions, five of them without an answer. End on 2.112, the reply that says "I have successfully registered you". Do not explain it. It is the first slide of tomorrow.
