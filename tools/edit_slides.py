"""edit_slides.py: change a slide file by slide id, then renumber it.

Used by the revision passes. An edit file is Python that calls:
    cut('1.20')
    change('1.13', title=..., type=..., screen=..., notes=..., add=' extra sentence in the notes')
    after('1.27', 'Title', 'worked', 'Screen ...', 'Notes ...')
    python tools/edit_slides.py content/slides-day1.md edits.py
"""
import re
import sys


def run(path, edits):
    text = open(path, encoding='utf-8').read()
    body = re.sub(r'\nTotal slides: \d+\s*$', '\n', text)
    parts = re.split(r'(?m)^(?=### |## )', body)
    ids = {}
    for i, p in enumerate(parts):
        m = re.match(r'### (\S+) · ', p)
        if m:
            ids[m.group(1)] = i
    extra = {}

    def block(sid):
        if sid not in ids:
            raise SystemExit(f'no slide {sid}')
        return ids[sid]

    def cut(sid):
        parts[block(sid)] = ''

    def change(sid, title=None, type=None, screen=None, notes=None, add=None, swap=()):
        i = block(sid)
        p = parts[i]
        for name, new in (('Type', type), ('Screen', screen), ('Notes', notes)):
            if new is not None:
                p, n = re.subn(rf'(?m)^{name}: .*$', lambda m: f'{name}: {new}', p, count=1)
                if not n:
                    raise SystemExit(f'{sid}: no {name} line')
        if title:
            p = re.sub(r'^### (\S+) · .*$', lambda m: f'### {m.group(1)} · {title}', p, count=1, flags=re.M)
        if add:
            p = re.sub(r'(?m)^(Notes: .*)$', lambda m: m.group(1) + add, p, count=1)
        for a, b in swap:
            if p.count(a) != 1:
                raise SystemExit(f'{sid}: {p.count(a)} times: {a}')
            p = p.replace(a, b)
        parts[i] = p

    def after(sid, title, type, screen, notes):
        extra.setdefault(block(sid), []).append(f'### new · {title}\nType: {type}\nScreen: {screen}\nNotes: {notes}\n\n')

    exec(compile(open(edits, encoding='utf-8').read(), edits, 'exec'), dict(cut=cut, change=change, after=after))
    out = ''.join(p + ''.join(extra.get(i, [])) for i, p in enumerate(parts))
    day = re.search(r'(?m)^### (\d)\.', text).group(1)
    n = 0

    def number(m):
        nonlocal n
        n += 1
        return f'### {day}.{n:02d} · '
    out = re.sub(r'(?m)^### \S+ · ', number, out).rstrip() + f'\n\nTotal slides: {n}\n'
    open(path, 'w', encoding='utf-8', newline='\n').write(out)
    print(path, n, 'slides')


if __name__ == '__main__':
    run(*sys.argv[1:3])
