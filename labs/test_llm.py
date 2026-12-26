"""Tests for llm.py against a small fake server. No key and no internet needed.

    python -m pytest labs/test_llm.py -q
"""
import json
import os
import sys
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from typing import Literal, Optional

import pytest
from pydantic import BaseModel, Field

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import llm as L  # noqa: E402


class Request(BaseModel):
    intent: Literal["rules", "gpa", "seats"]
    course: Optional[str] = Field(None, pattern=r"^[A-Z]{2,4} \d{3}$")
    credits: Optional[int] = Field(None, ge=0, le=25)


class Fake(BaseHTTPRequestHandler):
    plan, seen = [], []

    def log_message(self, *a):
        pass

    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        Fake.seen.append(body)
        step = Fake.plan.pop(0) if Fake.plan else "ok"
        if isinstance(step, (int, tuple)):
            status, text = step if isinstance(step, tuple) else (step, "planned")
            self.send_response(status)
            if isinstance(step, int):
                self.send_header("retry-after", "0")
            self.end_headers()
            self.wfile.write(json.dumps([{"error": {"message": text}}]).encode())  # in a list, as Google does it
            return
        msg = step if isinstance(step, dict) else {"role": "assistant", "content": step}
        out = {"id": "x", "object": "chat.completion", "created": 0, "model": body["model"],
               "choices": [{"index": 0, "finish_reason": "stop", "message": msg}],
               "usage": {"prompt_tokens": 10, "completion_tokens": 5, "total_tokens": 15}}
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(out).encode())


@pytest.fixture(scope="module")
def url():
    server = HTTPServer(("127.0.0.1", 0), Fake)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{server.server_port}/v1"
    server.shutdown()


@pytest.fixture
def make(url):
    def build(provider, *plan):
        Fake.plan, Fake.seen = list(plan), []
        return L.LLM(provider, base_url=url, api_key="test", verbose=False)
    return build


@pytest.mark.parametrize("provider", list(L.PROVIDERS))
def test_same_shape_everywhere(make, provider):
    m = make(provider, "hello", '{"intent":"gpa","course":"MATH 208","credits":null}')
    assert m.ask("hi") == "hello"
    r = m.ask_json("what is my gpa", Request)
    assert (r.intent, r.course) == ("gpa", "MATH 208")
    assert m.usage.calls == 2 and m.usage.tokens_in == 20


def test_temperature_only_where_it_works(make):
    make("google", "a").ask("x", temperature=0.9)
    assert "temperature" not in Fake.seen[0]
    make("claude", "a").ask("x", temperature=0.2)
    assert "temperature" not in Fake.seen[0]
    make("gemma", "a").ask("x", temperature=0.9)
    assert Fake.seen[0]["temperature"] == 0.9


def test_effort_words(make):
    make("google", "a").ask("x", effort="minimal")
    assert Fake.seen[0]["reasoning_effort"] == "minimal"
    make("groq", "a").ask("x", effort="minimal")
    assert Fake.seen[0]["reasoning_effort"] == "low"
    make("claude", "a").ask("x", effort="high")
    assert "reasoning_effort" not in Fake.seen[0]


def test_gemma_answers_without_its_notes(make):
    gemma = make("gemma", "<thought>* Jeddah is by the sea.\nFinal choice: Coral.</thought>Coral", "ok")
    assert gemma.ask("a name") == "Coral"
    assert Fake.seen[-1]["reasoning_effort"] == "none"
    gemma.ask("a hard question", effort="high")
    assert "reasoning_effort" not in Fake.seen[-1]


def test_schema_goes_where_the_provider_wants_it(make):
    good = '{"intent":"rules","course":null,"credits":19}'
    make("groq", good).ask_json("x", Request)
    sent = Fake.seen[0]["response_format"]["json_schema"]
    assert sent["strict"] and sent["schema"]["additionalProperties"] is False
    assert set(sent["schema"]["required"]) == {"intent", "course", "credits"}
    assert "pattern" not in json.dumps(sent["schema"])
    make("gemma", "Sure!\n```json\n" + good + "\n```").ask_json("x", Request)
    assert "response_format" not in Fake.seen[0] and "additionalProperties" in Fake.seen[0]["messages"][0]["content"]


def test_a_field_named_title_survives():
    class Petition(BaseModel):
        title: str
        format: str
    assert set(L.strict_schema(Petition)["properties"]) == {"title", "format"}


def test_repair_shows_the_model_its_error(make):
    m = make("google", '{"intent":"gpa","course":"math208","credits":3}', '{"intent":"gpa","course":"MATH 208","credits":3}')
    assert m.ask_json("x", Request).course == "MATH 208"
    assert m.repairs_used == 1 and "course" in Fake.seen[1]["messages"][-1]["content"]


def test_gives_up_after_the_cap(make):
    m = make("google", "no", "no", "no")
    with pytest.raises(L.InvalidOutput) as e:
        m.ask_json("x", Request)
    assert e.value.raw == "no" and len(Fake.seen) == 3


def test_retries_429_and_500_but_not_400(make):
    assert make("google", 429, 503, "ok").ask("x") == "ok"
    assert len(Fake.seen) == 3
    m = make("google", 400, "ok")
    with pytest.raises(Exception):
        m.ask("x")
    assert len(Fake.seen) == 1


def test_one_key_waits_for_the_next_minute(make, monkeypatch):
    waits = []
    monkeypatch.setattr(L.time, "sleep", waits.append)
    busy = (429, "Generate content requests per minute limit exceeded. Please retry in 31.5s.")
    m = make("google", busy, (429, "per minute, Please retry in 55.3ms."), 429, 429, 429, 429, "at last")
    assert m.ask("hi") == "at last"
    assert waits[0] == 32.5 and waits[1] == 4


def test_the_daily_limit_is_said_in_plain_words(make, monkeypatch):
    monkeypatch.setattr(L.time, "sleep", lambda s: pytest.fail("waiting does not help here"))
    with pytest.raises(L.LimitReached, match="used up"):
        make("google", (429, "quotaId: GenerateRequestsPerDayPerProjectPerModel-FreeTier")).ask("hi")


def test_the_daily_limit_in_googles_own_words(make, monkeypatch):
    monkeypatch.setattr(L.time, "sleep", lambda s: pytest.fail("waiting does not help here"))
    text = ("You exceeded your current quota. Quota exceeded for metric: generate_content_free_tier_requests, limit: 500, "
            "description: Generate content requests per day limit exceeded on Free Tier. Please retry in 10h29m13.7s.")
    with pytest.raises(L.LimitReached, match="used up"):
        make("google", (429, text)).ask("hi")


def test_tool_turn_keeps_the_hidden_signature(make):
    call = {"id": "c1", "type": "function", "function": {"name": "check_seats", "arguments": '{"course":"SWE 363"}'},
            "extra_content": {"google": {"thought_signature": "abc"}}}
    m = make("google", {"role": "assistant", "content": None, "tool_calls": [call]})
    msg = m.chat([{"role": "user", "content": "x"}], tools=[])
    turn = m.assistant_turn(msg)
    assert turn["tool_calls"][0]["extra_content"]["google"]["thought_signature"] == "abc"
    assert m.tool_result(msg.tool_calls[0], {"seats": 2})["tool_call_id"] == "c1"


def two_keys(url, monkeypatch, *plan):
    monkeypatch.setenv("GEMINI_API_KEY", "free")
    monkeypatch.setenv("GEMINI_API_KEY_PAID", "paid")
    Fake.plan, Fake.seen = list(plan), []
    return L.LLM("google", base_url=url, verbose=False)


def test_free_key_first_then_paid(url, monkeypatch):
    m = two_keys(url, monkeypatch, "ok")
    assert m.ask("x") == "ok" and m.client.api_key == "free" and not m.paid
    m = two_keys(url, monkeypatch, 403, "ok")
    assert m.ask("x") == "ok" and m.client.api_key == "paid" and m.paid
    m = two_keys(url, monkeypatch, 429, 429, 429, 429, 429, "ok")
    assert m.ask("x") == "ok" and m.client.api_key == "paid"


def test_threads_share_one_client_when_the_key_changes(url, monkeypatch):
    m = two_keys(url, monkeypatch, "ok")
    free = m.client
    m._next_key("limit reached")                      # another thread moved on
    paid, first = m.client, []

    class Late:                                       # this thread still held the old client
        class chat:
            class completions:
                @staticmethod
                def create(**args):
                    first.append(1)
                    m.client = paid
                    Fake.plan = [429]
                    return free.with_options(max_retries=0).chat.completions.create(**args)
    m.client = Late
    assert m.ask("x") == "ok" and first == [1] and m.client is paid


def test_a_bad_request_never_moves_to_the_paid_key(url, monkeypatch):
    m = two_keys(url, monkeypatch, 400)
    with pytest.raises(Exception):
        m.ask("x")
    assert m.client.api_key == "free" and not m.paid


def test_missing_key_message(monkeypatch, tmp_path):
    monkeypatch.chdir(tmp_path)
    monkeypatch.delenv("GROQ_API_KEY", raising=False)
    with pytest.raises(RuntimeError, match="GROQ_API_KEY"):
        L.LLM("groq")
