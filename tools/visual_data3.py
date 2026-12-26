"""visual_data3.py: the saved agent runs of Lab 3A, made small for visuals/agent-loop.html.

    python tools/visual_data3.py      writes visuals/data/day3.js from labs/saved/agent_traces.json (no requests)
"""
import json
import os

os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ALL = json.load(open('labs/saved/agent_traces.json', encoding='utf-8'))
PICK = [('petition', 'petition, no seat tool', 'check_seats', 'COE 292: seat, rule, petition'),
        ('grades', 'grades, no GPA tool', 'calculate_gpa', 'Grades for a GPA of 3.5'),
        ('course name', None, 'check_seats', 'Seats in Intro to AI')]


def slip(a):
    if 'planned' in a:
        return ', '.join(p['course'] + ' ' + p['grade'] for p in a['planned']) or 'nothing planned: the GPA today'
    return a.get('question') or a.get('reason') or a.get('course')


def result(tool, r):
    if isinstance(r, list):
        return r[0]['id'] + (f' and {len(r) - 1} more' if len(r) > 1 else '')
    if 'error' in r:
        return r['error'].split('. We have')[0] + '. We have: ...' if 'We have' in r['error'] else r['error']
    if 'gpa' in r:
        return str(r['gpa'])
    if 'sections' in r:
        return ', '.join(f"{s['section']}: {s['seats_left']} left" for s in r['sections'])
    return 'draft, not sent'


def small(run):
    return dict(q=run['question'], a=run['answer'].replace('**', '').replace('\n', ' '), tok=run['tokens_in_each_step'],
                steps=[[s['tool'], slip(s['arguments']), result(s['tool'], s['result']), int('error' in s['result'] if isinstance(s['result'], dict) else 0)] for s in run['steps']])


def find(name):
    """The first run where every request asked for one tool, so that steps and requests match."""
    runs = [r for r in ALL['runs'] if r['name'] == name and r['calls'] == len(r['steps']) + 1]
    return small(next((r for r in runs if '**A** in both' in r['answer'] and 'A+' not in r['answer']), runs[0]))


out = [dict(label=label, tool=tool, run=find(a), less=find(b) if b else None) for a, b, tool, label in PICK]
open('visuals/data/day3.js', 'w', encoding='utf-8', newline='\n').write('/* made by tools/visual_data3.py from real runs, ' + ALL['made'] + ' */\nvar DAY3 = ' + json.dumps(out, ensure_ascii=False) + ';\n')
print(len(out), 'runs')
