# The three revision passes

Done for every deck, after it is built, in this order. They are real work, about as long as writing the deck. A pass that changes nothing was not done.

Musa's words: *"i hate ai slop content on my slides when teaching."* He stands in front of adults and reads these slides aloud. Every weak slide costs him.

Keep a short log in `content/review/dayN.md`: slide number, what was wrong, what you changed. Aim to rewrite, merge or cut **at least 15 slides a day**. If you cannot find 15, you are being too kind.

## Pass 1 · Is it true, and is it worth a slide?

Read as an experienced engineer who has built these systems and is hard to impress.

1. **Delete test.** If this slide disappeared, would anyone miss it? If not, delete it or merge it.
2. **Swap test.** Could the same sentence be on a slide about another topic ("quality matters", "choose the right tool")? Then it says nothing. Replace it with the specific fact, number, example or failure.
3. **So what?** After reading it, can the student do or decide something new?
4. **Show me.** Every claim has an example, a number, a real prompt with its real output, or a picture. "Models can hallucinate" is a claim. The exact wrong answer our model gave about KFUPM is a slide.
5. **Recalculate every number.** Check every fact you are not sure of on the web. Remove what you cannot confirm.
6. **Go one step deeper** where a curious student would ask "but why?". Musa dislikes shallow content more than long content.

## Pass 2 · Does it sound like a person?

Run `python tools/check_slop.py N` and fix every suspect. Then read the whole deck **aloud in your head**, screen and notes, and rewrite:

- Lines that could be on a poster. Headlines in pairs or threes for rhythm. A dramatic short last line.
- "It's not X, it's Y", "not just", "more than a", a question answered in the next breath.
- Groups of three where there are really two things, or five.
- Notes that say what the screen says. Notes are for the story, the example from real work, the mistake students make, the question to ask the room.
- Every slide with the same rhythm: title, four cards, one closing line. Vary them because the ideas differ.
- Big words for small ideas. Say it the way Musa would to a student standing beside him.

Examples:

| Slop | Better |
|---|---|
| Prompt engineering: the art of effective communication | The same question, asked two ways: 4 of 10 right, then 9 of 10 |
| Chunking is crucial for optimal retrieval performance | Cut here, and the rule loses its exception |
| Agents: powerful, flexible, autonomous | 95% right per step is 60% right after ten steps |
| Always validate your outputs for robust applications | The model wrote `"credits": "twenty-one"`. The code crashed. |

(The numbers in this table are examples of style. Use our own real results.)

## Pass 3 · Does the picture teach?

Look at every slide as an image, at full size, not only as a contact sheet.

1. Cover the title. Is the idea still visible? If the slide is only text boxes, ask what it would look like drawn: a timeline, a before and after, a stack, a map, a real message with parts marked.
2. Three text slides in a row: turn at least one into a figure, a worked example or a `live` visual.
3. Real things beat drawings of things: a real prompt, reply, JSON, trace or error message, with the important part marked.
4. Nothing cut off, overlapping, tiny, or shrunk by the auto-fit. Labels readable from the back row. One strong thing per slide.
5. Every figure in the course style (`assets/course-deck.css`), not five different looks.
6. Try every `live` visual inside the slide with the mouse and the keyboard, and apply the test in `03-visuals.md`. If it needs instructions, redo it.

## Finished when

`check_slides`, `check_decks` and `check_slop` all pass, the log is written, and you would be happy to teach this deck to a room yourself.
