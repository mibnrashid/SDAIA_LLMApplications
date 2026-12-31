# Project brief

<!-- Source of project/index.html. Build with: python tools/build_project.py
     {{flow}} is the picture, {{steps}} makes the numbered steps from the table below it. -->

## The project in one picture

Your team **chooses its own use case** and builds **one agent** for it.

{{flow}}

The model decides which tool it needs, and searching your documents is one of these tools. Your code does not fix the order. You do not need MCP.

The labs already build an assistant for university students, so please choose something else.

## The five steps

The starter notebook has the same five steps with the same names.

{{steps}}
| Step | Points | What you do | Copy from |
|---|---|---|---|
| Use case | 10 | Write who uses the agent, what it does for them, and its steps in 4 to 6 lines. No diagram. | your own work or life |
| Define the agent | 15 | Choose the model. Write the system prompt with its six parts: role, task, context, rules, format, examples. Then write one output schema for the final answer with Pydantic, for example `answer`, `sources`, `needs_person`. Your code turns it into JSON schema. | Labs [1A and 1B](../notebooks/index.html#day1) |
| Prepare the knowledge | 15 | Clean and parse your text, cut it into chunks, embed the chunks, and put them into an index. Then search by meaning with the Google embedding model. You do not need hybrid search or reranking. | Lab [2A](../notebooks/index.html#day2) |
| Define the tools | 15 | Write `search_documents` and at least one tool of your own. Each tool has a name, a description and typed inputs. Then write the agent loop with a limit. | Lab [3A](../notebooks/index.html#day3) |
| Test prompts | 5 | Run five prompts and keep the output of each one, with the tools that were called. One needs the documents, one needs your other tool, one needs both, one has no answer, and one is free. | Lab [3A](../notebooks/index.html#day3), Part 5 |

## Starter notebook

It is a small agent for a lost and found desk, with the same five steps. You change it into your own agent.

1. Open it, and choose **File → Save a copy in Drive**.
2. Run the cells from top to bottom once, with your key in Colab Secrets as in the labs. Read what each cell prints.
3. Then go through the parts marked **TODO** and put in your own use case.

[[Open the starter notebook in Colab|STARTER]]

## Finished example

**The desk agent of Olive House** answers the tenants of an apartment building. Its documents are the house handbook. Its own tool, `repair_status`, looks up the repairs of one flat. The building and the messages are invented, and the answers come from a real run.

| Step | One message on its way through the agent |
|---|---|
| A message comes in | "My AC still blows warm air, flat 8. How long can this take, and when does somebody come?" |
| The agent calls `repair_status` | It asks for flat 8. The result: air conditioner, planned, Thursday, 10:00 |
| The agent calls `search_documents` | It searches for "repair times" and finds `handbook.5`, "Air conditioner does not cool" |
| A structured answer | **answer:** "It is repaired within 2 working days. A technician is scheduled to come on Thursday at 10:00." **sources:** `handbook.5` **needs_person:** false |

[[Open its notebook in Colab|EXAMPLE]] [[See its repo files|https://github.com/mibnrashid/SDAIA_LLMApplications/tree/main/project/example]]

## Grading

| Part | Points | For full marks |
|---|---|---|
| Use case | 10 | Who uses the agent, what it does for them, and its steps in 4 to 6 lines |
| System prompt and output schema | 15 | All six parts are there and fit your use case. The final answer comes as JSON that fits your schema |
| Knowledge | 15 | Clean text, sensible chunks, and a search by meaning that finds the right chunk |
| Tools and agent | 15 | `search_documents` and at least one tool of your own, with clear descriptions and typed inputs. The loop has a limit |
| Test prompts | 5 | Five prompts, each with its output and the tools that were called |
| **Project** | **60** | The same mark for everyone in the team |
| Presentation | 10 | Clear use case 3, working demo 3, how the agent works 2, answers to questions 2. Seven minutes, then three minutes of questions |
| Theory exam | 30 | Thursday at about 9:30, Days 1 to 3, mostly Days 1 and 2 |
| **Course total** | **100** | |

## Ideas

Take one, change one, or bring a boring task from your own work.

| Idea | Its documents | Its own tool |
|---|---|---|
| HR assistant | A leave policy | `days_left(employee)`: the free leave days of one person |
| Clinic front desk | How to prepare for each visit, opening hours | `free_slots(department, day)`: the free appointments |
| Shop support | Returns, delivery and warranty rules | `order_status(order_number)`: where the order is |
| Travel desk | Short texts about places | `trip_price(place, days, people)`: Python adds up the price |
| Study partner | One chapter of a book | `next_exam(subject)`: the date and the topics |
| Restaurant assistant | The menu with ingredients | `free_table(day, people)`: the free tables |
| Gym desk | Class descriptions and house rules | `class_times(class_name)`: the days and free places |

Use public or invented data, and no real people. In health, law and money, the agent should not give the final advice. It says which person will.

## What to submit

A **public** GitHub repo with three things:

- the notebook, with its outputs saved
- the documents of your agent
- a `README.md` of a few lines: your names and the link to SDAIA Academy at the top, then what the agent does and how to run it

Start your `README.md` with these lines, and write your own title and names:

```
# The name of your agent

**Team:** Name 1, Name 2, Name 3

**SDAIA Academy:** https://github.com/SDAIAAcademy
```

There must be **no key** in the repo. If a key was ever saved in a file, delete that key and make a new one.

You may use AI tools. Every member of the team must be able to explain every line.

Then send the link with the [project form](#team) **before Thursday 1:00 pm**. This is the only date.
