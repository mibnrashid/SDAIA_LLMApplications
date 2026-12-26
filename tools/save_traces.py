"""save_traces.py: runs the agent of Lab 3A for real and keeps every step in labs/saved/agent_traces.json.

    python tools/save_traces.py                  about 80 requests, one minute
    python tools/save_traces.py grades thanks    only these questions, the other runs are kept

The slides of Day 3 and visuals/agent-loop.html use these traces. Nothing in the file is written by hand.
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

QUESTIONS = {
    'petition': ('I need COE 292 to stay on my plan. Is there a seat? If it is full, tell me the rule and prepare the petition.', 2, {}),
    'course name': ('Any seats in Intro to AI?', 2, {}),
    'grades': ('Which grades do I need in SWE 363 and STAT 319 to reach a GPA of 3.5?', 8, dict(max_steps=10)),
    'two tools': ('Is there a free seat in SWE 363? And what will my GPA be if I get an A in it?', 1, {}),
    'thanks': ('thanks a lot!', 1, {}),
    'five courses': ('Compare the seats of SWE 206, SWE 363, MATH 208, STAT 319 and PHYS 101 and tell me which has the most free seats.', 1, {}),
    'petition, no seat tool': ('I need COE 292 to stay on my plan. Is there a seat? If it is full, tell me the rule and prepare the petition.', 2, dict(without='check_seats')),
    'grades, no GPA tool': ('Which grades do I need in SWE 363 and STAT 319 to reach a GPA of 3.5?', 2, dict(without='calculate_gpa', max_steps=10)),
}


def one(job):
    name, question, options = job
    llm = LLM('google', verbose=False)
    first = len(llm.usage.log)
    options = dict(options)
    tools = make_tools(Rules(llm))
    tools.pop(options.pop('without', None), None)
    out = run_agent(llm, question, tools, **options)
    return dict(name=name, question=question, tokens_in_each_step=[c['tokens_in'] for c in llm.usage.log[first:]],
                **{k: out[k] for k in ('answer', 'stopped', 'calls', 'tokens_in', 'tokens_out', 'seconds', 'steps')})


if __name__ == '__main__':
    ONLY = sys.argv[1:]                                     # names of the questions to run again
    jobs = [(n, q, o) for n, (q, times, o) in QUESTIONS.items() if not ONLY or n in ONLY for _ in range(times)]
    with ThreadPoolExecutor(4) as ex:
        runs = list(ex.map(one, jobs))
    path = 'labs/saved/agent_traces.json'
    if ONLY and os.path.exists(path):                       # keep the other runs as they are
        runs = [r for r in json.load(open(path, encoding='utf-8'))['runs'] if r['name'] not in ONLY] + runs
    json.dump(dict(model='gemini-3.5-flash-lite', made=time.strftime('%Y-%m-%d'), runs=runs), open(path, 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, indent=1)
    for r in runs[-len(jobs):]:
        print(f"\n{r['name']} · {r['calls']} requests · {r['tokens_in']} in · {r['tokens_out']} out · {r['seconds']} s · {r['stopped']} · {r['tokens_in_each_step']}")
        for s in r['steps']:
            print('   ', s['tool'], json.dumps(s['arguments'], ensure_ascii=False)[:150], '->', json.dumps(s['result'], ensure_ascii=False)[:90])
        print('   ', r['answer'].replace('\n', ' '))
