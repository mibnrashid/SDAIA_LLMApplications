"""build_site.py: home, labs, visuals and key-setup pages, in the look of the Computer Vision course.

    python tools/build_site.py

Links to a file that does not exist yet are left out, so the site never has a dead link.
The test pages, project, resources and results pages have their own builders.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _page import footer, header, page  # noqa: E402
from course import COURSE, DAYS, LABS, REPO, ROOT, VISUALS, exists, write  # noqa: E402


def has_test(name):
    """A test is linked once its questions are on the site."""
    return exists('assessment/questions.js') and f'"{name}": [' in open(os.path.join(ROOT, 'assessment', 'questions.js'), encoding='utf-8').read()


def style(path):
    return open(os.path.join(ROOT, 'tools', path), encoding='utf-8').read().rstrip()


# ------------------------------------------------------------------ home

def daycard(d):
    x = DAYS[d]
    links = []
    if exists(f'slides/day{d}.html'):
        links.append(f'<a href="./slides/day{d}.html">Slides →</a>')
    if exists(f'slides_pdf/{x["pdf"]}'):
        links.append(f'<a href="./slides_pdf/{x["pdf"]}">PDF ↓</a>')
    if any(l[1] == d and exists(f'notebooks/Lab_{l[0]}_unsolved.ipynb') for l in LABS):
        links.append(f'<a href="./notebooks/index.html#day{d}">Labs →</a>')
    if any(v[1] == d and exists(f'visuals/{v[0]}.html') for v in VISUALS):
        links.append(f'<a href="./visuals/index.html#day{d}">Visuals →</a>')
    if d == 5:
        if has_test('exam'):
            links.append('<a href="./assessment/exam.html">Exam →</a>')
        if has_test('posttest'):
            links.append('<a href="./assessment/posttest.html">Post-test →</a>')
        links.append('<a href="./project/index.html">Project →</a>')
    foot = '\n              '.join(links)
    return f'''          <article class="card daycard daycard--{x["tone"]}" id="day{d}">
            <div class="daycard__head">
              <span class="daycard__num" aria-hidden="true">0{d}</span>
              <span class="daycard__badge">Day {d}</span>
            </div>
            <div class="daycard__body">
              <span class="daycard__when">{x["when"]}</span>
              <h3>{x["title"]}</h3>
              <p class="daycard__theme">{x["theme"]}</p>
              <p>{x["text"]}</p>
            </div>
            <div class="daycard__foot">
              {foot}
            </div>
          </article>'''


HOME_JS = '''  <script src="./assets/store.js"></script>
  <script>
    (function () {
      'use strict';
      var TESTS = [['pretest', 'Pre-test', './assessment/pretest.html'], ['exam', 'Theory exam', './assessment/exam.html'],
                   ['posttest', 'Post-test', './assessment/posttest.html']].filter(function (t) { return HAVE.indexOf(t[0]) >= 0; });
      var stats = document.getElementById('progress-stats'), list = document.getElementById('progress-list');

      function item(label, value, done, href) {
        var li = document.createElement('li'), a = document.createElement('a'), b = document.createElement('b');
        if (done) li.className = 'is-done';
        a.href = href; a.textContent = label; b.textContent = value;
        li.appendChild(a); li.appendChild(b); list.appendChild(li);
      }
      function render() {
        list.innerHTML = '';
        var n = 0;
        TESTS.forEach(function (t) {
          var r = Store.get(t[0], null), done = !!(r && typeof r.score === 'number');
          if (done) n++;
          item(t[1], done ? r.score + ' / ' + r.max : 'not done', done, t[2]);
        });
        var sent = Store.get('project-submitted', null);
        item('Project form', sent ? 'sent' : 'not sent', !!sent, './project/index.html#team');
        var name = Store.get('my-name', '');
        stats.textContent = (name ? name + ': ' : '') + n + ' of ' + TESTS.length + ' tests done on this computer. ' +
          (Store.pending() ? 'Something is still waiting for the internet. Keep this page open.' : '');
      }
      document.getElementById('reset-progress').addEventListener('click', function () {
        if (window.confirm('Clear your name, answers and results on this computer? Anything already sent stays with Musa.')) { Store.reset(); render(); }
      });
      Store.onSync(render);
    })();
  </script>'''


def home():
    have = [t for t in ('pretest', 'exam', 'posttest') if has_test(t)]
    cards = '\n\n'.join(daycard(d) for d in DAYS)
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{COURSE} · Musa Ibn Rashid</title>
  <meta name="description" content="{COURSE}, a five-day course designed and taught by Musa Ibn Rashid at SDAIA Academy, 27–31 December 2026.">
  <link rel="icon" href="./assets/favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="./assets/theme.css">
  <link rel="stylesheet" href="./assets/site.css">
  <style>
{style("home.css")}
  </style>
</head>
<body>
  <a class="skip-link" href="#main">Skip to content</a>

  <main id="main">

    <!-- ---------- Hero (the header lives inside it) ---------- -->
    <section class="hero on-dark">
{header("./")}

      <div class="container hero-inner hero-grid">
        <div>
          <p class="eyebrow">A five-day course at SDAIA Academy</p>
          <h1>{COURSE}</h1>
          <p>You start with one call to a model from Python. By Wednesday the same assistant finds the right rule,
             shows where it found it, uses tools, passes its tests and runs as a small web app.
             The slides, labs, visuals, tests and project brief are all on this site.</p>
          <ul class="chips">
            <li class="chip">Prompts &amp; typed output</li>
            <li class="chip">Search with sources</li>
            <li class="chip">Tools &amp; agents</li>
            <li class="chip">MCP</li>
            <li class="chip">Testing &amp; attacks</li>
          </ul>
          <dl class="hero-facts">
            <div><dt>Dates</dt><dd>Sunday 27 – Thursday 31 December 2026</dd></div>
            <div><dt>Daily</dt><dd>9:00 – 3:00</dd></div>
          </dl>
        </div>

        <aside class="author-card" aria-label="Instructor">
          <span class="author-card__mono" aria-hidden="true">MIR</span>
          <span class="author-card__label">Designed and taught by</span>
          <span class="author-card__name">Musa Ibn Rashid</span>
          <ul class="author-card__creds">
            <li>Software Engineering (AI Focus), KFUPM</li>
            <li>KAUST AI Training Graduate</li>
            <li>AI Instructor, SDAIA Academy</li>
          </ul>
        </aside>
      </div>
    </section>

    <!-- ---------- First things ---------- -->
    <section class="section--tight">
      <div class="container">
        <div class="cta">
          <div>
            <h2>Day 1 starts with two things</h2>
            <p>The pre-test: 20 questions, not graded, about 15 minutes. Before lunch, your free API key: the setup page shows every click.</p>
          </div>
          <div style="display:flex;gap:var(--s3);flex-wrap:wrap">
            <a class="btn btn--on-teal" href="./assessment/pretest.html">Start pre-test →</a>
            <a class="btn btn--on-teal" href="./setup/index.html">Get your key →</a>
          </div>
        </div>
      </div>
    </section>

    <!-- ---------- Five days ---------- -->
    <section class="section--tight">
      <div class="container">
        <div class="section-head">
          <h2>The five days</h2>
          <p class="muted">Sunday to Wednesday: one deck and two Colab labs a day, each lab unsolved and solved, and a review lab in the morning from Monday on. Thursday: exam and presentations.</p>
        </div>

        <div class="grid grid--five">

{cards}

        </div>
      </div>
    </section>

    <!-- ---------- Project, visuals, resources ---------- -->
    <section class="section--tight">
      <div class="container">
        <div class="duo">
          <a class="card linkcard" href="./project/index.html">
            <h3>The project</h3>
            <p>Build an LLM application for a problem your team chooses. Teams of 2–3, one GitHub repo, a 7-minute presentation on Thursday. Team and idea are due on Sunday night.</p>
            <span class="go">Open the brief →</span>
          </a>
          <a class="card linkcard" href="./visuals/index.html">
            <h3>Visuals</h3>
            <p>The moving pictures from the slides. Change one thing and see what it does. They work without internet.</p>
            <span class="go">See all visuals →</span>
          </a>
          <a class="card linkcard" href="./resources/index.html">
            <h3>Resources</h3>
            <p>Official documentation, the terms of the week in plain words, and what to read next.</p>
            <span class="go">Open resources →</span>
          </a>
        </div>
      </div>
    </section>

    <!-- ---------- Progress ---------- -->
    <section class="section--tight">
      <div class="container">
        <div class="card progress">
          <div class="progress__row">
            <div>
              <h2 id="progress-label">Your progress</h2>
              <p class="progress__stats" id="progress-stats" role="status">Loading…</p>
            </div>
            <button type="button" class="btn btn--ghost" id="reset-progress">Reset on this computer</button>
          </div>
          <ul class="progress__list" id="progress-list" aria-labelledby="progress-label"></ul>
        </div>
      </div>
    </section>

  </main>

{footer("./")}

{HOME_JS.replace("HAVE.", repr(have) + ".")}
</body>
</html>
'''
    write('index.html', html)


# ------------------------------------------------------------------ labs

LAB_CSS = '''    .daygroup { margin-bottom: var(--s6); }
    .daygroup > h2 { margin-bottom: var(--s3); }
    .labgrid { display: grid; gap: var(--s4); grid-template-columns: repeat(auto-fit, minmax(19rem, 1fr)); }
    .lab { display: flex; flex-direction: column; overflow: hidden; }
    .lab__head { display: flex; align-items: baseline; justify-content: space-between; gap: var(--s3); padding: var(--s3) var(--s4); color: #fff; }
    .lab--teal .lab__head { background: var(--teal); }
    .lab--ink .lab__head { background: var(--ink); }
    .lab--bright .lab__head { background: var(--teal-bright); color: var(--ink); }
    .lab__id { font-family: var(--font-display); font-size: 2.2rem; font-weight: 700; line-height: 1; }
    .lab__when { font-size: 0.72rem; font-weight: 700; letter-spacing: var(--tracking-eyebrow); text-transform: uppercase; }
    .lab__body { padding: var(--s4); flex: 1 1 auto; }
    .lab__body h3 { font-family: var(--font-display); font-size: 1.3rem; margin: 0 0 var(--s2); }
    .lab__body p { color: var(--text-muted); font-size: var(--fs-small); margin: 0 0 var(--s2); }
    .lab__foot { display: grid; gap: var(--s2); padding: var(--s3) var(--s4); border-top: 1px solid var(--border); background: var(--card-2); }
    .lab__btns { display: flex; flex-wrap: wrap; gap: var(--s2); }
    .colab { display: inline-flex; align-items: center; border-radius: 6px; overflow: hidden; text-decoration: none; font-size: 0.8rem; font-weight: 700; border: 1px solid #b98600; white-space: nowrap; }
    .colab span:first-child { background: #4a4d52; color: #fff; padding: 5px 8px; }
    .colab span:last-child { background: #f9ab00; color: #1a1c1f; padding: 5px 9px; }
    .colab:hover span:last-child { background: #ffbe1a; }
    .lab__dl { font-size: 0.8rem; }
    .note { border-left: 5px solid var(--amber); background: rgba(240,160,60,.12); padding: var(--s4); border-radius: var(--radius-sm); margin-bottom: var(--s5); }'''


def labs():
    colab = f'https://colab.research.google.com/github/{REPO}/blob/main/notebooks/'
    groups = ''
    for d in (1, 2, 3, 4):
        cards = ''
        for lid, day, when, title, text in LABS:
            if day != d or not exists(f'notebooks/Lab_{lid}_unsolved.ipynb'):
                continue
            cards += f'''
          <article class="card lab lab--{DAYS[d]["tone"]}">
            <div class="lab__head"><span class="lab__id">{lid}</span><span class="lab__when">Day {d} · {when}</span></div>
            <div class="lab__body">
              <h3>{title}</h3>
              <p>{text}</p>
            </div>
            <div class="lab__foot">
              <div class="lab__btns">
                <a class="colab" href="{colab}Lab_{lid}_unsolved.ipynb" target="_blank" rel="noopener"><span>Open unsolved in</span><span>Colab</span></a>
                <a class="colab" href="{colab}Lab_{lid}_solved.ipynb" target="_blank" rel="noopener"><span>Open solved in</span><span>Colab</span></a>
              </div>
              <span class="lab__dl">Download: <a href="./Lab_{lid}_unsolved.ipynb" download>unsolved .ipynb</a> · <a href="./Lab_{lid}_solved.ipynb" download>solved .ipynb</a></span>
            </div>
          </article>'''
        if cards:
            groups += f'''
        <div class="daygroup" id="day{d}">
          <h2>Day {d} · {DAYS[d]["title"]}</h2>
          <div class="labgrid">{cards}
          </div>
        </div>'''
    body = f'''    <section class="section--tight">
      <div class="container">
        <div class="note"><strong>How to start a lab:</strong> you need your own free key once (<a href="../setup/index.html">setup page</a>). Then click <em>Open unsolved in Colab</em> and run the cells from top to bottom. No graphics card is needed. The solved version is the one that Musa explains on the projector, with a comment above every new line. The unsolved version is the same notebook with a few important lines left out, and a hint or a check for each. In a review lab you work in pairs, and a check prints ✅ or says what is missing. Colab forgets files between sessions, so run from the top when you come back.</div>{groups}
      </div>
    </section>
'''
    n = sum(exists(f'notebooks/Lab_{l[0]}_unsolved.ipynb') for l in LABS)
    write('notebooks/index.html', page(
        '../', 'Labs', 'The labs',
        'The Colab labs from Sunday to Wednesday build one assistant. The review labs (R) open the next morning: you build something small with the ideas of the day before. Every lab comes <em>solved</em> and <em>unsolved</em>.',
        body, style=LAB_CSS))
    print('   labs on the page:', n)


# ------------------------------------------------------------------ visuals

VIS_CSS = '''    .daygroup { margin-bottom: var(--s6); }
    .daygroup > h2 { margin-bottom: var(--s3); }
    .vgrid { display: grid; gap: var(--s4); grid-template-columns: repeat(auto-fill, minmax(18rem, 1fr)); }
    .vcard { display: flex; flex-direction: column; overflow: hidden; text-decoration: none; color: inherit; }
    .vcard:hover { border-color: var(--teal); }
    .vcard img { display: block; width: 100%; aspect-ratio: 16 / 9; object-fit: contain; border-bottom: 1px solid var(--border); background: var(--paper); }
    .vcard div { padding: var(--s4); }
    .vcard h3 { font-family: var(--font-display); font-size: 1.3rem; margin: 0 0 var(--s2); color: var(--text); }
    .vcard p { color: var(--text-muted); font-size: var(--fs-small); margin: 0; }'''


def visuals():
    groups = ''
    for d in (1, 2, 3, 4):
        cards = ''.join(f'''
          <a class="card vcard" href="./{v}.html">
            <img src="./still/{v}.png" alt="" loading="lazy">
            <div><h3>{title}</h3><p>{text}</p></div>
          </a>''' for v, day, title, text in VISUALS if day == d and exists(f'visuals/{v}.html') and exists(f'visuals/still/{v}.png'))
        if cards:
            groups += f'''
        <div class="daygroup" id="day{d}">
          <h2>Day {d} · {DAYS[d]["title"]}</h2>
          <div class="vgrid">{cards}
          </div>
        </div>'''
    body = f'''    <section class="section--tight">
      <div class="container">{groups}
      </div>
    </section>
'''
    write('visuals/index.html', page(
        '../', 'Visuals', 'Visuals',
        'The moving pictures from the slides. Each one has one to three controls. Change something, look at what moved, and read the sentence under it.',
        body, style=VIS_CSS))


# ------------------------------------------------------------------ key setup

SETUP_CSS = '''    .wrap { max-width: 60rem; }
    .steps { list-style: none; margin: 0 0 var(--s6); padding: 0; display: grid; gap: var(--s4); counter-reset: st; }
    .steps > li { counter-increment: st; display: grid; grid-template-columns: 3.4rem 1fr; gap: var(--s4); padding: var(--s5); background: var(--card); border: 1px solid var(--border); border-radius: var(--radius); }
    .steps > li::before { content: counter(st); font-family: var(--font-display); font-size: 2.4rem; font-weight: 700; line-height: 1; color: var(--teal); }
    .steps h3 { margin: 0 0 var(--s2); font-size: 1.25rem; font-family: var(--font-display); }
    .steps p { margin: 0 0 var(--s2); max-width: 68ch; }
    .steps ul { margin: 0; padding-left: 1.1rem; } .steps li li { margin-bottom: 0.3rem; }
    .draw { margin: var(--s3) 0 0; border: 1px solid var(--border); border-radius: var(--radius-sm); overflow: hidden; background: var(--paper); max-width: 34rem; font-size: var(--fs-small); }
    .draw__bar { padding: 0.45rem 0.8rem; background: var(--card-2); border-bottom: 1px solid var(--border); color: var(--text-muted); font-size: 0.78rem; }
    .draw__in { padding: var(--s3) var(--s4); display: grid; gap: var(--s2); }
    .fake { display: inline-block; padding: 0.4rem 0.9rem; border-radius: 999px; background: var(--ink); color: #fff; font-weight: 700; }
    .fake--light { background: var(--card); color: var(--text); border: 1px solid var(--border); }
    .fields { display: grid; grid-template-columns: 5.5rem 1fr; gap: 0.4rem 0.8rem; align-items: center; }
    .fields b { font-weight: 600; color: var(--text-muted); }
    .fields span { font-family: var(--font-mono); padding: 0.35rem 0.6rem; border: 1px solid var(--border); border-radius: 6px; background: var(--card); overflow-wrap: anywhere; }
    .sw { display: inline-block; width: 2.6rem; height: 1.4rem; border-radius: 999px; background: var(--teal); position: relative; vertical-align: middle; }
    .sw::after { content: ""; position: absolute; right: 3px; top: 3px; width: calc(1.4rem - 6px); height: calc(1.4rem - 6px); border-radius: 50%; background: #fff; }
    .warn { border-left: 5px solid var(--coral); background: rgba(228,96,42,.09); padding: var(--s4); border-radius: var(--radius-sm); margin-bottom: var(--s5); }
    .warn p { margin: 0 0 var(--s2); max-width: 72ch; } .warn p:last-child { margin: 0; }
    .tablewrap { overflow-x: auto; margin-bottom: var(--s6); }
    table { width: 100%; border-collapse: collapse; min-width: 40rem; background: var(--card); border: 1px solid var(--border); }
    th, td { text-align: left; padding: 0.7rem 0.85rem; border-bottom: 1px solid var(--border); vertical-align: top; font-size: var(--fs-small); }
    thead th { background: var(--ink); color: var(--text-on-dark); font-size: 0.72rem; letter-spacing: .08em; text-transform: uppercase; }
    td:first-child { font-weight: 700; }
    code { font-family: var(--font-mono); font-size: 0.92em; }
    @media (max-width: 560px) { .steps > li { grid-template-columns: 1fr; gap: var(--s2); } }
    @media (max-width: 640px) { table { min-width: 0; } table, tbody, tr, td { display: block; } thead { display: none; } tbody tr { padding: 0.5rem 0; border-bottom: 1px solid var(--border); } tbody td { border: 0; padding: 0.15rem 0.85rem; } }'''

SETUP = '''    <section class="section--tight">
      <div class="container wrap">

        <h2>What is an API key?</h2>
        <p>It is a long password that your code sends with every request, so the company knows who is asking. You make it once, keep it secret, and use it in all the labs. It takes about five minutes, and it is free.</p>

        <div class="warn">
          <p><strong>Two things to avoid.</strong></p>
          <p><strong>Do not set up billing.</strong> If a page asks for a payment card or shows <em>Set up billing</em>, you do not need it. The free plan is enough for the whole week, and without billing nobody can charge you.</p>
          <p><strong>Do not share the key.</strong> Not in a chat, a screenshot, a slide or a notebook. Each person makes their own.</p>
        </div>

        <h2>Part 1: make the key</h2>
        <ol class="steps">
          <li><div>
            <h3>Open Google AI Studio</h3>
            <p>Go to <a href="https://aistudio.google.com/apikey" target="_blank" rel="noopener">aistudio.google.com/apikey ↗︎</a> and sign in with a Google account.</p>
            <ul>
              <li>A personal Gmail account is the safest choice. Work and university accounts are sometimes blocked by their administrator.</li>
              <li>Google asks for an age of 18 or older.</li>
              <li>The first time, it asks you to accept the terms of service.</li>
            </ul>
          </div></li>
          <li><div>
            <h3>Create the key</h3>
            <p>If you are new, Google may already have made one key for you, and it is in the list. If the list is empty, press <strong>Create API key</strong> and accept the project it suggests.</p>
            <div class="draw" role="img" aria-label="Drawing of the API keys page with the Create API key button"><div class="draw__bar">API Keys (a drawing, the real page may look a little different)</div>
              <div class="draw__in"><span><span class="fake">Create API key</span></span><div class="fields"><b>Key</b><span>...x7Qk</span><b>Project</b><span>Default Gemini Project</span></div></div></div>
          </div></li>
          <li><div>
            <h3>Copy it</h3>
            <p>Click the key, then the copy button. Do not type it by hand, it is long and one wrong letter breaks it. You can come back to this page and copy it again at any time.</p>
          </div></li>
        </ol>

        <h2>Part 2: put it in Colab</h2>
        <ol class="steps">
          <li><div>
            <h3>Open Lab 1A in Colab</h3>
            <p>Use the <a href="../notebooks/index.html#day1">labs page</a> and press <em>Open unsolved in Colab</em>. Sign in with the same Google account.</p>
          </div></li>
          <li><div>
            <h3>Open Secrets</h3>
            <p>On the left side of Colab there is a column of small icons. Click the <strong>key icon</strong>. The panel is called Secrets.</p>
          </div></li>
          <li><div>
            <h3>Add the secret</h3>
            <p>Press <strong>Add new secret</strong>. The name must be exactly <code>GEMINI_API_KEY</code>, in capitals, with no space before or after. Paste your key as the value, and turn on <strong>Notebook access</strong>.</p>
            <div class="draw" role="img" aria-label="Drawing of the Colab Secrets panel with notebook access on, the name GEMINI_API_KEY and a hidden value"><div class="draw__bar">Secrets (a drawing)</div>
              <div class="draw__in"><div class="fields"><b>Access</b><i class="sw"></i><b>Name</b><span>GEMINI_API_KEY</span><b>Value</b><span>••••••••••••••••••</span></div></div></div>
          </div></li>
          <li><div>
            <h3>Run the first two cells</h3>
            <p>If you see a reply from the model, you are done. In every other notebook the secret is already there, you only turn on <strong>Notebook access</strong> again.</p>
          </div></li>
        </ol>

        <h2>What the error means</h2>
        <div class="tablewrap"><table>
          <thead><tr><th>You see</th><th>What it means</th><th>What to do</th></tr></thead>
          <tbody>
            <tr><td>No key found for google</td><td>Colab has no secret with that name, or this notebook may not read it.</td><td>Open Secrets. Check the spelling of the name, and turn on Notebook access.</td></tr>
            <tr><td>400, API key not valid</td><td>The key was copied with a piece missing or with a space.</td><td>Copy it again with the copy button and replace the value.</td></tr>
            <tr><td>401 or 403</td><td>Google does not accept this key: it was deleted, blocked, or belongs to an account that is not allowed. A key made a moment ago can also need one minute.</td><td>Wait one minute and try again. Then make a new key. If it happens again, use a personal Gmail account.</td></tr>
            <tr><td>403, key reported as leaked</td><td>Somebody found the key in a public place, and Google closed it.</td><td>Make a new key, and find out where the old one was visible.</td></tr>
            <tr><td>429</td><td>Too many requests in one minute, or the free requests of today are used up.</td><td>Wait one minute. The free key allows 15 requests a minute and 500 a day (checked 27 December), and a lab needs about 30. If it still says 429, change <code>PROVIDER</code> to <code>"gemma"</code> in the first cell. It uses the same key and has its own limit, but it is often slow or busy.</td></tr>
            <tr><td>500 or 503</td><td>Google is overloaded. It is not your fault.</td><td>Nothing. The notebook waits and tries again by itself.</td></tr>
            <tr><td>Secret access was not granted</td><td>Colab asked a question and it was closed or answered with no.</td><td>Run the cell again and allow access, or turn on Notebook access in Secrets.</td></tr>
          </tbody>
        </table></div>

        <h2>Good to know</h2>
        <ul>
          <li>The limit belongs to the project, so a second key in the same project does not give you more requests.</li>
          <li>On the free plan, Google may use what you send to improve its products. Send only invented or public text, never a real person's details.</li>
          <li>After the course you can delete the key on the same page where you made it.</li>
        </ul>
        <p class="small muted">Checked against Google's documentation on 26 December 2026.</p>
      </div>
    </section>
'''


def setup():
    write('setup/index.html', page('../', 'Get your free API key', 'Get your free API key',
                                   'For everyone who has never seen one. Seven small steps, about five minutes, no payment card.', SETUP, style=SETUP_CSS))


if __name__ == '__main__':
    setup()
    visuals()
    labs()
    home()
