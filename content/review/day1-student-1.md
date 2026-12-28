# Day 1, review by the weakest student (round 1)

I was absent on Sunday. I read the 125 slide pictures alone at home. I did not see the notes, the source, or older reviews. The moving visuals (26, 38, 95) I saw only as still pictures.

**OK** = I can explain it to a friend. **Hard** = I needed two or three readings, or one part stays dark. **Words only** = I can repeat the sentence, but I cannot explain it.

## 1. Log, with my three questions after each act

### Opening

- 1 | Name of the course and of day 1 | OK
- 2 | Who the teacher is | OK
- 3 | Everybody says name, work and one boring text task | OK
- 4 | A test before the course, no grade | OK
- 5 | We build one student assistant in the labs and another app in a team | OK
- 6 | Each day solves the problem of the day before | Words only: "a fixed shape", "hands" and "proof" say nothing to me on the first day
- 7 | The six topics and what I can do after each | OK
- 8 | Hours and breaks | OK
- 9 | How the points are given | OK

Questions:
1. What does "+ hands" on Day 3 mean?
2. I was absent. Where do I send my team and idea?
3. Can I still do the pre-test at home?

### Act 1

- 10 | Start of act 1 | OK
- 11 | AI contains machine learning, then deep learning, then generative AI, then LLM | OK, but "neural networks" is not explained here
- 12 | An LLM writes the next piece of a text again and again | OK. "Training" is used without a meaning, but I can guess it
- 13 | An LLM application is normal code with one model step | OK, very good picture
- 14 | Five jobs that LLMs do | OK. "Petition" is a new word for me
- 15 | When to use a model and when code | OK, very useful
- 16 | RAG gives the model documents, an agent uses tools | Hard: I understand the rows, but "tool" has no example of what it is
- 17 | The answer sounds good and is wrong, 12 and not 13 | OK
- 18 | Which parts of our example are real and which are invented | Hard: "one poisoned page" is not explained
- 19 | The words of act 1 | OK
- 20 | Four questions, model or code | OK, but there is no answer. At home I cannot know if I am right

Questions:
1. What is a "tool" for an agent? Is it a Python function?
2. On 13 "the model understands the message", on 12 "it predicts how a text continues". Which one is it?
3. For question 4 on slide 20: is reading the model, and sending the code?

### Act 2

- 21 | Start of act 2 | OK
- 22 | The model gives a score to every possible next token, and one is chosen | OK
- 23 | One run writes one token, until the end token | OK, best slide of the act
- 24 | Text is cut into tokens, and each has a number | Hard: why is "strawberry" 3 tokens at the start and 1 inside? The slide shows it and does not say why
- 25 | How the token list is made: join the most common neighbours | OK, I could do it by hand. "Byte" is not explained
- 26 | The same rule needs more tokens in Arabic | OK
- 27 | Calculate tokens and words | Hard: 57% more on lines 1 and 2, then 1.29 and 1.66 from other texts. Two different measurements on one slide
- 28 | The model does not see letters, so it counts them wrong | OK, very good
- 29 | Five stations from tokens to scores | Hard: "Small network: calculate" says nothing. I know where it is, not what it does
- 30 | Each token becomes a list of numbers | Hard: "The position is added", but in the picture 1, 2, 3 only stands between two arrows. What is added to what?
- 31 | "it" looks back and takes most from "petition" | OK
- 32 | Query times key gives a match, and this becomes a percentage | Words only: I can calculate 2 x 3 = 6. I do not know where query and key come from. How 3 becomes 84.4% is not shown, and softmax comes five slides later
- 33 | Several looks at the same time, and many layers | Hard: I can repeat "head", but I do not see why 60 layers are needed
- 34 | Three steps of training, with the same question after each | OK, very good
- 35 | Predict, compare, change the parameters | OK. How a mistake changes a number is not said, but I accept it
- 36 | Good answers, then answers that people put in order | OK. "One model, 2022": which model?
- 37 | Softmax changes scores into percentages | Hard: what is e, and which key on my calculator? The rest is clear
- 38 | Temperature changes the chances | Hard: "courses" has 63% here and 67% on 37 and 39
- 39 | Divide by T first, then softmax | Hard: 4, 2 and 0 are given, then 87% appears. The middle step is missing
- 40 | Cut away the unlikely tokens | OK. 59 + 24 + 18 is 101, I think it is rounding
- 41 | When low and when high temperature | Hard: slide 39 divides by T, and here T = 0. We cannot divide by zero
- 42 | The model knows nothing after a date | Hard: two dates, March 2026 and January 2025, and no name of the model
- 43 | A false sentence is made in the same way as a true one | OK, very good
- 44 | Four kinds of errors and what helps | OK. "Prompt" is used before it is explained (68)
- 45 | All text that fits in one request | OK. But if the rule book fits easily, why do we need RAG tomorrow?
- 46 | What LLMs do well and badly | OK
- 47 | The words of act 2 | OK, but it says attention takes from "earlier tokens". Slide 31 says also itself
- 48 | Four questions about failures | OK, no answers again

Questions:
1. Where do the numbers 2, 0, 0, 1 of the query come from?
2. If T = 0, do we divide by zero?
3. Why does everything say "courses" with another percentage: 10 and 60 (35), 67 (37), 63 (38), 50 (40)?

### Act 3

- 49 | Start of act 3 | OK
- 50 | My code sends a request, and a response comes back | OK
- 51 | How request and response look as text | Hard: "choices" is not explained, and "prompt_tokens / completion_tokens" are new names for tokens in and out
- 52 | Three roles: system, user, assistant | OK
- 53 | Six lines of Python that ask a model | Hard: the output is not shown. I do not see what `print(llm.usage)` prints
- 54 | Three settings | Hard: I do not see how I write a setting in the code. "Hidden thinking" is explained only on 82 and 114
- 55 | Why the model stopped: stop or length | OK, very good
- 56 | The model forgets everything after each call | OK
- 57 | My code sends all old messages again | OK, good picture
- 58 | I pay for tokens in and tokens out | OK
- 59 | Calculate the price of a request | OK, I can do it alone
- 60 | A key is a secret, keep it in Colab Secrets | Hard: what is Colab, and where is "Secrets"? `client = OpenAI(` was never shown before
- 61 | Numbers of errors and what to do | OK
- 62 | How many requests in a minute and in a day | OK
- 63 | Wait longer after each failure, with a small random change | OK. No code, so I do not know if `llm.py` does it for me
- 64 | Lab 1A, first half | OK
- 65 | The words of act 3 | OK
- 66 | Four questions about failures | OK, no answers

Questions:
1. Does `llm.py` already wait and try again, or do I write this?
2. How do I write `temperature` in `llm.ask(...)`?
3. The whole history is sent each time. Do I ever delete old messages?

### Act 4

- 67 | Start of act 4 | OK
- 68 | A prompt is all the text, and I must test it | OK
- 69 | Seven parts of a prompt | Hard: "role" was system, user or assistant on 52, and here it is something else
- 70 | An instruction without an example, but with a list of labels | OK
- 71 | 26 of 30 right, and the four mistakes | OK, very honest
- 72 | Say what each label means | OK
- 73 | Put solved examples into the prompt | OK. "Two examples are close to test messages": so is 30 of 30 true or not?
- 74 | The model copies the mistakes of the only example | Hard: the wrong places are red, but I do not see the three messages or the right values
- 75 | Four prompts, right answers and price | Hard: I cannot get $1.95 from 40 tokens. 40 x 100,000 x $0.30 per million is $1.20
- 76 | A role changes the tone, not the knowledge | OK
- 77 | The model obeys the text of the student | OK, very good
- 78 | Marks around the data | OK. "An attacker can type the tag too": good
- 79 | "Do not" does not say what I want | OK
- 80 | Give choices and an exit | Hard: in the column "Say what to do" the last line begins with "Do not name a dose"
- 81 | Write the steps, then the answer | OK
- 82 | Steps help, but the sum can be wrong | OK
- 83 | Save versions and run each one several times | OK after two readings
- 84 | What a prompt cannot repair | OK
- 85 | Lab 1A, second half | OK, but "prompt A / prompt B" is new after "v1, v2, v3"
- 86 | The words of act 4 | OK
- 87 | Five questions | OK, no answers

Questions:
1. Is `ask_rule` something in Python, or only a word that you chose?
2. If examples are the best, why not give 50 examples?
3. In slide 75, what is the other $0.75?

### Act 5

- 88 | Start of act 5 | OK
- 89 | Code cannot find the number in a free text | OK
- 90 | "21" is text and 21 is a number | OK, very good for me
- 91 | How JSON looks | OK. "Intent" is not explained
- 92 | Five common mistakes in JSON | OK
- 93 | Asking only for JSON is not enough | OK
- 94 | A schema is a form | OK, very good picture
- 95 | The form is checked before my program gets it | Hard: the still picture shows only the easy case. The stop and the repair stand in small grey text
- 96 | The form as a Python class | Hard: `Literal`, `Optional`, `Field` and the pattern come at one time. "Model" is here a class, not an LLM
- 97 | What each piece of the class allows | Hard: `Optional[int]` is "or nothing" and `Field(None, ...)` is "may be missing". I cannot say the difference
- 98 | Ask with the form and use the fields | OK
- 99 | Tokens that break the schema are crossed out | Hard: good calculation. But "every token that would break the schema" does not fit slide 101
- 100 | Three ways to get JSON | Words only: I have never seen JSON mode or "a setting with your schema" in code
- 101 | Who checks which rule | Hard: "providers support different parts of JSON schema", so 99 is only half true?
- 102 | Send the error back and ask again, two times at most | OK, but the picture is a straight line, not a loop
- 103 | A value can fit the form and be false | OK, best slide of the act
- 104 | Give the model a way to say "nothing" | OK. The last line about "CSE 101" I read three times
- 105 | 100% valid, 90% correct | OK
- 106 | The three wrong messages and what to change | OK
- 107 | Is 90% enough? It depends | Hard: 120 minutes and 400 minutes are calculated, and the answer does not use them
- 108 | Lab 1B | OK
- 109 | The words of act 5 | OK
- 110 | Four questions about forms | OK, no answers

Questions:
1. If tokens that break the schema are impossible, how can "math 101" come back?
2. What is the difference between `Optional` and `= None`?
3. After "I must fix 40", how do I find which 40 are wrong?

### Act 6 and close

- 111 | Start of act 6 | OK
- 112 | Closed models, open models at a host, open models on my laptop | OK. What is the "weight" in "open-weight"?
- 113 | No model is best in everything. First privacy | OK
- 114 | Thinking tokens: slower, more expensive, right | OK, very good test
- 115 | How much effort for which task | OK
- 116 | 149 times the price for the same question | OK
- 117 | A public ranking gives names, my own test decides | Hard: the picture has no place for step 2 "Your limits"
- 118 | The five models and their names in code | OK
- 119 | No real people and no secrets on a free plan | OK, important
- 120 | The words of act 6 | Hard: "trade-off" is here "first privacy, then quality", and that is an order, not a trade-off
- 121 | Four questions | OK, no answers
- 122 | The day in six lines | Hard: "code changes the calendar" is called an example from today. I did not find a calendar on any slide
- 123 | Three last questions | OK, no answers
- 124 | Homework | OK
- 125 | Tomorrow our code gives the rule to the model | OK, very good end

Questions:
1. Slide 34 says my chat does not change the model. Slide 119 says my text is used to improve the products. Are both true?
2. Is a "host" the same as a "provider"?
3. The rule book uses 0.17% of the context window (45). With how much text do I begin to need RAG?

**Count: 93 OK, 29 Hard, 3 Words only (6, 32, 100).**

## 2. The questions I need most

The three questions for each act stand in part 1. The five that I need most: divide by zero at T = 0 (41), how "math 101" can come back (99 and 101), where query and key come from (32), does `llm.py` wait and repeat for me (63), does my text train the model or not (34 and 119).

## 3. Words

### Used before they are explained

| Word | First used | Explained |
|---|---|---|
| neural network | 11 | 29 |
| training | 12 | 34, 35 |
| tool | 16 | never on this day |
| poisoned page | 18 | never on this day |
| softmax | 32 ("We explain it soon") | 37 |
| prompt | 44 | 68 |
| credit hours, minimum load | 17, 42 | never |
| petition | 14, 15, 31, 51 | never. On 51 the answer "A petition is a ..." is cut exactly there |
| hidden thinking | 54, 58 | 82, 114 |
| Colab, Secrets | 60 | never |
| Arabizi | 71 | 46 has the meaning ("Arabic in Latin letters"), but not the word |
| intent | 91 | never. It is the old "label" |
| exit value | 95 | 104 |
| e (2.72) | 37 | never |
| choices | 51 | never |
| JSON mode | 100 | only "a setting: write JSON" |

### Two words for one thing

- label (70), kind (74), intent (91).
- schema, form, contract (94), class, Pydantic model (96).
- provider (50), host (112), company (112).
- run (23), call (53, 56), request (50, 57), try (63).
- answer, reply, response.
- tokens in / tokens out (53, 75), `prompt_tokens` / `completion_tokens` (51), input / output (58).
- open model (12, 100), open-weight model (112).
- Gemma 4 with 30.7 billion parameters (12), Gemma 4 31B (29).
- prompt v1, v2, v3 (83), prompt 1 to 4 (75), prompt A and B (85). The numbers do not fit either: "2 Zero-shot, labels" on 75 is "v1" on 83.
- effort, thinking level (114), reasoning effort (115).

### One word for two things

- **role**: system, user, assistant (52), and "You sort messages for a desk" (69, 76).
- **weight**: percentage in attention (32), "more weight" for the system message (52), open-weight (112).
- **model**: the LLM everywhere, a Python class on 96.
- **limit**: rate limit, `max_tokens`, 0 to 25, "your limits" (117), limits of prompts (84).

## 4. Titles

Alone, the titles are nearly a table of contents. Acts 2 and 3 are very good: I could find a topic for the exam. The problems:

- 17 "Demo and product": it is about a wrong answer that sounds perfect. Better: "A good demo can be wrong".
- 89 "Free text and code": better "Why code cannot use free text".
- 95 "Schema: a check at the door": picture language. Better "Checking a reply against the schema".
- 96 "A Pydantic model": I think of an LLM. Better "Writing the schema as a Pydantic class".
- 100 "Prompted or enforced structure": I did not understand it before the table. Better "Three ways to get JSON".
- 106 "Reading the errors": there is also 61 "Error codes". Better "The three wrong messages".
- 107 "Is 90% good enough?": better "The cost of wrong answers".
- 75 "Four prompts compared": better "Four prompts compared: quality and price".
- 80 "Positive instructions: choices and an exit": "exit" is new here, good only with 104.
- 6 "The five days": fine, but the slide does not name the topics of the days (RAG, agents). As a table of contents it fails.

## 5. Ten small exam questions, answered from the slides only

1. **What is a token? How many tokens are about 1,000 English words?** A unit that the model reads: a word, a part, a sign or a space. 1,000 x 1.29 = about 1,290. Slides 24, 27. I am sure.
2. **Softmax by hand for the scores 2, 0 and 0.** 7.39 + 1 + 1 = 9.39. 7.39 / 9.39 = 79%, and 11% for each other. Slide 37. I can do it only because 7.39 is on the slide. For score 3 I **fail** without somebody who tells me the e key.
3. **Scores 2, 1, 0 and T = 0.5. Which token wins and why?** The scores become 4, 2, 0. The distance grows, so the best gets 87%. Slide 39. I can say it, but I **cannot get 87% myself** from the slide, the middle step is missing. And for T = 0 I have no answer.
4. **Attention in one sentence.** Each token looks at itself and at the tokens before it, decides how important each is, and mixes their information into its own vector. Slide 31. Good. What query and key are: "what it looks for" and "what it offers" (32). **Only words.**
5. **2,000 tokens in and 100 out, $0.30 and $2.50 per million. Price?** 2,000 x 0.30 / 1,000,000 = 0.0006. 100 x 2.50 / 1,000,000 = 0.00025. Together $0.00085. Slide 59. I am sure.
6. **You get 429. What do you do?** Too many requests: wait, and wait longer each time. If the limit of the day is used up, waiting a minute does not help. Slides 61, 62, 63. I am sure. How I see which of the two limits it is: **not on a slide.**
7. **What is few-shot, and is the model trained by it?** A few solved examples stand in the prompt. Nothing is trained, and I pay for them in each request. Slide 73. I am sure.
8. **40 forms are valid and 6 totals are wrong. Two numbers?** Valid 40 / 40 = 100%. Correct 34 / 40 = 85%. Slides 103, 105. I am sure.
9. **Why does a form need an exit value?** Without `other` or `null` the model must write something, and it invents a value that is valid and false. Slide 104. I am sure. For the clinic question on 110 (Friday is not in the list) I think a wrong day comes back, but **I cannot check it.**
10. **A ministry may not send letters outside. Which model?** An open-weight model on its own machine. Then a test with 20 to 50 own inputs, and the cheapest that is good enough. Slides 112, 113, 117. I am sure.

Result: 5 full (1, 5, 7, 8, 10), 5 with a hole (2, 3, 4, 6, 9).

## 6. The 12 slides that most need repair

1. **32, Attention: a small calculation.** It uses softmax before slide 37, and 84.4% falls from the sky. Keep the table, but add the step. New text of box 3: "Percentages. Use e = 2.72: petition 2.72³ = 20.1, sent 2.72¹ = 2.7, student 2.72⁰ = 1. The sum is 23.8. 20.1 ÷ 23.8 = 84.4%. This step is called softmax." Add under the table: "Query and key are made from the token's vector, with parameters that training has set. The column names are ours. In a real model nobody can name them." Say also: "We show three of the eight tokens."
2. **99 and 101, Constrained decoding and who checks.** They seem to contradict: 99 says nothing can break the schema, 101 lets "math 101" pass. New box on 99: "Constrained decoding crosses out every next token that would break **the schema that the provider received**." Last bullet: "Our file does not send the pattern and the numbers 0 to 25. Pydantic checks those (next slides)." The first box on 101 needs a second line in amber: "does not send: pattern, 0 to 25".
3. **All quick checks: 20, 48, 66, 87, 110, 121, 123.** No answer anywhere on the screen. For a student at home they are lost. After each check, one slide "Answers: ..." with one short line for each, or a small line "Answers: on the site, Day 1", with the real link. Example for 20: "1 code. 2 model. 3 code, with today's rate. 4 the model gives the label, code sends it."
4. **39, Temperature: a calculation** (with 41). The middle is missing, and T = 0 is not possible with this formula. New step 2: "T = 0.5: the scores become 4, 2, 0. e to the score: 54.6, 7.39, 1. The sum is 63. 54.6 ÷ 63 = 87%." New line at the end: "T = 0 is a special case: nothing is divided, the program takes the best token." Repeat this in the cell "T = 0" on 41.
5. **37, Softmax.** Add to step 1: "e is a fixed number, about 2.72. e² = 2.72 × 2.72 = 7.39, and e⁰ = 1. On a calculator: the key eˣ, in Python: `math.exp(2)`."
6. **53, The first call in Python.** Show what is printed. Below the code, a white box "Output": the sentence of the answer, and the line of `llm.usage` from a real run. Add one line for the setting that 54 needs, for example the real form of `temperature` in `llm.ask`.
7. **95, Schema: a check at the door.** The still picture must show the difficult case: "math 101" stopped in front of the wall in orange, the error text, the arrow back to the model, then "MATH 101" on the right. Now the middle of the slide is empty and the lesson is in the grey caption. This also makes the PDF useful.
8. **96 and 97, Pydantic.** Too much at one time. Start 96 with two fields only (`intent` and `credits`), and the filled form of slide 94 beside it, with lines from each field to its code line. The pattern comes on 97. Text for the difference: "`Optional[int]`: the value may be empty. `None` in `Field`: if the model leaves the field out, Python writes `None`." Title: "Writing the schema as a Pydantic class".
9. **75, Four prompts compared.** The price cannot be calculated. Add below: "Example, line 2: 40 tokens in × 100,000 × $0.30 per million = $1.20. The answers cost $0.75. Together $1.95." And use the names of 83 (v1, v2, v3), or the numbers of 75 on both.
10. **107, Is 90% good enough?** The calculation and the answer do not meet. New answer: "Nobody knows which 40 are wrong. To find them, a person must read all 400: 400 minutes. This is worth it for a dose, and not for holiday photos."
11. **30 and 29, Token vectors and transformer.** On 30 show the addition with numbers for one token: "vector of student + vector of place 2 = vector that goes in". On 29 change "calculate" to what the small network does: "works on each token alone, with what attention collected".
12. **74, Few-shot: copied mistakes.** Show the message of each of the three rows, and one right line next to a wrong one: "should be: PETITION | COE 292 | section is closed". Take the right line from the test data. Now the wrong places are red, but nothing shows what should stand there.

Near the list: 102 (draw the arrow back, a loop needs a loop), 42 (name the model and put January 2025 into one sentence below), 122 (the calendar is not an example of today, use "swe363 full??" from slide 15), 120 (trade-off: "better on one point, often worse on another"), 80 (clinic row: first "Reply: A nurse will call you back", then the "do not"), 34 against 119 (add to 34: "The company may use your text later to train a new model, slide 119").

## 7. Visual faults

**Too small.**
- 26, 38 and 95: the most important sentence stands in small grey text at the bottom. On 38 this is the definition of temperature, on all other slides the definition has a green box on top.
- 11, 13, 35, 107: second lines in the boxes ("draft a reply to a complaint", "all parameters, a little") are very small.
- 91: the JSON in the two boxes is small, and it is the lesson.
- 73: the prompt with the tags is small and dense.
- The three-column bullets (22, 24, 29, 30, 31, 42, 63, 114) are clearly smaller than the bullets on 43 or 45.

**Labels and position.**
- 105: "each square is one message" stands under the four field boxes, which are not messages. Put it under the first squares.
- 37: the word "courses" stands above and left of its row, very near to the column head "Score".
- 102: three boxes on top and four steps below. They do not stand under each other, and there is no arrow back.
- 117: four steps, but the picture has no "Your limits".
- 31: the thin lines join into one bundle over "sent" and "it". I can follow only the green one.
- 30: the position number stands between two arrows as if the token becomes the number 1.
- 22, 29: "pizza 0" has a bar. Zero should have no bar.
- 122: the last row nearly touches the footer. 34, 36, 81 and 97 are also very full at the bottom.
- 3, 4, 64, 85, 108: title and title in the orange box say the same.

**Half empty.** 3, 8, 9, 18, 54, 92, 118. 95 is empty in the middle, 38 between the bars and the text. 54 has place for one line of code, and I need it there.

**Colours that change their meaning.**
- 6: the text says "Red is the problem, green is what we added". The red is orange-brown, and Day 5 is dark blue.
- Dark blue is "the model" on 12, 13, 50, 56, but the best token on 37 to 39, the token numbers on 28, and "good" on 113.
- Amber is "the new message" (57), "request" (50, 51), "you are here" (30, 31, 33), "too many tokens" (24), "Pydantic" (101), "privacy" (113), and "worse result" (75).
- Green and dark blue table heads: on 119 green = allowed, on 46 green = strong. But on 41, 76 and 100 green is only the first column. On 100 green is the weakest way, on 76 it is "without a role".
- Orange numbers in the calculations (27, 37, 59) have the same colour as errors (17, 43, 61). In "One request: $0.0012" nothing is wrong.
- 26: English green, Arabic orange-red. It looks as if Arabic is an error.

**What is good, please keep.** 13, 23, 28, 34, 43, 55, 57, 59, 77, 90, 94, 103, 114, 125. They have one example, one picture and one sentence that I can repeat with my own words.
