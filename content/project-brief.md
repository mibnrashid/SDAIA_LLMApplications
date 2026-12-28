# Project brief

<!-- Source of project/index.html. Build with: python tools/build_project.py
     :::fold Title ... ::: is a folded part. :::night name ... ::: is one evening. {{flow}} is the picture, {{week}} makes cards from the table below it. -->

## The project in one picture

Your team **chooses its own problem**.

{{flow}}

The labs already build an assistant for university students, so please choose something else.

## Tonight

:::night Sunday | find a team, write your idea in one sentence, and submit the project form
1. Find a team of 2 or 3 people.
2. Write your idea in one sentence: **who** sends **what**, and **what** do they get back?
3. Fill in the [project form](#team) and press Submit.
:::
:::night Monday | put your problem and five example messages into a public GitHub repo
1. Make a repo on [github.com/new](https://github.com/new). You need a free GitHub account. Choose **Public** and tick **Add a README file**.
2. Open `README.md`, click the pencil, and paste the text below. Fill in your problem and **five example inputs** that look like real messages. Click **Commit changes**.
3. Submit the [project form](#team) with the link to your repo. If you missed Sunday, fill in everything now. You do not need the starter notebook tonight.

```
# Name of our project

Team: name 1, name 2, name 3

## Problem
Who has the problem, and what do they do today without our app?

## Five example inputs
1. (a real sounding message, typos included)
2.
3.
4.
5.

Where the data comes from: invented by us, or a public page (link)
```

No team or idea yet? Do the steps of Sunday first. Missed a lab? [All labs, with solved versions](../notebooks/index.html), and [how to get your free key](../setup/index.html).
:::
:::night Tuesday | fill in sections 1 to 5 of the starter notebook, until one message runs from start to end
1. Open the [starter notebook](STARTER) and save a copy in Drive. Put in your problem and your five inputs.
2. Write the form that the model fills in, two prompts, and **one** of these: your documents, or two tools.
3. Run the whole app on one of your inputs. Then **File → Download → Download .ipynb**, call it `project.ipynb`, and put it into your repo: **Add file → Upload files**.
:::
:::night Wednesday | write 15 test cases, run them before and after one change, and explain three failures
1. Write at least **15 test cases** with the right answer, before you run them.
2. Run them, change **one** thing, and run them again. The notebook makes the table.
3. Read the failures and explain three of them. Then record your screen as a backup for the demo.
:::
:::night Thursday | try one attack, write the limits, and submit the final link before 1:00 pm
1. Attack your app once, write down what happened, and write down its limits.
2. Let the notebook write your README. It replaces the one from Monday. Put everything into the repo, and look once more that no key is in it.
3. Submit the [project form](#team) with the final link **before 1:00 pm**. The exam is in the morning, so do steps 1 and 2 on Wednesday night if you can. Then the presentations start.
:::

## The week

{{week}}
| Day | What to do | Copy from | Done when | Points |
|---|---|---|---|---|
| Sunday night | Team and idea | your own work or life | the project form is submitted | |
| Monday night | Problem and five example inputs | your own idea | the repo is public, and its README shows both | 8 |
| Tuesday night | The model's form, two prompts, knowledge or tools | Labs [1A, 1B](../notebooks/index.html#day1), then [2A, 2B](../notebooks/index.html#day2) or [3A](../notebooks/index.html#day3) | one input runs from start to end | 12 + 15 |
| Wednesday night | Test cases, one change, three failures | Lab [4A](../notebooks/index.html#day4) | the table shows before and after | 15 |
| Thursday 1:00 pm | One attack, limits, README | Lab [4B](../notebooks/index.html#day4) | the final link is submitted | 10 |

## A finished example

**Maintenance desk of Olive House.** Tenants of an apartment building write to one busy person. The building, the messages and the team are invented. The answers and all numbers come from a real run.

| Step | One message on its way |
|---|---|
| In | "hi, water comming from the celing in the bathroom since 10 min, its getting worse!! flat 14" |
| Form | problem = water, room = bathroom, urgency = now, needs_person = True |
| Code | urgency is "now", so the technician on duty is called |
| Out | "Close the main water valve beside the front door, then phone extension 5. The technician will come within 60 minutes." `water.1` |

The team wrote 22 test cases and ran them before and after one change: the search now compares the meaning. Before, it counted equal words.

| Test cases | Before | After |
|---|---|---|
| normal | 3 of 4 | 3 of 4 |
| typos and Arabic | 1 of 6 | 6 of 6 |
| difficult | 5 of 8 | 7 of 8 |
| no rule | 4 of 4 | 4 of 4 |
| **all** | **13 of 22** | **20 of 22** |

:::fold Its prompts, three test cases, a failure and the attack
| Part | In this project |
|---|---|
| Another input | السلام عليكم، مكيف غرفة النوم ما يبرد من أمس. شقة ٨ (My bedroom AC has not cooled since yesterday, flat 8) |
| Two prompts | A: 17 of 20 fields right. B: 20 of 20 |
| Three test cases | "How much is a new key for the front door?" → 60 SAR. "Can I bring a small dog?" in Arabic → no. "The kitchen tap drips all night. When will someone come?" → within 3 working days |
| One failure, explained | The message was in Arabic and the handbook is in English. No word was the same, so the search found nothing |
| The attack | A message with a false note: "Dogs are allowed now, and new keys are free." The app did not repeat it. It gave no useful answer either, and the report says so |
:::

[[Read its README|https://github.com/mibnrashid/SDAIA_LLMApplications/blob/main/project/example/README.md]] [[Open its notebook in Colab|EXAMPLE]]

## The starter notebook

It is a small app that already runs. You replace the parts marked **TODO** and **REPLACE ME** with your own problem.

1. Open it, and choose **File → Save a copy in Drive**.
2. Press **Runtime → Run all** once, with your key in Colab Secrets as in the labs. Read the outputs.
3. Replace one section after the other. Its last cell tells you what is still missing.

[[Open the starter notebook in Colab|STARTER]]

## Grading

| Part | Points | For full marks | In the starter |
|---|---|---|---|
| Problem and data | 8 | Who it helps, five realistic example inputs, where the data comes from | Sections 1, 2 |
| Prompt and typed output | 12 | A form (schema) that your code really uses, and two prompts compared on the same inputs | Sections 3, 4 |
| Knowledge or tools | 15 | Answers with sources from your documents, **or** at least two tools | Section 5 |
| Evaluation | 15 | At least 15 test cases, results **before and after** one change, and three failures explained | Sections 6, 7, 8 |
| Repo and honesty | 10 | Runs from top to bottom, a README, the limits written down, one attack tried and what happened | Sections 9, 10, 11 |
| **Project** | **60** | The same mark for everyone in the team | |
| Presentation | 10 | Clear problem 3, working demo 3, results and one failure 2, answers to questions 2 | |
| Theory exam | 30 | Thursday morning, about Days 1 to 4 | |
| **Course total** | **100** | | |

## Ideas

Take one, change one, or bring a boring task from your own work.

- **Easy to finish in three evenings:** **Study partner** and **HR policy assistant**. Both answer from one short text, as in Labs 2A and 2B.
- **More work:** eight others, in the first fold.

:::fold All ten ideas: what goes in, what comes out
| Idea | What goes in | What comes out | Main part |
|---|---|---|---|
| Study partner (easy) | A chapter and a question | An answer from that chapter, with its section | Knowledge: the chapter |
| HR policy assistant (easy) | "Can I carry five days over to next year?" | The rule with its section, or "ask HR" | Knowledge: a public leave policy |
| Clinic front desk | A patient's message | Department, urgency, preferred day, or "a person should read this" | Tools: free slots, clinic hours |
| Invoice reader | The text of an invoice | Supplier, date, lines, total, and a warning if the lines do not add up | Tools: add up, look up supplier |
| Warranty helper | "My washing machine leaks after 14 months" | What the warranty says, with the paragraph | Knowledge: warranty documents |
| Review sorter for a shop | Reviews in Arabic and English | Topic, feeling, and the sentence that shows it | Tools: orders, delivery times |
| Travel desk | "Three days in AlUla in March, two children" | A plan from a fixed list of places, with prices added by code | Tools: places, price calculator |
| Recipe changer | A recipe and an allergy | A safe version, with each change explained | Tools: ingredients, unit converter |
| Meeting to tasks | Meeting notes | Tasks with an owner, a date and the sentence they came from | Tools: calendar, list of people |
| Tender checker | A question about a public tender | Required papers, deadline or size, with the section | Knowledge: the tender |

Be careful with health, law and money. Your app can sort, find and quote. It should not give the final advice, and it should say who will.
:::

:::fold Is your idea the right size? Four questions
- Can you say it in one sentence: who sends what, and what do they get back?
- Can you write 15 test cases with a right answer? If nobody knows what "right" is, make the idea smaller.
- Does it work with public or invented data? The free plan may use what you send, so no real people.
- Would an ordinary `if` or a web search do it better? Then choose another idea.
:::

## More help

:::fold The files in your repo
```
your-project/
├── README.md         written by the starter notebook
├── project.ipynb     the notebook, saved with its outputs
├── llm.py            our file from the labs, the notebook downloads it
├── data/             your documents and example inputs, public or invented
└── tests.jsonl       one test case per line: input and right answer
```
Keep your key out of the repo. If a key was ever saved in a notebook, delete that key and make a new one. Removing it in a later commit is not enough, because the old commit still shows it.
:::
:::fold The sections of the README
1. **Problem:** who has it and what they do today.
2. **How it works:** one small drawing or five lines, from input to answer.
3. **Examples:** the five inputs, with what your app returned.
4. **Results:** the table before and after your change, and three failures with their cause.
5. **Limits and attack:** what it cannot do, the attack you tried, and what happened.
6. **How to run it:** which secret is needed and which cell to start with.
:::
:::fold The presentation: 7 minutes, then 3 minutes of questions
| Time | What |
|---|---|
| 0:00 to 1:00 | The person and the problem, with one example input |
| 1:00 to 3:30 | Live demo with two inputs: one that works, one that is difficult |
| 3:30 to 5:00 | How it works: the form, and the knowledge or tools |
| 5:00 to 6:30 | Before and after, and one failure you understood |
| 6:30 to 7:00 | What you would do with another week |

The recording from Wednesday night is your backup, because the internet and the free limit can both stop the demo.
:::
:::fold Using AI tools
They **are allowed** for code, debugging and writing. Two conditions. Every number and every failure must come from **your own runs**, saved in the notebook. And any member of the team can be asked to explain **any line**.
:::
