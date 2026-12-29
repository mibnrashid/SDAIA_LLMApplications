"""build_notebooks.py: writes notebooks/Lab_XX_solved.ipynb and _unsolved.ipynb from tools/nb/lab*.py.

    python tools/build_notebooks.py            every lab
    python tools/build_notebooks.py 1A 1B      some labs

The solved notebooks keep the saved outputs of tools/run_notebooks.py --save as
long as the cells have not changed.
"""
import importlib
import os
import sys

import nbformat
from nbformat.v4 import new_code_cell, new_markdown_cell, new_notebook

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IDS = ['1A', '1B', 'R1', '2A', '2B', '2C', 'R2', '3A', '3B', 'R3', '4A', '4B']


def labs(ids=None):
    here = os.path.join(ROOT, 'tools', 'nb')
    return [importlib.import_module('nb.lab' + i.lower()) for i in (ids or IDS) if os.path.exists(os.path.join(here, f'lab{i.lower()}.py'))]


def build(lab, solved):
    nb = new_notebook()
    nb.metadata = {'kernelspec': {'name': 'python3', 'display_name': 'Python 3', 'language': 'python'},
                   'language_info': {'name': 'python'}, 'colab': {'provenance': []}}
    for i, c in enumerate(lab.CELLS):
        if c.only and c.only != ('solved' if solved else 'unsolved'):
            continue
        src = c.source(solved)
        cell = new_markdown_cell(src) if c.kind == 'md' else new_code_cell(src)
        cell.id = f'lab{lab.META["id"].lower()}-{i:02d}'            # fixed ids, so a rebuild changes nothing by itself
        cell.metadata.update(c.meta)
        nb.cells.append(cell)
    return nb


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    os.makedirs(os.path.join(ROOT, 'notebooks'), exist_ok=True)
    for lab in labs(sys.argv[1:]):
        for solved in (True, False):
            path = os.path.join(ROOT, 'notebooks', f"{lab.META['file']}_{'solved' if solved else 'unsolved'}.ipynb")
            nb, note = build(lab, solved), ''
            if solved and os.path.exists(path):
                old = nbformat.read(path, as_version=4)
                if [c.source for c in old.cells] == [c.source for c in nb.cells]:
                    nb, note = old, 'saved outputs kept'
                elif any(c.get('outputs') for c in old.cells):
                    then, now = ([c for c in x.cells if c.cell_type == 'code'] for x in (old, nb))
                    if [c.source for c in then] == [c.source for c in now]:        # only text cells changed
                        for a, b in zip(then, now):
                            b.outputs, b.execution_count = a.outputs, a.execution_count
                        note = 'only text changed, saved outputs kept'
                    else:
                        note = 'CELLS CHANGED: outputs dropped, run tools/run_notebooks.py --save again'
            nbformat.validate(nb)
            with open(path, 'w', encoding='utf-8', newline='\n') as fh:
                nbformat.write(nb, fh)
            print(os.path.basename(path), len(nb.cells), 'cells', note)


if __name__ == '__main__':
    main()
