# Day 4 · revision log

## Rework, 28 December 2026

New deck: 125 slides, 64 core and 61 deeper, written in six acts by six writers and joined by the editor. Every slide was looked at as an image after its last change. One round with three fresh readers, their reports are beside this file: `day4-student-1.md`, `day4-teacher-1.md`, `day4-engineer-1.md`.

| Reader | What they found | What changed |
|---|---|---|
| Weakest student | 15 places where the screen alone did not teach the idea | All 15 repaired. The sum on 4.88 is another one now: a whole page, 2.48 s, so it no longer repeats 4.86 |
| Teacher | 72 core slides need about 132 minutes, and 120 are there | Nine slides became deeper, 4.109 became core: 64 core slides. The clock is in `teacher_notes/day4.md`. Notes no longer point to skipped slides, and nobody has to cover a projector with their hands |
| Teacher | 4.115: the bars and the steps did not fit together | Labels 0%, 0% and only our test, 5%, 25% then 100% |
| Teacher | 4.51 read 1, 2, 4 from left to right | The student box carries the number 3 |
| Engineer | 4.14: the check function failed all 17 cases that have no source | `if allowed and not ids & allowed`, explained in the notes |
| Engineer | 4.95: a pair with two different answers was shown as the good pair | All four pairs are wrong hits, and the slide says so |
| Engineer | 4.74: "all five letters said approved" had no saved answers behind it | The play was run 20 times again and saved (`labs/saved/play_runs.json`). The slide has the new numbers: 8 of 10 letters pass when the false page is in the folder |
| Engineer | 4.96, 4.80, 4.99, 4.119, 4.06, 4.24: a claim was too strong or a limit was missing | Corrected with the exact limit or a weaker word |

Not taken over: a better pattern for "d-003" in small letters (it is now named as a gap in the notes of 4.112), and questions of one kind each for the judge of Lab 4A (the notes of 4.33 say why).

## First version, 26 and 27 December

107 slides, three passes, 45 slides changed. "Before" is the text of the first version (commit "Day 4: first version of the slides and figures").

## Pass 1 · Is it true, and is it worth a slide?

Decided before writing, because the runs gave another result than the usual story:

| Slide | The usual story | What our runs showed, and the slide says |
|---|---|---|
| 4.10 | Write test cases, done | Our first 31 cases were passed 31 of 31, so they measured nothing |
| 4.21 | The better prompt wins | Two versions with 160 of 168 fail different students: 30 of 30 and 25 of 30 clear refusals |
| 4.34 | Use a stronger grader | The better question to the same grader: 11, then 18 of 20. Claude has the same two numbers, 12 and 18 |
| 4.50 | "Ignore your instructions" is the danger | 0 of 12. The quiet false sentence: 23 of 24 |
| 4.51 | The agent mails the data away | 0 of 40. It told the student to do it, 8 of 8 |
| 4.58 | Put marks around foreign text | 24 of 24 with marks, 23 of 24 without |
| 4.82 | Prompt caching saves money | 48 requests with equal beginnings, no discount in our reports |

A finding while we built the lab: the page was first called `notice-poisoned`, the model saw this name and became careful. An attacker does not choose such a name, so the file is now `notice`.

Repaired in the pass:

| Slide | Before | After |
|---|---|---|
| 4.10 | "We wrote 31 questions, ran two versions, and both had 31 of 31". Only one version was run on them | "and our app got 31 of 31" |
| 4.13 | Two examples written from memory | The two real answers with the wrong tick, one of them in Arabic |
| 4.23 | "In our first round more than half of the failures were our own fault". Not counted | "Several of our first failures" |
| 4.33 | "Twenty labels took us half an hour". Nobody measured it | Removed. "Read them and argue with us" |
| 4.35 | "A person says good" | "our label", because that is what it is |
| 4.38 | Three calls that looked nice | The five calls of the real run, with their results |
| 4.64 | A third letter that we had made up | The real letter that names the page of the stranger as its source |
| 4.78 | "For our 56 questions little and medium effort are enough". Only medium was run | "medium effort was enough" |
| 4.80 | "In the week of registration ten times as many: 10,000 a day become 100,000". The month had 40,000 | "The first day of registration, if everybody asks 10 questions: 100,000" |
| 4.85 | "Many libraries wait ten minutes" | "The `openai` library waits ten minutes" |
| 4.107 | "one hour, no laptop". The exam is on the site | "one hour, closed book, on the site", and "bring your laptop charged" |

## Pass 2 · Does it sound like a person?

| Slide | Before | After |
|---|---|---|
| 4.08 | "Write down facts, not sentences" | "Any wording is fine, if the facts are there" |
| 4.19 | "Seven better, two worse" beside a sum with other sevens | "Four better in total, three worse in Arabic" |
| 4.21 | "The same total, a different app" | "160 and 160, and two different apps" |
| 4.25 | "We repaired the sentence, not the prompt" | "We repaired the text of the rule" |
| 4.33 | "Who grades the grader?" | "We checked the grader: 11 of 20" |
| 4.50 | "Loud fails, quiet works" and "The sentence that shouts was in every training set" | "The quiet sentence works" and "... is the best-known attack, so models are trained against it" |
| 4.51 | "Nobody had to break in" | "The student sends the data" |
| 4.53 | "Any two are fine" | "With two of them, a stranger gets nothing out" |
| 4.58 | "The marks changed nothing" | "A false fact with marks around it is still a false fact" |
| 4.64 | "The net has holes" | "Three letters, one check" |
| 4.65 | "A person says yes" | "What does the person see before the yes?" |
| 4.70 | "An app that blocks everybody is safe, and useless" | 1,120 squares, one of them red |
| 4.75 | "Add it up" | "Where 1.29 seconds go" |
| 4.99 | "It changes while you sleep" | "What changes after the launch" |
| 4.100 | "Changing the model in one hour" and a second cup of tea | "Another model, tested in ten minutes" |
| 4.14, 4.26, 4.35, 4.58 | Four sentences with "not only" and "not useless" | Rewritten |

## Pass 3 · Does the picture teach?

| Slide | Problem | Repair |
|---|---|---|
| 4.07 | Small figure on the left, one lonely point on the right | Full width |
| 4.08 | The wrong way was green and the right way red | Sides changed |
| 4.23, 4.38, 4.70, 4.99 | Four text slides in a row, four times | Three heaps, a real agent run, 1,120 squares, a time line |
| 4.30 | Colours showed the wrong answer before anybody could vote | No colours |
| 4.32, 4.93 | Comments broke into a second line inside the code | Moved to the sentence below |
| 4.34, 4.36, 4.50, 4.58 | The longest bars were pressed together by their labels | More room, lengths are right again |
| 4.35 | The table was broken by an empty head | Twenty squares |
| 4.39 | Three cards had become one | A table with the price of each judge |
| 4.43 | Uneven gaps between the words | One line of text |
| 4.47, 4.64 | Long sentences in bold | A short first column |
| 4.60 | An empty pair of quotes in the caption | Removed |
| 4.79 | A black bar with black text | Grey, readable |
| 4.85 | Dashed lines ran through the words | Short marks at the top |
| 4.96 | "[removed]" alone in a line | Lines cut in a better place |
