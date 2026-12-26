"""rules.py: what you built in Lab 2A, ready to use in the later labs.

    from rules import Rules
    rules = Rules(llm)
    rules.search("How many credits can I take in summer?", k=3)

Each result is a section: id, title, text, source, date, outdated, score.
Course demo. Not an official KFUPM service. Check every rule with the registrar.
"""
import json
import math
import os
import re


def load_sections(folder="data/kfupm/rules"):
    """Cut every rule file at its numbered headings."""
    out = []
    for name in sorted(os.listdir(folder)):
        text = open(os.path.join(folder, name), encoding="utf-8").read()
        head, body = text.split("---", 2)[1:]
        info = dict(line.split(": ", 1) for line in head.strip().splitlines())
        old = re.findall(r"[\w-]+\.\d+", info.get("outdated_sections", ""))
        for part in body.split("\n## ")[1:]:
            first, rest = part.split("\n", 1)
            id, title = first.split(" · ")
            out.append(dict(id=id, title=title, text=rest.strip(), source=info["source"],
                            publisher=info["publisher"], date=info["retrieved"], outdated=id in old))
    return out


def cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    return dot / math.sqrt(sum(x * x for x in a) * sum(y * y for y in b))


class Rules:
    def __init__(self, llm, folder="data/kfupm/rules", saved="labs/saved"):
        self.llm, self.sections = llm, load_sections(folder)
        self.vectors = json.load(open(os.path.join(saved, "rule_vectors.json")))["vectors"]
        self._questions = {}                       # question -> vector, so the same question is embedded once
        ready, asked = os.path.join(saved, "question_vectors.json"), "data/kfupm/golden_questions.jsonl"
        if os.path.exists(ready) and os.path.exists(asked):
            saved_vectors = json.load(open(ready))["vectors"]
            for line in open(asked, encoding="utf-8"):
                q = json.loads(line)
                self._questions[q["question"]] = saved_vectors[q["id"]]

    def search(self, question, k=4, outdated=False):
        """The k sections closest in meaning. Outdated sections are left out unless you ask for them."""
        if question not in self._questions:
            self._questions[question] = self.llm.embed(question)[0]
        q = self._questions[question]
        found = [dict(s, score=round(cosine(q, self.vectors[s["id"]]), 3))
                 for s in self.sections if outdated or not s["outdated"]]
        return sorted(found, key=lambda s: -s["score"])[:k]

    def add_page(self, path):
        """Put one more file into the search, for example a page from the web. Its sections are embedded now."""
        folder, name = os.path.split(path)
        new = [s for s in load_sections(folder) if s["id"].startswith(name.removesuffix(".md"))]
        for s, vector in zip(new, self.llm.embed([f"{s['title']}\n{s['text']}" for s in new])):
            self.vectors[s["id"]] = vector
            self.sections.append(s)
        return new

    def get(self, id):
        return next((s for s in self.sections if s["id"] == id), None)
