"""run_notebooks.py: runs notebooks from top to bottom with real keys and reports.

    python tools/run_notebooks.py 1A 1B                solved notebooks, provider google
    python tools/run_notebooks.py 1A --free            only the free key, as a student has it
    python tools/run_notebooks.py 1A --save            keep the outputs in the solved notebook
    python tools/run_notebooks.py 1B --provider claude
    python tools/run_notebooks.py R1 --paid            only the paid key, to keep the free one for class
    python tools/run_notebooks.py 1A --unsolved        what a student sees before doing anything

Several labs run at the same time, each in its own empty folder. Course files are
copied from this computer instead of downloaded, and the install lines are skipped.
Every run adds a line to content/lab-runs.csv.
"""
import csv
import os
import re
import shutil
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor

import nbformat
from nbclient import NotebookClient

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'labs'))
from llm import PROVIDERS, find_key  # noqa: E402

FLAGS = [a for a in sys.argv[1:] if a.startswith('--')]
ARGS = [a for a in sys.argv[1:] if not a.startswith('--')]
PROVIDER = ARGS.pop(ARGS.index(next(a for a in ARGS if a in PROVIDERS))) if '--provider' in FLAGS else 'google'


def secrets():
    names = {c['key'] for c in PROVIDERS.values() if c['key']} | {'GEMINI_API_KEY_PAID'}
    return {n: find_key(n) for n in names if find_key(n)}


def run(lab):
    kind = 'unsolved' if '--unsolved' in FLAGS else 'solved'
    path = os.path.join(ROOT, 'notebooks', f'Lab_{lab}_{kind}.ipynb')
    nb = nbformat.read(path, as_version=4)
    work = tempfile.mkdtemp(prefix=f'lab{lab}-')
    shutil.copy(os.path.join(ROOT, 'labs', 'llm.py'), work)
    original = [c.source for c in nb.cells]
    for c in nb.cells:
        if c.cell_type == 'code':
            for p in re.findall(r'^    "((?:data|labs)/[^"]+)",$', c.source, re.M):
                os.makedirs(os.path.join(work, os.path.dirname(p)), exist_ok=True)
                shutil.copy(os.path.join(ROOT, p), os.path.join(work, p))
            c.source = re.sub(r'^(\s*)[!%](pip|wget).*$', r'\1pass', c.source, flags=re.M)
            c.source = re.sub(r'^PROVIDER = "google"', f'PROVIDER = "{PROVIDER}"', c.source, flags=re.M)
    env = {k: v for k, v in os.environ.items()} | secrets() | {'MPLBACKEND': 'module://matplotlib_inline.backend_inline', 'PYTHONUTF8': '1'}
    if '--free' in FLAGS:
        env.pop('GEMINI_API_KEY_PAID', None)
    if '--paid' in FLAGS:                       # the review labs call openai directly, so the first key must be the paid one
        env['GEMINI_API_KEY'] = env['GEMINI_API_KEY_PAID']
    client = NotebookClient(nb, timeout=900, kernel_name='python3', allow_errors=True, resources={'metadata': {'path': work}})
    t0 = time.time()
    client.execute(env=env)
    took = time.time() - t0
    errors, fails, usage, text = [], [], '', ''
    for i, c in enumerate(nb.cells, 1):
        for o in c.get('outputs', []) if c.cell_type == 'code' else []:
            if o.output_type == 'error':
                errors.append(f'cell {i}: {o.ename}: {o.evalue[:300]}')
            t = o.get('text', '') if o.output_type == 'stream' else ''
            text += t
            fails += [f'cell {i}: {l.strip()[:200]}' for l in t.split('\n') if '❌' in l]
            for m in re.finditer(r'^(\d+) calls · .*$', t, re.M):
                usage = m.group(0)
    paid = 'PAID backup key' in text
    print(f"== Lab {lab} {kind} · {PROVIDER}{' · free key only' if '--free' in FLAGS else ''}: {took:.0f} s · {len(errors)} errors · {len(fails)} open checks · "
          f"{text.count('✅')} ✅ · used in the lab: {usage or '?'}{' · PAID KEY USED' if paid else ''}")
    for e in errors + fails:
        print('    ', e)
    for c, src in zip(nb.cells, original):
        c.source = src
        c.metadata.pop('execution', None)
        for o in c.get('outputs', []) if c.cell_type == 'code' else []:
            if o.output_type == 'stream':
                o.text = re.sub(r'^  First key stopped working.*\n', '', o.text, flags=re.M)
        if c.cell_type == 'code':
            c.outputs = [o for o in c.outputs if (o.output_type != 'stream' or o.text) and o.get('name') != 'stderr']
    blob = nbformat.writes(nb)
    if any(v in blob for v in secrets().values()):
        sys.exit('A KEY IS IN THE OUTPUT. Nothing was saved.')
    out = os.path.join(tempfile.gettempdir(), f'executed-{lab}-{kind}-{PROVIDER}.ipynb')
    open(out, 'w', encoding='utf-8', newline='\n').write(blob)
    if '--save' in FLAGS and kind == 'solved' and not errors and not fails:
        nbformat.validate(nb)
        open(path, 'w', encoding='utf-8', newline='\n').write(blob)
        print('     outputs saved in', os.path.basename(path))
    log = os.path.join(ROOT, 'content', 'lab-runs.csv')
    new = not os.path.exists(log)
    with open(log, 'a', encoding='utf-8', newline='') as fh:
        w = csv.writer(fh, lineterminator='\n')
        if new:
            w.writerow(['when', 'lab', 'kind', 'provider', 'key', 'seconds', 'errors', 'open checks', 'usage'])
        w.writerow([time.strftime('%Y-%m-%d %H:%M'), lab, kind, PROVIDER, 'free only' if '--free' in FLAGS else 'paid only' if '--paid' in FLAGS else ('paid used' if paid else 'free'),
                    round(took), len(errors), len(fails), usage])
    return not errors and (not fails or kind == 'unsolved')


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    if '--provider' in FLAGS and PROVIDERS[PROVIDER]['key'] and not find_key(PROVIDERS[PROVIDER]['key']):
        sys.exit(f'NOT RUN: no key for {PROVIDER}')
    with ThreadPoolExecutor(4) as ex:
        good = list(ex.map(run, ARGS))
    sys.exit(0 if all(good) else 1)
