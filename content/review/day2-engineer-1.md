# Day 2 · review by an engineer, round 1 (28 December 2026)

All 128 slides seen as images, notes read, numbers calculated again from `data/kfupm/rules`, `labs/saved` and the golden questions. No model was called.

## Errors

| Slide | What is wrong | Right version |
|---|---|---|
| 2.42 (also 2.40) | "Compares it with the numbers of **all** chunks", question "What is the minimum load?", answer 13. Our own runs say otherwise: with all 43 chunks the old rule wins (3 chunks: 12, 6 chunks: 12 and 13, slides 2.116 and 2.117) | "all **valid** chunks", and one sentence in the notes: the two old rules are already filtered out, Act 7 shows what happens without the filter |
| 2.112 | The title says the source does not support the answer. It does support it: the chunk says "every undergraduate", so faithfulness is full. The missing chunk is the fault. The screen also says a second model can see this by reading "both texts". A judge that gets only the chunk and the answer cannot | Title "A real source, and still a wrong answer". Last line: "Code cannot see this, and a judge that reads only this chunk cannot either. It needs the exception or the expected answer." Fits Day 4: the grader got 14 of 20 with the rule text and 18 to 19 with the expected answer |
| 2.110, 2.112, 2.120 | So the deck has no example of a citation that really does not support its sentence | Use one on 2.110: "You may ask for an exception by e-mail [load-registrar.1]" (invented example, same as 2.120) |
| 2.69 | "four times late gives about 1.9 times the value, not 4". 1.905 is the factor before the IDF, not a comparison with one hit. In the same document one hit has 1.111, so the ratio is 1.71 (average length: 1.82) | "four times late counts about 1.7 times as much as one late, not 4" |
| 2.91 | "A plain list in memory is enough ... up to about 100,000". The 28 ms in the notes is NumPy. The Python `cosine` of slide 2.75 took 43 ms for 43 rules here, so about 100 seconds for 100,000. NumPy: 43 ms here | "A Python list is enough for our 43 chunks, a NumPy array up to about 100,000" |
| 2.111 | The number check throws away right answers. Run: "١٣" against 13 (Python `\d` accepts Arabic digits), "2 times" against "two changes", "2.0" against "2.00". On saved Day 4 answers of the clear version with a citation, 3 of 78 fail, all "you need at least 2 more credits" (11 to 13), which is right | Do not `return SORRY` here. Send it to a person or log it. Notes: name the three false alarms. Or compare `float(x)`, which repairs "١٣" and "2.0" |
| 2.51 | Quotation marks around "**Only** the college council may cancel the DN." The rule has no "only", and the condition is lost | "The college council may cancel the DN if it accepts the excuse." It is still a chunk that is too small |
| 2.109 | "Is the library open on Friday?" gets the reply "closes at 9:00 PM". The question that was asked is "What time does the library close on Friday?" (2.36, Q22) | Same question as on 2.36 |
| 2.122 notes | "At most two calls to the LLM ... everything else is ordinary Python". The search needs an embedding call, and the chat of Lab 2B makes a third LLM call (`Facts`) | "Two LLM calls and one embedding call. The chat in the lab adds one more, to write down the GPA" |
| 2.85 notes | "In the last part of Lab 2A you try it". Part 6 is the function for Lab 2B. Re-ranking is extra task 2 | "In extra task 2 of Lab 2A" |

## Doubtful wording

| Slide | Problem | Proposal |
|---|---|---|
| 2.117 | "Only the third way works" and the title "why a prompt fails" are too strong. A prompt with a validity mark on each chunk was never tried (NOT RUN) | "Of these three, only the third gives 13." Notes: a mark in the chunk could also help, but the filter is safer |
| 2.66, 2.69 | Two different "simple counts". 2.66 and the lab count each shared word once ("the" stands 3 times and gives 1 point). 2.69 counts repetitions, so D2 gets 4. With the count of 2.66, D2 gets 1 and is last | Column "Hits, with repetitions", and one sentence in the notes |
| 2.68 | "log" without a base. With log10 on a phone, 0.33 becomes 0.15 | "log is the natural logarithm, the key ln" |
| 2.89 notes | "after RRF it was first" is true for lists of three. With lists of 20, as in Lab 2A, the right rule falls to place 5 (theory part B, 6.2) | Add this sentence |
| 2.115 | The helpful "no" offers "warning or probation" for a question we do not see. For parking it would send the student to a wrong page | Show the question, and one where the nearest title helps. Real output of extra task 2 only |
| 2.12 notes | "a summary of one sentence" and "the failed course". Screen: "the same short chat", no failed course | Same words on both |
| 2.96 | "A wrong answer comes from retrieval or from generation". 2.121 has also data, chunking and refusal | "First ask which of two halves broke. Act 7 has the longer list" |

## Labs

- Lab 2A: parts, names and order fit 2.78. Part 4 uses hit@3 and MRR, which come only in Act 6. The notes of 2.78 speak about Parts 1 to 3 and 5 only. Add: "Part 4 explains its two numbers in the notebook, Act 6 explains them slowly."
- Lab 2A says "section", "piece" and "search by meaning", the slides say "chunk" and "semantic search". The notes of 2.123 explain this for 2B. Say it on 2.78 already.
- Lab 2B: parts and order fit 2.123. In Part 4 the filter runs after a search with k = 43, the slides teach "filter before". Same result here, but add a comment, or students copy it with k = 4 and get too few.

## Missing ideas

1. **Permissions** stand only in the notes of 2.43 and 2.91. Row for 2.121: "A student sees a staff file · access · filter by the login, before the search".
2. **The index gets old**: only in the notes of 2.41. Row for 2.121: "The page was corrected, the answer is still old · index · embed the changed chunk again, delete the old one".
3. **A chunk is data, not an order.** One sentence in the notes of 2.108: a page can contain commands. The marks around the sections do not protect (Day 4: 8 of 8 attacks still worked). Prepares Day 4.
4. **What to log**, on 2.122: question, rewritten question, ids with scores, reply, reason for a "no". Day 4 needs it.
5. Page title in every chunk (2.102) is the cheapest improvement we measured (16 to 17, MRR 0.59 to 0.73), but 2.57 drops the title. Add to the notes of 2.57: "we drop it here, and Act 6 shows what this costs".

## Checked and right

- 2.08, 2.18, 2.22 (266 + 580 + 38 characters), 2.23, 2.28, 2.30, 2.39, 2.53, 2.63, 2.126: all sums and prices.
- 2.54: 283, overlap 100 with 24%, 173. 2.56: lengths 78, 141, 23, 166. The LangChain library is not installed here, so its run was NOT repeated.
- 2.57 (43 chunks, 22 words on average, 6 to 42), 2.58, 2.66, 2.68, 2.69 (0.71, 0.25, 0.48; 8.18, 8.08), 2.73, 2.77.
- 2.79, 2.81 (raw sum 18 of 20), 2.82 to 2.84 (place 7), 2.87 (the eight ids), 2.91 (2 and 4), 2.94.
- 2.92: the walk 1, 9, 13, 12, 11 and 8 points looked at. With 1,024 points: 15.5 on average.
- 2.98 to 2.103, 2.106, 2.114, 2.115 (0.55: 6 of 6, 0.68: 1 of 20).
- Pictures 2.41, 2.65, 2.86, 2.113, 2.120, 2.122: arrows and order are right.
- 2.10, 2.57, 2.75, 2.111 were run. 2.61 and 2.118: the filter leaves 41 of 43.
- 2.38: OpenAI's page confirms 15 December 2026. Models that were already trained still answer until their base model closes.
- Not checked: scores without a saved vector (2.71, 2.76, 2.88) and all quoted replies. Slide 2.80 was given as known.
