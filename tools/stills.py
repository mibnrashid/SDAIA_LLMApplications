"""stills.py: one still picture per visual, for the PDFs, in its most telling state.

    python tools/stills.py                 # all, saved to visuals/still/
    python tools/stills.py tokens          # one
    python tools/stills.py tokens --all --out FOLDER   # every state listed here, to look at

Opens each visual exactly as a slide does (?embed, same size) and sets the state
with the real controls, so it also proves that the controls work.
"""
import os
import sys

from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SEL = "document.getElementById('%s').value='%s';document.getElementById('%s').dispatchEvent(new Event('change'));"
CLICK = "document.getElementById('%s').click();"
SLIDE = "var e=document.getElementById('%s');e.value='%s';e.dispatchEvent(new Event('input'));"


def sel(i, v):
    return SEL % (i, v, i)


def click(i, n=1):
    return CLICK % i * n


def slide(i, v):
    return '(function(){' + SLIDE % (i, v) + '})();'


# first state = the one saved for the PDF
STATES = {
    'next-token': [click('many', 3), slide('temp', 0.2) + click('many'), slide('temp', 2) + click('many')],
    'tokens': [sel('pick', 0), sel('pick', 1), sel('pick', 3), sel('pick', 4) + click('cut')],
    'schema-gate': [sel('pick', 1), sel('pick', 0), sel('pick', 3), sel('pick', 2) + click('out'), sel('pick', 3) + click('out'), sel('pick', 1) + click('pat')],
    'context-window': [click('turn', 7), click('reset'), click('turn', 7) + sel('how', 'sum'), click('doc', 3) + click('turn', 2)],
    'chunker': [slide('size', 283), slide('size', 263), slide('size', 423), slide('size', 283) + slide('over', 150), click('head'), slide('size', 93)],
    'meaning-map': [sel('pick', 'Q15'), sel('pick', 'Q15') + click('word'), sel('pick', 'Q17'), sel('pick', 'Q17') + click('word'), sel('pick', 'Q21'), sel('pick', 'Q19'), sel('pick', 'Q18')],
    'rank-merge': [sel('pick', 'Q19') + click('go'), sel('pick', 'Q19'), sel('pick', 'Q07'), sel('pick', 'Q07') + click('go'), sel('pick', 'Q14') + click('go')],
    'tool-call': [click('next', 2), click('next', 1), click('next', 4), click('next', 5), click('next', 6), click('next', 7), click('fail') + click('next', 4), click('fail') + click('next', 6)],
    'agent-loop': [sel('pick', 1) + click('step', 16), click('step', 3), click('step', 10), sel('pick', 1) + sel('max', 3) + click('step', 10), sel('pick', 1) + click('less') + click('step', 4), click('less') + click('step', 7), sel('pick', 2) + click('step', 7), sel('pick', 2) + click('step', 3), ''],
    'mcp-wiring': [click('mcp'), '', click('a1', 3) + click('t1', 3), click('a1', 3) + click('t1', 3) + click('mcp'), click('a0', 2) + click('t0', 3) + click('mcp')],
    'before-after': [click('b1'), '', click('b2'), click('b1') + click('b2'), click('b1') + click('only')],
    'one-stream': ['', click('flat'), sel('how', 'marks'), sel('how', 'only our pages'), sel('pick', 1) + sel('how', 'exit'), sel('pick', 1) + sel('how', 'marks'), sel('pick', 3), sel('pick', 3) + sel('how', 'login check'), sel('pick', 2) + sel('how', 'exit')],
    'request-timeline': ['', click('stream'), sel('len', 2), sel('len', 2) + click('stream'), sel('len', 2) + click('think') + click('stream'), sel('len', 0), click('kept')],
    'refuse-line': [slide('line', .70), slide('line', .63), slide('line', .58), slide('line', .80)],
}


def main(argv):
    every = '--all' in argv
    out = argv[argv.index('--out') + 1] if '--out' in argv else os.path.join(ROOT, 'visuals', 'still')
    names = [a for a in argv[1:] if a in STATES] or [n for n in STATES if os.path.exists(os.path.join(ROOT, 'visuals', n + '.html'))]
    os.makedirs(out, exist_ok=True)
    bad = 0
    with sync_playwright() as p:
        b = p.chromium.launch(channel='chrome')
        page = b.new_page(viewport={'width': 1128, 'height': 392}, device_scale_factor=2, reduced_motion='reduce')
        said = []
        page.on('console', lambda m: said.append(m.text))
        page.on('pageerror', lambda e: said.append(str(e)))
        for n in names:
            for k, js in enumerate(STATES[n] if every else STATES[n][:1]):
                page.goto('file:///' + os.path.join(ROOT, 'visuals', n + '.html').replace(os.sep, '/') + '?embed')
                page.evaluate('() => {' + js + '}')
                page.wait_for_timeout(250)
                f = os.path.join(out, n + (f'-{k}' if every else '') + '.png')
                page.screenshot(path=f)
                over = page.evaluate('() => Math.max(document.documentElement.scrollHeight, document.querySelector(".v").scrollHeight) - innerHeight')
                print(f'{n} state {k}: {"OK" if over <= 1 else "TOO TALL by " + str(over)} · {page.evaluate("() => (document.getElementById(`say`) || {}).textContent")}')
                bad += over > 1
        if said:
            print('CONSOLE', said)
        b.close()
    return 1 if bad or said else 0


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    sys.exit(main(sys.argv))
