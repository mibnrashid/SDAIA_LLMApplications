# Day 1, review by the weakest student (round 2)

I looked at all 125 slides as pictures, alone, without the notes. The moving slides (26, 39, 104) I saw only as a still.

**OK** = I could explain it to a friend. A short question after OK is small and did not stop me. **Hard** = a word, a picture or a step stopped me. **Words only** = I can repeat the sentence and I cannot explain it.

**Counts: 104 OK, 15 Hard (27, 30, 32, 37, 42, 44, 51, 64, 69, 74, 75, 93, 95, 96, 106), 6 Words only (6, 17, 29, 33, 54, 99).**

## 1. Slide by slide

### Opening

- 1 | The name of the course and the day | OK
- 2 | Who the teacher is | OK
- 3 | We introduce ourselves and name one boring text task | OK
- 4 | A test without a grade, to compare with Thursday | OK
- 5 | What we build and what I do not need | OK
- 6 | Each day adds one thing that repairs a problem | Words only: "+ a fixed form" and "+ tools". I do not know what form, or how a form repairs "another answer each time". "The red line" is also not a line, it is red text
- 7 | The six topics of today | OK
- 8 | The times and breaks | OK
- 9 | How the 100 points are divided | OK

### Act 1

- 10 | Start of Act 1 | OK
- 11 | AI contains machine learning, that contains deep learning, that contains generative AI, and the LLM is inside | OK (I know what is inside what. "Neural network" and "layers" are only names here)
- 12 | An LLM writes the next piece of text again and again, and what it learned is numbers | OK
- 13 | An application is normal code with one model step | OK
- 14 | Five kinds of jobs for an LLM | OK
- 15 | When to use a model and when code | OK ("classical machine learning" is not explained, I skipped it)
- 16 | A perfect sounding answer can be wrong: 12 and not 13 | OK
- 17 | RAG gives the model documents, an agent chooses tools | Words only: the letters RAG have no full name here. For the agent: a model only writes text (slide 12), so how can it "pick a tool" and "run the tests"? Who runs it?
- 18 | Which student question needs what | OK
- 19 | Summary of Act 1 | OK
- 20 | Four small cases, with answers | OK

### Act 2

- 21 | Start of Act 2 | OK
- 22 | The model gives a score to every next token, one is chosen, and it starts again | OK
- 23 | One run writes one token, until the end token | OK. Very clear picture
- 24 | Text is cut into tokens, each has a number | OK (what is "o200k"? Only slide 28 says that it is a tokenizer)
- 25 | BPE joins the pair that comes most often | OK. I could do it on paper
- 26 | The same sentence needs more tokens in Arabic | OK
- 27 | How to calculate words from tokens | Hard: first 57% more, then "another count" with 1.29 and 1.66. 1.66 ÷ 1.29 is only 29% more. Is Arabic 57% or 29% more? The first counts one sentence, the second counts for each word, and nobody says why they differ
- 28 | The model sees numbers and no letters, so it counts letters badly | OK
- 29 | The five stations inside the model | Words only: "small network, each one alone". What does it do that attention does not? And how does a list of colours at the end become a score for "courses"?
- 30 | Each token becomes a list of numbers | Hard: slide 24 says that the model receives the token id (one number). Here one token has four numbers. The step between is missing. The row "place 1" stands between token and vector, and I do not see what it changes in the numbers
- 31 | "it" collects information, mostly from "petition" | OK. The thick line helps very much
- 32 | How the 84.4% is calculated | Hard: (a) where do 2, 0, 0, 1 come from? (b) "Raise e to each match": but the match of petition is 6, and 20.1 comes from the 3 in the column "÷ 2". (c) "raise e" is explained only on slide 37. (d) The numbers stand as 20.1, 2.7, 1, but the table order is student, petition, sent. (e) Slide 31 says "it" also looks at itself, but it has no row
- 33 | Many heads and many layers | Words only: "Each layer continues with the vectors of the layer before". I see the same box 60 times. I do not know what is better after layer 2 than after layer 1
- 34 | Three steps of training, with one question after each | OK. Very good example
- 35 | Predict, compare, change the numbers a little | OK
- 36 | Instructions teach to answer, preferences teach the better answer | OK
- 37 | Scores become percentages | Hard: "Raise e to each score". I do not know this use of "raise". I can add and divide, but I do not know how 2 becomes 7.39 without the special key. And I ask why we do not simply calculate 2 ÷ 3
- 38 | Low temperature makes the best token stronger | OK, after I believed slide 37
- 39 | Try the temperature with a slider | OK (still picture)
- 40 | Remove the unlikely tokens before picking | OK (but I never see where to set it: slide 54 does not have it)
- 41 | Low for fixed answers, high for ideas | OK (what was the question for "the classroom empty"?)
- 42 | The model has read nothing after a date | Hard: the picture has two end dates, January 2025 and March 2026. Which is the cutoff? Also "Today's rule says 13": I do not know when the rule changed, so I cannot see that the cutoff is the reason
- 43 | False answers are made in the same way as right ones | OK. Good slide
- 44 | Four kinds of error and what helps | Hard, only row 3: "21 credits, no approval needed". Asked again: 18. 18 what? And which one is true? The other three rows are clear
- 45 | All that the model sees in one request | OK
- 46 | What it does well and badly | OK
- 47 | Summary of Act 2 | OK as a list, with the holes of 29 and 33
- 48 | Four cases, with answers | OK

### Act 3

- 49 | Start of Act 3 | OK
- 50 | My code sends a request, the provider sends a response | OK
- 51 | How the request and response look | Hard: I read the left box. In the right box the brackets `{ "choices": [ {` ... `} ],` lose me, I cannot see what is inside what. And the address belongs to Google but says "openai", why?
- 52 | system is the developer, user is the person, assistant is the model | OK
- 53 | The first call in six points | OK (again "openai package" for a Google model. And where does the file llm.py come from?)
- 54 | Three settings | Words only: "effort" and "the hidden thinking". The model only predicts tokens, so what is "thinks"? It is explained 60 slides later, on 114
- 55 | stop is finished, length is cut | OK
- 56 | Each call starts from zero | OK
- 57 | My code sends the old messages again | OK. The picture explains everything
- 58 | Input and output have different prices | OK
- 59 | How to calculate the price | OK. I could do it alone
- 60 | The key is secret and does not belong in the notebook | OK (I do not know "Git", so "a file that Git ignores" says nothing to me)
- 61 | What each error number means | OK
- 62 | 15 a minute, 500 a day | OK (why 11:00? What is "the same project"?)
- 63 | Wait 2, 4, 8, 16 seconds, not all at the same moment | OK
- 64 | What to do in Lab 1A | Hard: "put your free key into Colab Secrets". No slide tells me where I get a key. I was absent, so I stop at the first line
- 65 | Summary of Act 3 | OK
- 66 | Four cases, with answers | OK

### Act 4

- 67 | Start of Act 4 | OK
- 68 | An open question gives a different essay each time | OK
- 69 | A prompt has seven parts | Hard: `ask_rule`, `<message>` and `->` stand here as if I know them. The list of labels comes on slide 70 and the tags on slide 78. The questions in the middle column are good
- 70 | Instruction without example, and a list of labels | OK
- 71 | The four errors of the first prompt | OK
- 72 | Give each label a meaning | OK
- 73 | Show a few solved examples | OK
- 74 | A bad example is copied | Hard: a new job starts, and it is explained only at the bottom. The table shows three replies but only the first message, so I cannot check rows 2 and 3. I read it three times before I saw that "closed section" stands in the place of the course
- 75 | Count right answers and price for each version | Hard: "$0.75 for the answers", no calculation, so I cannot get $1.95 alone. The last line sounds as if one more message costs three times the price
- 76 | A role changes the tone and adds no facts | OK (the cell "fit the place, like a children's teacher" is not a clear sentence)
- 77 | The model can obey a sentence inside the data | OK. Good
- 78 | Marks around the data | OK (the `f` before the quotes is not explained)
- 79 | "Do not" does not say what I want | OK
- 80 | Say the allowed choices and an exit | OK
- 81 | Steps first, answer last | OK
- 82 | Steps help, and the sum can still be wrong | OK
- 83 | Save each version and run it several times | OK
- 84 | Problems that wording cannot repair | OK
- 85 | What to do in Parts 6 and 7 | OK
- 86 | Summary of Act 4 | OK
- 87 | Five cases, with answers | OK

### Act 5

- 88 | Start of Act 5 | OK
- 89 | Code cannot find the number in a free text | OK
- 90 | "21" is text and 21 is a number | OK. Very useful for me
- 91 | JSON has names and values | OK (I needed this slide before slide 51)
- 92 | Five mistakes and the right form | OK
- 93 | Asking only for "JSON" is not enough | Hard: `json.loads` was never explained. "So the `if` never runs": which `if`? There is none on the slide. The title uses "schema" one slide before its meaning
- 94 | A schema is the description of a form | OK. The paper form is the best picture of this act
- 95 | The same form in Python | Hard: `class`, `BaseModel` and `Field(None, ...)`. I know variables and `def`, not classes. The field `course` is in the paper form and missing in the code, so I searched for it
- 96 | Small rules for each field | Hard: the last row. I cannot match `^`, `[A-Z]`, `{2,4}`, `\d{3}`, `$` with the words beside them, and the space disappears at the line break. Row 2 says "may be empty", but its examples are about words and numbers, not about empty
- 97 | One function call gives me fields | OK
- 98 | Tokens that break the form are crossed out | OK. I used the numbers of slide 37 again, good
- 99 | Three ways to get JSON | Words only: `json_object` and `json_schema`. I have not seen where they are written, and I see no reply for each way. I cannot tell a friend which one `ask_json` uses with our Google model
- 100 | The provider checks a part, Pydantic checks all | OK
- 101 | Send the exact error back, at most two times | OK
- 102 | A reply can fit the form and be wrong | OK. The best slide of the act
- 103 | Give the model a way to say "nothing" | OK
- 104 | Try the check and the repair | OK (still picture)
- 105 | Count valid and correct separately | OK
- 106 | Read each error and change one thing | Hard: slide 73 says that the Arabic grade message is "now right". Here the same message is wrong again. And "28 of 30" does not say that it was 27 before
- 107 | The price of an error decides how much a person reads | OK
- 108 | What to do in Lab 1B | OK
- 109 | Summary of Act 5 | OK
- 110 | Four cases, with answers | OK

### Act 6 and close

- 111 | Start of Act 6 | OK
- 112 | Closed file, public file at a company, public file on my machine | OK
- 113 | First privacy, then quality, then cost and speed | OK
- 114 | Hidden thinking tokens, 0 of 5 and 5 of 5 | OK. Now I understand "effort"
- 115 | How much effort for which task | OK ("Google's advice" is not a reason)
- 116 | The high effort costs 149 times more | OK
- 117 | Ranking, my limits, my own test, choice | OK
- 118 | The names I can write in the code | OK
- 119 | What I may send on a free plan | OK
- 120 | Summary of Act 6 | OK
- 121 | Four cases, with answers | OK
- 122 | The day in one table | OK
- 123 | Three questions about the day | OK
- 124 | What I do tonight | OK
- 125 | Tomorrow the code looks up the rule first | OK. Here RAG becomes clear for me

## 2. Words used before they were explained

| Slide | Word | Where it is explained |
|---|---|---|
| 6 | fixed form | 89 and 94 |
| 6 | tools | 17, in brackets |
| 11 | neural network, layers | 29 |
| 12 | open model | 112 |
| 15 | classical machine learning | never |
| 17 | RAG (the full name) | 125 |
| 18 | GPA | 81 |
| 24 | o200k | 28 says "the o200k tokenizer" |
| 26 | "more to pay" (that I pay for tokens) | 58 |
| 32 | softmax, "raise e" | 37 |
| 37 | probability | never in a sentence, I guessed it from the % |
| 41 | labels | 70 |
| 44 | prompt | 68 |
| 51 | JSON with brackets `{}` and `[]` | 91 |
| 51, 53 | openai (at a Google address) | never |
| 54 | effort, hidden thinking | 58 a little, 114 fully |
| 60 | Git | never |
| 62 | project (of a key) | never |
| 64 | cell | never |
| 69 | ask_rule and other labels | 70 and 72 |
| 69 | `<message>` tags | 78 |
| 71, 94 | Arabizi | never by name. 46 says "Arabic in Latin letters" |
| 78 | `f"..."` | never |
| 93 | schema (in the title) | 94 |
| 93 | `json.loads` | never |
| 95 | class, BaseModel | never |
| 97 | "raises an error", "catch" | never |

One word with three meanings: "Weight" is a percentage on 32, "more weight" is importance on 52, and "weights" are the parameters on 112.

Days: slide 6 says Day 2 and Day 3, slides 17, 18 and 84 say Monday and Tuesday. I had to count.

## 3. After each act

**Act 1. Could I explain it? Yes, without agents.** I can say what an LLM application is and when code is better.
- What does RAG stand for?
- If the model writes only text, who runs the tool?

**Act 2. Half.** I can explain next token, tokens, BPE, training, temperature, hallucination and context window. I cannot explain the inside of the transformer. I can say "attention finds that it means petition", and then it stops.
- How does a token id become a list of numbers?
- What does the small network do? Why 60 layers?
- How does the last vector become the scores?
- Why e, and not simply divide?
- Which date is the cutoff?

**Act 3. Yes.** This is the act I can explain best. Stateless, history and price are very clear.
- Where do I get my free key?
- Why does a Google model need something called openai?
- Where is the file llm.py?

**Act 4. Yes.** The same 30 messages from 71 to 83 help me: I see what each change repairs.
- Slide 74: which messages belong to replies 2 and 3?
- Where do the $0.75 come from?

**Act 5. The idea yes, the code no.** I can explain form, check, repair, valid and correct. I could not write the class of slide 95 alone.
- What is a class? What does BaseModel do?
- Must I learn the signs of the pattern, or copy them?
- Which of the three ways does `ask_json` use?
- Why is the Arabic message wrong again?

**Act 6. Yes.** Small question: how do I change the effort in my code? I had to go back to slide 54.

## 4. The ten slides that most need repair, worst first

1. **Slide 32, attention calculation.** The text says "each match", but the calculation uses the next column, and the order of the numbers is not the order of the table. Words that would help: "Training gives these numbers. Here we invented them. Match for petition: 2×3 + 0×0 + 0×0 + 1×0 = 6. Half of it is 3. 2.72 to the power 3 is 20.1." And: add a column "e to it" with 1, 20.1, 2.7 before "Weight", and say "The row of 'it' itself is left out."
2. **Slide 95, Pydantic class.** The word class is not explained, and `course` is missing from the code. Words: "A class is a plan for an object. BaseModel gives this plan the power to check values. Each line is one field: name, colon, what is allowed. Everything after = is extra: None means it may be left out." And show the line for `course`, or write a comment line in the code: `# course: see the next slide`.
3. **Slide 64, Lab 1A.** I cannot start, because no slide says where the key comes from. Words: "1. Open the page of the provider and make a free key. 2. In Colab click the key symbol. 3. Name: GEMINI_API_KEY. 4. Paste it and allow the notebook to use it." With the link.
4. **Slide 29 (and 33), transformer and layers.** The small network and the repetition have a name and no job. Words: "Attention brings information from other tokens. The small network then works on what this one token has collected. After one layer the vector of 'it' knows 'petition'. The next layer starts from this richer vector, so it can find more." And for the end: "The last vector is compared with every token of the vocabulary. The better the fit, the higher the score."
5. **Slide 37, softmax.** "Raise e to each score" is not in my English. Words: "Multiply 2.72 by itself, as many times as the score says: score 2 is 2.72 × 2.72 = 7.39, score 1 is 2.72, score 0 is always 1." And one line for why: "We cannot divide the scores directly, because a score can be 0 or negative, and a percentage cannot be negative."
6. **Slide 74, copied mistakes.** Three replies but only one message, and the job is explained last. Put the job first: "New job: turn each message into one line: kind | course | reason." Then a table with the student's message beside each reply, or only one reply. Mark the red cell with "this is no course".
7. **Slide 96, types and limits.** The pattern is not readable for me. Split it: `[A-Z]{2,4}` = 2 to 4 capital letters, then a space, `\d{3}` = 3 digits, `^` and `$` = start and end, nothing more. Add "Copy it, you do not have to write it." Example for `Optional[int]`: "21 or None is accepted, "twenty-one" is refused."
8. **Slide 30, token vectors.** The step from one number to many is missing. Words: "The token id is a row number in a big table. The model takes this row: this is the vector." For the place: "The same word at place 1 and place 4 is treated differently, because the model also calculates with the place."
9. **Slide 51, request and response in JSON.** JSON is shown 40 slides before it is explained. Words: "{ } holds names with values, [ ] holds a list. Read it from inside: choices, first reply, message, content: this is the answer." Colour the content line in the response. And: "The address says openai because Google accepts the same form of request as OpenAI. The model is still Gemini."
10. **Slide 17, RAG and agents.** The model "picks a tool" and I do not know who runs it. Words: "RAG = retrieval-augmented generation: look up, then answer." For the agent: "The model writes the name of a tool as text. Your Python code runs it and sends the result back."

Nearly in the list: **54** ("effort: how many hidden tokens the model writes for itself before the answer, see Act 6"), **75** (show the calculation of the $0.75), **99** (one short reply under each way, and "ask_json uses the third way with Gemini"), **27** (say that the 57% is one sentence and the average is less), **42** (one main date, the other as a small note), **106** ("This is another prompt than in Act 4, so the same message can fail again. Before: 27, after: 28"), **93** ("json.loads turns JSON text into Python data"), **44** (write the true rule in row 3), **69** (move it after 73, or show the five labels first), **6** ("a fixed form" -> "answers in a fixed form, like a filled in paper form").

## 5. Things to see: cut off, overlapping, too small, wrong arrows

I found no text that is cut off and no arrow that points to a wrong thing. The small points:

- **74:** the grey line "THE FIRST MESSAGE, AND ITS RIGHT LINE" sits directly under the table and touches its last row. It needs space.
- **96:** the pattern breaks into two lines exactly at the space, so the space of "a space" cannot be seen.
- **101:** the two code lines in the dark box ("course": "math 101") fill their boxes to the edge. "After that: a person" does not say after what. Better "after two repairs: a person".
- **33:** "many heads" touches both sides of its box.
- **28:** "= 17" stands far away, outside the dashed line, at the right border of the slide.
- **38:** classes and summer have the same green. The legend "classes, then summer" must be read to know which is which. Two shades would help.
- **37:** "courses" stands directly under the heading "Score", so at first it looks like a value of this column.
- **31:** four thin lines run together above "petition". You see the thick one, but not where the thin ones begin.
- **22:** "all others (example scores)" reads like one label. "and all others" as on slide 29 is better.
- **26:** the spaces are not marked with the sign of slide 24, except before 13. The full stop falls alone into a second line.
- **42:** two dates in the same orange colour family fight for my eye. The dot of "today" stands on the frame and "today" stands above it to the left.
- **45:** the arrow to the thin orange line is very small. From the back I would see an empty bar.
- **122:** the last row of the table comes very near to the footer.
- **104:** in the still, "try 2" stands alone with an empty space beside it, and the arrow is far to the right.

Too small for the back row:
- **11** (grey examples in the boxes), **13** (grey text in the boxes), **35** (small line in the three boxes), **98** (whole table), **107** (second line in the four boxes), **37** and **38** (labels of the picture on the right), **104** (field names, "stopped: ..."), **26** (the grey line about Gemini), **29** (small network boxes).
- On 37, 38, 40, 98 and 107 there is free space under or beside the picture, so it could be bigger.
