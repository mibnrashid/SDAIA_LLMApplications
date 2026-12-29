**Question:** A student asks in their own words. How does the computer find the right rule among 43?
**Minutes (estimate):** Steps 1-2: 10 · Step 3: 8 · Steps 4-5: 10 · Steps 6-7: 7 · Step 8: 5 · total 40.
**When late, skip:** the "Try it" cells, then the typing of `multiply_and_add` (only run it), then Step 7 (say it in one sentence). Never skip the last question of Step 8.

### Step 1 · Read a rule file
**Say:** "Before we search, we look at what we search in."
**Point at:** `text = file.read()`
**They may ask:** Is this the official text? No. It is paraphrased for a course demo, as the top of the file says.

### Step 2 · Cut the files into rules
**Say:** "A cut by size does not care about meaning, a cut at the heading keeps one whole rule."
**Point at:** `pieces = body.split("\n## ")`
**They may ask:** What if a document has no headings? Then cut at paragraphs, and keep an exception together with its rule.

### Step 2 · From one piece to all 43 rules
**Say:** "One piece has a number, a title and a text. We take them out once, slowly, and then a function does the same for all 17 files."
**Point at:** `first_line, rule_text = piece.split("\n", 1)`
**They may ask:** What is a dictionary here? You give the number of a rule, and you get its title, its text and if it is old. `[1:]` in the function skips the first piece, which is only the title of the file.

### Step 3 · Search by words
**Say:** "We count the words that the question and the rule have in common."
**Point at:** `return len(question_words & rule_words)`
**They may ask:** Can we remove words like "a" and "of"? Yes, and it helps, but "class" and "course" still do not match. Lab 2C improves this.

### Step 4 · Turn text into numbers
**Say:** "A model turns each text into a list of 3072 numbers that stands for its meaning."
**Point at:** `vector_a, vector_b, vector_c = llm.embed([sentence_a, sentence_b, sentence_c])`
**They may ask:** What does one number mean? Nothing that we can name. Only the whole list is useful.

### Step 5 · Compare two lists of numbers
**Say:** "Multiply and add, then divide by the two lengths."
**Point at:** `return multiply_and_add(first, second) / (length(first) * length(second))`
**They may ask:** Is 0.79 a good score? A score means something only next to other scores: here the other topic gets 0.52.

### Step 6 · Search by meaning
**Say:** "The rules got their numbers once, only the question needs new ones."
**Point at:** `score = cosine(question_vector, rule_vectors[rule_id])`
**They may ask:** What with a million rules? A vector database does the same comparison, with shortcuts to be fast.

### Step 7 · Ask in Arabic
**Say:** "The words share nothing, the meaning is still close."
**Point at:** `arabic_vector = llm.embed([arabic_question])[0]`
**They may ask:** Does it work for every language? It depends on the model. Test it with your own questions.

### Step 8 · One search function, and an old rule
**Say:** "The search found a rule about the minimum load, and it is the old one."
**Point at:** `if rules[rule_id]["old"]:`
**They may ask:** Why not delete old rules? We can leave them out of the search. Lab 2B looks at what happens when an old rule reaches the answer.
