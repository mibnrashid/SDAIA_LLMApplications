"""browser_check.py: open every page in a real Chrome, click everything.

    python tools/browser_check.py                      # every page, projector and phone
    python tools/browser_check.py index.html ...       # just these
    python tools/browser_check.py --out folder         # also save a picture of each page

A page fails when it writes anything to the console, throws an error, asks
for a file that is not there, or is wider than the screen. Every button,
summary, select, slider and box is used once. Requests to other servers are
answered here with an empty list, so no test result ever reaches the real
database; the names of those servers are printed at the end.
"""
import argparse
import functools
import http.server
import sys
import threading
from collections import Counter
from pathlib import Path

from playwright.sync_api import Error, sync_playwright

ROOT = Path(__file__).resolve().parent.parent
SCREENS = {'projector': (1280, 720), 'phone': (390, 844)}
SKIP = {'.git', 'content', 'tools', 'node_modules', 'teacher_notes'}
MANY = 150          # clicks on one page before we call it enough


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def pages():
    return sorted(p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*.html')
                  if not SKIP & set(p.relative_to(ROOT).parts))


USE = """(done) => {
  const seen = window.__seen || (window.__seen = new WeakSet());
  const all = [...document.querySelectorAll('button, summary, select, input, textarea, [role=button], [role=tab]')];
  for (const el of all) {
    if (seen.has(el) || el.disabled) continue;
    const r = el.getBoundingClientRect();
    if (!r.width || !r.height || getComputedStyle(el).visibility === 'hidden') continue;
    seen.add(el);
    const name = (el.id || el.textContent || el.name || el.type || el.tagName).trim().slice(0, 40);
    if (el.tagName === 'SELECT') { el.selectedIndex = el.options.length - 1; el.dispatchEvent(new Event('change', {bubbles: true})); return name; }
    if (el.type === 'range') { el.value = el.max; el.dispatchEvent(new Event('input', {bubbles: true})); el.dispatchEvent(new Event('change', {bubbles: true})); return name; }
    if (el.tagName === 'TEXTAREA' || ['text', 'search', 'password', 'number'].includes(el.type)) {
      el.value = el.type === 'number' ? '3' : 'Test'; el.dispatchEvent(new Event('input', {bubbles: true})); el.dispatchEvent(new Event('change', {bubbles: true})); return name; }
    el.click(); return name;
  }
  return null;
}"""


COVERED = """() => [...document.querySelectorAll('.slide.is-active iframe, .slide.is-active a')].filter(e => {
  const r = e.getBoundingClientRect(); if (!r.width) return false;
  const top = document.elementFromPoint(r.x + r.width / 2, r.y + r.height / 2);
  return !(top === e || e.contains(top));
}).map(e => e.tagName + ' ' + (e.src || e.href)).join(', ')"""


def check(browser, base, page_name, screen, out, servers):
    w, h = SCREENS[screen]
    ctx = browser.new_context(viewport={'width': w, 'height': h}, has_touch=screen == 'phone', accept_downloads=True)
    problems = []

    def route(r):
        url = r.request.url
        if url.startswith((base, 'data:', 'blob:')):
            return r.continue_()
        servers[url.split('/')[2]] += 1
        r.fulfill(status=200, content_type='application/json', headers={'access-control-allow-origin': '*'}, body='[]')
    ctx.route('**/*', route)
    page = ctx.new_page()
    page.on('console', lambda m: problems.append(f'console {m.type}: {m.text[:160]}'))
    page.on('pageerror', lambda e: problems.append(f'error: {str(e)[:160]}'))
    page.on('response', lambda r: r.status >= 400 and problems.append(f'{r.status} {r.url[len(base):]}'))
    page.on('dialog', lambda d: d.accept())
    page.goto(f'{base}/{page_name}', wait_until='load')
    page.wait_for_timeout(500)

    def wide(when):
        over = page.evaluate('document.documentElement.scrollWidth - window.innerWidth')
        if over > 1:
            who = page.evaluate("""() => { const w = innerWidth; const bad = [...document.querySelectorAll('body *')].filter(e => e.getBoundingClientRect().right > w + 1);
                return bad.slice(0, 3).map(e => e.tagName.toLowerCase() + '.' + e.className).join(' | '); }""")
            problems.append(f'{when}: {over}px wider than the screen ({who[:140]})')

    wide('at the start')
    if out:
        page.screenshot(path=str(Path(out) / f"{page_name.replace('/', '-')[:-5]}-{screen}.png"), full_page=not page_name.startswith('slides/'))
    clicks = 0
    if page_name.startswith('slides/'):
        for _ in range(int(page.evaluate("document.querySelectorAll('.slide').length"))):
            covered = page.evaluate(COVERED)
            if covered:
                problems.append(f'slide {clicks + 1}: covered, cannot be clicked: {covered}')
            page.keyboard.press('ArrowRight')
            page.wait_for_timeout(15)
            clicks += 1
        for key in 'Home', 'End', 'o', 'Escape', '?', 'Escape':
            page.keyboard.press(key)
            page.wait_for_timeout(60)
    elif page_name in ('assessment/pretest.html', 'assessment/posttest.html'):
        page.click('text=I cannot use the code')
        page.fill('#t-name', 'Test Person')
        page.click('#t-start-form button[type=submit]')
        while page.locator('#t-question').is_visible():
            page.locator('#t-opts label').nth(clicks % 4).click()
            page.click('#t-next')
            clicks += 1
        page.click('#t-submit')
        page.wait_for_timeout(400)
        if not page.locator('#t-score').is_visible():
            problems.append('no score after submitting')
        else:
            print('       score shown:', ' '.join(page.locator('#t-score').inner_text().split()))
    else:
        while clicks < MANY:
            try:
                used = page.evaluate(USE, None)
            except Error:                       # "Clear the form" loads the page again: everything before it was used
                page.wait_for_load_state()
                break
            if used is None:
                break
            clicks += 1
            page.wait_for_timeout(30)
            if not page.url.startswith(f'{base}/{page_name}'):
                problems.append(f'"{used}" left the page for {page.url[len(base):]}')
                break
    if page_name.startswith('visuals/') and page_name != 'visuals/index.html':
        for button in '#next', '#step', '#turn', '#one', '#go', '#reset':
            for _ in range(30):
                b = page.locator(button)
                if not b.count() or not b.is_visible() or not b.is_enabled():
                    break
                b.click()
                clicks += 1
                page.wait_for_timeout(30)
        wide('after walking to the last step')
    wide('after the clicks')
    ctx.close()
    return clicks, list(dict.fromkeys(problems))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('pages', nargs='*')
    ap.add_argument('--out')
    a = ap.parse_args()
    if a.out:
        Path(a.out).mkdir(parents=True, exist_ok=True)
    http.server.ThreadingHTTPServer.request_queue_size = 64
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Quiet, directory=str(ROOT)))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    base = f'http://127.0.0.1:{srv.server_port}'
    bad, servers, names = 0, Counter(), a.pages or pages()
    with sync_playwright() as p:
        browser = p.chromium.launch(channel='chrome')
        for name in names:
            for screen in SCREENS:
                clicks, problems = check(browser, base, name, screen, a.out, servers)
                bad += bool(problems)
                print(f"[{'FAIL' if problems else ' ok '}] {name} · {screen} · {clicks} used")
                for x in problems[:8]:
                    print('      ', x)
        browser.close()
    print('Other servers asked:', dict(servers) or 'none')
    print('ALL PASS' if not bad else f'{bad} FAILED')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
