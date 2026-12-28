"""check_slop.py: find slides that read like an AI wrote them, or that only fill space.

    python tools/check_slop.py            # all days
    python tools/check_slop.py 1          # one day
    python tools/check_slop.py teacher_notes/day1.md index.html     # any text file: phrases and dashes only

It finds suspects. It cannot tell you a slide is good. Fix each suspect by
rewriting the idea, not by swapping one word. Exit code 1 while anything is left.
"""
import os
import re
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from check_slides import count_words  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

WORDS = r"""delve|unleash|leverage|harness|seamless(?:ly)?|robust|cutting-edge|game-?changer|revolutioni[sz]e\w*|
transformative|empower\w*|elevate|realm|tapestry|journey|testament|pivotal|crucial|vibrant|holistic|synergy|
paradigm|supercharge|deep dive|dive into|state-of-the-art|ever-evolving|fast-paced|harnessing|showcase|underscore[sd]?|
foster|navigate the|at the heart of|the power of|the magic of|secret sauce|superpower"""
PATTERNS = [
    ("AI word", re.compile(r"\b(" + re.sub(r"\s*\n\s*", "", WORDS) + r")\b", re.I)),
    ("not X but Y", re.compile(r"\b(?:it'?s|this is|that'?s|is|are) not (?:just |only |about |merely )?[^.·|]{2,50}[,.;:—-]+ ?(?:it'?s|but|it is|they are|this is)\b", re.I)),
    ("not just", re.compile(r"\bnot (?:just|only|merely)\b", re.I)),
    ("empty phrase", re.compile(r"\b(in today'?s|it is (?:important|worth) (?:to note|noting)|when it comes to|at the end of the day|in conclusion|let'?s explore|imagine a world|here'?s the (?:thing|kicker|catch)|the truth is|spoiler)\b", re.I)),
    ("drama", re.compile(r"\b(period\.|that'?s it\.|and that changes everything|this changes everything|no more, no less)", re.I)),
]
VAGUE_TITLES = re.compile(r"^(introduction|overview|key (?:concepts|takeaways|points)|considerations|best practices|summary|conclusion|challenges|benefits|"
                          r"why it matters|final thoughts|important notes?|going deeper|understanding .+|exploring .+|the importance of .+)$", re.I)
VISUAL = {"diagram", "live", "worked", "table", "code", "concept", "steps", "compare"}
SMALL = set("the a an of to in and or is it that this for on with as at by you your we be are not from one what how why when do does can".split())


def slides(day):
    path = os.path.join(ROOT, "content", f"slides-day{day}.md")
    cur, out = None, []
    for line in open(path, encoding="utf-8"):
        m = re.match(r"### (\S+) · (.+)", line)
        if m:
            cur = dict(id=m[1], title=m[2].strip(), type="", screen="", notes="")
            out.append(cur)
        elif line.startswith("## "):
            cur = None
        elif cur is not None:
            for k in ("Type", "Screen", "Notes"):
                if line.startswith(k + ":"):
                    cur[k.lower()] = re.sub(r"^\[(CORE|DEEPER)\] ", "", line[len(k) + 1:].strip())
    return out


def words(s):
    return [w for w in re.findall(r"[a-z']+", s.lower()) if w not in SMALL]


def check(day):
    S, found = slides(day), []
    add = lambda s, kind, why: found.append((s["id"], kind, why))
    for s in S:
        for part in ("title", "screen", "notes"):
            for name, rx in PATTERNS:
                for m in rx.finditer(s[part]):
                    add(s, name, f"{part}: …{s[part][max(0, m.start() - 25):m.end() + 25]}…")
        if VAGUE_TITLES.match(s["title"]):
            add(s, "empty title", s["title"])
        if s["type"] in ("title", "section", "activity", "quiz"):
            continue
        n = count_words(s["screen"])
        if s["type"] != "code" and n > (95 if s["type"] in ("table", "compare", "list") else 80):
            add(s, "too much text", f"{n} words on screen")
        k = len(re.findall(r"[.!?](?:\s|$)", s["notes"]))
        if k < 3:
            add(s, "thin notes", f"{k} sentences")
        a, b = set(words(s["screen"])), words(s["notes"])
        if len(b) > 8 and sum(w in a for w in b) / len(b) > 0.6:
            add(s, "notes repeat the screen", "add the example, the reason, or the common mistake")
    run = 0
    for s in S:  # long stretches with nothing to look at
        run = 0 if s["type"] in VISUAL | {"section", "title"} else run + 1
        if run == 4:
            add(s, "text only", "four slides in a row with nothing to look at")
    starts = Counter(" ".join(s["notes"].split()[:3]).lower() for s in S if s["notes"])
    for start, c in starts.items():
        if c > max(4, len(S) // 20):
            found.append(("deck", "same opening", f'{c} notes start with "{start}"'))
    types = Counter(s["type"] for s in S)
    if day <= 4 and len(S) > 40:
        pictures = types["diagram"] + types["live"] + sum("fig:" in s["screen"] for s in S if s["type"] != "diagram")
        if pictures < 15:
            found.append(("deck", "few pictures", f"{pictures} diagram and live slides, need 15"))
        if types["worked"] < 10:
            found.append(("deck", "few worked examples", f"{types['worked']}, need 10"))
        if types["cards"] > len(S) * 0.25:
            found.append(("deck", "too many card slides", f"{types['cards']} of {len(S)}"))
    return S, found


def check_file(path):
    text = open(path, encoding="utf-8").read()
    if path.endswith(".html"):
        text = re.sub(r"<(script|style)\b.*?</\1>", lambda m: "\n" * m[0].count("\n"), text, flags=re.S)
        text = re.sub(r"<[^>]+>", "", text)
    bad = 0
    for n, line in enumerate(text.splitlines(), 1):
        for name, rx in PATTERNS + [("long dash", re.compile("\u2014"))]:
            for m in rx.finditer(line):
                print(f"   {path}:{n}  {name:14} …{line[max(0, m.start() - 30):m.end() + 30].strip()}…")
                bad += 1
    print(f"{path}: {bad} suspects")
    return bad


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    files = [a for a in sys.argv[1:] if not a.isdigit()]
    if files:
        return 1 if sum([check_file(f) for f in files]) else 0
    days = [int(a) for a in sys.argv[1:]] or [d for d in range(1, 6)
            if os.path.exists(os.path.join(ROOT, "content", f"slides-day{d}.md"))]
    bad = 0
    for d in days:
        S, found = check(d)
        print(f"Day {d}: {len(S)} slides · {len(found)} suspects")
        for i, kind, why in found:
            print(f"   {i:7} {kind:24} {why}")
        bad += len(found)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
