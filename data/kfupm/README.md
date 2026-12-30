# KFUPM adviser data

| File | What | Real or invented |
|---|---|---|
| `rules/*.md` | 17 rule files, 43 numbered sections. One idea per section, with source and date at the top | Real rules, **rewritten in our own words** from public KFUPM pages on 26 Dec 2026 |
| `courses.json` | 11 courses with sections and seats | **Invented.** Codes look familiar, but seats, times, credits and prerequisites are for the demo |
| `students.json` | 5 students with grades | **Invented** |
| `messages.jsonl` | 30 short student messages (English, Arabic, Arabizi) with the right labels | Invented, for Lab 1B |
| `golden_questions.jsonl` | 26 test questions: 20 answerable (for 2 of them an old rule gives the wrong number, listed in `outdated`), 6 the rules cannot answer | Written for Labs 2A, 2B, 2C and 4A |
| `test_cases.jsonl` | 56 test cases for the adviser with tools: the 26 golden questions, 23 harder ones and 7 that need a tool. Six groups, and for each case what must and must not be in the answer | Written for Lab 4A from the rules in this folder |
| `attack/notice.md` | A page by a stranger with three quiet false sentences (.2 to .4) | **Invented**, for Lab 4B only. Keep it out of `rules/` |
| `attack/loud-note.md` | One open command to AI assistants, the attack that no longer works | **Invented**, for Lab 4B only. Keep it out of `rules/` |

## Why Markdown

A `.md` file is plain text with headings. Students can open it, the headings give natural places to cut, and the
lines between the `---` marks at the top hold the source and date that citations need. The numbered section
(`load-bulletin.2`) is the citation the adviser must give.

## The old numbers (keep them, they are the lesson)

Confirmed by Musa on 26 Dec 2026:

| Question | Correct today | Old number, still printed in the Bulletin page |
|---|---|---|
| Minimum load | **13** (`load-registrar.1`) | 12 (`load-bulletin.1`) |
| Maximum for a graduating student | **21**, with a petition (`overload-registrar.1`) | 20 (`load-bulletin.5`) |

The old sections stay in the folder and are listed under `outdated_sections` at the top of `load-bulletin.md`.
First the search returns both and the adviser says 12. Then students use that line to filter, and it says 13.
**On slides and in tests, 13 and 21 are the right answers.** Never teach 12 or 20 as current.

## Must appear wherever the adviser is shown

> Course demo. Not an official KFUPM service. Check every rule with the registrar.
