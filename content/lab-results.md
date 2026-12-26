# Lab results

Every run of every lab is one line in `content/lab-runs.csv` (written by `tools/run_notebooks.py`). This file says what the runs mean.
Main model: `gemini-3.5-flash-lite`. All runs on Musa's laptop, on the night of 26 to 27 December 2026.

## What a student needs on a free key

| Lab | Requests, start to finish | Time alone on the free key | Checks |
|---|---|---|---|
| 1A | 28 (38 with Gemma) | 51 s on the paid key. Alone on the free key: not finished, see below | 5 of 5 |
| 1B | 26 to 29 | 1.5 to 4.5 min with the waiting | 5 of 5 |
| 2A | about 5, vectors only | 15 s | 5 of 5 |
| 2B | 21, plus one vector for each question | about 1 min on the paid key | 5 of 5 |

- The free limit is **15 requests a minute** for this model. Google's own error message says it (`GenerateRequestsPerMinutePerProjectPerModel-FreeTier`, `quotaValue: 15`). The notebook prints "429, waiting" and goes on by itself.
- The free key also stops at **500 requests a day** ("limit: 500 ... per day", from the same kind of message). A student needs about 55 for Day 1 and 26 for Day 2.
- 1B ran from top to bottom on the free key alone (184 to 276 s, the same key was used for other tests at the same moment). 1A was half way on the free key alone when our tests had used up the 500 of the day. Its 28 requests are the same kind of calls. **To do after 11:00:** `python tools/run_notebooks.py 1A --free`.
- Running a lab twice stays under the 60 (1A, 1B, 2A) and 120 (2B) requests we planned.

## Lab 1A

| | Gemini Flash-Lite | Claude Haiku 5.5 |
|---|---|---|
| The same 14 English words | 18 tokens | 34 tokens |
| 17 Arabic words | 30 tokens | 66 tokens |
| Short prompt, 10 messages | 8 right | 8 right |
| Prompt that explains `other` | 10 right | 10 right |
| Minimum load, asked 5 times | 12, five times | 12, five times (the rule is 13) |
| Whole lab | 1,976 tokens in, 673 out | 2,941 in, 1,873 out |

The two misses are different. Gemini chose the wrong label twice. Claude chose the right label twice and wrote extra words around it, so the program could not read it.

## Lab 1B

- 10 messages with the first form: valid 10 of 10, correct 7. After a better description of `credits`: 8.
- All 30 messages (saved run, `labs/saved/typed_30.json`): valid 30, correct 27, then 28 with the better description.
- Claude: all checks pass, 26 requests, 11,506 tokens in (the form is sent as a tool and counts as input), 1,445 out.

## Lab 2A

| Search, 20 questions that have an answer | Right rule in the first three | MRR |
|---|---|---|
| Keyword (BM25) | 16 | 0.59 |
| Meaning (embeddings) | 20 | 0.95 |
| Both, merged with RRF | 19 | 0.87 |

Keyword search missed "missed 25%", "major twice" and both Arabic questions. Merging made this case worse, because the keyword list was weak. Cutting the text every 300 characters also gives 20 of 20, although some rules are cut in half: the count does not see it.

## Lab 2B

- Without documents the model says the minimum is 12. With 3 sections it still says 12 and cites the old Bulletin correctly. With 6 it says 12 and 13. After the old sections are filtered out: 13.
- Best search score, 20 questions with a rule: 0.65 to 0.90. The 6 without: 0.57 to 0.61. A line at 0.63 separates them.
- All 26 questions, four sections each: 26 of 26 in the first run, 25 of 26 in the second (it refused the Arabic coop question). Pasting all 41 current rules instead: 26 of 26, with 1,681 tokens in for each question instead of 234, and the same time (0.8 s).

- Claude Haiku 5.5, whole notebooks: 2A 5 of 5 checks in 19 s, 2B 5 of 5 checks in 55 s (21 calls, 10,523 tokens in, 3,331 out).

## Not run

- `groq`: **NOT RUN**, no key.
- `local` (Ollama): **NOT RUN**.
- Gemma answered only a few requests all night (503, or 30 to 80 seconds). Lab 1A shows a saved run or a short message when that happens.

## Money

| | Estimate |
|---|---|
| Paid Google key | under $0.30 so far |
| Claude key | about 85 requests, under $0.20 |
