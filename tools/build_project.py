"""build_project.py — render content/project-brief.md into project/index.html.

    python tools/build_project.py

The markdown is converted with a tiny converter (headings, paragraphs,
lists, tables, bold, links, the picture, the five steps) so the page never drifts
from the brief. The page adds the project form (saved on the computer, sent with
store.js). Also checks that the points add to 60 and the grading to 100.
"""
import html
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _page import page  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


COLAB = 'https://colab.research.google.com/github/mibnrashid/SDAIA_LLMApplications/blob/main/project/'
LINKS = {'STARTER': COLAB + 'starter.ipynb', 'EXAMPLE': COLAB + 'example/project.ipynb'}


def link(text, href, cls=''):
    href = LINKS.get(href, href)
    new = ' target="_blank" rel="noopener"' if href.startswith('http') else ''
    return f'<a{cls} href="{href}"{new}>{text}</a>'


def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r'\[\[([^|\]]+)\|([^\]]+)\]\]', lambda m: link(m[1], m[2], ' class="btn"'), s)
    s = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', lambda m: link(m[1], m[2]), s)
    s = re.sub(r'[\u0600-\u06ff][\u0600-\u06ff\u0660-\u0669 ،.؟]*[\u0600-\u06ff\u0660-\u0669؟]', lambda m: f'<span lang="ar" dir="rtl">{m[0]}</span>', s)
    s = re.sub(r'`([^`]+)`', r'<code>\1</code>', s)
    s = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', s)
    s = re.sub(r'(?<![\w*])\*([^*]+)\*(?!\w)', r'<em>\1</em>', s)
    return s


FLOW = [('A message comes in', 'from a user of your agent', 'Step 1', ''),
        ('The agent', 'the model and your system prompt', 'Step 2', ''),
        ('Its tools', 'search your documents, and your own tool', 'Steps 3 and 4', 'The result goes back to the agent. It can use a tool again before it answers.'),
        ('A structured answer', 'JSON that your code can read', 'Step 2', '')]


def flow():
    """The project as a row of boxes, with the way back from the tools to the agent."""
    boxes = ''.join(f'<li><b>{a}</b><span>{b}</span><i>{c}</i>{f"<em>{back}</em>" if back else ""}</li>' for a, b, c, back in FLOW)
    return f'<div class="flow"><ol>{boxes}</ol></div>'


def steps(rows):
    """One row for each step, from the table below {{steps}}."""
    return '<ol class="steps">' + ''.join(
        f'<li><div><h3>{inline(name)} <span>{points} points</span></h3><p>{inline(what)}</p></div><p class="steps__lab"><span>Copy from</span>{inline(lab)}</p></li>'
        for name, points, what, lab in rows) + '</ol>'


def md_to_html(md):
    lines = md.split('\n')
    out, i = [], 0
    cards = False
    while i < len(lines):
        l = lines[i]
        if l == '{{flow}}':
            out.append(flow())
            i += 1
        elif l == '{{steps}}':
            cards = True
            i += 1
        elif l.startswith('## '):
            t = l[3:]
            slug = re.sub(r'[^a-z0-9]+', '-', t.lower()).strip('-')
            out.append(f'</div></section><section class="panel brief" id="{slug}"><div><h2>{inline(t)}</h2>')
            i += 1
        elif l.startswith('|'):
            rows = []
            while i < len(lines) and lines[i].startswith('|'):
                rows.append([c.strip() for c in lines[i].strip('|').split('|')])
                i += 1
            head, body = rows[0], [r for r in rows[2:]]
            if cards:
                out.append(steps(body))
                cards = False
                continue
            t = '<div class="tablewrap"><table><thead><tr>' + ''.join(f'<th>{inline(c)}</th>' for c in head) + '</tr></thead><tbody>'
            t += ''.join('<tr>' + ''.join(f'<td data-h="{html.escape(h)}">{inline(c)}</td>' for h, c in zip(head, r)) + '</tr>' for r in body)
            out.append(t + '</tbody></table></div>')
        elif re.match(r'^(\d+\.|-) ', l):
            ordered = l[0].isdigit()
            items = []
            while i < len(lines) and re.match(r'^(\d+\.|-) ', lines[i]):
                items.append(re.sub(r'^(\d+\.|-) ', '', lines[i]))
                i += 1
            tag = 'ol' if ordered else 'ul'
            out.append(f'<{tag}>' + ''.join(f'<li>{inline(x)}</li>' for x in items) + f'</{tag}>')
        elif l == '```':
            end = lines.index('```', i + 1)
            out.append('<pre style="white-space:pre-wrap;overflow-wrap:anywhere;padding:14px 16px;border:1px solid currentColor;border-radius:8px"><code>' + html.escape('\n'.join(lines[i + 1:end]), quote=False) + '</code></pre>')
            i = end + 1
        elif l.startswith('<!--'):
            while '-->' not in lines[i]:
                i += 1
            i += 1
        elif l.strip() == '' or l.startswith('# '):
            i += 1
        else:
            out.append(f'<p>{inline(l)}</p>')
            i += 1
    h = '\n'.join(out)
    h = h.replace('</div></section>', '', 1)
    return h + '</div></section>'


def check_points(md):
    rows = [[c.strip() for c in l.strip('|').split('|')] for l in re.search(r'## Grading\n\n(\|.*?)\n\n', md, re.S).group(1).split('\n')[2:]]
    points = {re.sub(r'\*', '', r[0]): int(re.sub(r'\D', '', r[1])) for r in rows}
    project, total = points.pop('Project'), points.pop('Course total')
    exam, talk = points.pop('Theory exam'), points.pop('Presentation')
    print(f'rubric = {sum(points.values())} (must be 60) · grading = {project + exam + talk} (must be 100)')
    assert sum(points.values()) == project == 60 and total == project + exam + talk == 100 and (talk, exam) == (10, 30)
    assert list(points.values()) == [10, 15, 15, 15, 5]
    return project, total


def check_example(md):
    """Everything that the page shows of the example must stand in the saved outputs of its notebook,
    the five steps must have the same names in both notebooks, and the starter must have no outputs."""
    import nbformat
    part = md[md.index('## Finished example'):md.index('## Grading')]
    folder = os.path.join(ROOT, 'project', 'example')
    example = nbformat.read(os.path.join(folder, 'project.ipynb'), as_version=4)
    starter = nbformat.read(os.path.join(ROOT, 'project', 'starter.ipynb'), as_version=4)
    printed = '\n'.join(o.text for c in example.cells if c.cell_type == 'code' for o in c.outputs)
    run = printed[printed.index('===== needs both'):printed.index('===== has no answer')]
    for quote in re.findall(r'"([^"]+)"', part) + ['repair_status {"flat":8}', 'handbook.5', '"needs_person": false']:
        assert quote in (run if quote != 'Air conditioner does not cool' else printed), 'not in the saved run: ' + quote
    assert "'air conditioner', 'status': 'planned', 'technician_comes': 'Thursday, 10:00'" in printed
    names = re.findall(r'^\| ([^|]+?) \| \d+ \| .*\[', md[md.index('{{steps}}'):md.index('## Starter')], re.M)
    names = ['Use case'] + names
    for nb in (starter, example):
        text = '\n'.join(c.source for c in nb.cells if c.cell_type == 'markdown')
        assert re.findall(r'^## Step \d · (.+)$', text, re.M) == names, names
    assert not any(c.get('outputs') for c in starter.cells) and all(c.outputs for c in example.cells if c.cell_type == 'code')
    assert sorted(os.listdir(folder)) == ['README.md', 'documents', 'project.ipynb'], 'an old file is left in project/example'
    print('example: every quote is in the saved run, the five steps have the same names')


FORM = '''    <section class="panel brief" id="team">
      <div>
        <h2>Project form</h2>
        <p>One person per team fills this in, <strong>before Thursday 1:00 pm</strong>. Teams are 2 to 3 people, and 4 is accepted. You can submit as many times as you like. Musa sees the latest one. The form is also saved on this computer as you type.</p>
        <div class="nm-gate" id="p-gate"></div>
        <form id="team-form" class="tform" data-name-field>
          <div class="f"><label for="p-m1">Member 1</label><input type="text" id="p-m1" name="m1" maxlength="80" required></div>
          <div class="f"><label for="p-m2">Member 2</label><input type="text" id="p-m2" name="m2" maxlength="80" required></div>
          <div class="f"><label for="p-m3">Member 3 (optional)</label><input type="text" id="p-m3" name="m3" maxlength="80"></div>
          <div class="f"><label for="p-m4">Member 4 (optional)</label><input type="text" id="p-m4" name="m4" maxlength="80"></div>
          <div class="f wide"><label for="p-desc">Short description</label>
            <textarea id="p-desc" name="desc" rows="4" maxlength="800" required placeholder="Example: our agent helps the guests of a small hotel. It searches the house rules and looks up free rooms."></textarea></div>
          <div class="f wide"><label for="p-repo">GitHub repo link</label><input type="text" id="p-repo" name="repo" maxlength="200" required placeholder="https://github.com/..."></div>
        </form>
        <div class="rowline" style="margin-top:var(--s3)" id="p-buttons">
          <button type="button" class="btn" id="send">Submit</button>
          <button type="button" class="btn btn--ghost" id="export">Export as text</button>
          <button type="button" class="btn btn--ghost" id="clear">Clear form</button>
          <span class="small" id="status" role="status"></span>
        </div>
        <textarea id="out" class="hidden" rows="8" readonly aria-label="The form as text"></textarea>
      </div>
    </section>'''

STYLE = '''    .brief { margin-bottom: var(--s4); }
    .brief h2 { font-family: var(--font-display); font-size: var(--fs-h2); margin-bottom: var(--s3); }
    .panel { background: var(--card); border: 1px solid var(--border); border-radius: var(--radius); padding: var(--s4); }
    .brief p, .brief li { max-width: 78ch; }
    .tablewrap { overflow-x: auto; margin: var(--s3) 0; }
    .brief table { width: 100%; border-collapse: collapse; }
    @media (min-width: 641px) { .brief table { min-width: 34rem; } }
    .brief th, .brief td { text-align: left; padding: 0.6rem 0.75rem; border-bottom: 1px solid var(--border); vertical-align: top; font-size: var(--fs-small); }
    .brief thead th { background: var(--ink); color: var(--text-on-dark); font-size: 0.72rem; letter-spacing: .08em; text-transform: uppercase; }
    .brief tbody tr:nth-child(even) td { background: var(--card-2); }
    .brief h3 { font-size: var(--fs-h3); margin: 0 0 var(--s2); }
    .brief ol, .brief ul { padding-left: 1.4rem; }
    .brief li + li { margin-top: var(--s2); }
    [hidden] { display: none !important; }
    .page-hero .btn--on-dark { color: var(--ink); margin: 0 var(--s2) var(--s2) 0; }
    .brief .btn { margin: var(--s2) var(--s2) 0 0; }
    .flow ol { list-style: none; padding: 0; margin: var(--s3) 0; display: grid; gap: 1.6rem; grid-template-columns: repeat(4, 1fr); }
    .flow li { margin: 0 !important; position: relative; background: var(--card-2); border: 2px solid var(--teal); border-radius: var(--radius-sm); padding: var(--s3); display: grid; gap: 4px; align-content: start; }
    .flow li:first-child { border-color: var(--amber); }
    .flow li + li::before { content: "→"; position: absolute; left: -1.45rem; top: 50%; transform: translateY(-50%); font-size: 1.3rem; font-weight: 700; color: var(--teal); }
    .flow li span { font-size: var(--fs-small); color: var(--text-muted); }
    .flow i { font-style: normal; font-size: 0.78rem; font-weight: 700; color: var(--teal-dark); }
    .flow ol { padding-bottom: 3.4rem; }
    .flow em { position: absolute; top: calc(100% + 4px); right: 50%; width: calc(100% + 1.6rem); padding: 0.45rem 0.5rem 0.4rem; border: 2px solid var(--coral); border-top: 0; border-radius: 0 0 12px 12px; font-style: normal; font-size: 0.78rem; font-weight: 700; line-height: 1.3; text-align: center; color: var(--coral-ink); }
    .flow em::before { content: "\\25B2"; position: absolute; left: -0.55rem; top: -0.55rem; font-size: 0.95rem; line-height: 1; color: var(--coral); }
    .steps { list-style: none; counter-reset: step; padding: 0 !important; margin: var(--s3) 0 0; }
    .steps li { counter-increment: step; max-width: none; margin: 0 !important; padding: var(--s3) 0; border-top: 1px solid var(--border); display: grid; grid-template-columns: 2.6rem 1fr 11rem; gap: var(--s3); align-items: start; }
    .steps li::before { content: counter(step); display: grid; place-items: center; width: 2.4rem; height: 2.4rem; border-radius: 50%; background: var(--teal); color: #fff; font-weight: 700; }
    .steps p { margin: 0; }
    .steps h3 span { margin-left: var(--s2); font-family: var(--font-body, inherit); font-size: 0.78rem; font-weight: 700; color: var(--teal-dark); white-space: nowrap; }
    .steps__lab { font-size: var(--fs-small); }
    .steps__lab span { display: block; font-size: 0.72rem; font-weight: 700; color: var(--text-muted); }
    @media (max-width: 640px) { .brief table:has(th:nth-child(3)), .brief table:has(th:nth-child(3)) tbody, .brief table:has(th:nth-child(3)) tr, .brief table:has(th:nth-child(3)) td { display: block; } .brief table:has(th:nth-child(3)) thead { display: none; } .brief table:has(th:nth-child(3)) td { border: 0; padding: 0.15rem 0.75rem; } .brief table:has(th:nth-child(3)) td:first-child { font-weight: 700; padding-top: 0.7rem; } .brief table:has(th:nth-child(3)) tr { border-bottom: 1px solid var(--border); padding-bottom: 0.6rem; } .brief table:has(th:nth-child(3)) td:not(:first-child)::before { content: attr(data-h) ": "; color: var(--text-muted); } .brief td:empty { display: none !important; } }
    @media (max-width: 760px) { .flow ol { grid-template-columns: 1fr; } .flow li + li::before { content: "↓"; left: 50%; top: -0.85rem; transform: translate(-50%, -50%); } .flow ol { padding-bottom: 0; } .flow em { position: static; width: auto; margin-top: 4px; border: 2px solid var(--coral); border-radius: 8px; } .flow em::before { content: "\\2191\\00a0"; position: static; font-size: inherit; }
      .steps li { grid-template-columns: 2.6rem 1fr; } .steps__lab { grid-column: 2; } .steps__lab span { display: inline; margin-right: 0.4rem; } }
    .toc { display: flex; flex-wrap: wrap; gap: var(--s2); margin-bottom: var(--s4); }
    .toc a { font-size: var(--fs-small); font-weight: 600; text-decoration: none; padding: 0.3rem 0.8rem; border: 1px solid var(--border); border-radius: 999px; background: var(--card); }
    .tform { display: grid; gap: var(--s3); grid-template-columns: repeat(auto-fit, minmax(min(22rem, 100%), 1fr)); }
    .tform .f { display: grid; gap: 4px; align-content: start; }
    .tform label { font-size: var(--fs-small); font-weight: 700; }
    .tform .wide { grid-column: 1 / -1; }
    .tform input, .tform select, .tform textarea, #out { font: inherit; font-weight: 400; padding: 0.55rem 0.7rem; border: 1px solid var(--border); border-radius: var(--radius-sm); background: var(--paper); }
    #out { width: 100%; margin-top: var(--s3); font-family: var(--font-mono); font-size: 0.85rem; }
    .hidden, .tform [hidden] { display: none; }
    .tform textarea { resize: vertical; }
    .rowline { display: flex; gap: var(--s3); align-items: center; flex-wrap: wrap; }'''

SCRIPT = '''  <script src="../assets/store.js"></script>
  <script src="../assets/names.js"></script>
  <script>
    (function () {
      'use strict';
      var $ = function (id) { return document.getElementById(id); };

      var form = $('team-form'), out = $('out'), status = $('status'), busy = true;
      var KEY = 'project-team', LAST = 'project-submitted', saved = Store.get(KEY, {});
      var FIELDS = Array.prototype.filter.call(form.elements, function (el) { return el.name; });
      FIELDS.forEach(function (el) { if (saved[el.name]) el.value = saved[el.name]; });

      function data() { var d = {}; FIELDS.forEach(function (el) { d[el.name] = el.value.trim(); }); return d; }
      function members(d) { return [d.m1, d.m2, d.m3, d.m4].filter(Boolean); }
      function when(iso) { return new Date(iso).toLocaleString('en-GB', { weekday: 'short', day: 'numeric', month: 'short', hour: '2-digit', minute: '2-digit' }); }
      function showLast() {
        var t = Store.get(LAST, null);
        status.textContent = t ? (Store.pending() ? 'Saved here. It will be sent when the internet is back.' : '✓ Submitted ' + when(t)) : '';
      }
      function changed() { if (busy) return; Store.set(KEY, data()); status.textContent = 'Saved on this computer, not submitted yet'; }
      form.addEventListener('input', changed);
      form.addEventListener('change', changed);
      form.addEventListener('submit', function (e) { e.preventDefault(); });
      Names.start({ gate: $('p-gate'), fields: [$('p-m1'), $('p-m2'), $('p-m3'), $('p-m4')],
        toggle: function (on) { $('p-buttons').hidden = !on; }, ready: function () { busy = false; } });
      showLast();

      function text() {
        var d = data();
        return ['PROJECT', 'Members: ' + members(d).join(', '), 'Description: ' + d.desc, 'Repo: ' + d.repo].join('\\n');
      }
      $('export').addEventListener('click', function () { out.value = text(); out.classList.remove('hidden'); out.focus(); out.select(); });
      $('send').addEventListener('click', function () {
        var d = data(), m = members(d);
        Store.set(KEY, d);
        var say = !d.m1 ? 'Choose member 1 first.' : !d.m2 ? 'Choose member 2. A team has at least two people.' :
          m.some(function (n, i) { return m.map(Names.key).indexOf(Names.key(n)) !== i; }) ? 'The same person is in the team twice.' :
          !d.desc ? 'Write a short description.' : !d.repo ? 'Add the link to your GitHub repo.' :
          !/^https?:\\/\\/(www\\.)?github\\.com\\/[^\\/\\s]+\\/[^\\/\\s]+/i.test(d.repo) ? 'The link should look like https://github.com/your-name/your-repo' : '';
        if (say) { status.textContent = say; return; }
        Store.submit('project-team', { name: m.join(', '), payload: d });
        Store.set(LAST, new Date().toISOString());
        showLast();
      });
      Store.onSync(function () { if (Store.get(LAST, null) && !/not submitted/.test(status.textContent)) showLast(); });
      $('clear').addEventListener('click', function () {
        if (!window.confirm('Clear the form on this computer? Anything already submitted stays with Musa.')) return;
        Store.remove(KEY); window.location.reload();
      });
    })();
  </script>'''


def main():
    md = open(os.path.join(ROOT, 'content', 'project-brief.md'), encoding='utf-8').read()
    check_points(md)
    check_example(md)
    body_html = md_to_html(md)
    sections = re.findall(r'<section class="panel brief" id="([^"]+)"><div><h2>(.*?)</h2>', body_html)
    toc = '<nav class="toc" aria-label="On this page">' + ''.join(f'<a href="#{s}">{t}</a>' for s, t in sections) + '<a href="#team">Project form</a></nav>'
    body = f'''    <section class="section--tight">
      <div class="container">
        {toc}
{body_html}
{FORM}
      </div>
    </section>
'''
    out = page('../', 'Project', 'Build an AI agent for a real use case',
               'A team of 2 or 3 builds one agent. It searches your documents, uses a tool of your own, and gives a structured answer. Submit before Thursday 1:00 pm.',
               body, css_links=['../assets/names.css'], style=STYLE, scripts=SCRIPT,
               hero_extra='\n        <p><a class="btn btn--on-dark" href="#the-five-steps">The five steps</a> <a class="btn btn--on-dark" href="' + LINKS['STARTER'] + '" target="_blank" rel="noopener">Starter notebook</a> <a class="btn btn--on-dark" href="#team">Project form</a></p>')
    with open(os.path.join(ROOT, 'project', 'index.html'), 'w', encoding='utf-8', newline='\n') as fh:
        fh.write(out)
    print('wrote project/index.html')


if __name__ == '__main__':
    main()
