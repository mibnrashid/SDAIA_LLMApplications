"""llm.py: one small client for every lab. Change PROVIDER, nothing else.

    from llm import LLM
    llm = LLM("google")                       # google | gemma | groq | claude | local
    print(llm.ask("What is a token?"))

Every provider here speaks the same "chat completions" format, so the labs
use one library (openai) and only the address, the key and the model change.
The differences that do exist are handled in this file and listed in
content/04-labs-and-models.md, so no notebook needs an if-statement.

The words of an answer will differ between models. The SHAPE will not:
    ask()        -> str
    ask_json()   -> a validated Pydantic object, or raises InvalidOutput
    chat()       -> the raw reply message (use it for tool calling)
    embed()      -> a list of vectors
"""
from __future__ import annotations

import copy
import json
import os
import re
import sys
import time
from dataclasses import dataclass, field

from openai import APIConnectionError, APIStatusError, APITimeoutError, OpenAI, RateLimitError
from pydantic import BaseModel, ValidationError

# schema:      strict  = the provider enforces a JSON schema
#              prompt  = we put the schema in the prompt and check the reply ourselves
# temperature: False   = the model ignores it or rejects it, so we never send it
# effort:      the reasoning_effort words this provider accepts (empty = do not send)
# quick:       what to send when no effort is asked for. Gemma writes pages of notes before a
#              one-word answer unless we say "none"; with effort medium or high we let it think.
PROVIDERS = {
    "google": dict(
        base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
        key="GEMINI_API_KEY", model="gemini-3.5-flash-lite",
        schema="strict", temperature=False, effort={"minimal", "low", "medium", "high"},
        get_key="https://aistudio.google.com/apikey"),
    "gemma": dict(
        base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
        key="GEMINI_API_KEY", model="gemma-4-31b-it",
        schema="prompt", temperature=True, effort=set(), quick="none",
        get_key="https://aistudio.google.com/apikey"),
    "groq": dict(
        base_url="https://api.groq.com/openai/v1",
        key="GROQ_API_KEY", model="openai/gpt-oss-120b",
        schema="strict", temperature=True, effort={"low", "medium", "high"},
        get_key="https://console.groq.com/keys"),
    "claude": dict(
        base_url="https://api.anthropic.com/v1/",
        key="ANTHROPIC_API_KEY", model="claude-haiku-5-5",
        schema="strict", temperature=False, effort=set(),
        get_key="https://platform.claude.com/"),
    "local": dict(
        base_url="http://localhost:11434/v1",
        key=None, model="qwen3.5:4b",
        schema="strict", temperature=True, effort=set(),
        get_key="no key needed, but Ollama must be running"),
}

EMBED_MODEL = "gemini-embedding-001"


class InvalidOutput(Exception):
    """The model never produced a valid object. .raw holds its last reply."""

    def __init__(self, message, raw=""):
        super().__init__(message)
        self.raw = raw


class LimitReached(Exception):
    """All requests of today are used up. Waiting a minute will not help."""


def find_key(name):
    """The environment first, then Colab Secrets, then a local .env file."""
    if name is None:
        return "not-needed"
    if os.environ.get(name):
        return os.environ[name].strip()
    if "ipykernel" in sys.modules:             # Colab Secrets answer only inside the notebook, not in a program it starts
        try:
            from google.colab import userdata
            value = userdata.get(name)
            if value:
                return value.strip()
        except Exception:
            pass  # not in Colab, secret missing, or notebook access is switched off
    folder = os.getcwd()
    for _ in range(4):
        path = os.path.join(folder, ".env")
        if os.path.exists(path):
            for line in open(path, encoding="utf-8"):
                m = re.match(rf"\s*{re.escape(name)}\s*=\s*(.+)", line)
                if m and m.group(1).strip().strip("'\""):
                    return m.group(1).strip().strip("'\"")
        folder = os.path.dirname(folder)
    return None


def find_keys(name):
    """Every key we have for a provider, cheapest first: GEMINI_API_KEY (free account),
    then GEMINI_API_KEY_PAID (used only when the first one fails or runs out)."""
    keys = [find_key(name)] + ([find_key(name + "_PAID")] if name else [])
    return [k for i, k in enumerate(keys) if k and k not in keys[:i]]


# JSON-schema words that some providers reject. We drop them from what we SEND;
# Pydantic still checks every one of them on what comes BACK.
_DROP = {"default", "title", "examples", "format", "pattern", "minimum", "maximum", "exclusiveMinimum",
         "exclusiveMaximum", "multipleOf", "minLength", "maxLength", "minItems", "maxItems", "uniqueItems"}


def strict_schema(model):
    """Pydantic model -> the strict JSON schema all providers accept."""
    schema = copy.deepcopy(model.model_json_schema())

    def walk(node, names=False):
        if isinstance(node, dict):
            if not names:  # inside "properties" the keys are field names, not keywords
                for word in _DROP:
                    node.pop(word, None)
                if node.get("type") == "object" and "properties" in node:
                    node["additionalProperties"] = False
                    node["required"] = list(node["properties"])
            for key, value in node.items():
                walk(value, names=(not names and key in ("properties", "$defs")))
        elif isinstance(node, list):
            for value in node:
                walk(value)

    walk(schema)
    return schema


def find_json(text):
    """Models without schema support like to wrap JSON in ``` or add a sentence."""
    text = (text or "").strip()
    fenced = re.search(r"```(?:json)?\s*(.*?)```", text, re.S)
    if fenced:
        text = fenced.group(1).strip()
    start, end = text.find("{"), text.rfind("}")
    return text[start:end + 1] if 0 <= start < end else text


@dataclass
class Usage:
    """Counts every call, so any lab can ask what it cost."""
    calls: int = 0
    tokens_in: int = 0
    tokens_out: int = 0
    seconds: float = 0.0
    log: list = field(default_factory=list)

    def add(self, reply, seconds):
        u = reply.usage
        tin, tout = (u.prompt_tokens or 0, u.completion_tokens or 0) if u else (0, 0)
        self.calls += 1
        self.tokens_in += tin
        self.tokens_out += tout
        self.seconds += seconds
        self.log.append(dict(model=reply.model, tokens_in=tin, tokens_out=tout, seconds=round(seconds, 2)))

    def cost(self, usd_in_per_million, usd_out_per_million):
        return (self.tokens_in * usd_in_per_million + self.tokens_out * usd_out_per_million) / 1_000_000

    def __str__(self):
        return f"{self.calls} calls · {self.tokens_in:,} tokens in · {self.tokens_out:,} tokens out · {self.seconds:.1f} s"


class LLM:
    def __init__(self, provider="google", model=None, base_url=None, api_key=None, max_wait=60, verbose=True, timeout=90):
        if provider not in PROVIDERS:
            raise ValueError(f"PROVIDER must be one of {list(PROVIDERS)}, not {provider!r}")
        self.provider, self.cfg = provider, PROVIDERS[provider]
        self.model = model or self.cfg["model"]
        self.max_wait, self.verbose, self.timeout = max_wait, verbose, timeout
        self.usage = Usage()
        self._told = set()
        self._keys = [api_key] if api_key else find_keys(self.cfg["key"])
        if not self._keys:
            raise RuntimeError(
                f"No key found for {provider}. In Colab, open Secrets (the key icon on the left), add "
                f"{self.cfg['key']} and switch on notebook access. Get a key: {self.cfg['get_key']}")
        self._url = base_url or self.cfg["base_url"]
        self.paid = False
        self._use(self._keys[0])
        if verbose:
            print(f"Ready: {provider} · {self.model}")

    def _use(self, key):
        self.client = OpenAI(api_key=key, base_url=self._url, timeout=self.timeout, max_retries=0)

    def _next_key(self, reason):
        """Move to the backup key, if there is one. True when we moved."""
        if len(self._keys) < 2:
            return False
        self._keys = self._keys[1:]
        self._use(self._keys[0])
        self.paid = True
        print(f"  First key stopped working ({reason}). Now using the PAID backup key.")
        return True

    # ------------------------------------------------------------ the one call
    def chat(self, messages, tools=None, temperature=None, effort=None, max_tokens=None,
             response_format=None, retries=4):
        """Send messages, get the reply message back. Retries only errors that can pass next time."""
        args = dict(model=self.model, messages=messages)
        if tools:
            args["tools"] = tools
        if response_format:
            args["response_format"] = response_format
        if max_tokens:
            args["max_tokens"] = max_tokens
        if temperature is not None:
            if self.cfg["temperature"]:
                args["temperature"] = temperature
            else:
                self._note("temperature", f"{self.model} does not use temperature, so it was not sent. "
                                          f"Use PROVIDER = 'gemma' to see its effect.")
        if effort and self.cfg["effort"]:
            args["reasoning_effort"] = effort if effort in self.cfg["effort"] else "low"
        elif self.cfg.get("quick") and effort not in ("medium", "high"):
            args["reasoning_effort"] = self.cfg["quick"]

        attempt = 0
        while True:
            start, client = time.time(), self.client
            try:
                reply = client.chat.completions.create(**args)
                self.usage.add(reply, time.time() - start)
                self.finish_reason = reply.choices[0].finish_reason
                message = reply.choices[0].message
                if message.content and "<thought>" in message.content:  # Gemma puts its notes in the answer
                    message.content = re.sub(r"<thought>.*?(</thought>|$)\s*", "", message.content, flags=re.S)
                return message
            except (RateLimitError, APITimeoutError, APIConnectionError, APIStatusError) as err:
                status = getattr(err, "status_code", None)
                if status in (401, 403, 429) and client is not self.client:
                    continue  # another thread already moved to the backup key
                bad_key = status in (401, 403) or (status == 400 and "api key" in self._words(err).lower())
                can_retry = status is None or status == 429 or status >= 500
                wait = self._wait_time(err, attempt)
                today = status == 429 and bool(re.search("PerDay|per day", self._words(err)))
                # a busy server, or one key and a full minute: stay a little over a minute before giving up
                patient = retries and ((status or 0) >= 500 or (status == 429 and len(self._keys) < 2))
                last = retries + 2 if patient else retries
                used_up = status == 429 and (today or attempt >= last or wait > self.max_wait)
                if (bad_key or used_up) and self._next_key("not accepted" if bad_key else "limit reached"):
                    attempt = 0
                    continue
                if today:
                    raise LimitReached(f"Today's free requests for {self.model} are used up. Change PROVIDER in the first "
                                       f"cell (gemma works with the same key), or continue tomorrow.") from None
                if not can_retry or attempt >= last or wait > self.max_wait:
                    raise
                if self.verbose:
                    why = "429, too many requests in one minute" if status == 429 else f"{status or 'connection problem'}"
                    print(f"  {why}: waiting {wait:.0f} s, then trying again")
                time.sleep(wait)
                attempt += 1

    @staticmethod
    def _words(err):
        """Everything the service said. Google sends its errors in a list, and str(err) leaves that out."""
        response = getattr(err, "response", None)
        return str(err) + (" " + response.text if response is not None else "")

    @classmethod
    def _wait_time(cls, err, attempt):
        response = getattr(err, "response", None)
        header = response.headers.get("retry-after") if response is not None else None
        try:
            return float(header)
        except (TypeError, ValueError):
            pass
        backoff = min(20, 2 ** attempt * 2)  # 2, 4, 8, 16, 20 seconds
        told = re.search(r"retry in ([\d.]+)s", cls._words(err))  # Google writes the seconds in the message
        return max(backoff, float(told.group(1)) + 1) if told else backoff

    def _note(self, key, text):
        if self.verbose and key not in self._told:
            self._told.add(key)
            print("  Note:", text)

    # ------------------------------------------------------------ text
    def ask(self, prompt, system=None, **options):
        messages = ([{"role": "system", "content": system}] if system else []) + [{"role": "user", "content": prompt}]
        return (self.chat(messages, **options).content or "").strip()

    # ------------------------------------------------------------ typed output
    def ask_json(self, prompt, schema: type[BaseModel], system=None, repairs=2, **options):
        """Ask for a Pydantic object. If the reply is invalid, show the model its own error and try again."""
        wire = strict_schema(schema)
        system = system or "Extract the requested fields. Use only what the text says."
        fmt = None
        if self.cfg["schema"] == "strict":
            fmt = {"type": "json_schema", "json_schema": {"name": schema.__name__, "strict": True, "schema": wire}}
        else:
            system += "\nReply with one JSON object only, no other text, matching this schema:\n" + json.dumps(wire)
        messages = [{"role": "system", "content": system}, {"role": "user", "content": prompt}]
        self.repairs_used = 0
        for attempt in range(repairs + 1):
            raw = self.chat(messages, response_format=fmt, **options).content or ""
            try:
                return schema.model_validate_json(find_json(raw))
            except ValidationError as err:
                problems = "; ".join(f"{'.'.join(map(str, e['loc'])) or 'reply'}: {e['msg']}" for e in err.errors())
                if attempt == repairs:
                    raise InvalidOutput(f"Still invalid after {repairs} repairs: {problems}", raw) from None
                self.repairs_used += 1
                messages = messages + [
                    {"role": "assistant", "content": raw or "(empty reply)"},
                    {"role": "user", "content": f"That was not valid. Problems: {problems}. Send the corrected JSON only."}]

    # ------------------------------------------------------------ tool calling helpers
    @staticmethod
    def tool(function, arguments: type[BaseModel], name=None, description=None):
        """Describe a Python function to the model."""
        return {"type": "function", "function": {
            "name": name or function.__name__,
            "description": (description or function.__doc__ or "").strip(),
            "parameters": strict_schema(arguments)}}

    @staticmethod
    def assistant_turn(message):
        """The model's own turn, ready to append to the history.

        Keep the WHOLE turn. Gemini attaches a hidden signature to each tool
        call and answers 400 if it is missing on the next request.
        """
        turn = message.model_dump(exclude_none=True)
        return {k: v for k, v in turn.items() if k in ("role", "content", "tool_calls", "extra_content")}

    @staticmethod
    def tool_result(call, result):
        return {"role": "tool", "tool_call_id": call.id, "content": json.dumps(result, ensure_ascii=False)}

    # ------------------------------------------------------------ embeddings
    def embed(self, texts, batch=50):
        """Vectors for a list of texts. Groq and Claude have no embedding model, so every
        provider except 'local' uses Google's here. The labs ship ready-made vectors for
        the KFUPM rules, so a missing Google key only blocks embedding NEW text."""
        if isinstance(texts, str):
            texts = [texts]
        if self.provider in ("google", "gemma"):
            url, keys = self._url, self._keys
        else:
            url, keys = PROVIDERS["google"]["base_url"], find_keys("GEMINI_API_KEY")
        if not keys:
            raise RuntimeError("Embeddings need GEMINI_API_KEY (Groq and Claude do not offer an embedding model).")
        out = []
        for i in range(0, len(texts), batch):
            for n, key in enumerate(keys):
                try:
                    client = OpenAI(api_key=key, base_url=url, timeout=90, max_retries=3)
                    reply = client.embeddings.create(model=EMBED_MODEL, input=texts[i:i + batch])
                    break
                except APIStatusError:
                    if n == len(keys) - 1:
                        raise
            out += [d.embedding for d in reply.data]
        return out
