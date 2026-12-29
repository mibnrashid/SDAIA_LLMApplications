"""lab_picture.py: draws the small picture at the top of a story lab, from META['steps'] and META['result'].

    python tools/lab_picture.py 2A 3A      then build the notebook again

META['steps'] = [("Read", "a rule"), ...]          the parts of the lab in their order, number 1 first
META['result'] = ("What you see at the end", "text of the real result")
"""
import html
import importlib
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from playwright.sync_api import sync_playwright  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))


def page(meta):
    steps = meta['steps']
    per_row = 4 if len(steps) in (4, 7, 8) else 3 if len(steps) in (5, 6) else 5
    boxes = ''.join(f'<div class="s"><b>{n}</b><div><strong>{html.escape(a)}</strong><span>{html.escape(b)}</span></div></div>'
                    for n, (a, b) in enumerate(steps, 1))
    head, text = meta['result']
    return f'''<style>*{{box-sizing:border-box;margin:0}}body{{font-family:"Segoe UI",Arial,sans-serif;background:#fff;color:#1d2433}}
#p{{width:940px;padding:16px;border:1px solid #c9d1dc;border-radius:14px;background:#fff}}
.g{{display:grid;grid-template-columns:repeat({per_row},1fr);gap:12px}}
.s{{display:flex;gap:10px;background:#e9f7f1;border:1.5px solid #0e8264;border-radius:10px;padding:11px 12px;align-items:flex-start}}
.s b{{background:#0e6b55;color:#fff;border-radius:50%;min-width:28px;height:28px;display:grid;place-items:center;font-size:16px}}
.s strong{{display:block;font-size:17px;line-height:1.25}}.s span{{font-size:15px;color:#3d4757;line-height:1.3}}
.r{{margin-top:13px;background:#fdeecb;border-radius:10px;padding:12px 16px;font-size:16.5px;line-height:1.45;white-space:pre-line}}.r b{{display:block;font-size:15px;color:#6b4e00}}</style>
<div id="p"><div class="g">{boxes}</div><div class="r"><b>{html.escape(head)}</b>{html.escape(text)}</div></div>'''


def main():
    os.makedirs(os.path.join(HERE, 'nb', 'img'), exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(channel='chrome')
        tab = browser.new_page(viewport=dict(width=980, height=700), device_scale_factor=1.5)
        for lab in sys.argv[1:]:
            tab.set_content(page(importlib.import_module('nb.lab' + lab.lower()).META))
            out = os.path.join(HERE, 'nb', 'img', f'lab{lab.lower()}.png')
            tab.locator('#p').screenshot(path=out)
            print(out, os.path.getsize(out) // 1024, 'KB')
        browser.close()


if __name__ == '__main__':
    main()
