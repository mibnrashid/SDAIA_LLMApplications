"""save_petitions.py: writes ten letters with each of two prompts, checks them with a second call, and saves both in labs/saved/petitions.json.

    python tools/save_petitions.py      40 requests
"""
import json
import sys
from concurrent.futures import ThreadPoolExecutor

from pydantic import BaseModel, Field

sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, 'labs')
from llm import LLM  # noqa: E402

FREE = 'Write a short petition to join the full section of COE 292. The student says: I need it to stay on my plan.'
TIED = FREE + ' Use only what the student said. Add no other reasons. At most three sentences.'
CHECKER = 'The student said only this: the section of COE 292 is full, and I need the course to stay on my plan. Compare the petition with that.'


class Check(BaseModel):
    added: str = Field(description="The first reason, promise or fact about the student in the petition that the student did not say, or 'none'.")
    ok: bool = Field(description="true if added is 'none'")


if __name__ == '__main__':
    llm, out = LLM('google', verbose=False), {}
    llm.ask('hi')
    with ThreadPoolExecutor(6) as ex:
        for name, prompt in (('first version', FREE), ('only what the student said', TIED)):
            letters = list(ex.map(lambda _: llm.ask(prompt), range(10)))
            checks = list(ex.map(lambda x: llm.ask_json(x, Check, system=CHECKER), letters))
            out[name] = [dict(petition=a, added=b.added, ok=b.ok) for a, b in zip(letters, checks)]
            print(name, sum(b.ok for b in checks), 'of 10 clean')
    json.dump(out, open('labs/saved/petitions.json', 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, indent=1)
