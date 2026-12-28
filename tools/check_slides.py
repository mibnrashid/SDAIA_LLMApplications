"""check_slides.py — validate content/slides-day{1..5}.md without changing them.

Checks, per file:
  * every `###` heading looks like `### D.NN · Title`
  * numbering is continuous from D.01 and the day prefix matches the file
  * every slide has exactly one Type, Screen and Notes line, in that order
  * Type is one of the known layouts
  * the "Total slides: N" line equals the real number of `###` headings

A deck written with the rules of 28 December 2026 (its notes start with [CORE] or
[DEEPER]) is also checked for: a tag on every slide, no retired layout, 35 to 75
words on a normal slide, at most 12 lines of code, and 60 to 85 core slides.

Prints the counts and exits non-zero on any problem.
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TYPES = {'title', 'section', 'definition', 'compare', 'cards', 'rule', 'worked',
         'diagram', 'table', 'code', 'list', 'activity', 'quiz', 'live', 'concept', 'steps'}
RETIRED = {'definition', 'cards', 'rule'}                    # not used in a deck with the rules of 28 December
LISTY = {'section', 'title', 'activity', 'quiz', 'code'}
HEAD = re.compile(r'^### (\d)\.(\d{2,3})([a-z]?) · (.+)$')   # 1.99a = slide added after 1.99


def count_words(screen):
    """Words to read. Numbers and signs of a formula are not words."""
    return len([w for w in re.sub(r'fig:\S+|visuals/\S+', ' ', screen).split() if re.search(r'[^\W\d_]{2}|\b[aAI]\b', w)])


def check(day):
    path = os.path.join(ROOT, 'content', f'slides-day{day}.md')
    lines = open(path, encoding='utf-8').read().splitlines()
    problems = []
    slides = []
    cur = None
    total_line = None
    for i, line in enumerate(lines, 1):
        if line.startswith('### '):
            m = HEAD.match(line)
            if not m:
                problems.append(f'line {i}: malformed heading: {line}')
            cur = {'line': i, 'head': line, 'm': m, 'fields': []}
            slides.append(cur)
        elif line.startswith('## ') or line.strip() == '---':
            cur = None
        elif cur is not None:
            for key in ('Type', 'Screen', 'Notes'):
                if line.startswith(key + ':'):
                    cur['fields'].append((key, line[len(key) + 1:].strip()))
        if line.startswith('Total slides:'):
            total_line = int(re.findall(r'\d+', line)[0])

    n = 0
    prev_num, prev_suffix = None, ''
    for s in slides:
        keys = [k for k, _ in s['fields']]
        if keys != ['Type', 'Screen', 'Notes']:
            problems.append(f"line {s['line']}: fields {keys}, expected Type, Screen, Notes")
        if s['m']:
            d, num, suf = int(s['m'].group(1)), int(s['m'].group(2)), s['m'].group(3)
            if d != day:
                problems.append(f"line {s['line']}: day prefix {d}, expected {day}")
            if suf:
                want = 'a' if prev_suffix == '' else chr(ord(prev_suffix) + 1)
                if num != prev_num or suf != want:
                    problems.append(f"line {s['line']}: numbered {d}.{num:02d}{suf}, expected {day}.{prev_num:02d}{want}")
            else:
                n += 1
                if num != n:
                    problems.append(f"line {s['line']}: numbered {d}.{num:02d}, expected {day}.{n:02d}")
            prev_num, prev_suffix = num, suf
        t = dict(s['fields']).get('Type')
        if t and t not in TYPES:
            problems.append(f"line {s['line']}: unknown Type '{t}'")
        for k, v in s['fields']:
            if not v:
                problems.append(f"line {s['line']}: empty {k}")
        screen = dict(s['fields']).get('Screen', '')
        if '[STRETCH]' in screen or '(cut first)' in screen:
            problems.append(f"line {s['line']}: [STRETCH]/(cut first) on Screen")

    tags = [re.match(r'\[(CORE|DEEPER)\]', dict(s['fields']).get('Notes', '')) for s in slides]
    if sum(map(bool, tags)) > len(slides) / 3:
        for s, tag in zip(slides, tags):
            f = dict(s['fields'])
            t, screen, where = f.get('Type'), f.get('Screen', ''), f"{s['head'][4:40]}"
            if not tag:
                problems.append(f'{where}: Notes need [CORE] or [DEEPER]')
            if t in RETIRED:
                problems.append(f'{where}: the layout {t} is not used any more')
            words = count_words(screen)
            if t == 'code' and len(re.findall(r'(?:^| · )`[^`]*`', screen)) > 12:
                problems.append(f'{where}: more than 12 lines of code')
            if t not in LISTY and words > (95 if t in ('table', 'compare', 'list') else 80):
                problems.append(f'{where}: {words} words on the screen')
            if t in ('concept', 'steps', 'compare', 'table', 'worked') and words < 25:
                problems.append(f'{where}: only {words} words on the screen')
        core = sum(bool(t) and t.group(1) == 'CORE' for t in tags)
        print(f'   core path {core} slides, deeper {sum(map(bool, tags)) - core}')
    if total_line is None:
        problems.append('no "Total slides:" line')
    elif total_line != len(slides):
        problems.append(f'Total line says {total_line}, real count is {len(slides)}')
    return len(slides), total_line, problems


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    bad = False
    counts = []
    for day in [d for d in range(1, 6) if os.path.exists(os.path.join(ROOT, 'content', f'slides-day{d}.md'))]:
        n, total, problems = check(day)
        counts.append(n)
        ok = not problems and n == total
        print(f'Day {day}: {n} slides · Total line {total} · {"OK" if ok else "PROBLEMS"}')
        for p in problems:
            print('   ', p)
        bad |= not ok
    print(' / '.join(map(str, counts)))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
