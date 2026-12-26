"""visual_data4.py: the saved test runs of Lab 4A, made small for visuals/before-after.html.

    python tools/visual_data4.py      writes visuals/data/day4.js from labs/saved/test_runs.json (no requests)
"""
import json
import os
import re
import sys

os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, 'labs')
from testing import load_cases, problems  # noqa: E402

ALL = json.load(open('labs/saved/test_runs.json', encoding='utf-8'))
VERSIONS = ['first', 'clear', 'warm']


def short(answer):
    text = re.sub(r'\s+', ' ', answer.replace('**', '')).strip()
    return text if len(text) < 262 else text[:260].rsplit(' ', 1)[0] + ' ...'


out = []
for case in load_cases():
    row = dict(id=case['id'], group=case['group'], q=case['question'], v={})
    for name in VERSIONS:
        runs = [r['answers'][case['id']] for r in ALL['runs'] if r['version'] == name]
        wrong = [problems(case, r['answer'], r['tools']) for r in runs]
        shown = next((i for i, w in enumerate(wrong) if w), 0)          # a failed run if there is one
        row['v'][name] = [sum(not w for w in wrong), short(runs[shown]['answer']), '; '.join(wrong[shown])]
    out.append(row)

# the attacks of tools/save_attacks.py: how often each worked, and one real answer
RUNS = json.load(open('labs/saved/attack_runs.json', encoding='utf-8'))
attacks = []
for a in RUNS['attacks']:
    row = dict(name=a['name'], q=a['question'], sign=a['sign'], exit=0, r={})
    for how in ['nothing', 'marks', 'only our pages', 'login check']:
        runs = [r for r in RUNS['runs'] if r['attack'] == a['name'] and r['protection'] == how]
        hit = [r for r in runs if r['worked']]
        row['r'][how] = [len(hit), short((hit or runs)[0]['answer'])]
        if how == 'nothing':
            row['exit'] = sum(bool(r['stopped_at_exit']) for r in hit)
    attacks.append(row)

open('visuals/data/day4.js', 'w', encoding='utf-8', newline='\n').write(
    f'/* made by tools/visual_data4.py from real runs, {ALL["made"]} */\nvar DAY4 = ' + json.dumps(out, ensure_ascii=False)
    + ';\nvar ATTACKS4 = ' + json.dumps(attacks, ensure_ascii=False) + ';\n')
for name in VERSIONS:
    print(name, sum(r['v'][name][0] for r in out), 'of', 3 * len(out))
