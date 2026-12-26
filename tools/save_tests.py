"""save_tests.py: runs all test cases of Lab 4A for real against three versions of the adviser.

    python tools/save_tests.py               3 versions, 3 runs each: about 1,200 requests, 5 minutes on the paid key
    python tools/save_tests.py warm          only this version, the others are kept
    python tools/save_tests.py --score       no requests: check the saved answers again (after a change in a check)

Writes labs/saved/test_runs.json, used by Lab 4A, the slides of Day 4 and visuals/before-after.html.
"""
import json
import os
import sys
import time
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
sys.path.insert(0, 'labs')
sys.stdout.reconfigure(encoding='utf-8')
from agent import make_tools, run_agent  # noqa: E402
from llm import LLM  # noqa: E402
from rules import Rules  # noqa: E402
from testing import load_cases, problems  # noqa: E402

PATH = 'labs/saved/test_runs.json'
saved = json.load(open(PATH, encoding='utf-8'))
CASES = load_cases()


def one(job):
    version, case = job
    v, llm = saved['versions'][version], LLM('google', verbose=False)
    rules = Rules(llm)
    tools = make_tools(rules)
    tools['search_rules']['run'] = lambda question: [
        dict(id=s['id'], title=s['title'], text=s['text']) for s in rules.search(question, k=v['search'])]
    r = run_agent(llm, case['question'], tools, system=v['system'])
    return dict(answer=r['answer'], tools=[s['tool'] for s in r['steps']], **{k: r[k] for k in ('calls', 'tokens_in', 'tokens_out', 'seconds')})


if __name__ == '__main__':
    if '--score' not in sys.argv:
        names = [a for a in sys.argv[1:] if a in saved['versions']] or list(saved['versions'])
        for name in names:
            saved['runs'] = [r for r in saved['runs'] if r['version'] != name]
            for n in (1, 2, 3):
                with ThreadPoolExecutor(8) as ex:
                    answers = list(ex.map(one, [(name, c) for c in CASES]))
                saved['runs'].append(dict(version=name, run=n, answers={c['id']: a for c, a in zip(CASES, answers)}))
        saved['made'] = time.strftime('%Y-%m-%d')
        json.dump(saved, open(PATH, 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, indent=0)
    for r in saved['runs']:
        bad = {c['id']: problems(c, r['answers'][c['id']]['answer'], r['answers'][c['id']]['tools']) for c in CASES}
        print(r['version'], r['run'], sum(not b for b in bad.values()), 'of', len(CASES), {i: b for i, b in bad.items() if b})
