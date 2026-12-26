"""show_notebook.py: prints the outputs of an executed notebook, to read them like a student does.

    python tools/show_notebook.py notebooks/Lab_1B_solved.ipynb [first cell] [last cell]
"""
import sys

import nbformat

sys.stdout.reconfigure(encoding='utf-8')
nb = nbformat.read(sys.argv[1], as_version=4)
a, b = (int(x) for x in (sys.argv[2:4] + ['1', '999'][len(sys.argv) - 2:])[:2]) if len(sys.argv) > 2 else (1, 999)
for i, c in enumerate(nb.cells, 1):
    if c.cell_type == 'code' and a <= i <= b:
        out = ''.join(o.get('text', '') or o.get('data', {}).get('text/plain', '') or f"{o.get('ename', '')}: {o.get('evalue', '')}" for o in c.outputs)
        print(f'--- {i}: {c.source.strip().splitlines()[0][:90]}\n{out.rstrip()}')
