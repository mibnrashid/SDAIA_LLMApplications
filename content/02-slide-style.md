# How slides are written

The standard is the Computer Vision course **after** its December edits. Read `content/slides-day1.md` slides 1.99a–1.99k and `content/slides-day2.md` slides 2.17–2.22a, 2.57a, 2.63a, 2.72a, 2.75a in https://github.com/mibnrashid/SDAIA_ComputerVision before writing anything. Musa was very happy with those.

## Format

```
### 1.21 · A token is not a word
Type: worked
Screen: First point · Second point · Third point
Notes: What Musa says out loud, in full sentences.
```

- One `###` = one slide. Numbering runs without gaps. A slide added later is `1.21a`, so other numbers stay the same.
- `Screen` is exactly what appears. ` · ` separates points, ` | ` separates rows or columns. **A sentence that contains ` · ` is split in two**, so never use it inside a sentence or a formula (write × for multiply).
- Pairs work as `Head · lowercase explanation`. If both start with a capital they become two separate cards.
- Last line of the file: `Total slides: N`.
- Types: `title` `section` `definition` `compare` `cards` `rule` `worked` `diagram` `table` `code` `list` `activity` `quiz` and the new `live`.
- `live`: `Screen: visuals/next-token.html · one short caption`. The page is shown inside the slide.
- `diagram`: draw it in `tools/diagrams.py` and register the slide id in `CUSTOM`, or write a simple flow with ` → `.

## What makes a slide good here

1. **One idea.** If the title needs "and", split it.
2. **Problem first.** Each act opens with something that fails. The next slide's topic is the answer to a question the last one raised.
3. **Show it with numbers.** At least 12 `worked` slides a day, with small numbers students can check by hand. Calculate every number; do not guess.
4. **Draw it.** At least 15 `diagram` or `live` slides a day. A row of text boxes with arrows is the last choice, not the first.
5. **Same example twice.** Show the picture, then the same example in code or numbers.
6. **Which mistake is worse?** When there is a trade-off, name a product where each side wins.
7. **Use our own results.** After a lab is run for real, put its numbers on the slides ("our Lab 2A: hit@3 went from 0.61 to 0.83"). Until then write `[from Lab 2A]` in Notes, never an invented result.
8. **A quick check** every 12 to 15 slides: one question, answer in Notes.
9. **Plain words before the term.** Explain, then name it.

## Notes

Three to six full sentences a tired teacher can say aloud. Order: the idea, the example, the thing students get wrong, sometimes a question for the room. Not a repeat of the screen.

## Language

- Short, direct, human. The level of a good second-year textbook, not a marketing page.
- No "delve", "unlock", "leverage", "robust", "seamless", "powerful", "journey", "game-changer", "in today's world".
- No "It's not X, it's Y" lines, no groups of three for rhythm, no dramatic one-line endings, few dashes.
- Titles say something: "The middle gets lost", not "Context considerations".
- Prices, limits and model names change. Put them only on slides marked in Notes with "checked on <date>", and keep them few.

## Before saying a deck is done

`python tools/check_slides.py`, then `python tools/build_decks.py N`, then `python tools/check_decks.py N`. Then **look at every slide** as an image (`tools/snap.py`) and fix: a sentence split across cards, text that shrank a lot, a figure with cut-off labels, three text-only slides in a row.
