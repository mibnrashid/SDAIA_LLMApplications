"""build_project.py — render content/project-brief.md into project/index.html.

    python tools/build_project.py

The markdown is converted with a tiny converter (headings, paragraphs,
lists, tables, code blocks, bold, links, folded parts, evenings) so the page never
drifts from the brief. Numbers of the finished example are compared with its README.
The page adds the "Project submission" form (saved to localStorage, exportable as
text). Also checks that the rubric adds to 60 and the grading to 100.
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


FLOW = [('A message comes in', 'five realistic examples', 'your idea'), ('The model fills in a form', 'and your code reads it', 'Labs 1A, 1B'),
        ('Your documents or tools', 'add the facts', 'Labs 2A, 2B or 3A'), ('An answer goes out', 'with its source', 'Lab 2B')]


def flow():
    """The project as a row of boxes, with the test under it."""
    boxes = ''.join(f'<li><b>{a}</b><span>{b}</span><i>{c}</i></li>' for a, b, c in FLOW)
    return (f'<div class="flow"><ol>{boxes}</ol><p><b>A test counts how many answers are right,</b> before and after one change <i>Lab 4A</i></p>'
            '<p><b>One attack</b> shows where the app breaks <i>Lab 4B</i></p></div>')


def week(rows):
    """One card for each evening, from the table below {{week}}."""
    out = ''
    for day, do, lab, done, points in rows:
        pts = f'<span class="wk__p">{points} points</span>' if points else ''
        out += (f'<li class="wk" data-night="{day.split()[0]}"><h3>{day}{pts}</h3><p><b>{inline(do)}</b></p>'
                f'<p><span>Copy from</span>{inline(lab)}</p><p><span>Done when</span>{inline(done)}</p></li>')
    return f'<ol class="week">{out}</ol>'


def md_to_html(md):
    lines = md.split('\n')
    out, i = [], 0
    cards = False
    while i < len(lines):
        l = lines[i]
        if l.startswith(':::fold '):
            out.append(f'<details class="fold"><summary>{inline(l[8:])}</summary><div>')
            i += 1
        elif l.startswith(':::night '):
            day, short = l[9:].split(' | ')
            out.append(f'<div class="night" data-night="{day}" data-short="{html.escape(short)}"><h3>{day}</h3>')
            i += 1
        elif l == ':::':
            j = max((k for k, x in enumerate(out) if x.startswith(('<details', '<div class="night"')) and '<!--end-->' not in x), default=0)
            out[j] += '<!--end-->'
            out.append('</div></details>' if out[j].startswith('<details') else '</div>')
            i += 1
        elif l == '{{flow}}':
            out.append(flow())
            i += 1
        elif l == '{{week}}':
            cards = True
            i += 1
        elif l.startswith('```'):
            j = i + 1
            while not lines[j].startswith('```'):
                j += 1
            out.append('<pre class="tree">' + html.escape('\n'.join(lines[i + 1:j])) + '</pre>')
            i = j + 1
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
                out.append(week(body))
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
    assert list(points.values()) == [8, 12, 15, 15, 10]
    return project, total


def check_example(md):
    """Every number and quote of the example must stand in the README of the real project."""
    part = md[md.index('## A finished example'):md.index('## The starter notebook')]
    readme = open(os.path.join(ROOT, 'project', 'example', 'README.md'), encoding='utf-8').read()
    for group, before, after in re.findall(r'\| \**([\w ]+?)\** \| \**(\d+ of \d+)\** \| \**(\d+ of \d+)\** \|', part):
        row = f'| {"ALL" if group == "all" else group} | {before} | {after} |'
        assert row in readme, row
    for quote in ['hi, water comming from the celing in the bathroom since 10 min, its getting worse!! flat 14', 'مكيف غرفة النوم ما يبرد من أمس',
                  'Close the main water valve beside the front door, then phone extension 5. The technician will come within 60 minutes.',
                  'problem = water, room = bathroom, urgency = now, needs_person = True', '17 of 20', '20 of 20']:
        assert quote in part and quote in readme, quote


FORM = '''    <section class="panel brief" id="team">
      <div>
        <h2>Project form</h2>
        <p>One person per team fills this in. Submit it on <strong>Sunday night</strong> with your team and idea, on <strong>Monday night</strong> with the repo link, and on <strong>Thursday before 1:00 pm</strong> when everything is in the repo. Musa sees the latest one. What you type is also kept on this computer.</p>
        <div class="nm-gate" id="p-gate"></div>
        <form id="team-form" class="tform" data-name-field>
          <div class="f wide"><label for="p-team">Team name</label><input type="text" id="p-team" name="team" maxlength="60"></div>
          <div class="f"><label for="p-m1">You</label><input type="text" id="p-m1" name="m1" maxlength="80"></div>
          <div class="f"><label for="p-m2">Member 2</label><input type="text" id="p-m2" name="m2" maxlength="80"></div>
          <div class="f"><label for="p-m3">Member 3 (optional)</label><input type="text" id="p-m3" name="m3" maxlength="80"></div>
          <div class="f wide"><label for="p-desc">The problem: who has it, and what do they do today?</label>
            <textarea id="p-desc" name="desc" rows="3" maxlength="800" placeholder="Example: the front desk of a small clinic reads 80 messages a day and forwards each one by hand."></textarea></div>
          <div class="f wide"><label for="p-io">What goes in, and what comes out?</label>
            <textarea id="p-io" name="io" rows="2" maxlength="500" placeholder="Example: in, one patient message. Out, the department, how urgent it is, and the day they prefer."></textarea></div>
          <div class="f wide"><label for="p-kind">Main part</label>
            <select id="p-kind" name="kind">
              <option value="">Choose one</option>
              <option>Knowledge with sources</option><option>Tools</option><option>Both</option><option>Not decided yet</option>
            </select></div>
          <div class="f wide"><label for="p-repo">GitHub repo link (from Monday night, final by Thursday 1:00 pm)</label><input type="text" id="p-repo" name="repo" maxlength="200" placeholder="https://github.com/..."></div>
        </form>
        <div class="rowline" style="margin-top:var(--s3)" id="p-buttons">
          <button type="button" class="btn" id="send">Submit</button>
          <button type="button" class="btn btn--ghost" id="export">Show as text</button>
          <button type="button" class="btn btn--ghost" id="clear">Clear form</button>
          <span class="small" id="status" role="status"></span>
        </div>
        <textarea id="out" class="hidden" rows="10" readonly aria-label="The form as text"></textarea>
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
    pre.tree { background: var(--ink); color: #e8ecf5; padding: var(--s3); border-radius: var(--radius-sm); overflow-x: auto; font-size: 0.85rem; }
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
    .flow p { max-width: none; margin: var(--s2) 0; padding: var(--s2) var(--s3); border-left: 4px solid var(--coral); background: var(--card-2); border-radius: 0 var(--radius-sm) var(--radius-sm) 0; }
    .flow p i { float: right; }
    .week { list-style: none; padding: 0 !important; display: grid; gap: var(--s3); grid-template-columns: repeat(auto-fit, minmax(11.5rem, 1fr)); }
    .wk { margin: 0 !important; border: 1px solid var(--border); border-top: 5px solid var(--teal); border-radius: var(--radius-sm); padding: var(--s3); background: var(--card); }
    .wk p { font-size: var(--fs-small); margin: 0 0 var(--s2); }
    .wk p span { display: block; font-size: 0.72rem; font-weight: 700; color: var(--text-muted); }
    .wk__p { display: block; font-size: 0.78rem; font-weight: 700; color: var(--teal-dark); }
    .wk.now { border-color: var(--coral); background: #fff8f4; }
    .wk.now h3::before { content: "Now · "; color: var(--coral-ink); }
    .night + .night { margin-top: var(--s4); }
    .nights { display: flex; flex-wrap: wrap; gap: var(--s2); margin-bottom: var(--s3); }
    .nights button { font: inherit; font-size: var(--fs-small); font-weight: 600; padding: 0.3rem 0.9rem; border: 1px solid var(--border); border-radius: 999px; background: var(--card); cursor: pointer; }
    .nights button[aria-pressed="true"] { background: var(--ink); color: #fff; }
    .night[hidden] { display: none; }
    .fold { border: 1px solid var(--border); border-radius: var(--radius-sm); margin: var(--s2) 0; background: var(--card); }
    .fold summary { cursor: pointer; font-weight: 700; padding: 0.7rem 1rem; }
    .fold > div { padding: 0 1rem 0.6rem; }
    @media (max-width: 640px) { .brief table:has(th:nth-child(4)), .brief table:has(th:nth-child(4)) tbody, .brief table:has(th:nth-child(4)) tr, .brief table:has(th:nth-child(4)) td { display: block; } .brief table:has(th:nth-child(4)) thead { display: none; } .brief table:has(th:nth-child(4)) td { border: 0; padding: 0.15rem 0.75rem; } .brief table:has(th:nth-child(4)) td:first-child { font-weight: 700; padding-top: 0.7rem; } .brief table:has(th:nth-child(4)) tr { border-bottom: 1px solid var(--border); padding-bottom: 0.6rem; } .brief table:has(th:nth-child(4)) td:not(:first-child)::before { content: attr(data-h) ": "; color: var(--text-muted); } .brief td:empty { display: none !important; } }
    .copy { position: relative; }
    .copy button { position: absolute; top: 8px; right: 8px; font: inherit; font-size: 0.78rem; font-weight: 700; padding: 0.25rem 0.7rem; border: 0; border-radius: 999px; background: var(--teal-bright); color: var(--ink); cursor: pointer; }
    @media (max-width: 760px) { .flow ol { grid-template-columns: 1fr; } .flow li + li::before { content: "↓"; left: 50%; top: -0.85rem; transform: translate(-50%, -50%); } .flow p i { float: none; display: block; } }
    .toc { display: flex; flex-wrap: wrap; gap: var(--s2); margin-bottom: var(--s4); }
    .toc a { font-size: var(--fs-small); font-weight: 600; text-decoration: none; padding: 0.3rem 0.8rem; border: 1px solid var(--border); border-radius: 999px; background: var(--card); }
    .tform { display: grid; gap: var(--s3); grid-template-columns: repeat(auto-fit, minmax(16rem, 1fr)); }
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

      // Tonight: show one evening. A night ends at 5:00 in the morning, Riyadh time (UTC+3)
      var nights = Array.prototype.slice.call(document.querySelectorAll('.night')), names = nights.map(function (n) { return n.getAttribute('data-night'); });
      var day = Math.floor((Date.now() + (3 - 5) * 3600000 - Date.UTC(2026, 11, 27)) / 86400000);
      day = Math.max(0, Math.min(names.length - 1, day));
      var bar = document.createElement('div'); bar.className = 'nights';
      function pick(k) {
        nights.forEach(function (n, i) { n.hidden = i !== k; });
        Array.prototype.forEach.call(bar.children, function (b, i) { b.setAttribute('aria-pressed', i === k); });
      }
      names.forEach(function (n, i) { var b = document.createElement('button'); b.type = 'button'; b.textContent = n; b.onclick = function () { pick(i); }; bar.appendChild(b); });
      nights[0].parentNode.insertBefore(bar, nights[0]); pick(day);
      $('hero-tonight').textContent = 'For ' + names[day] + (day < 4 ? ' night: ' : ': ') + nights[day].getAttribute('data-short') + '.';
      document.querySelectorAll('.wk')[day].classList.add('now');
      document.querySelectorAll('.night pre').forEach(function (p) {
        var box = document.createElement('div'), b = document.createElement('button'); box.className = 'copy'; b.type = 'button'; b.textContent = 'Copy';
        p.parentNode.insertBefore(box, p); box.appendChild(p); box.appendChild(b);
        b.onclick = function () { navigator.clipboard.writeText(p.textContent).then(function () { b.textContent = 'Copied'; }, function () { b.textContent = 'Select the text and copy it'; }); };
      });

      var form = $('team-form'), out = $('out'), status = $('status'), busy = true;
      var KEY = 'project-team', LAST = 'project-submitted', saved = Store.get(KEY, {});
      var FIELDS = Array.prototype.filter.call(form.elements, function (el) { return el.name; });
      FIELDS.forEach(function (el) { if (saved[el.name]) el.value = saved[el.name]; });

      function data() { var d = {}; FIELDS.forEach(function (el) { d[el.name] = el.value.trim(); }); return d; }
      function members(d) { return [d.m1, d.m2, d.m3].filter(Boolean); }
      function when(iso) { return new Date(iso).toLocaleString('en-GB', { weekday: 'short', day: 'numeric', month: 'short', hour: '2-digit', minute: '2-digit' }); }
      function showLast() {
        var t = Store.get(LAST, null);
        status.textContent = t ? (Store.pending() ? 'Saved here. It will be sent when the internet is back.' : '✓ Submitted ' + when(t)) : '';
      }
      function changed() { if (busy) return; Store.set(KEY, data()); status.textContent = 'Saved on this computer, not submitted yet'; }
      form.addEventListener('input', changed);
      form.addEventListener('change', changed);
      form.addEventListener('submit', function (e) { e.preventDefault(); });
      Names.start({ gate: $('p-gate'), fields: [$('p-m1'), $('p-m2'), $('p-m3')],
        toggle: function (on) { $('p-buttons').hidden = !on; }, ready: function () { busy = false; } });
      showLast();

      function text() {
        var d = data();
        return ['PROJECT', 'Team: ' + d.team, 'Members: ' + members(d).join(', '), 'Problem: ' + d.desc,
                'In and out: ' + d.io, 'Main part: ' + d.kind, 'Repo: ' + d.repo].join('\\n');
      }
      $('export').addEventListener('click', function () { out.value = text(); out.classList.remove('hidden'); out.focus(); out.select(); });
      $('send').addEventListener('click', function () {
        var d = data(), m = members(d);
        Store.set(KEY, d);
        var say = !d.team ? 'Write a team name first.' : !d.m1 ? 'Choose your own name first.' :
          m.length < 2 ? 'Add at least one more member. Teams are 2 or 3 people.' :
          m.some(function (n, i) { return m.map(Names.key).indexOf(Names.key(n)) !== i; }) ? 'The same person is in the team twice.' :
          !d.desc ? 'Describe the problem in a sentence or two.' : !d.io ? 'Write what goes in and what comes out.' :
          d.repo && !/^https?:\\/\\//.test(d.repo) ? 'The repo link should start with https://' : '';
        if (say) { status.textContent = say; return; }
        Store.submit('project-team', { team: d.team, name: m.join(', '), payload: d });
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
    out = page('../', 'Project', 'Build an LLM application for a real problem',
               'A team of 2 or 3 builds one app that answers one kind of message, and shows with a test how often it is right.',
               body, css_links=['../assets/names.css'], style=STYLE, scripts=SCRIPT,
               hero_extra=f'\n        <p id="hero-tonight" style="color:#fff;font-weight:600"></p>\n        <p><a class="btn btn--on-dark" href="#tonight">The steps for tonight</a> <a class="btn btn--on-dark" href="{LINKS["STARTER"]}" target="_blank" rel="noopener">Starter notebook, from Tuesday</a></p>')
    with open(os.path.join(ROOT, 'project', 'index.html'), 'w', encoding='utf-8', newline='\n') as fh:
        fh.write(out)
    print('wrote project/index.html')


if __name__ == '__main__':
    main()
