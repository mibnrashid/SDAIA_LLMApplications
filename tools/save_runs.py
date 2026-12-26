"""save_runs.py: real runs that the labs show without using a student's requests.

    python tools/save_runs.py typed_30

Writes labs/saved/<name>.json. Uses the forms and prompts of the lab itself.
"""
import json
import os
import sys
import time
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(ROOT, 'labs'), os.path.join(ROOT, 'tools')]
from llm import LLM  # noqa: E402


def cells(lab, *starts):
    """Run the solved cells of a lab that contain one of these texts, and return their names."""
    import importlib
    space = {}
    for c in importlib.import_module('nb.lab' + lab).CELLS:
        if c.kind == 'code' and any(s in c.src for s in starts):
            space.setdefault('src', []).append(c.source(True))
    return space['src']


def lines(path):
    return [json.loads(x) for x in open(os.path.join(ROOT, path), encoding='utf-8')]


def save(name, data):
    path = os.path.join(ROOT, 'labs', 'saved', name + '.json')
    os.makedirs(os.path.dirname(path), exist_ok=True)
    json.dump(data, open(path, 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, indent=1)
    print('wrote', path)


def typed_30():
    from typing import Literal, Optional
    from pydantic import BaseModel, Field, ValidationError
    space = dict(BaseModel=BaseModel, Field=Field, Literal=Literal, Optional=Optional, ValidationError=ValidationError)
    form, better = cells('1b', 'class StudentRequest', 'class BetterRequest')
    exec(form.split('def try_form')[0], space)
    exec(better.split('correct_2')[0], space)
    system = 'Fill in the form for one student message. Use only what the message says.'
    msgs, runs = lines('data/kfupm/messages.jsonl'), {}

    def one(form, m):
        c = LLM('google', verbose=False, max_wait=20)
        try:
            return m['id'], c.ask_json(m['text'], form, system=system).model_dump()
        except Exception as e:
            print(m['id'], e)
            return m['id'], None
    with ThreadPoolExecutor(5) as ex:
        for name, form in (('first description', space['StudentRequest']), ('better description', space['BetterRequest'])):
            runs[name] = dict(ex.map(lambda m: one(form, m), msgs))
            for i in [i for i, got in runs[name].items() if got is None]:       # a busy server is not a wrong answer
                time.sleep(5)
                runs[name][i] = one(form, next(m for m in msgs if m['id'] == i))[1]
    save('typed_30', dict(when=time.strftime('%Y-%m-%d'), model='gemini-3.5-flash-lite', runs=runs))
    truth = {m['id']: m for m in msgs}
    for name, run in runs.items():
        bad = [(i, f, g[f], truth[i][f]) for i, g in run.items() if g for f in ('intent', 'course', 'credits', 'language') if g[f] != truth[i][f]]
        print(name, 'valid', sum(bool(g) for g in run.values()), 'wrong messages', len({b[0] for b in bad}), bad)


def sections():
    """The 43 numbered sections of the rule files, with title, date and an outdated mark."""
    import re
    out, folder = [], os.path.join(ROOT, 'data', 'kfupm', 'rules')
    for name in sorted(os.listdir(folder)):
        text = open(os.path.join(folder, name), encoding='utf-8').read()
        head, body = text.split('---', 2)[1:]
        old = re.search(r'outdated_sections: \[(.*?)\]', head)
        old = [x.strip() for x in old.group(1).split(',')] if old else []
        for part in body.split('\n## ')[1:]:
            first, rest = part.split('\n', 1)
            id, title = first.split(' · ')
            out.append(dict(id=id, title=title, text=rest.strip(), outdated=id in old))
    return out


def rule_vectors():
    """One vector per section, rounded to 5 decimals. The labs load this file, so students embed only questions."""
    S = sections()
    llm = LLM('google', verbose=False)
    texts = [f"{s['title']}. {s['text']}" for s in S]
    vectors = llm.embed(texts)
    save_compact('rule_vectors', dict(model='gemini-embedding-001', when=time.strftime('%Y-%m-%d'), texts='title. text',
                                      size=len(vectors[0]), vectors={s['id']: [round(x, 5) for x in v] for s, v in zip(S, vectors)}))
    Q = lines('data/kfupm/golden_questions.jsonl')
    save_compact('question_vectors', dict(model='gemini-embedding-001', when=time.strftime('%Y-%m-%d'),
                                          vectors={q['id']: [round(x, 5) for x in v] for q, v in zip(Q, llm.embed([q['question'] for q in Q]))}))


def save_compact(name, data):
    path = os.path.join(ROOT, 'labs', 'saved', name + '.json')
    json.dump(data, open(path, 'w', encoding='utf-8', newline='\n'), separators=(',', ':'))
    print('wrote', path, f'{os.path.getsize(path) / 1e6:.1f} MB')


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    for name in sys.argv[1:]:
        globals()[name]()
