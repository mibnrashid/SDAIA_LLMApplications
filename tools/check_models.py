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


def run(provider):
    out, m = {}, LLM(provider, verbose=False)

    def step(name, fn):
        try:
            out[name] = "✅ " + str(fn()).replace("\n", " ").replace("|", "/")[:90]
        except Exception as e:  # a failed check is a result, not a crash
            out[name] = "❌ " + type(e).__name__ + ": " + str(e).replace("\n", " ").replace("|", "/")[:160]

    step("text", lambda: m.ask("Reply with exactly: ready") or 1 / 0)

    def typed():
        r = m.ask_json("Is there any seat left in SWE 363?", StudentRequest)
        assert r.intent == "check_seats", r
        return f"{r.intent}, {r.course}, repairs {m.repairs_used}"
    step("typed output", typed)

    def arabic():
        r = m.ask_json("كم معدلي لو جبت B في MATH 208؟", StudentRequest)
        assert r.intent == "calculate_gpa", r
        return f"{r.intent}, {r.course}"
    step("Arabic message", arabic)

    state = {}

    def call():
        state["history"] = [{"role": "user", "content": "How many seats are open in SWE 363? Use the tool."}]
        state["tools"] = [m.tool(check_seats, SeatArgs)]
        msg = m.chat(state["history"], tools=state["tools"], effort="medium")
        assert msg.tool_calls, "no tool call: " + str(msg.content)
        state["msg"] = msg
        return msg.tool_calls[0].function.name + " " + msg.tool_calls[0].function.arguments
    step("tool call", call)

    def back():
        msg = state["msg"]
        h = state["history"] + [m.assistant_turn(msg)]
        for c in msg.tool_calls:
            h.append(m.tool_result(c, check_seats(**json.loads(c.function.arguments))))
        answer = m.chat(h, tools=state["tools"], effort="medium").content
        assert "2" in (answer or "") or "two" in (answer or "").lower(), answer
        return answer
    step("tool result sent back", back)

    if m.cfg["temperature"]:
        step("temperature accepted", lambda: m.ask("One word: a colour.", temperature=1.0))
    else:
        out["temperature accepted"] = "– not used by this model (by design)"
    out["usage"] = str(m.usage)
    return m.model, out


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    asked = sys.argv[1:]
    names = asked or [p for p in PROVIDERS if p != "local" and find_key(PROVIDERS[p]["key"])]
    if not names:
        print("No keys found. Copy .env.example to .env and paste your keys there.")
        return 1
    lines = ["# Model check", "", f"Run {datetime.datetime.now():%d %b %Y, %H:%M} with `python tools/check_models.py`.", ""]
    bad = False
    for p in names:
        model, res = run(p)
        lines += [f"## {p} · `{model}`", "", "| Check | Result |", "|---|---|"]
        for k, v in res.items():
            print(f"{p:8} {k:24} {v}")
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
