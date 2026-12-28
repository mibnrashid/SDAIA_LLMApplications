# Day 1 · final reading, 28 December 2026

All 125 slides looked at as images, with text and notes. Every calculation on the slides was done again, and the token counts on 1.24 and 1.28 were checked with o200k.

73 repairs in `content/slides-day1.md` (list R) and 5 in the figure files. In a copy of the repo, all of them were applied: `check_slides.py` then has no problem for Day 1, and 28 slides were built and looked at (nothing is cut off or overlaps). After applying them: `python tools/build_decks.py 1`, `check_slides.py`, `check_slop.py 1`, new PDF.

## The most important ones

| Slide | Problem | Repair |
|---|---|---|
| 1.59 and 1.27 | Two different numbers for the same thing. 1.27: 1,000 tokens are 775 English or 602 Arabic words. The picture on 1.59: one million tokens are 750,000 or 550,000 | Figure: 775,000 and 600,000 |
| 1.98 | The picture shows three labels that share 100%, the form has five. "Only our labels" is wrong for the reader | Bullet says: three of our five labels. Notes too |
| 1.124 | The notes speak of "the question about the minimum load". It is not on the slide, it is extra task 2 of Lab 1A, and the notes of 2.35 ask for it tomorrow | Notes name the extra task |
| 1.41 | "the classroom empty" cannot be understood, the sentence the model had to finish was only in the notes | Full sentence on the screen |
| 1.60 | Notes: "look at the two middle lines". They mean the input and output lines, and these are lines 1 and 2 | "the first two lines" |
| 1.29 | "Vector" is used, 1.30 explains it | Short explanation on 1.29 |
| 1.46 (and 1.71, 1.94, 1.95) | "Arabizi" is on three later screens and explained on none | "Arabic in Latin letters (Arabizi)" on 1.46 |
| 1.25 | The numbers 5, 3 and 2 are not explained on the screen | One sentence with the example text |
| 1.14, 1.52, 1.57, 1.58, 1.64, 1.112, 1.113 | An added sentence stands at the wrong place in the notes, mostly before the start. On 1.14 "There a language model is strongest" now points to photos. 1.52 says the same about Chat Completions twice | Sentences moved, 1.52 said once |

Slides of `check_slides.py`: 1.08 has more words now (what happens in each block today), 1.62 loses the sentence about the second key to its notes, all others are only shorter.

## Repairs in figure files

| File | Old | New | Slide |
|---|---|---|---|
| `tools/figs/day1_act3.py` | `One million tokens are roughly 750,000 English words or 550,000 Arabic words.` | `One million tokens are about 775,000 English words or 600,000 Arabic words.` | 1.59 |
| `tools/figs/day1_act2a.py` | `'0', '0', '1.0', '4.2%'` | `'0', '0', '1.00', '4.2%'` | 1.32 |
| `tools/figs/day1_act2a.py` | `'6', '3', '20.1', '84.4%'` | `'6', '3', '20.09', '84.4%'` (the step below says 20.09) | 1.32 |
| `tools/figs/day1_act2a.py` | `'2', '1', '2.7', '11.4%'` | `'2', '1', '2.72', '11.4%'` | 1.32 |
| `tools/figs/day1.py` | `panel('next message, same prompt', ` | `panel('same prompt, message: "swe363 full?? any other section"', ` (the message was not on the screen; it is M06, as in Part 1 of Lab 1B) | 1.93 |

## Not checked

- 1.41 names the source "GPT-6 Astra guide", 1.113 the model "GPT-6.3 Astra". Both can be right. I did not open the pages of OpenAI.
- Prices, limits and dates were compared inside the repo only, not on the web.

## All repairs for `content/slides-day1.md`

Every `old` stands exactly once in the file, also when they are applied one after the other in this order.

```python
R = [
# --- 1. Slides outside the word limit ---
# 1.08
('Screen: Block · Time · Then | 1 · 9:00 to 10:05 · 10 minute break | 2 · 10:15 to 11:05 · 10 minute break | 3 · 11:15 to 12:00 · lunch until 1:00 | 4 · 1:00 to 1:50 · 10 minute break | 5 · 2:00 to 2:50 · close by 3:00',
 'Screen: Block · Time · Today · Then | 1 · 9:00 to 10:05 · pre-test, topic 1 · 10 minute break | 2 · 10:15 to 11:05 · topic 2, how an LLM works · 10 minute break | 3 · 11:15 to 12:00 · topic 3, Lab 1A · lunch until 1:00 | 4 · 1:00 to 1:50 · topic 4, end of Lab 1A · 10 minute break | 5 · 2:00 to 2:50 · topics 5 and 6, Lab 1B · close by 3:00'),
# 1.12
('What it learned is stored in **parameters**: numbers that training has set. Training means: the program reads the text and adjusts its numbers. Gemma 4 31B, an open model from Google, has 30.7 billion.',
 'What it learned is stored in its **parameters**. These are numbers. In training, the program reads text and adjusts them. Gemma 4 31B, an open model from Google, has 30.7 billion.'),
# 1.17
('Long name and idea · retrieval-augmented generation: look something up, then write · a model that chooses its next step and uses **tools**, functions that it may ask for | How it works · the application looks up fitting text and gives it to the model · the model writes the name of a tool, your code runs it and sends the result back, and the model decides again | Example · a bank assistant that quotes the current fees · a coding assistant that runs the tests and repairs the code |',
 'Idea · retrieval-augmented generation: look something up, then write · a model that chooses its next step and asks for **tools**, functions of your program | How it works · the application finds fitting text for the model · the model names a tool, your code runs it, the model reads the result and decides again | Example · a bank assistant quotes the current fees · a coding assistant runs tests and repairs code |'),
# 1.22
('One token is chosen and added to the text. Then the model reads the longer text and gives new scores.',
 'One token is chosen and added. Then the model starts again with the longer text.'),
# 1.29
('A **neural network** is a long calculation that uses the parameters of the model. · In one **layer**, attention brings information from other tokens, and the small network works on what one token has collected. · At the end, the last vector is compared with every token of the vocabulary. The better the fit, the higher the score.',
 'A **neural network** is a long calculation that uses the parameters. · In one **layer**, attention brings information from other tokens, and the small network works on each token alone. · A vector is a list of numbers. The last one is compared with the whole vocabulary: a better fit gives a higher score.'),
# 1.42
("For the minimum load it said 12 credit hours. Today's rule says 13, and older texts say 12.",
 "For the minimum load it said 12 credit hours, like older texts. Today's rule says 13."),
# 1.45
('Our rule book has about 1,300 words, that is 1,777 tokens, so it fits easily.',
 'Our rule book has 1,777 tokens (about 1,300 words), so it fits easily.'),
# 1.47
('Token · a word, a part of a word, or a sign. The tokenizer cuts the text ·',
 'Token · a word or part of a word, cut by the tokenizer ·'),
# 1.51
('In Google Colab, the website where our notebooks run, it belongs in **Secrets** (the key symbol on the left). On a laptop it belongs in a `.env` file that Git ignores.',
 'In Google Colab, the website where our notebooks run, it belongs in **Secrets** (the key symbol on the left). On a laptop, use a `.env` file and never upload it.'),
# 1.61
('the key is not accepted · check the key. Is it brand new? Wait one minute. Then make a new one |',
 'the key is not accepted · check it. A brand new key may need one minute. Otherwise make a new one |'),
('too many requests, or the limit of the day is used up · wait a minute. If the limit of the day is used up, this does not help |',
 'too many requests in a minute, or in a day · wait a minute. The limit of the day starts again at 11:00 |'),
# 1.62
('30 messages need 30 requests. 15 can go at once and 15 in the next minute, so it takes between one and two minutes ·',
 '30 messages: 15 go at once, 15 in the next minute ·'),
('Answer: count your requests before you start a loop. If 429 comes again after a minute, read the message: it names the limit. The limit of the day starts again at 11:00 in the morning. A second key in the same project shares the same limit',
 'Answer: count your requests before you start a loop. If error 429 comes again after a minute, the message names the limit. The day starts again at 11:00 in the morning'),
('Two notebooks that are open at the same time use the same 15.',
 'A second key in the same project shares these limits, and two notebooks that are open at the same time use the same 15.'),
# 1.73
('Use three to five, with different labels: with only one, many replies copy it.',
 'Use three to five with different labels: the model copies a single one.'),
# 1.76
('The prompt starts with · the task · one line that says who the model is or where the answer is used |',
 'First line · the task · who the model is, or where the answer is used |'),
('· "The student wants to know if they can take 21 credits next term." · "The student wants to know if they can take 21 credits next term (with a GPA of 3.2)." |',
 '· "The student wants to know if they can take 21 credits ..." · the same sentence, plus "(with a GPA of 3.2)" |'),
('It does not replace a missing rule, and it is not the role of a message (system, user, assistant).',
 'It cannot replace a missing rule. Message roles (system, user, assistant) are something else.'),
('the words that such a person would use |', 'the words of such a person |'),
# 1.84
('the current rule is not in the prompt · put the rule into the prompt, on Monday |',
 'the prompt does not contain it · the rule in the prompt, on Monday |'),
# 1.94
('A **schema** describes a form: which fields there are, which type each one has (text or a whole number), which values are allowed, and what may stay empty.',
 'A **schema** describes a form: its fields, the type of each one (text or a whole number), the allowed values, and what may stay empty.'),
('Here `intent` (the label from the last act) and', 'Here `intent` (our label) and'),
('The model reads it, so it is a part of your prompt.', 'The model reads it as a part of your prompt.'),
# 1.98
('Each token gets a score, as always. These are example scores, and here each label is one token.',
 'The picture shows example scores for three of our five labels, each as one token.'),
('It guarantees an allowed label, and not the right one. Rules that we do not send, Pydantic checks later.',
 'The label is allowed, but it can be wrong. Pydantic checks the rules that we did not send.'),
# 1.99
('What you send · the form, as text in the prompt · the setting `json_object` · the setting `json_schema`, with your form |',
 'What you send · the form as text · the setting `json_object` · the setting `json_schema` and your form |'),
('In all three cases, check the reply in your own code.', 'Always check the reply in your own code.'),
('JSON that Python can read · field names, types and labels |', 'readable JSON · field names, types and labels |'),
('a wrong value, a reply that was cut, a refusal', 'a wrong value, a cut reply, a refusal'),
# 1.109
('Validation · your program checks the reply before it uses it ·', 'Validation · your program checks the reply before using it ·'),
('Valid and correct · it fits the form, and it is true: two numbers',
 'Valid and correct · it fits the form, and it is true'),
('the Python library that makes the schema and checks the reply', 'a library that makes the schema and checks the reply'),
# 1.112
('the file with the **parameters** (also called weights) ·', 'the file with the **parameters** (weights) ·'),
# 1.120
('Trade-off · better on one point is often worse on another. Decide in this order: privacy, quality, cost and speed ·',
 'Trade-off · better on one point, often worse on another. Check privacy first, then quality, then cost and speed ·'),
('Benchmark · a public test, good for a list of a few names ·', 'Benchmark · a public test that gives you a few names ·'),
('20 to 50 inputs from your task with right answers. Use it for the final choice', '20 to 50 inputs from your task with right answers'),
# 1.122
('the second call did not know the GPA from the first |', 'the second call did not know the GPA |'),
('it predicts, and does not check the truth ·', 'it predicts and checks no facts ·'),

# --- 2. Other repairs on the screen ---
# 1.25
('joins the two neighbours that stand together most often, again and again. ·',
 'joins the two neighbours that stand together most often, again and again. Our text has low 5 times, slow 3 times and now 2 times. ·'),
# 1.26
('Press **Cut into tokens** to hide the cuts, choose a sentence, and guess which language needs more tokens. Then press the button again.',
 'The button **Cut into tokens** hides and shows the cuts. Hide them, choose a sentence, and guess which language needs more tokens. Then show them again.'),
# 1.32
('Softmax does this, see a few slides later.', 'Softmax does this (slide 1.37).'),
# 1.33
('One such look is an **attention head**. A layer has many heads:', 'An **attention head** looks back at the sentence in one way. A layer has many heads:'),
# 1.35
('It continues text, but it did not learn to follow instructions.', 'It continues text, but it has not learned to follow instructions.'),
# 1.41
('T = 0 (always the best token): "the classroom empty", five times of five ·',
 'T = 0: "The student opened the door and found the classroom empty", five times out of five ·'),
('high when you want ideas. Some models ignore temperature, top-k and top-p, also our Gemini 3.5 Flash-Lite.',
 'high when you want ideas. Some models ignore these settings, also our Gemini 3.5 Flash-Lite.'),
# 1.46
('Arabic in Latin letters · single letters', 'Arabic in Latin letters (Arabizi) · single letters'),
('one multiplication, wrong five times of five', '48,271 × 3,964: wrong, five times out of five'),
# 1.79
('But nobody gave the model a floor or a form, it added both.', 'But nobody told the model about a floor or a form. It added both.'),
# 1.96
('greater or equal 0, less or equal 25', 'at least 0, at most 25'),

# --- 3. Notes ---
# 1.14
('everything the model needs is in the text that we send. Many models also read photos and PDF files, so the input can be a picture of an invoice. There a language model is strongest.',
 'everything the model needs is in the text that we send. There a language model is strongest. Many models also read photos and PDF files, so the input can be a picture of an invoice.'),
# 1.35
('Parameters are the numbers inside the model, we met them in the first act.', 'Parameters are the numbers inside the model. We met them in the first act.'),
# 1.36
('A small amount of examples changes', 'A small number of examples changes'),
# 1.38
('Do the row for 0.5 with the room. Two of the rows add up to 101, and that comes from rounding.',
 'Do the line for 0.5 with the room. In the picture, the percentages for 0.5 and for 2 add up to 101, and that comes from rounding.'),
# 1.52
('We use the form called Chat Completions, because one code works with many providers. For a new product look at the newer APIs too: OpenAI recommends Responses, and Google recommends Interactions. This is a real call',
 'This is a real call'),
('This format comes from OpenAI and is called Chat Completions. Google, Anthropic, Groq and a local program called Ollama accept it too. OpenAI has a newer one for new projects and says that this one stays supported.',
 'This format comes from OpenAI and is called Chat Completions. We use it because Google, Anthropic, Groq and a local program called Ollama accept it too, so one code works with all of them. For a new product look at the newer APIs too: OpenAI recommends Responses, and Google recommends Interactions. OpenAI says that Chat Completions stays supported.'),
# 1.57
('[CORE] Newer APIs can store the chat on the server of the provider and add it for you, and the model still reads it all again. These are two real calls',
 '[CORE] These are two real calls'),
('Do not build an app on that promise.',
 'Do not build an app on the promise in the first reply. Newer APIs can store the chat on the server of the provider and add it for you, and the model still reads it all again.'),
# 1.58
('[CORE] Providers can give a discount for the part of a prompt that is the same each time. It is called prompt caching, and we meet it tomorrow. Here is the answer:',
 '[CORE] Here is the answer to the question about ChatGPT:'),
('Tomorrow we calculate that and find ways to cut it.',
 'Tomorrow we calculate that and find ways to cut it. One of them is prompt caching, a discount for the part of a prompt that is the same each time.'),
# 1.60
('Then look at the two middle lines.', 'Then look at the first two lines.'),
# 1.64
('[CORE] They count tokens in Part 2 and get other numbers than on the slide. The lab sentence is a little longer, and Gemini counts: 18 tokens in English and 30 in Arabic. The first goal is small:',
 '[CORE] The first goal is small:'),
('The most common mistakes are the forgotten division by a million',
 'In Part 2 they get other token counts than on slide 1.27, because the lab sentence is a little longer and Gemini counts: 18 tokens in English and 30 in Arabic. The most common mistakes are the forgotten division by a million'),
# 1.72
('In the lab after this act you write the line for "other" yourself.', 'In the lab at the end of this act you write the line for "other" yourself.'),
# 1.78
('This is the last slide as code.', 'Here are the marks from the previous slide in code.'),
# 1.82
('people stop checking.  The steps also cost money: about 87 tokens for each reply and not 4.',
 'people stop checking. The steps also cost money: about 87 tokens for each reply in place of 4.'),
# 1.98
('With the schema, three candidates are left and they share the 100 percent.',
 'With the schema, only our labels are left, and the three in the picture share the 100 percent.'),
# 1.105
('on the thirty messages that you sorted in the last act.', 'on the thirty messages from the last act.'),
# 1.110
('ask who would raise it: With an enforced schema', 'ask who would raise it. With an enforced schema'),
# 1.112
('[CORE] Some companies also install a closed model in the building of a very large customer, for example Gemini on Google Distributed Cloud. Remember the parameters',
 '[CORE] Remember the parameters'),
('with a host, your text still goes to a company. Before you use',
 'with a host, your text still goes to a company. For a very large customer, some companies also install a closed model in the building of this customer, for example Gemini on Google Distributed Cloud. Before you use'),
# 1.113
('[DEEPER] If nobody waits for the answer, send the requests as a batch: many providers take half the price for it. A large model',
 '[DEEPER] A large model'),
('Do not take the biggest model to be safe.',
 'If nobody waits for the answer, send the requests as a batch: many providers take half the price for it. Do not take the biggest model to be safe.'),
# 1.124
('The question about the minimum load takes one minute, and tomorrow we come back to that number.',
 'Extra task 2 of Lab 1A asks the model five times for the minimum load. It takes one minute, and tomorrow we come back to that number.'),
]
```
