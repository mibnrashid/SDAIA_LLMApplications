# Day 2 · engineer review 2

28 December 2026. All 125 slides (sheets), notes, Labs 2A and 2B with their saved outputs, `labs/llm.py`, `labs/rules.py`, `lab-results.md`, the rule files. Search numbers recomputed from `labs/saved/*_vectors.json`. No model calls. The 1,000 orders of 2.77 were skipped as asked.

## Problems, most serious first

| Slide | What is wrong | Evidence or source | Exact repair |
|---|---|---|---|
| **2.116** picture and notes | The two "real" replies stand under a question they did not answer. The slide asks "My GPA is 3.4. Can I register 21 credits?" and shows "Yes ... because your cumulative GPA is above 3.00". For the 3.4 question the lab's first prompt named **both** rules, so "Our first version quoted only one rule and never mentioned the other" is false for the question shown | Saved output of `Lab_2B_solved.ipynb`: the 3.4 question gives "... Alternatively, you may take up to 21 credit hours ... if your GPA over the last 28 credit hours is 3.00 or higher", cited `load-bulletin.2` and `overload-registrar.2`. Both replies on the slide come from extra task 1, with another question | In `tools/figs/day2_act7.py`, `conflict()`, change the user line to: "My cumulative GPA is 3.1 but my GPA over the last 28 credits is 2.7. Can I take 21 credits?" The replies then fit, and the lesson is stronger: one rule says yes, the other says no |
| **2.23** notes | "8,000 tokens ... 1.2 billion tokens. At 30 cents per million that is 360 dollars a month." The budget contains 1,000 tokens of **answer**, and output costs $2.50, not $0.30 | Google price page: $0.30 in, $2.50 out. 150,000 requests: input 7,000 × 150,000 = 1.05 billion, $315. Output 1,000 × 150,000 = 150 million, $375. Together $690 if every part is full | "7,000 tokens in and up to 1,000 out, 5,000 requests a day, 30 days: 1.05 billion in at $0.30 is $315, and up to 150 million out at $2.50 is $375. Together up to $690 a month." |
| **2.14** table, 2.13 notes | Structured memory: "Cost of a long chat: very small". The table charges the summary for "an extra call sometimes", but hides that structured memory makes an extra call for **every** message | 2.13: "A form reads each new message". Lab 2B `chat()`: one `llm.ask_json(message, Facts, ...)` for each message | Table cell: "few tokens, but an extra call for each message". Add to the notes of 2.13: "The form costs one more small call for each message." |
| **2.87** screen and notes | Notes: "the prerequisite rule was in place 1". Not for the question printed on the slide | BM25 of Lab 2A. Printed wording "How many credits in summer, and who ...": `change-major.2`, `closed-sections.2` (place **2**), `load-bulletin.2`, `load-bulletin.3` (place 4). The tested wording was "How many credits **can I take** in summer, and who approves a missing prerequisite?": places 1 and 4 | Put the tested wording on the slide: "How many credits can I take in summer, and who approves a missing prerequisite?" The notes are then right |
| **2.40, 2.53, 2.86, 2.107, 2.113, 2.114, 2.116** | The adviser answers a KFUPM question without the required line. It stands only on 2.21, 2.119 and 2.120 | CLAUDE.md: "Wherever the adviser appears, show: Course demo. Not an official KFUPM service. Check every rule with the registrar." | Add the sentence to these slides, as a small line under the picture if space is short |
| **2.29, 2.30** | Nothing says that a cache expires. A student with one request an hour will expect the saving and not get it | Anthropic: 5 minutes by default. OpenAI: 30 minutes by default for new models. Google: best effort, no guaranteed time | 2.29, third point: "Short beginnings are not cached, and a stored beginning is deleted after some minutes or hours without use." 2.30, Given: "100 requests, **shortly after each other**, each with ..." |
| **2.35** screen | "A model reads both in training and does not learn which one is valid today" is stated as a fact. The notes say the opposite: "We cannot look into the training data, so we do not know exactly which page the model read" | The slide against its own notes | "A model may have read both in training, and nothing tells it which one is valid today." |
| **2.114** picture | The boxes read as a ranking (the old rule really is first), but the new rule is drawn in the wrong place | Saved Lab 2B: with 6 chunks the order is `load-bulletin.1`, `load-bulletin.6`, `load-registrar.2`, **`load-registrar.1` at place 4**. After the filter the new rule is **third** of three | Column 2: "old rule: 12", "2 other rules", "new rule: 13", "2 other rules". Column 3: "another rule", "another rule", "new rule: 13". Or write under the picture "not in the order of the search" |
| **2.08** screen and notes, 2.123 | A turn is "one question with its answer", 200 tokens, and "Turn 1 **sends** 200 tokens". The answer of turn 1 is not sent, it is written. 200 × n is sent plus received. Notes: "people wrote 2,000 new tokens", but the model wrote part of them | Request n sends 200 × (n − 1) plus the new question | Say "Turn 1 uses 200 tokens (question and answer)", "Turn 10 uses 2,000". Notes: "In ten turns 2,000 new tokens were written, and 11,000 were read or written." In 2.123: "11,000 tokens used" |
| **2.118** notes | "In the first four rows the prompt is not the place that broke." It is the first **five**: row 5 is the index | The table itself: retrieval, ranking, chunking, data, index | "In the first five rows ..." |
| **2.56** picture | "0.66 cut here" is rounded twice | cosine(`attendance.3`, `drop-withdraw.1`) = 0.65479, so 0.65 | `sim` in `d2a4-semantic`: .66 becomes .65. The cuts stay the same |
| **2.55** code | `chunks.append` without `chunks = []` stops with a NameError. The real heading is `## load-registrar.1 · Minimum credit hours`, so `title` here also holds the id | `data/kfupm/rules/load-registrar.md`; Lab 2A cuts the id off with `partition(" · ")` | Add the line `chunks = []` before the loop, and write the real heading in the text below: `## load-registrar.1 · Minimum credit hours` |
| **2.49** notes | "chunks of 200 and of 400 tokens were almost equally good" is true for recall only | Chroma report, recursive splitter without overlap: recall 88.1 and 89.5, but precision 7.0 and 3.6 | "... found almost the same share of the right text, and the smaller ones brought half as much text that nobody needed." |
| **2.116** notes | "For most students the result is the same." Nobody measured this | No source in the repo | "For many students both GPAs are close." Or delete the sentence |
| **2.22** notes | "The whole request has 884 characters" leaves out the `<sections>` marks and the word "Question:" (35 characters) and the answer form that is sent too | Rebuilt with `make_prompt`: 266 + 580 + 38 = 884, with the marks 919 | "Without the marks between the parts, the request has 884 characters" |

## Called a test or a real run, without a record in `content/lab-results.md`

I could not repeat these without a model call. Add one line for each to `lab-results.md`, with the date.

- 2.08: a real chat of ten turns, 3,363 tokens, 611 in the last request. 2.09: about 40 percent of the tokens, and the reply "You haven't mentioned which course you want".
- 2.12: five summaries, two with "must avoid".
- 2.21 and 2.53: three tries on each side, "yes" and "no".
- 2.36: the library at 9:00 PM and the parking fine. 2.107 notes: "With this prompt, both questions get not found". In the lab both already stop at the threshold.
- 2.39 notes: output about 14 cents for 1,000 questions.
- 2.47: table without its header, 40, 28, 40, and 28 three times.
- 2.75: the five pairs 0.94, 0.88, 0.82, 0.76, 0.51. The sentences and vectors are not saved in the repo.
- 2.85 and 2.108: `load-bulletin.9`. The saved Lab 2A run shows the other failure, `load-bulletin.5` twice.
- 2.89 notes: 100,000 vectors in about 28 ms (my run on this laptop: 52 ms, the same size of number).
- 2.109 notes: one of 26 answers with the id in brackets.
- 2.114 notes: five times asked with both rules, both numbers five times.

Reproducible, but also missing there: counting shared words 13 of 20 and MRR 0.58, raw scores added 18 of 20, page title in every chunk 17 of 20.

## Checked and right

- Lab numbers: 13, 16, 19, 20 of 20; MRR 0.58, 0.59, 0.87, 0.95; first place 18 of 20; precision@3 0.37 is the maximum; raw sum 18; page title: 17, and the rule at place 2.
- 2.64 to 2.67: 6 against 3 shared words, IDF 2.87, 0.33 and 2.28, BM25 8.18 and 8.08, clinic table 0.71, 0.25, 0.48, factor 1.7.
- 2.72, 2.79 to 2.81, 2.93: cosine 0.96 and 16 degrees, all RRF sums, place 7 for the 25% question.
- 2.87: multi-query first with lists of 3 and place 5 with lists of 20.
- 2.89: 132,096 multiplications, 2 against 4 results. 2.90: 8 of 16 points, finds 11; 1,024 points: about 16 on average.
- 2.97 to 2.99 and 2.105: every value in the pictures and answers.
- 2.50 to 2.54: 123 characters, 4 chunks, 15%, visual at 283, 100 and 173, 24%; recursive cuts repeated with langchain-text-splitters 1.2.0.
- 2.23 to 2.30, 2.39, 2.123: all other sums. 2.102: the cut chunk is exactly as shown.
- 2.110 to 2.113: thresholds 0.55, 0.63, 0.70 and the gap 0.61 to 0.65.
- Code of 2.10, 2.73, 2.74, 2.109, 2.115 runs and agrees with the labs.
- Sources opened today: Lost in the Middle (Tables 1 and 6), Context Rot, ALCE, Qu et al., Chroma chunking, the end of fine-tuning at OpenAI (15 December 2026) and Google (May 2025), window and price of our model, 2,048 tokens for the embedding model, minimum sizes for caching.
- KFUPM rules on the slides agree with `data/kfupm/rules/`. 12 and 20 are never shown as current.
- Pictures: arrows, labels and colours are right, except the ones above.
