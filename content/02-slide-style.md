# How slides are written

Changed on 28 December 2026. The aim: **look at the slide, get the main idea, then Musa adds to it.** More theory is fine. Tidy matters more than short.

## The rules

**The title is the name of the concept,** the words a student would type into a search engine: "Tokens", "Temperature", "Hallucination", "Chunk overlap", "Hybrid search", "Reciprocal rank fusion (RRF)", "Tool calling". When a slide shows one side of a concept, say which: "Chunk size: too small and too big". The test: read only the titles of an act, and you should see its table of contents.

**The screen teaches by itself.** A student who was absent can read it at home and understand. The explanation is on the screen, not in the notes. About 35 to 70 words on a normal slide, in full, simple sentences or clear points. If it needs more, make it two slides. Never shrink the text.

**Each concept follows the same road,** over one slide or several:
1. What it is, in one sentence
2. Why we need it: the problem without it
3. How it works: the mechanism, drawn or step by step
4. An example, with real text or numbers a student can check
5. The common mistake, or when not to use it

A big concept (embeddings, chunking, attention, tool calling) takes four to seven slides on this road. A small one takes one slide.

**Use the proper term, and explain it the first time.** Then keep the same word all day.

**Our own test results support the theory, they do not replace it.** Teach the concept first, then one line or one slide with our number. Keep the strong stories: the 12 and 13 credit hours, the rule without its exception, the old page with a perfect citation, "I've successfully registered you", the GPA it cannot add.

**One running example per act.** The KFUPM adviser is the main thread, and a second example from another field (a clinic, a shop, a bank) makes the idea wider.

**Each act** starts with a section slide and a small map that shows where we are, and ends with a summary slide of its terms, one line each, before the quick check.

**Length.** Days 1 to 4 have about 105 to 125 slides each. Every slide is marked `[CORE]` or `[DEEPER]` in the Notes. The core path, about 70 slides, tells the whole story alone. The deeper ones fill the time when he is fast. Both are listed in the teacher notes.

## Format

```
### 1.21 · Tokens
Type: concept
Screen: A token is a piece of text, often a word or a part of a word. The model reads and writes tokens. | fig:tokens-split | First point. · Second point. · Third point.
Notes: [CORE] What Musa says out loud, in full sentences.
```

- One `###` = one slide. Numbering runs without gaps. Last line of the file: `Total slides: N`.
- ` · ` separates points and ` | ` separates parts. Never use ` · ` or ` | ` inside a sentence, a formula or a line of code (write × for multiply).
- `**word**` is bold, and `` `word` `` is code.
- A line `Demo: yes` between `Screen:` and `Notes:` puts the sentence "Course demo. Not an official KFUPM service. Check every rule with the registrar." into the footer. Use it on every slide where the KFUPM adviser answers.
- Figures are functions in `tools/figs/day*.py`, registered with `@fig('name')` (beside the text) or `@fig('name', wide=True)` (full width). Draw with the small kit in `tools/figs/kit.py`.

## Six layouts, used again and again

| Type | Use | Screen |
|---|---|---|
| `concept` | A new term | `Definition. \| fig:name \| Point · Point · Point`. The definition is in a box at the top, the picture on the left, two or three points on the right. Without a picture: `Definition. \| Point · Point · Point` |
| `steps` | A process | `Head · one short explanation \| Head · explanation \| ... \| Note: a last line`. Up to four steps run from left to right, five or more run down. Start with `fig:name \|` to put a wide picture above the steps |
| `compare` | Two or three options | `Option A · Option B \| What it is · for A · for B \| Costs · for A · for B \| Choose: when to choose which`. The same rows for each option. When there is nothing to choose, write `Note: a last line` in place of `Choose:` |
| `worked` | A calculation | `Given: ... · step · step · Answer: ...` |
| `code` | Code, at most 12 lines | `` `line of code` short explanation · `next line` · A sentence under the code ``. The explanation of a line stands beside the code with its number |
| `diagram`, `live` | A picture that needs the full width | `fig:name · one or two sentences`, `visuals/name.html · one sentence` |

These stay for their own jobs: `title`, `section`, `list` (also for the summary of terms), `table`, `quiz`, `activity`. The old `definition`, `cards` and `rule` are not used in new slides.

A `quiz` slide has a line `Answers:` between Screen and Notes, one short answer for each question, separated by `·`. The slide shows a button **Show the answers**, so a student at home can check. The answers must fit on the slide when they are open.

A section slide draws the map of the day's acts by itself, with the current one marked. Its Screen is `3 · Name of the act · One sentence that says what it covers`.

## Notes

Full sentences Musa can say aloud, from the foundation to the detail to the payoff, so that he can stop anywhere. They add an example, a question for the room and the usual mistake. They do not repeat the screen. New theory names its source at the end: `Source: ...`.

## Language

- Short, simple, human sentences. The level of a clear second-year textbook. The weakest student can read and edit Python but cannot write it from nothing.
- No slogans, no "It's not X, it's Y", no groups of three for rhythm, no dramatic last lines, few dashes, no filler.
- No "delve", "unlock", "leverage", "robust", "seamless", "powerful", "journey", "game-changer".
- Prices, limits and model names change. Put them only on slides marked in Notes with "checked on <date>", and keep them few.
- Calculate every number. Never invent a result.

## Before saying a deck is done

`python tools/check_slides.py`, `python tools/build_decks.py N`, `python tools/check_decks.py N`, `python tools/check_slop.py N`. Then **look at every slide** as an image (`tools/snap.py`) and fix: text that shrank, a figure with cut-off labels, a title that does not name its concept.
