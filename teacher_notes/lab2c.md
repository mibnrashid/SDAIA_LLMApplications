# Lab 2C · Make it better

**Question:** Our adviser works. How do we know if a change makes it better or worse?
**Minutes (estimate):** Steps 1 to 3: 10. Steps 4 to 6: 15. Steps 7 and 8: 12. Step 9: 5.
**When late:** skip the Try it cells, then run the BM25 cells without explaining them and explain only the result (BM25 finds 16 of 20). Do not skip a cell, the later ones need it. Keep Step 6 and Step 9.

Setup: one sentence. `adviser(question)` is the adviser of Lab 2B and gives back `answer`, `sources`, `why`.

### Step 1 · Questions with a known answer
**Say:** Before we change anything, we write down what the right result is.
**Point at:** `if item["sources"]:`
**They may ask:** Who writes these questions? You do, with somebody who knows the rules. 20 is small but already useful.

### Step 2 · hit@3
**Say:** One question by eye first, then the same thing for all 20 in a loop.
**Point at:** `if rule_id in right_ids:`
**They may ask:** Why three? The model reads the first few rules (our adviser reads four), so the right one must be near the top.

### Step 3 · MRR
**Say:** First place is worth 1, second a half, third a third.
**Point at:** `return 1 / place`
**They may ask:** Why do we need it beside hit@3? Meaning finds 20 of 20, but MRR 0.95 shows that not all are in first place.

### Step 4 · Search by words (BM25)
**Say:** A rare word tells us more than a common one, and a long rule gets no advantage.
**Point at:** `score = score + rarity(word) * times_value(times, len(words))`
**They may ask:** Do I have to write this myself? No, search libraries have BM25. We write it once to see what it does. Counting finds 13, BM25 finds 16.

### Step 5 · RRF
**Say:** The scores cannot be added, but the places can.
**Point at:** `return 1 / (60 + place)`
**They may ask:** Why 60? It is the usual value. It keeps first place from deciding everything.

### Step 6 · The honest result
**Say:** Here the mixture is worse than meaning alone: 19 against 20.
**Point at:** `measure("both", search_with_both)`
**They may ask:** So hybrid search is bad? No. With product codes or order numbers it can be much better. Measure on your own data.

### Step 7 · A follow-up question
**Say:** The search only sees the text we give it, so we give it a complete question.
**Point at:** `full_question = rewrite("student: " + first_message, follow_up)`
**They may ask:** Does this cost more? Yes, one extra model call for each follow-up message.

### Step 8 · Facts we remember
**Say:** The rewriting reads only the last four messages, but the facts stay in a dictionary.
**Point at:** `if value is not None:`
**They may ask:** What if the GPA changes? The new value replaces the old one in the dictionary.

### Step 9 · The final count
**Say:** After every change we run this again and compare the number.
**Point at:** `point = judge(item, reply)`
**They may ask:** Is a right source enough? No. The sentence can still be wrong, so a person or a second model has to read it.
