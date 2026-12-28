"""build_resources.py: resources/index.html with slides, documentation links and the glossary.

    python tools/build_resources.py

The glossary comes from content/glossary.md, one line per term. The slide is
given by its title or by its number, and it is checked against the slide files.
"""
import html
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _page import page  # noqa: E402
from course import DAYS, ROOT, exists, write  # noqa: E402

KEYS = [
    ('Google AI Studio', 'https://aistudio.google.com/', 'Free key', 'Create the key we use all week. Our setup page shows every step.'),
    ('Gemini API documentation', 'https://ai.google.dev/gemini-api/docs', 'Google', 'Models, prices, limits and error codes. Check here before you trust a price on a slide.'),
    ('Groq', 'https://console.groq.com/docs/overview', 'Second provider', 'Runs open models very quickly. The labs can switch to it with one word.'),
    ('Claude documentation', 'https://platform.claude.com/docs/en/home', 'Third provider', 'A paid provider the labs can also use. Good pages on prompts, tools and testing.'),
    ('Ollama', 'https://docs.ollama.com/', 'On your laptop', 'Runs smaller open models on your own computer, with no key and no internet.'),
]

DOCS = [
    ('openai (Python)', 'https://github.com/openai/openai-python', 'Apache 2.0', 'The library inside llm.py. Google, Groq and Claude all accept its request format.'),
    ('Pydantic', 'https://docs.pydantic.dev/latest/', 'MIT', 'Forms with rules: fields, types, allowed values and readable errors (Lab 1B).'),
    ('MCP for Python', 'https://py.sdk.modelcontextprotocol.io/', 'MIT', 'Version 2. Many examples on the web are for version 1 and no longer run (Lab 3B).'),
    ('Model Context Protocol', 'https://modelcontextprotocol.io/', 'Open standard', 'What hosts, clients and servers are, explained by the people who write the standard (Day 3).'),
    ('Gradio', 'https://www.gradio.app/docs', 'Apache 2.0', 'A small web app from a Python function (Lab 4B).'),
    ('NumPy', 'https://numpy.org/doc/stable/', 'BSD', 'Used for the vectors in our search (Lab 2A).'),
]

DEEPER = [
    ('Building effective agents', 'https://www.anthropic.com/engineering/building-effective-agents', 'Article', 'When a fixed workflow is enough, and when an agent is worth it. Read it after Day 3.'),
    ('Prompting guide for Gemini', 'https://ai.google.dev/gemini-api/docs/prompting-strategies', 'Guide', 'Google\'s own advice for the models we use. Compare it with what you measured in Lab 1A.'),
    ('OWASP Top 10 for LLM applications', 'https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/', 'Checklist', 'The ten risks security people look for. Read it after Day 4, with your own project beside you.'),
    ('Hugging Face LLM Course', 'https://huggingface.co/learn/llm-course', 'Free course', 'Open models, tokenizers and fine-tuning: the parts we left out on purpose.'),
]


def glossary():
    known, titles, entries, day = set(), {}, [], 0
    for d in DAYS:
        path = os.path.join(ROOT, 'content', f'slides-day{d}.md')
        if os.path.exists(path):
            for num, title in re.findall(r'^### (\d+\.\d+) · (.+)$', open(path, encoding='utf-8').read(), re.M):
                known.add(num)
                titles.setdefault((d, title.strip()), []).append(num)
    for line in open(os.path.join(ROOT, 'content', 'glossary.md'), encoding='utf-8'):
        if line.startswith('## Day '):
            day = int(line.split()[-1])
        elif day and line.count(' | ') == 2:
            term, meaning, slide = [x.strip() for x in line.split(' | ')]
            slide = titles.get((day, slide), [slide])[-1]        # a title also works, and survives a new order
            if slide not in known:
                sys.exit(f'glossary: "{term}" points to slide {slide}, which does not exist')
            entries.append({'term': term, 'def': meaning, 'slide': slide, 'day': day})
    entries.sort(key=lambda e: e['term'].lower())
    return entries


def fmt(s):
    s = html.escape(s, quote=False)
    return re.sub(r'`([^`]+)`', r'<code>\1</code>', s)


def cards(rows):
    return ''.join(f'<article class="card res"><span class="lic">{tag}</span><h3><a href="{url}" target="_blank" rel="noopener">{name} ↗︎</a></h3><p>{desc}</p></article>'
                   for name, url, tag, desc in rows)


STYLE = '''    .res-group { margin-bottom: var(--s6); }
    .res-group > h2 { margin-bottom: var(--s2); }
    .res-group > .note { color: var(--text-muted); max-width: 70ch; margin-bottom: var(--s4); }
    .res-grid { display: grid; gap: var(--s4); grid-template-columns: repeat(auto-fit, minmax(18rem, 1fr)); }
    .res { display: flex; flex-direction: column; padding: var(--s4); }
    .res h3 { font-size: 1.08rem; margin: 0 0 var(--s2); }
    .res h3 a { text-decoration: none; }
    .res h3 a:hover { text-decoration: underline; }
    .res p { color: var(--text-muted); font-size: var(--fs-small); margin: 0; }
    .lic { align-self: flex-start; margin-bottom: var(--s2); font-size: 0.7rem; font-weight: 700; letter-spacing: .1em; text-transform: uppercase; padding: 0.2rem 0.6rem; border-radius: 999px; background: var(--card-2); color: var(--text-muted); }
    .lic--agpl { background: rgba(228,96,42,.15); color: var(--coral-ink); }
    .adv { display: inline-block; margin-left: var(--s2); font-size: 0.7rem; font-weight: 700; letter-spacing: .1em; text-transform: uppercase; padding: 0.2rem 0.6rem; border-radius: 999px; background: var(--ink); color: var(--teal-bright); vertical-align: middle; }
    .gsearch { width: 100%; max-width: 28rem; font: inherit; padding: 0.7rem 0.9rem; border: 1px solid var(--border); border-radius: var(--radius-sm); margin-bottom: var(--s4); }
    .gloss { display: grid; gap: var(--s2); }
    .gloss div { padding: var(--s3) var(--s4); background: var(--card); border: 1px solid var(--border); border-radius: var(--radius-sm); }
    .gloss dt { font-weight: 700; }
    .gloss dd { margin: var(--s1) 0 0; color: var(--text-muted); font-size: var(--fs-small); }
    .gloss .src { font-size: 0.72rem; color: var(--text-muted); font-family: var(--font-mono); }
    .quick { display: flex; flex-wrap: wrap; gap: var(--s2); }
    .quick a { text-decoration: none; font-weight: 600; font-size: var(--fs-small); padding: 0.4rem 0.9rem; border-radius: 999px; border: 1px solid var(--border); background: var(--card); }'''

SCRIPT = '''  <script>
    (function () {
      'use strict';
      var input = document.getElementById('gsearch'), items = document.querySelectorAll('#gloss > div'), count = document.getElementById('gcount');
      input.addEventListener('input', function () {
        var q = input.value.trim().toLowerCase(), n = 0;
        Array.prototype.forEach.call(items, function (it) { var hit = it.textContent.toLowerCase().indexOf(q) >= 0; it.hidden = !hit; if (hit) n++; });
        count.textContent = n + ' of ' + items.length + ' terms';
      });
    })();
  </script>'''


def main():
    g = glossary()
    gl = ''.join(f'<div><dt>{fmt(e["term"])}</dt><dd>{fmt(e["def"])}</dd><a class="src" href="../slides/day{e["day"]}.html#{e["slide"].split(".")[1]}">Slide {e["slide"]}</a></div>' for e in g)
    quick = ''.join(f'<a href="../slides/day{d}.html">Day {d} slides</a>' for d in DAYS if exists(f'slides/day{d}.html'))
    quick += ''.join(f'<a href="../slides_pdf/{x["pdf"]}">Day {d} PDF ↓</a>' for d, x in DAYS.items() if exists(f'slides_pdf/{x["pdf"]}'))
    body = f'''    <section class="section--tight">
      <div class="container">
        <div class="res-group">
          <h2>Course material</h2>
          <div class="quick">
            {quick}
            <a href="../setup/index.html">Get your key</a><a href="../notebooks/index.html">Labs</a><a href="../visuals/index.html">Visuals</a><a href="../project/index.html">Project brief</a>
          </div>
        </div>
        <div class="res-group" id="keys">
          <h2>Models and keys</h2>
          <p class="note">Everything in the labs runs on the free Google key. The others are there if you want to compare.</p>
          <div class="res-grid">{cards(KEYS)}</div>
        </div>
        <div class="res-group" id="docs">
          <h2>The libraries in our labs</h2>
          <p class="note">The official pages. These libraries changed a lot in 2026, so prefer them to an older video or blog post.</p>
          <div class="res-grid">{cards(DOCS)}</div>
        </div>
        <div class="res-group" id="deeper">
          <h2>After the course</h2>
          <div class="res-grid">{cards(DEEPER)}</div>
        </div>
        <div class="res-group" id="glossary">
          <h2>Glossary</h2>
          <p class="note">The words of the course in plain English, each with its slide. <span id="gcount">{len(g)} terms</span></p>
          <input type="search" id="gsearch" class="gsearch" placeholder="Search, for example: token" aria-label="Search the glossary">
          <dl class="gloss" id="gloss">{gl}</dl>
        </div>
      </div>
    </section>
'''
    write('resources/index.html', page('../', 'Resources', 'Resources',
          'Slides, documentation, reading for after the course, and a glossary with the slide for every term.',
          body, style=STYLE, scripts=SCRIPT))
    print(f'{len(g)} glossary terms')


if __name__ == '__main__':
    main()
