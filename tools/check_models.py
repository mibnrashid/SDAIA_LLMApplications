"""check_models.py: do the real models do what the labs need?

    python tools/check_models.py                 # every provider that has a key in .env
    python tools/check_models.py google claude   # only these

Six real checks per provider: text, typed output, an Arabic message, a tool call,
the tool result sent back, and temperature. Prints a table and writes
content/model-check.md. Uses about 6 requests per provider. Keys are never printed.
"""
import datetime
import json
import os
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from typing import Literal, Optional

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
sys.path.insert(0, os.path.join(ROOT, "labs"))
from pydantic import BaseModel  # noqa: E402

from llm import LLM, PROVIDERS, find_key  # noqa: E402


class StudentRequest(BaseModel):
    intent: Literal["ask_rule", "calculate_gpa", "check_seats", "write_petition", "other"]
    course: Optional[str]


class SeatArgs(BaseModel):
    course: str


def check_seats(course):
    """Look up how many seats are open in a course, for example 'SWE 363'."""
    return {"course": course, "open_seats": 2}


QUICK = dict(retries=1)          # one retry is enough here: a check should say "slow", not wait for minutes
STEPS = ["text", "typed output", "Arabic message", "tool call", "tool result sent back", "temperature accepted"]


def client(provider):
    return LLM(provider, verbose=False, timeout=30, max_wait=15)


def text(m):
    answer = m.ask("Reply with exactly: ready", **QUICK)
    assert answer, "empty reply"
    return answer


def typed(m):
    r = m.ask_json("Is there any seat left in SWE 363?", StudentRequest, **QUICK)
    assert r.intent == "check_seats", r
    return f"{r.intent}, {r.course}, repairs {m.repairs_used}"


def arabic(m):
    r = m.ask_json("كم معدلي لو جبت B في MATH 208؟", StudentRequest, **QUICK)
    assert r.intent == "calculate_gpa", r
    return f"{r.intent}, {r.course}"


def temperature(m):
    return m.ask("One word: a colour.", temperature=1.0, **QUICK)


def tools(m, report):
    """The tool call, then its result sent back. The second needs the first, so they stay in order."""
    history = [{"role": "user", "content": "How many seats are open in SWE 363? Use the tool."}]
    offered = [m.tool(check_seats, SeatArgs)]
    state = {}

    def call(m):
        msg = state["msg"] = m.chat(history, tools=offered, effort="medium", **QUICK)
        assert msg.tool_calls, "no tool call: " + str(msg.content)
        return msg.tool_calls[0].function.name + " " + msg.tool_calls[0].function.arguments

    def back(m):
        msg = state["msg"]
        assert msg.tool_calls, "skipped, there was no tool call"
        h = history + [m.assistant_turn(msg)]
        for c in msg.tool_calls:
            h.append(m.tool_result(c, check_seats(**json.loads(c.function.arguments))))
        answer = m.chat(h, tools=offered, effort="medium", **QUICK).content
        assert "2" in (answer or "") or "two" in (answer or "").lower(), answer
        return answer
    report("tool call", call, m)
    report("tool result sent back", back, m)


def run(provider):
    """All checks for one provider. Checks that do not need each other run at the same time."""
    out, used = {}, []

    def report(name, fn, m=None):
        start = time.time()
        try:
            m = m or client(provider)
            if m not in used:
                used.append(m)
            out[name] = "✅ " + str(fn(m)).replace("\n", " ").replace("|", "/")[:90]
        except Exception as e:  # a failed check is a result, not a crash
            out[name] = "❌ " + type(e).__name__ + ": " + str(e).replace("\n", " ").replace("|", "/")[:160]
        out[name] += f" ({time.time() - start:.1f} s)"
        print(f"{provider:8} {name:24} {out[name]}", flush=True)

    with ThreadPoolExecutor(max_workers=3) as pool:
        jobs = [pool.submit(report, "text", text), pool.submit(report, "typed output", typed),
                pool.submit(report, "Arabic message", arabic), pool.submit(tools, client(provider), report)]
        if PROVIDERS[provider]["temperature"]:
            jobs.append(pool.submit(report, "temperature accepted", temperature))
        else:
            out["temperature accepted"] = "– not used by this model (by design)"
        for j in jobs:
            j.result()
    res = {k: out[k] for k in STEPS if k in out}
    u = [m.usage for m in used]
    res["usage"] = f"{sum(x.calls for x in u)} calls · {sum(x.tokens_in for x in u):,} tokens in · {sum(x.tokens_out for x in u):,} tokens out"
    if any(m.paid for m in used):
        res["key"] = "⚠️ the free key did not work for at least one check, the PAID key answered"
    return PROVIDERS[provider]["model"], res


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    asked = sys.argv[1:]
    names = asked or [p for p in PROVIDERS if p != "local" and find_key(PROVIDERS[p]["key"])]
    if not names:
        print("No keys found. Copy .env.example to .env and paste your keys there.")
        return 1
    lines = ["# Model check", "", f"Run {datetime.datetime.now():%d %b %Y, %H:%M} with `python tools/check_models.py`.", ""]
    bad = False
    # Providers do not depend on each other, so they run side by side. Inside one provider the order stays.
    with ThreadPoolExecutor(max_workers=len(names)) as pool:
        results = list(pool.map(run, names))
    for p, (model, res) in zip(names, results):
        lines += [f"## {p} · `{model}`", "", "| Check | Result |", "|---|---|"]
        for k, v in res.items():
            lines.append(f"| {k} | {v} |")
            bad |= v.startswith("❌")
        lines.append("")
    if "google" in names or "gemma" in names:
        try:
            v = LLM("google", verbose=False).embed(["GPA", "course load"])
            msg = f"✅ {len(v)} vectors of {len(v[0])} numbers"
        except Exception as e:
            msg, bad = f"❌ {type(e).__name__}: {str(e)[:160]}", True
        print("google   embeddings              ", msg)
        lines += ["## Embeddings", "", msg, ""]
    open(os.path.join(ROOT, "content", "model-check.md"), "w", encoding="utf-8", newline="\n").write("\n".join(lines))
    print("\nWrote content/model-check.md")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
