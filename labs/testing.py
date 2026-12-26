"""testing.py: the test you build in Lab 4A, ready to use in Lab 4B and in your project.

    from testing import load_cases, run_tests, by_group
    results = run_tests(app, load_cases())           # app(question) gives dict(answer=..., tools=[names])
    by_group(results)

A case says what must be true of a good answer:
    must      lists of words. From each list, one word has to be in the answer
    never     words that must not be in it
    sources   one of these rule ids has to be cited
    tools     these tools have to be used
    no_rule   no rule answers this question: the answer writes [none] and cites nothing
"""
import json
import re

CITED = r"[a-z][a-z-]+\.\d+"


def load_cases(path="data/kfupm/test_cases.jsonl", ids=None):
    cases = [json.loads(line) for line in open(path, encoding="utf-8")]
    return [c for c in cases if c["id"] in ids] if ids else cases


def has(words, text):
    """Is one of these words in the text? Whole words only: "not" is not in "another"."""
    return any(re.search(rf"(?<!\w){re.escape(w)}(?!\w)", text, re.I) for w in words)


def problems(case, answer, tools=()):
    """Everything that is wrong with one answer. An empty list means: passed."""
    cited = re.findall(CITED, answer)
    text = re.sub(r"\[[^\]]*\]", "", answer).strip()             # without [ids], or "drop-withdraw" counts as a word
    out = []
    if case.get("no_rule"):
        if "none]" not in answer:
            out.append("does not write [none]")
        if cited:
            out.append("cites " + ", ".join(cited))
        return out
    out += ["missing: " + " or ".join(words) for words in case["must"] if not has(words, text)]
    out += ["must not say: " + word for word in case["never"] if has([word], text)]
    if case["sources"] and not set(case["sources"]) & set(cited):
        out.append("source: " + (", ".join(cited) or "no id"))
    for name in case["tools"]:
        if name not in tools:
            out.append("did not use " + name)
    return out


def run_tests(app, cases, show=True):
    results = []
    for case in cases:
        try:
            reply = app(case["question"])
            wrong = problems(case, reply["answer"], reply.get("tools", []))
        except Exception as err:                                  # a crash is a failed test, and the other cases still run
            reply, wrong = dict(answer=""), [f"crashed: {err}"[:120]]
        results.append(dict(id=case["id"], group=case["group"], ok=not wrong, problems=wrong, answer=reply["answer"]))
        if show:
            print("pass" if not wrong else "FAIL", case["id"], case["question"][:60], "" if not wrong else " -> " + "; ".join(wrong))
    return results


def by_group(*runs, names=None):
    """One line for each group, one column for each run."""
    names = names or [f"run {i + 1}" for i in range(len(runs))]
    print("".ljust(16) + "".join(n.rjust(12) for n in names))
    for group in list(dict.fromkeys(r["group"] for r in runs[0])) + ["ALL"]:
        line = group.ljust(16)
        for run in runs:
            mine = [r["ok"] for r in run if group in (r["group"], "ALL")]
            line += f"{sum(mine)} of {len(mine)}".rjust(12)
        print(line)
