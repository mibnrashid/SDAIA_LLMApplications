"""Shared building blocks for the lab notebooks.

A lab is a module with META and CELLS. In a code cell, a line written as

    @@ <solved code> ||| <unsolved code with a # TODO comment>

becomes the left side in the solved notebook and the right side in the
unsolved one. The unsolved side always runs: it gives a wrong or empty
result, never a crash, and the check cell below it says what is missing.
Answers of the extra tasks carry their own `unsolved=` source.
"""

REPO = 'mibnrashid/SDAIA_LLMApplications'
RAW = f'https://raw.githubusercontent.com/{REPO}/main'


class Cell:
    def __init__(self, kind, src, unsolved=None, tag='', meta=None, only=''):
        self.kind, self.src, self.tag = kind, src.strip('\n'), tag
        self.meta, self.only = meta or {}, only          # only='unsolved': a cell that the solved notebook does not need
        self.unsolved = unsolved.strip('\n') if unsolved is not None else None

    @property
    def is_todo(self):
        return any(l.lstrip().startswith('@@ ') for l in self.src.split('\n'))

    def source(self, solved):
        if self.unsolved is not None and not solved:
            return self.unsolved
        out = []
        for line in self.src.split('\n'):
            s = line.lstrip()
            if s.startswith('@@ '):
                left, right = s[3:].split(' ||| ', 1)
                line = line[:len(line) - len(s)] + (left if solved else right)
            out.append(line)
        return '\n'.join(out)


def md(src):
    return Cell('md', src)


def code(src, **kw):
    return Cell('code', src, **kw)


def extra(answer, start='# Your code here'):
    """The answer of an extra task: only in the solved notebook."""
    return Cell('code', answer, unsolved=start, tag='extra')


def how_to_use(lab, title, goal, day, minutes, needs='your free key in Colab Secrets (the setup page on the course site shows how)'):
    return md(f'''# Lab {lab} · {title}

**Building Applications on Large Language Models** · Day {day} · Musa Ibn Rashid, SDAIA Academy

{goal}

**You need:** {needs}. No graphics card.

**How it works**

1. Run the cells from top to bottom with *Shift + Enter*. Later cells use results from earlier ones.
2. A line with **TODO** is yours. It is one or two lines, and the next cell prints ✅ or a hint.
3. Stuck for five minutes? Open the solved version of this lab and compare.
4. If you see *429: waiting*, too many requests went out in one minute. The notebook waits and goes on by itself.
5. Colab forgets everything when you close it. Come back later, run again from the top.

{minutes if isinstance(minutes, str) else f'About {minutes} minutes in class.'} The extra tasks at the end are for those who are ahead, or for tonight.''')


def switch(more=''):
    """The first code cell. The same five lines in every lab."""
    return Cell('code', f'''PROVIDER = "google"  # @param ["google", "gemma", "groq", "claude", "local"]
!pip -q install openai pydantic{more}
!wget -q -nc {RAW}/labs/llm.py
from llm import LLM
llm = LLM(PROVIDER)''', tag='setup')


def files(*paths, more=''):
    """Downloads the course files and defines check(). Files that are already there are kept."""
    listed = ''.join(f'\n    "{p}",' for p in paths)
    return Cell('code', f'''# Course files for this lab, and the small function that checks your TODOs
import json, os, urllib.request
BASE = "{RAW}/"
for path in [{listed}
]:
    if not os.path.exists(path):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        urllib.request.urlretrieve(BASE + path, path)

def check(test, good, hint):
    try:
        ok = test()
    except Exception:
        ok = False
    print("✅ " + good if ok else "❌ Not yet. " + hint)
{more}
print("Files ready")''', tag='files')


def check(test, good, hint):
    return Cell('code', f'''# Check
check(lambda: {test},
      {good!r},
      {hint!r})''', tag='check')


# ================================================================ the story labs (2A to 4B since 29 December)
# One question per lab, one idea per cell, and Musa explains the solved version on the projector.
# The rules are in tools/nb/STORY.md, and tools/check_notebooks.py checks them.

def setup(*paths, pip='', more=''):
    """The one collapsed cell at the top: the model, the course files, and helpers that are not the topic."""
    listed = ''.join(f'\n    "{p}",' for p in paths)
    return Cell('code', f'''# @title Setup · press play once, and wait for "All set"
PROVIDER = "google"  # @param ["google", "gemma", "groq", "claude", "local"]
!pip -q install openai pydantic{pip}
!wget -q -nc {RAW}/labs/llm.py
from llm import LLM
llm = LLM(PROVIDER)

# The course files. Files that are already here are kept.
import json, os, sys, urllib.request
BASE = "{RAW}/"
for path in [{listed}
]:
    if not os.path.exists(path):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        urllib.request.urlretrieve(BASE + path, path)
sys.path.insert(0, "labs")
{more.strip()}
print("All set")''', tag='setup', meta={'cellView': 'form'})


def picture(lab):
    """The steps of the lab as a small picture inside the text cell. Made by: python tools/lab_picture.py 2A"""
    import base64
    import os
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'img', f'lab{lab.lower()}.png')
    if not os.path.exists(path):
        return ''
    return f'![The steps of Lab {lab}](data:image/png;base64,{base64.b64encode(open(path, "rb").read()).decode()})'


def opening(meta, question, story, demo='*Course demo. Not an official KFUPM service. Check every rule with the registrar.*'):
    """The first text cell: the question of the lab, what happens, the picture."""
    lab = meta['id']
    return md(f'''# Lab {lab} · {meta['title']}

**Building Applications on Large Language Models** · Day {meta['day']} · Musa Ibn Rashid, SDAIA Academy

## The question: {question}

{story}

{picture(lab)}

**How it works.** Run the cells from top to bottom with *Shift + Enter*. The text above a cell says what we do now. The text below it says what just happened. At **Try it**, change something and run the cell again. If you see *429: waiting*, the notebook waits and goes on by itself.

{demo}''')


def blank(solved, unsolved, hint):
    """One important line that the unsolved version leaves out, in its own small cell.

    The unsolved side keeps the comment, and gives the name a harmless value, so every later cell still runs.
    Returns two cells: a hint that only the unsolved notebook has, and the code cell."""
    return [Cell('md', f'''**Your line.** In the next cell, replace what is marked with `YOUR LINE`. <details><summary>Hint</summary>

{hint}

</details>''', only='unsolved', tag='hint'), Cell('code', solved, unsolved=unsolved, tag='blank')]


def happened(sentence):
    """The text under a cell."""
    return md(f'**What just happened:** {sentence}')


def try_it(text, src):
    """A small invitation to change something, and the cell where they do it."""
    return [md(f'**Try it.** {text}'), Cell('code', src, tag='try')]


def flat(*items):
    """A list of cells from single cells and lists of cells."""
    out = []
    for item in items:
        if isinstance(item, list):
            out += item
        else:
            out.append(item)
    return out
