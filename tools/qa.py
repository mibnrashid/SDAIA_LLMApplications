"""qa.py — static checks for the whole site. Run from the repo root:

    python tools/qa.py

Checks
  links     every relative href/src resolves to a file (and #fragment to an id)
  network   nothing is loaded from the internet; links outside only on the key and resources pages
  leftover  no text of the older courses; no model company on pages that are not about models
  time      no "9:15" where students can read it
  arabic    Arabic only as example data inside lang="ar" dir="rtl"
  slides    slide counts of Markdown, deck and PDF; notes and revision log exist
  refs      slide numbers in the teacher notes exist
  cards     every lab has both Colab links and both files; no error or local path in saved outputs
  keys      nothing in git looks like a key; the exam is not in git; commit messages are clean
  visuals   every visual has its page, its still picture and its slide
Exit code is non-zero if any check fails.
"""
import os
import re
import sys
from html.parser import HTMLParser
from urllib.parse import urlparse, unquote

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from course import LABS  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
SKIP_DIRS = {'.git', '.claude', 'content', 'tools', 'node_modules', '__pycache__'}
ALLOWED_HOSTS = ('colab.research.google.com', 'github.com', 'raw.githubusercontent.com')
# Library documentation links are allowed on the resources page only.
DOC_PAGES = {'resources/index.html', 'setup/index.html'}


def site_files(exts):
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for f in filenames:
            if f.lower().endswith(exts):
                yield os.path.join(dirpath, f)


def rel(p):
    return os.path.relpath(p, ROOT).replace(os.sep, '/')


class Collector(HTMLParser):
    def __init__(self):
        super().__init__()
        self.refs = []      # (attr, value, line)
        self.ids = set()

    def handle_starttag(self, tag, attrs):
        for k, v in attrs:
            if k == 'id' and v:
                self.ids.add(v)
            if k == 'name' and tag == 'a' and v:
                self.ids.add(v)
            if k in ('href', 'src') and v is not None:
                self.refs.append((k, v, self.getpos()[0], tag))


_parsed = {}


def parse(path):
    if path not in _parsed:
        c = Collector()
        with open(path, encoding='utf-8') as fh:
            c.feed(fh.read())
        _parsed[path] = c
    return _parsed[path]


def check_links():
    errors = []
    for page in site_files(('.html',)):
        c = parse(page)
        for attr, val, line, tag in c.refs:
            if not val or val.startswith(('mailto:', 'javascript:', 'data:', 'tel:')):
                continue
            u = urlparse(val)
            if u.scheme in ('http', 'https'):
                continue                         # judged by check_network
            if '${' in val or "' +" in val:
                continue
            target = page if not u.path else os.path.normpath(
                os.path.join(os.path.dirname(page), unquote(u.path)))
            if u.path.endswith('/'):
                target = os.path.join(target, 'index.html')
            if not os.path.exists(target):
                errors.append(f'{rel(page)}:{line} broken {attr}="{val}"')
                continue
            if u.fragment and target.endswith('.html') and not u.fragment.isdigit():
                if u.fragment not in parse(target).ids:
                    errors.append(f'{rel(page)}:{line} missing #{u.fragment} in {rel(target)}')
    return errors


def check_network():
    errors = []
    pat_attr = re.compile(r'''\b(src|href)\s*=\s*["'](https?://[^"']+)''', re.I)
    pat_css = re.compile(r'''(@import\s+(?:url\()?["']?https?://[^"')\s]+|url\(\s*["']?https?://[^"')\s]+)''', re.I)
    for f in site_files(('.html', '.css', '.js')):
        text = open(f, encoding='utf-8').read()
        r = rel(f)
        for m in pat_attr.finditer(text):
            host = urlparse(m.group(2)).netloc
            tag_start = text.rfind('<', 0, m.start())
            tag = text[tag_start:tag_start + 8].lower()
            is_link = tag.startswith('<a ') or tag.startswith('<a\n')
            if m.group(1).lower() == 'src':
                errors.append(f'{r}: network src {m.group(2)}')
            elif not is_link:
                errors.append(f'{r}: network href on non-link {m.group(2)}')
            elif host.endswith(ALLOWED_HOSTS) or r in DOC_PAGES:
                pass
            else:
                errors.append(f'{r}: external link {m.group(2)} (only Colab/GitHub allowed here)')
        for m in pat_css.finditer(text):
            errors.append(f'{r}: network CSS {m.group(1)}')
    return errors


COURSE_WORDS = [r'Computer Vision', r'SDAIA_ComputerVision', r'Applied Generative', r'\bYOLO', r'\bOpenCV\b', r'\bcv:', r'\bagai:', r'\bagv:',
                r'activities/', r'\bIoU\b', r'\bmAP\b', r'bounding box', r'U-Net', r'Lorem', r'\bTBD\b', r'\bFIXME\b', r'\bXXX\b']
# The company names belong to the slides, the labs, the key page, the links and the glossary.
MODEL_PAGES = ('slides/', 'notebooks/Lab_', 'setup/', 'resources/', 'labs/', 'visuals/')


def check_leftover():
    """Text of the older courses, and the name of a model company on a page that is not about models."""
    errors = []
    for f in site_files(('.html', '.js', '.css', '.ipynb', '.py', '.md')):
        r = rel(f)
        text = open(f, encoding='utf-8').read()
        for p in COURSE_WORDS + ([] if r.startswith(MODEL_PAGES) or r.startswith('teacher_notes/') else [r'\bClaude\b']):
            for m in re.finditer(p, text):
                if p == 'activities/' and r == 'CLAUDE.md' or r == 'CLAUDE.md':
                    continue
                line = text.count('\n', 0, m.start()) + 1
                errors.append(f'{r}:{line} leftover "{m.group(0)}"')
    return errors


def check_time():
    errors = []
    for f in site_files(('.html', '.js', '.json', '.jsonl', '.ipynb')):
        text = open(f, encoding='utf-8').read()
        for m in re.finditer(r'(?<![\d.:])9:15(?!\d)', text):
            line = text.count('\n', 0, m.start()) + 1
            errors.append(f'{rel(f)}:{line} "9:15" on a student-facing file')
    return errors


ARABIC = re.compile(r'[\u0600-\u06ff\u0750-\u077f\ufb50-\ufdff\ufe70-\ufeff]')


class Arabic(HTMLParser):
    """Arabic is example data: it stands inside an element with lang="ar" and dir="rtl"."""
    VOID = {'br', 'img', 'meta', 'link', 'input', 'hr', 'source', 'path', 'line', 'rect', 'circle'}

    def __init__(self):
        super().__init__()
        self.stack, self.bad = [], []

    def handle_starttag(self, tag, attrs):
        if tag not in self.VOID:
            a = dict(attrs)
            self.stack.append((tag, a.get('lang') == 'ar', a.get('dir') == 'rtl' or a.get('direction') == 'rtl'))

    def handle_startendtag(self, tag, attrs):
        pass

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                del self.stack[i:]
                break

    def handle_data(self, data):
        if ARABIC.search(data) and not any(t in ('script', 'style') for t, _, _ in self.stack):
            if not (any(x[1] for x in self.stack) and any(x[2] for x in self.stack)):
                self.bad.append((self.getpos()[0], data.strip()[:50]))


def check_arabic():
    errors = []
    for f in site_files(('.html',)):
        p = Arabic()
        p.feed(open(f, encoding='utf-8').read())
        errors += [f'{rel(f)}:{line} Arabic outside lang="ar" dir="rtl": {s}' for line, s in p.bad]
    return errors


def check_slides():
    """The Markdown, its Total line, the deck, the PDF, the notes and the revision log belong together."""
    from course import DAYS
    errors = []
    for d in DAYS:
        md = open(os.path.join(ROOT, 'content', f'slides-day{d}.md'), encoding='utf-8').read()
        heads = len(re.findall(r'^### ', md, re.M))
        total = int(re.search(r'^Total slides:\s*(\d+)', md, re.M).group(1))
        deck = open(os.path.join(ROOT, 'slides', f'day{d}.html'), encoding='utf-8').read()
        n = len(re.findall(r'<section class="slide[ "]', deck))
        pdf = open(os.path.join(ROOT, 'slides_pdf', DAYS[d]['pdf']), 'rb').read()
        pages = len(re.findall(rb'/Type\s*/Page\b', pdf))
        if not heads == total == n:
            errors.append(f'day{d}: md {heads}, Total line {total}, HTML {n}')
        if pages and pages != n:
            errors.append(f'day{d}: the PDF has {pages} pages, the deck {n} slides')
        if os.path.getmtime(os.path.join(ROOT, 'slides_pdf', DAYS[d]['pdf'])) < os.path.getmtime(os.path.join(ROOT, 'content', f'slides-day{d}.md')):
            errors.append(f'day{d}: the PDF is older than the Markdown, run tools/export_pdfs.py {d}')
        for extra in (f'teacher_notes/day{d}.md', f'content/review/day{d}.md'):
            if not os.path.exists(os.path.join(ROOT, extra)):
                errors.append(f'{extra} is missing')
    return errors


def check_refs():
    """Slide numbers in the teacher notes and the glossary exist."""
    errors, known = [], set()
    for d in range(1, 6):
        known |= set(re.findall(r'^### (\d\.\d+) ', open(os.path.join(ROOT, 'content', f'slides-day{d}.md'), encoding='utf-8').read(), re.M))
    for d in range(1, 6):
        p = os.path.join(ROOT, 'teacher_notes', f'day{d}.md')
        for n in re.findall(rf'(?<![\d.$])({d}\.\d\d\d?)(?![\d%])', open(p, encoding='utf-8').read()):
            if n not in known and n not in NUMBERS:
                errors.append(f'teacher_notes/day{d}.md: slide {n} does not exist')
    return errors


NUMBERS = {'3.75', '3.42', '3.51', '3.50', '2.76', '1.00'}       # grades and GPAs, not slides


def check_cards():
    """Every lab has a card with both Colab links, both notebooks exist, and no output holds a key, a path or an error."""
    import json
    errors = []
    text = open(os.path.join(ROOT, 'notebooks', 'index.html'), encoding='utf-8').read()
    labs = [l[0] for l in LABS if os.path.exists(os.path.join(ROOT, 'notebooks', f'Lab_{l[0]}_unsolved.ipynb'))]
    for lab in labs:
        for kind in ('unsolved', 'solved'):
            url = f'https://colab.research.google.com/github/mibnrashid/SDAIA_LLMApplications/blob/main/notebooks/Lab_{lab}_{kind}.ipynb'
            if url not in text:
                errors.append(f'Lab {lab}: missing Colab link for {kind}')
            p = os.path.join(ROOT, 'notebooks', f'Lab_{lab}_{kind}.ipynb')
            if not os.path.exists(p):
                errors.append(f'Lab {lab}: file Lab_{lab}_{kind}.ipynb missing')
                continue
            raw = open(p, encoding='utf-8').read()
            if re.search(r'C:\\\\|Users\\\\|OneDrive', raw):
                errors.append(f'Lab_{lab}_{kind}: a path of this laptop')
            for c in json.loads(raw)['cells']:
                if any(o.get('output_type') == 'error' for o in c.get('outputs', [])):
                    errors.append(f'Lab_{lab}_{kind}: a saved error')
    return errors


KEY = re.compile(r'AIza[0-9A-Za-z_-]{30,}|\bAQ\.[0-9A-Za-z_-]{30,}|sk-ant-[0-9A-Za-z_-]{20,}|gsk_[0-9A-Za-z]{20,}|hf_[0-9A-Za-z]{25,}')


def check_keys():
    """Nothing that git keeps looks like a key, and the private files are not in git."""
    import subprocess
    errors = []
    names = subprocess.run(['git', 'ls-files', '-z'], cwd=ROOT, capture_output=True).stdout.decode('utf-8').split('\0')
    for n in filter(None, names):
        if n == '.env' or n in ('tools/assess/exam.py', 'content/exam-private.md'):
            errors.append(f'{n} is in git')
        p = os.path.join(ROOT, n)
        if os.path.exists(p) and not n.lower().endswith(('.png', '.pdf')):
            m = KEY.search(open(p, encoding='utf-8', errors='ignore').read())
            if m:
                errors.append(f'{n}: looks like a key ({m.group(0)[:4]}...)')
    log = subprocess.run(['git', 'log', '--format=%an|%ae|%cn|%B'], cwd=ROOT, capture_output=True).stdout.decode('utf-8')
    if re.search(r'co-authored|generated with|claude', log, re.I):
        errors.append('a commit message mentions an assistant')
    return errors


def check_visuals():
    """Each moving visual is on the overview and in a deck, and has a still picture for the PDF."""
    from course import VISUALS
    errors = []
    over = open(os.path.join(ROOT, 'visuals', 'index.html'), encoding='utf-8').read()
    for name, day, *_ in VISUALS:
        if not os.path.exists(os.path.join(ROOT, 'visuals', name + '.html')):
            errors.append(f'visuals/{name}.html is missing')
        if not os.path.exists(os.path.join(ROOT, 'visuals', 'still', name + '.png')):
            errors.append(f'visuals/still/{name}.png is missing')
        if name + '.html' not in over:
            errors.append(f'{name} is not on the overview')
        if f'visuals/{name}.html' not in open(os.path.join(ROOT, 'content', f'slides-day{day}.md'), encoding='utf-8').read():
            errors.append(f'{name} is not in the deck of day {day}')
    return errors


CHECKS = {
    'links': check_links,
    'network': check_network,
    'leftover': check_leftover,
    'time': check_time,
    'arabic': check_arabic,
    'slides': check_slides,
    'refs': check_refs,
    'cards': check_cards,
    'keys': check_keys,
    'visuals': check_visuals,
}


def main(argv):
    sys.stdout.reconfigure(encoding='utf-8')
    names = argv[1:] or list(CHECKS)
    failed = 0
    for n in names:
        errs = CHECKS[n]()
        status = 'PASS' if not errs else f'FAIL ({len(errs)})'
        print(f'[{status}] {n}')
        for e in errs[:60]:
            print('   ', e)
        failed += bool(errs)
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
