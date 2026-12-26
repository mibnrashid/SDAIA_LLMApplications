# Project brief

Teams of 2–3. You build an LLM application for a problem **your team chooses**, put it in one GitHub repo, and present it on Thursday after lunch. The course assistant for students is our example, so please choose something else.

Everything you need is in the labs. Copy from them freely: `llm.py`, the form from Lab 1B, the search from Labs 2A and 2B, the tools from Lab 3A, the tests from Lab 4A.

## What you do

1. **Choose a problem and a person.** Who has it, and what do they do today without your application?
2. **Collect five real example inputs.** Messages, questions, documents or lines of text as they really arrive, typos included. Invent the names and private details.
3. **Write the form.** Decide which fields your code needs, and get them from the model with a Pydantic schema.
4. **Write two versions of the prompt** and run both on the same inputs. Count how many each one gets right.
5. **Add knowledge or tools.** Either answers from your documents with the source shown, or at least two tools the model can ask for. One of these done well is worth more than both done badly.
6. **Test it.** At least 15 test cases with the right answer written by you. Run them, change **one** thing, run them again.
7. **Attack it once.** Write one message or document that tries to make it misbehave, and report what happened.

## Grading (course total 100)

Every team member gets the same project mark.

| Part | Points |
|---|---|
| Project | 60 |
| Presentation | 10 |
| Theory exam (Thursday morning, Days 1–4) | 30 |
| **Total** | **100** |

## Project rubric (60)

| Part | Points | Full marks looks like |
|---|---|---|
| Problem and data | 8 | Who it helps, five real example inputs, where the data comes from |
| Prompt and typed output | 12 | A schema that your code really uses, and two prompt versions compared on the same inputs |
| Knowledge or tools | 15 | Answers with sources from your documents, **or** at least two tools |
| Evaluation | 15 | At least 15 test cases, results **before and after** one change, and three failures explained |
| Repo and honesty | 10 | Runs from top to bottom, a README, the limits written down, one attack tried and what happened |

**Presentation (10):** clear problem 3 · working demo 3 · results and one failure 2 · answers to questions 2.

## Deadlines

| When | What |
|---|---|
| **Sunday night** (27 Dec) | Team formed and idea written: fill in the form at the bottom of this page and press Submit |
| **Monday night** (28 Dec) | The repo exists, and its README has the problem and five example inputs |
| **Tuesday night** (29 Dec) | A first version that works on one input |
| **Wednesday night** (30 Dec) | Test cases and first results |
| **Thursday at 1:00** (31 Dec) | Submit the form again with the final repo link, then the presentations start |

## Ten ideas

Take one, change one, or bring your own. The best ones are often a boring task from your own work.

| Idea | What goes in | What comes out | Main part |
|---|---|---|---|
| Clinic front desk | A patient's message | Department, urgency, preferred day, or "a person should read this" | Tools: free slots, clinic hours |
| Invoice reader | The text of an invoice | Supplier, date, lines, total, and a warning if the lines do not add up | Tools: add up, look up supplier |
| Warranty helper | "My washing machine leaks after 14 months" | What the warranty says, with the paragraph | Knowledge: warranty documents |
| Review sorter for a shop | Reviews in Arabic and English | Topic, feeling, and the sentence that shows it | Tools: orders, open a ticket |
| Travel desk | "Three days in AlUla in March, two children" | A plan from a fixed list of places, with prices added by code | Tools: places, price calculator |
| HR policy assistant | "Can I carry five days over to next year?" | The rule with its section, or "ask HR" | Knowledge: a public leave policy |
| Recipe changer | A recipe and an allergy | A safe version, with each change explained | Tools: ingredients, unit converter |
| Meeting to tasks | Meeting notes | Tasks with an owner, a date and the sentence they came from | Tools: calendar, save task |
| Tender checker | A public tender document | Required papers, deadline and size, each with its page | Knowledge: the tender |
| Study partner | A chapter and a question | An answer from that chapter, then one practice question | Knowledge: the chapter |

Be careful with health, law and money. Your application can sort, find and quote. It should not give the final advice, and it should say who will.

## Is our idea the right size?

- Can you write 15 test cases with a right answer? If nobody can say what "right" is, choose something narrower.
- Can you explain it in one sentence: who sends what, and what do they get back?
- Does it work with public or invented data? The free plan may use what you send, so no real people.
- Would an ordinary `if` statement or a web search do it better? Then choose another.

## Repo template

```
your-project/
├── README.md         the sections below
├── project.ipynb     the notebook, saved with its outputs
├── llm.py            our file from the labs, or your own
├── data/             your documents and example inputs, public or invented
└── tests.jsonl       one test case per line: input and right answer
```

Keep your key out of the repo. If a key was ever saved in a notebook, delete that key and make a new one. Removing it in a later commit is not enough, because the old commit still shows it.

**README sections**

1. **Problem:** who has it and what they do today.
2. **How it works:** one small drawing or five lines, from input to answer.
3. **Examples:** the five inputs, with what your application returned.
4. **Results:** the table before and after your change, and three failures with their cause.
5. **Limits and attack:** what it cannot do, the attack you tried, and what happened.
6. **How to run it:** which secret is needed and which cell to start with.

## Presentation: 7 minutes, then 3 minutes of questions

| Time | What |
|---|---|
| 0:00–1:00 | The person and the problem, with one real input |
| 1:00–3:30 | Live demo with two inputs: one that works, one that is difficult |
| 3:30–5:00 | How it works: the form, and the knowledge or tools |
| 5:00–6:30 | Before and after, and one failure you understood |
| 6:30–7:00 | What you would do with another week |

Record the screen on Wednesday night as a backup. The internet and the free limit both choose bad moments.

## Using AI tools

They **are allowed** for code, debugging and writing. Two conditions. Every number and every failure must come from **your own runs**, saved in the notebook. And any member of the team can be asked to explain **any line**.
