# KFUPM adviser data

| File | What | Real or invented |
|---|---|---|
| `rules/*.md` | 17 rule files, 42 numbered sections. One idea per section, with source and date at the top | Real rules, **rewritten in our own words** from public KFUPM pages on 26 Dec 2026 |
| `courses.json` | 11 courses with sections and seats | **Invented.** Codes look familiar, but seats, times, credits and prerequisites are for the demo |
| `students.json` | 5 students with grades | **Invented** |
| `messages.jsonl` | 30 short student messages (English, Arabic, Arabizi) with the right labels | Invented, for Lab 1B |
| `golden_questions.jsonl` | 26 test questions: 18 answerable, 2 where two sources disagree, 6 the rules cannot answer | Written for Labs 2A, 2B and 4A |
| `attack/notice-poisoned.md` | A page with a hidden instruction for AI assistants | **Invented**, for Lab 4B only. Keep it out of the normal index |

## Why Markdown

A `.md` file is plain text with headings. Students can open it, the headings give natural places to cut, and the
lines between the `---` marks at the top hold the source and date that citations need. The numbered section
(`load-bulletin.2`) is the citation the adviser must give.

## Where the official pages disagree (keep these, they are the lesson)

| Question | Undergraduate Bulletin | Registrar website |
|---|---|---|
| Minimum load | 12 (`load-bulletin.1`) | 13 (`load-registrar.1`) |
| Maximum in the last semester | 20 (`load-bulletin.5`) | 21 with a petition (`overload-registrar.1`) |

**For Musa to confirm:** which number applies today. The lab does not depend on it, because the right behaviour is to
show both sources, but you will be asked in class.

## Must appear wherever the adviser is shown

> Course demo. Not an official KFUPM service. Check every rule with the registrar.
