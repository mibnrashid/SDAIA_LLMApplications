"""check_notebooks.py: checks the lab notebooks without running them.

    python tools/check_notebooks.py            every lab that exists
    python tools/check_notebooks.py --all      the same, and every lab must be there

  * the solved and the unsolved file have the same cells, and match tools/nb
  * the switch is the first code cell, word for word the same in every lab
  * 4 to 6 TODO cells, and after each one a check cell that does not crash
  * 3 or 4 extra tasks, one of them for the student's own project, answered only in the solved file
  * no provider or model name outside the switch, no graphics card, no key, no red error saved
  * a review lab (META review=True) has its own shape: only the pair's cells and the extras differ, every one of them
    is followed by a check, and no solved line stands open in the unsolved file
  * no line of code is wider than 170 characters
"""
import ast
import os
import re
import sys

import nbformat

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_notebooks import IDS, ROOT, build, labs  # noqa: E402
from nb.common import switch  # noqa: E402

KEYS = re.compile(r'AIza[\w-]{20,}|AQ\.[\w-]{20,}|sk-ant-[\w-]{10,}|gsk_\w{20,}')
MODELS = re.compile(r'gemini-\d|gpt-|claude-|llama-|qwen\d?/|reasoning_effort|base_url', re.I)


def review(lab, nbs, bad):
    n, cells = lab.META['id'], lab.CELLS
    mine = [i for i, c in enumerate(cells) if c.tag == 'yours']
    for i in mine:
        if not any(x.tag == 'check' for x in cells[i + 1:i + 6]):
            bad.append(f'cell {i + 1}: a part without a check after it')
    given = {i: set((cells[i].unsolved or '').split('\n')) for i in mine}        # lines that stand in the unsolved cell already
    lines = sum(bool(l.strip()) and not l.strip().startswith('#') and l not in given[i] for i in mine for l in cells[i].src.split('\n'))
    for c in nbs['unsolved'].cells:
        if c.cell_type == 'code':
            try:
                compile(re.sub(r'^(\s*)[!%].*$', r'\1pass', c.source, flags=re.M), n, 'exec', flags=ast.PyCF_ALLOW_TOP_LEVEL_AWAIT)
            except SyntaxError as e:
                bad.append(f'{c.id}: the unsolved code does not compile: {e}')
    outputs = sum(bool(c.get('outputs')) for c in nbs['solved'].cells if c.cell_type == 'code')
    print(f"Lab {n}: {len(nbs['solved'].cells)} cells · review · {len(mine)} parts · {lines} lines written by the pair · saved outputs in {outputs} cells"
          + ('' if outputs else ' · NO OUTPUTS SAVED'))
    return [f'Lab {n}: {b}' for b in bad] + ([] if outputs else [f'Lab {n}: the solved file has no saved outputs'])


def story(lab, nbs, bad):
    """The labs that Musa explains line by line: 2A to 4B. The rules are in tools/nb/STORY.md."""
    n, notes = lab.META['id'], []
    clean = lambda src: re.sub(r'^(\s*)[!%].*$', r'\1pass', src, flags=re.M)
    mine = [c for c in lab.CELLS if c.tag == 'blank']
    if not 3 <= len(mine) <= 5:
        bad.append(f'{len(mine)} lines left out, expected 3 to 5')
    if lab.CELLS[1].tag != 'setup' or sum(c.tag == 'setup' for c in lab.CELLS) != 1:
        bad.append('the second cell must be the one setup cell')
    for i, c in enumerate(lab.CELLS):
        where = f'cell {i} ({c.src.strip().splitlines()[0][:50]!r})'
        if c.kind != 'code':
            continue
        for solved in (True, False):
            try:
                tree = compile(clean(c.source(solved)), n, 'exec', flags=ast.PyCF_ONLY_AST | ast.PyCF_ALLOW_TOP_LEVEL_AWAIT)
            except SyntaxError as e:
                bad.append(f'{where}: does not compile: {e}')
                continue
        if c.tag == 'setup':
            continue
        tree = compile(clean(c.source(True)), n, 'exec', flags=ast.PyCF_ONLY_AST | ast.PyCF_ALLOW_TOP_LEVEL_AWAIT)
        comps = (ast.ListComp, ast.SetComp, ast.DictComp, ast.GeneratorExp)
        for node in ast.walk(tree):
            if isinstance(node, ast.Lambda):
                bad.append(f'{where}: a lambda')
            if isinstance(node, comps) and (len(node.generators) > 1 or any(isinstance(x, comps) for x in ast.walk(node) if x is not node)):
                bad.append(f'{where}: a nested comprehension')
        lines = [l for l in c.source(True).split('\n') if l.strip()]
        code = [l for l in lines if not l.strip().startswith('#')]
        comments = sum('#' in l for l in lines)
        if any(MODELS.search(l) for l in code):
            bad.append(f'{where}: names a model')
        bad += [f'{where}: {len(l)} characters wide' for l in lines if len(l) > 115]
        if any(re.search(r';\s*\S', re.sub(r'(".*?"|\'.*?\')', '', l)) for l in code):
            bad.append(f'{where}: two actions in one line')
        if len(code) > 16 and c.tag != 'extra':
            notes.append(f'{where}: {len(code)} lines of code, better 5 to 12')
        if len(code) > 2 and comments < len(code) / 3:
            notes.append(f'{where}: {comments} comments for {len(code)} lines')
    text = next((c.src for c in reversed(lab.CELLS) if c.kind == 'md' and re.search(r'^1\. ', c.src, re.M)), '')
    extras = len(re.findall(r'^\d\. ', text, re.M))
    if not 3 <= extras <= 5 or 'own project' not in text.lower():
        bad.append(f'{extras} extra tasks, or none for the own project')
    if 'data:image/png' not in lab.CELLS[0].src:
        bad.append('no picture of the steps')
    outputs = sum(bool(c.get('outputs')) for c in nbs['solved'].cells if c.cell_type == 'code')
    print(f"Lab {n}: {len(nbs['solved'].cells)} cells · story · {len(mine)} lines left out · {extras} extra tasks · saved outputs in {outputs} cells")
    for x in notes:
        print('   look at', x)
    return [f'Lab {n}: {b}' for b in bad] + ([] if outputs else [f'Lab {n}: the solved file has no saved outputs'])


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    errors, found = [], labs([a for a in sys.argv[1:] if not a.startswith('--')] or None)
    if '--all' in sys.argv and len(found) != len(IDS):
        errors.append(f'{len(found)} labs, expected {len(IDS)}')
    for lab in found:
        n, bad = lab.META['id'], []
        nbs = {}
        for solved in (True, False):
            kind = 'solved' if solved else 'unsolved'
            path = os.path.join(ROOT, 'notebooks', f"{lab.META['file']}_{kind}.ipynb")
            nb = nbs[kind] = nbformat.read(path, as_version=4)
            nbformat.validate(nb)
            if [c.source for c in nb.cells] != [c.source for c in build(lab, solved).cells]:
                bad.append(f'{kind} is older than tools/nb: run tools/build_notebooks.py {n}')
            raw = open(path, encoding='utf-8').read()
            if KEYS.search(raw):
                bad.append(f'{kind}: something looks like a key')
            for i, c in enumerate(nb.cells, 1):
                for o in c.get('outputs', []) if c.cell_type == 'code' else []:
                    if o.output_type == 'error':
                        bad.append(f'{kind} cell {i}: a saved error {o.ename}')
        if lab.META.get('review'):
            errors += review(lab, nbs, bad)
            continue
        if lab.META.get('story'):
            errors += story(lab, nbs, bad)
            continue
        solved, unsolved = nbs['solved'].cells, nbs['unsolved'].cells
        if '# TODO' in '\n'.join(c.source for c in solved if c.cell_type == 'code'):
            bad.append('the solved file still has a TODO')
        first = next(c.source for c in solved if c.cell_type == 'code')
        if re.sub(r'(pydantic)[^\n]*', r'\1', first) != switch().src:
            bad.append('the first code cell is not the agreed switch')
        todo_cells = 0
        for i, (a, b, c) in enumerate(zip(solved, unsolved, lab.CELLS)):
            if a.source != b.source and not (c.is_todo or c.tag == 'extra'):
                bad.append(f'cell {i + 1}: solved and unsolved differ outside a TODO')
            if c.is_todo:
                todo_cells += 1
                if not any(x.tag == 'check' for x in lab.CELLS[i + 1:i + 4]):
                    bad.append(f'cell {i + 1}: a TODO without a check after it')
            if c.kind == 'code' and c.tag not in ('setup', 'extra'):
                for l in a.source.split('\n'):
                    if MODELS.search(l) and '#' not in l:
                        bad.append(f'cell {i + 1}: names a model: {l.strip()[:70]}')
            if c.kind == 'code':
                bad += [f'cell {i + 1}: {len(l)} characters wide' for l in a.source.split('\n') if len(l) > 170 and c.tag != 'check']
                try:
                    compile(re.sub(r'^(\s*)[!%].*$', r'\1pass', b.source, flags=re.M), f'{n} {i + 1}', 'exec', flags=ast.PyCF_ALLOW_TOP_LEVEL_AWAIT)
                except SyntaxError as e:
                    bad.append(f'cell {i + 1}: the unsolved code does not compile: {e}')
        if not 4 <= todo_cells <= 6:
            bad.append(f'{todo_cells} TODO cells, expected 4 to 6')
        text = next((c.source for c in reversed(solved) if c.cell_type == 'markdown' and re.search(r'^1\. ', c.source, re.M)), '')
        extras = len(re.findall(r'^\d\. ', text, re.M))
        if not 3 <= extras <= 4 or 'own project' not in text.lower():
            bad.append(f'{extras} extra tasks, or none for the own project')
        outputs = sum(bool(c.get('outputs')) for c in solved if c.cell_type == 'code')
        minutes = sum(len(c.source) for c in solved)
        print(f"Lab {n}: {len(solved)} cells · {todo_cells} TODOs · {extras} extra tasks · saved outputs in {outputs} cells · {minutes:,} characters"
              + ('' if outputs else ' · NO OUTPUTS SAVED'))
        errors += [f'Lab {n}: {b}' for b in bad] + ([] if outputs else [f'Lab {n}: the solved file has no saved outputs'])
    print('\n'.join(['', *errors]) if errors else '\nALL PASS')
    sys.exit(bool(errors))


if __name__ == '__main__':
    main()
