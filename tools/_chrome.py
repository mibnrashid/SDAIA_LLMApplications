"""Chrome for the tools that need a page as text or as a PDF."""
import os
import subprocess
import tempfile

CANDIDATES = [
    r'C:\Program Files\Google\Chrome\Application\chrome.exe',
    r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe',
    '/usr/bin/google-chrome', '/usr/bin/chromium', '/usr/bin/chromium-browser',
]


def chrome():
    for c in CANDIDATES:
        if os.path.exists(c):
            return c
    return None


def file_url(path, query=''):
    p = os.path.abspath(path).replace(os.sep, '/')
    return 'file:///' + p.lstrip('/') + query


def run(path, query='', budget=4000, size='1280,800'):
    """Return (dom, console_lines) for one page."""
    exe = chrome()
    if not exe:
        raise SystemExit('No Chrome/Edge found for the browser check.')
    profile = tempfile.mkdtemp(prefix='llm-chrome-')
    cmd = [exe, '--headless=new', '--disable-gpu', '--no-first-run',
           '--no-default-browser-check', '--disable-extensions',
           '--allow-file-access-from-files',
           f'--user-data-dir={profile}', '--enable-logging=stderr', '--v=0',
           f'--window-size={size}', f'--virtual-time-budget={budget}',
           '--dump-dom', file_url(path, query)]
    p = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=120)
    lines = [l for l in p.stderr.splitlines() if ':CONSOLE' in l]
    return p.stdout, lines
