# Day 2 · Give it knowledge · notes for Musa

Slides: `slides/day2.html`, 125 slides. Press **P** for the notes of each slide. The notes of the 96 slides you teach begin with `[CORE]`, the notes of the 29 you may skip begin with `[DEEPER]`. Labs: Review 1, 2A, 2B.

The order is new: memory first, because the class has just built a chat that remembers in the review lab.

---

## Your hour before class

| Time | Do this |
|---|---|
| 8:00 – 8:10 | Open the site, then Review 1 and Lab 2A from their Colab links. Run the first cells with your key. |
| 8:10 – 8:25 | Read **Ten things to be sure of**, twice. Do the sums of 2.08, 2.72 and 2.79 once on paper. |
| 8:25 – 8:42 | Click through these slides and read their notes: 2.06, 2.12, 2.21, 2.40, 2.41, 2.53, 2.67, 2.69, 2.79, 2.98, 2.110, 2.113, 2.114. |
| 8:42 – 8:52 | Lab 2B on your own key, only Parts 2 to 4. See the 12 with its real source yourself, then the 13. |
| 8:52 – 9:00 | Try the moving pictures: 2.24 (add turns until the course name falls out, then *summarise*), 2.52 (size 283), 2.71 (by meaning, then by words), 2.80, 2.111. Open slide 2.02. |

**Only 30 minutes?** Ten things (12), the sums of 2.72 and 2.79 (5), slides 2.41, 2.53, 2.69, 2.113, 2.114 (6), Lab 2B Part 4 (7).

## The day

| Time | What |
|---|---|
| 9:00 – 10:00 | Review 1, in pairs (slide 2.02 on the screen). Your page: `teacher_notes/review1.md` |
| 10:15 – 10:35 | Opening and Act 1, conversation memory |
| 10:35 – 10:50 | Act 2, context engineering |
| 10:50 – 11:20 | Act 3, RAG |
| 11:20 – 11:40 | Act 4, documents and chunking |
| 11:40 – 12:00 | Act 5, from keyword search to 2.76 |
| 1:00 – 1:20 | 2.77 to 2.79 (codes, hybrid search, RRF), 2.82 re-ranking, 2.85 query rewriting, 2.88 vector database |
| 1:20 – 1:55 | Lab 2A (slide 2.90) |
| 1:55 – 2:13 | 2.91 to 2.105: summary of Act 5, then Act 6, evaluating retrieval |
| 2:13 – 2:35 | Act 7, grounded answers, to the summary 2.120 |
| 2:35 – 2:55 | Lab 2B (slide 2.121): run Part 1, then write Parts 2 to 4 |
| 2:55 – 3:00 | Close, 2.123 to 2.125 |

The morning is full. If you are at 2.40 later than 11:10, teach only the core slides of Act 4 and take questions after lunch.

**Slides you may skip** (`[DEEPER]`): 2.10, 2.16, 2.22, 2.26, 2.28 to 2.30, 2.36, 2.38, 2.47, 2.51, 2.55 to 2.57, 2.65, 2.66, 2.70, 2.73, 2.80, 2.81, 2.83, 2.84, 2.86, 2.87, 2.89, 2.102, 2.112, 2.116, 2.122.

---

## Ten things to be sure of

1. **A model is stateless.** It keeps nothing after a call. Your code sends the old messages again. Ten turns with 200 new tokens each send 11,000 tokens: 200 × 55. Twenty turns send 42,000.
2. **Prompt engineering and context engineering.** The first is about the wording of the instructions. The second is about everything that goes into the window: rules, old messages, facts about the user.
3. **Long context, RAG, fine-tuning.** Pasting works for a few pages: all 41 valid rules pasted answered 26 of 26. RAG searches first, for collections that are big or change often. Fine-tuning changes how a model behaves, and it is a poor place for a fact that changes.
4. **12 was true once.** The old Bulletin page says 12, the registrar's page says 13. The model learned the old page.
5. **A chunk must make sense alone.** Cut the rule from its exception, and the model says "Yes, 13" to a graduating student with 6 credits left, with a correct source.
6. **An embedding is a list of numbers for a text.** Texts with a similar meaning get vectors that are near each other. "You may" and "you may not" are at 0.88, so near does not mean true.
7. **Cosine of [3, 4] and [4, 3]:** 24 ÷ (5 × 5) = 0.96.
8. **RRF:** 1 ÷ (60 + place), added over the lists. Places 1 and 4 give 0.0320. Places 2 and 2 give 0.0323.
9. **hit@3, precision@3, recall@3, MRR.** Two chunks are needed and one is in the first three: hit 1, precision 1/3, recall 1/2. MRR is the average of 1 ÷ the place of the first right chunk.
10. **A correct citation can support an old rule.** The repair is in the data: a person marks the old rule, and the code removes it before the prompt is written.

---

## Act 1 · Conversation memory

**The idea.** The model keeps nothing. There are four ways to give it a memory: send everything, send the last turns, send a summary, keep facts in fields.

**Connect it.** They wrote `history.append(...)` an hour ago. Ask: "What would your café bot forget first if we sent only the last two turns?"

**Draw this.** The staircase of 2.07 for four messages. Then 1 + 2 + ... + 10 = 55.

**The usual mistake.** They use only a summary. Show 2.12: "I do not want ICS 353" became "must avoid". A wish turned into a rule.

**Likely questions**
- *How does ChatGPT remember me?* The product stores notes about you and puts them into the context window. The model itself does not change.
- *Where do I store it in my project?* A dictionary is enough for a demo. Use a table with a user id for real users.

## Act 2 · Context engineering

**The idea.** The same model and the same question give a different answer when something else is in the window.

**Draw this.** A tall box. Fill it from the top: instructions, rules, old messages, question, room for the answer. Ask which part grows by itself.

**The usual mistake.** "The window has a million tokens, so I send everything." Show 2.25: with 20 documents and the answer in the middle, GPT-3.5 did a little worse than with no documents.

**Likely questions**
- *How do I see what the model used?* You cannot see it directly. Take one chunk out, ask again and compare.
- *Does prompt caching work with our key?* We sent 48 requests with equal beginnings of up to 13,000 tokens and saw no cached tokens. So the numbers on 2.30 are an example, not our measurement.

## Act 3 · RAG

**The idea.** Look it up first, then write. The model does not change, only the prompt does.

**Draw this.** The two lines of 2.41 from memory: documents, clean text, chunks, embeddings, index. Under it: question, embedding, search, prompt, model, answer. Leave it on the board all day and point at the box where you are.

**The usual mistake.** They think that fine-tuning means uploading documents. Ask what they must do on the day a number changes.

**Likely questions**
- *Pasting got 26 of 26. Why do we need RAG here?* For our small rule book we do not. We learn it on a small example, because you can check each step by eye.
- *Can I just upload my PDF to a chat site?* For yourself, yes. A product needs the source of each answer, permissions and a test.
- *Does RAG stop hallucination?* It reduces it. If the search finds the wrong rule, the answer is wrong too.

## Act 4 · Documents and chunking

**The idea.** A chunk is small enough to find and complete enough to understand alone.

**Draw this.** One rule and its exception as two lines of text, then a line between them. "Which of the two chunks will the search find?"

**The usual mistake.** They look for the one best number of tokens. Start with 200 to 500, then print five chunks and read them.

**Likely questions**
- *What about PDFs with tables?* Repeat the header row in every chunk, or write each row as a sentence. Then check ten pages by hand.
- *Which strategy for my project?* By structure if the text has headings, recursive if it has none.

## Act 5 · Retrieval

**The idea.** Keyword search compares words. Semantic search compares meaning. Each one fails where the other works.

**Draw this.** The arrows [3, 4] and [4, 3] on the board, then [−4, 3]. The sum is zero, so the arrows stand at a right angle.

**The usual mistakes**
- They read 0.6 as "60% right". Unrelated sentences get about 0.5 with this model.
- They add the two scores. 8.18 and 0.81 are on different scales.
- They believe that hybrid search always helps. On our 20 questions it found 19, and semantic search alone found 20.

**Likely questions**
- *Which vector database should I use?* For 43 rules, a Python list. For the project, a list too.
- *Is a score of 0.75 good?* Compare it only with other scores of the same model. Sentences with nothing in common get about 0.5 here.
- *Why 60 in RRF?* The authors tried several values in 2009, and the exact value was not critical.
- *Why is BM25 wrong for the minimum credits?* The waitlist rule shares "register" and "number", which are rare in our rules. 8.18 against 8.08 is almost equal.
- *Does it work for Arabic?* Both Arabic questions of our test were found. Two questions are few, so put Arabic questions into your own test.
- *Why did semantic search lose the order number?* Two order numbers look almost the same to an embedding model. With 1,000 invented orders it put the right one first 69 times in 100, and keyword search did it 100 times.

## Act 6 · Evaluating retrieval

**The idea.** Measure the search alone, before the model writes. Then read every miss.

**Draw this.** The table of 2.97 with four questions. Fill in hit@3 together, then precision and recall, then MRR.

**The usual mistake.** They write the test questions with the words of the documents. Then every search looks perfect.

**Likely questions**
- *We measure the first three and send four. Is this a mistake?* No, it is a bit stricter. In your project, measure at the number that you send.
- *How many questions are enough?* Twenty for a class project. One question is then 5 points, so a small difference can be luck.
- *Our search has 100%. Are we done?* Show 2.102: a rule was cut in the middle of a word, and the metric still said 20 of 20.

## Act 7 · Grounded answers

**The idea.** Answer only from the chunks, name them, let code check the ids, and say "I cannot find this" when nothing fits. Remove old rules first.

**Draw this.** The four checks of 2.113 with four times "yes", and below them the question that nobody asked: is the rule still valid?

**The usual mistake.** They try to repair the old rule with a better prompt. With three chunks the new rule was not in the prompt at all.

**Likely questions**
- *Why not tell the model to prefer the newest date?* It can work only when both rules are in the window and both dates are right. Our two pages were read on the same day.
- *How does the program know that a rule is old?* It does not. A person marks it. A program can only report that a page changed.
- *Where does 0.63 come from?* From the gap between 0.61 and 0.65 on our 26 questions. It fits only this model and these rules.
- *What if two valid rules disagree?* Show both and send the student to the office. Slide 2.116 has a real case.

---

## Lab 2A · Build the search (Parts 1 to 5, 35 minutes)

| Part | What happens | Where people get stuck |
|---|---|---|
| 1 Cut | 17 files become 43 rules (TODO: the split) | They forget `[1:]`, so the title of the file becomes a chunk |
| 2 By words | Count shared words (TODO), then BM25, ready made | `set(...) & set(...)`. Show it once on the board with two short lists |
| 3 By meaning | Three sentences, then cosine (TODO: the last line) | They divide by one length only |
| 4 Measure | hit@3 for 20 questions (TODO) | `p` is `None` when the rule is missing |
| 5 Merge | RRF (TODO), and the result gets a little worse | They think they made a mistake. They did not |

The lab uses about five requests, so nobody reaches the limit. If somebody does not get 16, 20 and 19, look at the cut in Part 1 first.

**Stop everybody after Part 4** and ask for the four missed questions. Let them say why.

## Lab 2B · Answers with sources (run Part 1, write Parts 2 to 4 in class)

| Part | What happens | Where people get stuck |
|---|---|---|
| 1 Without rules | 12 again | Nothing to write |
| 2 With rules | Ids and titles in front of each rule (TODO) | Quotes inside an f-string: the outer ones are single, the inner ones double |
| 3 Check the source | Catch `load-bulletin.9` (TODO) | A list with a condition is new for some. Write it as a loop first |
| 4 The old rule | 12 with a real source, then 12 and 13, then the filter (TODO) and 13 | They think their code is broken. Let them say what happened |
| 5 The threshold | Choose a number (TODO) | They take 0.7, and a good question is refused |
| 6 A chat | Rewrite the follow-up question (TODO), keep the GPA as data | They forget to send the conversation |
| 7 Count | Six questions | 5 or 6 of 6. Not everybody gets the same |

One run needs 21 requests. Part 7 can say *429, waiting* on the free key, and it goes on by itself. Parts 5 to 7 can be done at home, and the function for Day 3 is ready in `rules.py`.

---

## If you run late, cut in this order

2.93, 2.104, 2.91, 2.103, 2.119, 2.101, 2.24, 2.54, 2.39. Say the name of the topic and go on, the slides are on the site. Never cut 2.07, 2.21, 2.41, 2.53, 2.69, 2.72, 2.79, 2.97, 2.98, 2.110, 2.113 to 2.115, and never cut the labs.

The tightest part is after Lab 2A. If the lab ends later than 2:00, show only the averages of 2.98 and 2.99 and do the sums of Q2.

## Before you close

- Parts 5 to 7 of Lab 2B are for home. Nobody needs a finished Lab 2A for Lab 2B or for tomorrow.
- Slide 2.124: the project repo with its README is due tonight. Teams also collect ten short documents and write twenty questions, five of them without an answer.
- End on 2.125, the reply that says "I have successfully registered you". Nothing was registered. Tomorrow starts there.
