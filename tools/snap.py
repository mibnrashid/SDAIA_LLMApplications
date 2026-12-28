"""snap.py: pictures of deck slides, for looking at them.

    python tools/snap.py 1                         # every slide of day 1, as contact sheets
    python tools/snap.py 1 12 13 40-46 --big       # only these positions, one full-size file each
    python tools/snap.py 1 1.21 1.40               # slide ids work too
    python tools/snap.py day2-act3                 # a draft built with build_decks.py day2-act3
    python tools/snap.py visuals/tokens.html       # any page, desktop + projector + phone
    options: --out FOLDER (default: a temp folder), --size 1280x800

A long deck is shared between four browsers, so 100 slides take about 20 seconds.
"""
import os
import re
import sys
import tempfile
from concurrent.futures import ProcessPoolExecutor

from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def url(path):
    return 'file:///' + os.path.join(ROOT, path).replace(os.sep, '/')


def positions(name, args):
    ids = re.findall(r'data-id="([^"]+)"', open(os.path.join(ROOT, 'slides', f'{name}.html'), encoding='utf-8').read())
    out = []
    for a in args:
        if '.' in a:
            out.append(ids.index(a) + 1)
        elif '-' in a:
            lo, hi = map(int, a.split('-'))
            out += range(lo, hi + 1)
        else:
            out.append(int(a))
    return ids, out or list(range(1, len(ids) + 1))


def shoot(day, name, wanted, ids, out, w, h):
    files, small = [], []
    with sync_playwright() as p:
        browser = p.chromium.launch(channel='chrome', args=['--allow-file-access-from-files'])
        page = browser.new_page(viewport={'width': w, 'height': h}, reduced_motion='reduce')
        page.goto(url(f'slides/{name}.html') + f'#{wanted[0]}')
        page.wait_for_timeout(500)
        for n in wanted:
            page.evaluate('n => { location.hash = "#" + n; }', n)
            live = page.evaluate('() => !!document.querySelector(".slide.is-active iframe")')
            page.wait_for_timeout(700 if live else 60)
            f = os.path.join(out, f'd{day}-{n:03d}.png')
            page.locator('.slide.is-active').screenshot(path=f)
            files.append((n, ids[n - 1], f))
            size = page.evaluate('() => parseFloat(getComputedStyle(document.querySelector(".slide.is-active .slide__body")).fontSize)')
            if size < 21:
                small.append(f'{ids[n - 1]} ({size:g}px)')
        browser.close()
    return files, small


def deck(day, args, out, big, w, h):
    name = f'day{day}' if day.isdigit() else '_' + day
    ids, wanted = positions(name, args)
    jobs = min(4, -(-len(wanted) // 15))
    size = -(-len(wanted) // jobs)
    parts = [wanted[i:i + size] for i in range(0, len(wanted), size)]
    with ProcessPoolExecutor(jobs) as pool:
        done = [f.result() for f in [pool.submit(shoot, day, name, part, ids, out, w, h) for part in parts]]
    files, small = [f for d in done for f in d[0]], [x for d in done for x in d[1]]
    print('text shrunk under 21px (normal is 26):', ', '.join(small) or 'none')
    if big:
        return [f for _, _, f in files]
    sheets, per, cols, w, h = [], 9, 3, 660, 371
    for k in range(0, len(files), per):
        part = files[k:k + per]
        sheet = Image.new('RGB', (cols * w, -(-len(part) // cols) * (h + 22)), '#ffffff')
        d = ImageDraw.Draw(sheet)
        for j, (n, sid, f) in enumerate(part):
            x, y = (j % cols) * w, (j // cols) * (h + 22)
            sheet.paste(Image.open(f).convert('RGB').resize((w - 6, h), Image.LANCZOS), (x, y + 20))
            d.text((x + 6, y + 4), f'{sid}  (#{n})', fill='#c0392b')
        name = os.path.join(out, f'sheet-d{day}-{k // per + 1:02d}.png')
        sheet.save(name)
        sheets.append(name)
    return sheets


def main(argv):
    big = '--big' in argv
    out = argv[argv.index('--out') + 1] if '--out' in argv else tempfile.mkdtemp(prefix='llm-snap-')
    size = argv[argv.index('--size') + 1] if '--size' in argv else '1304x800'
    skip = {'--big', '--out', out, '--size', size}
    args = [a for a in argv[1:] if a not in skip]
    os.makedirs(out, exist_ok=True)
    w, h = map(int, size.split('x'))
    if not args[0].endswith('.html'):
        files = deck(args[0], args[1:], out, big, w, h)
    else:
        with sync_playwright() as p:
            browser = p.chromium.launch(channel='chrome', args=['--allow-file-access-from-files'])
            page = browser.new_page(viewport={'width': w, 'height': h}, reduced_motion='reduce')
            files = []
            for name, vw, vh in (('desktop', 1280, 900), ('projector', 1280, 720), ('phone', 390, 844)):
                page.set_viewport_size({'width': vw, 'height': vh})
                page.goto(url(args[0]))
                page.wait_for_timeout(500)
                f = os.path.join(out, args[0].replace('/', '_')[:-5] + f'-{name}.png')
                page.screenshot(path=f, full_page=name != 'projector')
                files.append(f)
            browser.close()
    print('\n'.join(files))


if __name__ == '__main__':
    main(sys.argv)
