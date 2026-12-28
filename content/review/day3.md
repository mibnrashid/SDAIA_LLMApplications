# Day 3 · revision log

107 slides, three passes, 32 slides changed. "Before" is the text of the first version (commit "Day 3: first version of slides, three moving visuals"). Slides after 3.67 moved down by one, the numbers below are the new ones.

## Pass 1 · Is it true, and is it worth a slide?

Decided before writing, because the runs gave another result than the usual story:

| Slide | The usual story | What our runs showed, and the slide says |
|---|---|---|
| 3.07, 3.08 | A model claims it did things | Only when the prompt calls it a "registration assistant" (5 of 6). Without that line it refused six times |
| 3.32 | Long descriptions make tools work | Clear names with one-word descriptions got 16 of 16. The name did most of the work |
| 3.38 | "Did you mean ...?" is a good error | It sent the model from one wrong course to the next |
| 3.47 | Many tools confuse the model | 32 of 32 right with 40 tools. The bill was five times as high |
| 3.56 | A checker finds the mistakes | Our first checker also complained about 4 clean letters of 10 |
| 3.75 | The agent finds the answer | 4 of 8 answers were complete, and every tool result was right |

Repaired in the pass:

| Slide | Before | After |
|---|---|---|
| 3.05 | "with three ways to stop it", and 3.67 shows four | "with four ways to stop it" |
| 3.10 | A table of claims: "close, and close is wrong here", "it writes that it did" | Four real replies. The model counts an A as 4.0, at KFUPM it is 3.75, and it promises to forward the petition |
| 3.11 | "The tool does this the same way every time", no reason why it matters | The sum with the model's 4.0 is in the notes: 3.51, on the wrong side of 3.5 |
| 3.28 | "Tomorrow we attack the left side, and it falls every time." We had not run that yet | "we attack the left side and count how often it gives in" |
| 3.44 | "it takes the student four seconds". Nobody measured it | "For the student it is one look and one click" |
| 3.63 | "Now the loop is five lines of Python." The next slide shows nine | "nine lines" |
| 3.68 | (did not exist; the limit was only a word) | New worked example: twice the longest run is 20,000 tokens. One night without a limit is $69 |
| 3.76 | "With this tool: 2 requests, and all six pairs are in the result", not run | Built and run eight times: 2 requests, about 1,900 tokens, 8 of 8 complete, 0.07 s |
| 3.83 | "Many times many becomes many plus many" | "2 apps and 3 tools: 6, or 5. From about here it begins to pay" |

## Pass 2 · Does it sound like a person?

| Slide | Before | After |
|---|---|---|
| 3.04 | Two sentences of notes | Says which act to shorten if the labs take longer |
| 3.12 | 84 words on the screen | 60. "nothing, the text is all there" is now "nothing" |
| 3.30 | "Same model, same functions, better words" | "The functions stay as they are. We rename them, and count" |
| 3.39 | "Say what was wrong, say what exists, and say what to do next." The example did only two of the three | "Say what was wrong, and list what exists." |
| 3.46 | "First version: 10 of 10 letters contained something the student never said", already in the picture | "The student signs everything that is in the letter" |
| 3.47 | "40 tools" | "40 tools: still right, five times the bill" |
| 3.72 | "You see that the first four are always the same, so your code does them. They no longer depend on the model" | "The first four are always the same, so your code does them. Six steps left: 0.74" |
| 3.76 | "Turn the dance into a tool" | "Let Python try all 81 pairs" |
| 3.78 | "Can you write the steps on paper before the user arrives?", 79 words on the screen | "Can you write the steps on paper beforehand?", 55 words |
| 3.104 | "Names and errors are prompts, too", 94 words on the screen | "A clear name picks the right tool", 70 words |
| 3.106 | "copy the question and the answer into a file, not only to remember it" | "copy the question and the answer into a file. Tomorrow at nine they need it" |

## Pass 3 · Does the picture teach?

| Slide | Problem | Repair |
|---|---|---|
| 3.17, 3.65 | Controls of the loop picture needed two rows, results were cut in the middle of a word | Shorter labels, one row, results fit |
| 3.24 | "5 slips" was printed over the slips, and the last answer touched its frame | Moved, two lines |
| 3.27, 3.35, 3.57 | Comments broke into a second line inside the code | Shorter, or moved to the sentence below |
| 3.41 | "planned: []" was half hidden behind the model | Moved to the arrow |
| 3.54 | `elif` was not coloured like `if` | Repaired in the builder for all days |
| 3.56 | "after two rounds: a pe" cut at the edge | Fits |
| 3.71 | "90% 99% per step" could be read as two results | "99% per step: 0.90" |
| 3.77 | Two sentences cut at the edge | Two lines each |
| 3.102 | A table "They save you / They hide from you" with general words | Our own one-line call beside the four requests that went out for it |
| All worked slides | The digits of course codes (SWE 363, D-001) were coloured like results | Repaired in the builder for all days |

---

# Day 3 · rework of 28 December 2026

A new deck: 117 slides, 70 core. The numbers above belong to the old deck. One round with three fresh readers who looked at every slide as an image. Their full notes are in `day3-student-1.md`, `day3-teacher-1.md` and `day3-engineer-1.md`.

| Reader | Found | Done |
|---|---|---|
| Student, screen only | 98 clear, 12 hard, 7 where the words are known and the idea is not. Most of them in the code of tool calling and MCP | Step numbers and three "doors" beside the code, `await` and `async with` explained, a picture for supervisor and handoff, petition, log, session and open standard explained |
| Teacher | The afternoon needed 1.5 times its minutes | 20 slides moved to `[DEEPER]`, Lab 3B is Parts 1 to 4 in class, a new clock in `teacher_notes/day3.md` |
| Teacher | 3.79 said the opposite of our own test | New text: new information can help and is no guarantee |
| Engineer | 8 errors, the worst in the MCP server: a returned error is not marked as an error | `raise ToolError`, the search words of the right run on 3.81, a new calculation on 3.53, the limits on 3.70 and 3.78, "the address that we use" for strict mode |
| Engineer | Results of 3.36 and 3.37 had no record | Run again, 12 runs: 0 of 4, 0 of 4 and 4 of 4. In `content/lab-results.md` |

**Not done:** no class has seen this deck, so the minutes are an estimate. The lab server of 3B still returns a dictionary with the word error, and the notes of 3.93 say so.
