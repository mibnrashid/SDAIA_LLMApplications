# The revision of every deck

Changed on 28 December 2026. Three fresh readers look at every slide **as an image**, not only at the Markdown. They have not seen the writing. Then the editor repairs, rebuilds and looks again at every slide that changed. Nothing is cut to reach a number: a slide goes only when its content is on another slide.

Keep a short log in `content/review/dayN.md`: slide number, what was wrong, what changed.

## The three readers

1. **The weakest student** reads only the screen, without notes. For each slide: one sentence that says what it teaches. Every slide where that is hard goes on the list. Also every word used before it was explained.
2. **Musa at the front.** Can he look at the slide for two seconds and know what to say? Is there enough on it to talk for a minute or two? Is there anything he would skip?
3. **An experienced engineer.** Is it true? Is it current? Is a number wrong? Is an important idea missing?

## What the editor checks

- The titles of each act read like a table of contents. A riddle becomes the name of the concept.
- The explanation is on the screen. If only the notes explain the slide, move it.
- Every concept has its proper name, and one meaning.
- Every number is calculated again. Every fact that is not sure is checked against a real source, or removed.
- Lines that sound like a poster, "It's not X, it's Y", groups of three for rhythm, a dramatic last line: rewrite them as Musa would say them to a student beside him. `python tools/check_slop.py N` finds suspects.
- Nothing cut off, overlapping, tiny or shrunk by the auto-fit. Labels can be read from the back row. Every figure in the course style (`tools/figs/kit.py`).
- Every `live` visual works inside the slide with the mouse and the keyboard, and passes the test in `03-visuals.md`.

## Finished when

`check_slides`, `check_decks` and `check_slop` pass, the student reader could say what each slide teaches from the screen alone, and every slide was looked at after its last change.
