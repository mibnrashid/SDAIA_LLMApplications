"""build_project.py — render content/project-brief.md into project/index.html.

    python tools/build_project.py

The markdown is converted with a tiny converter (headings, paragraphs,
lists, tables, code blocks, bold) so the page never drifts from the brief.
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


def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r'`([^`]+)`', r'<code>\1</code>', s)
    s = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', s)
    s = re.sub(r'(?<![\w*])\*([^*]+)\*(?!\w)', r'<em>\1</em>', s)
    return s


def md_to_html(md):
    lines = md.split('\n')
    out, i = [], 0
    while i < len(lines):
        l = lines[i]
        if l.startswith('```'):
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
            t = '<div class="tablewrap"><table><thead><tr>' + ''.join(f'<th>{inline(c)}</th>' for c in head) + '</tr></thead><tbody>'
            t += ''.join('<tr>' + ''.join(f'<td>{inline(c)}</td>' for c in r) + '</tr>' for r in body)
            out.append(t + '</tbody></table></div>')
        elif re.match(r'^(\d+\.|-) ', l):
            ordered = l[0].isdigit()
            items = []
            while i < len(lines) and re.match(r'^(\d+\.|-) ', lines[i]):
                items.append(re.sub(r'^(\d+\.|-) ', '', lines[i]))
                i += 1
            tag = 'ol' if ordered else 'ul'
            out.append(f'<{tag}>' + ''.join(f'<li>{inline(x)}</li>' for x in items) + f'</{tag}>')
        elif l.strip() == '' or l.startswith('# ') or l.startswith('<!--'):
            i += 1
        else:
            out.append(f'<p>{inline(l)}</p>')
            i += 1
    h = '\n'.join(out)
    h = h.replace('</div></section>', '', 1)
    return h + '</div></section>'


def check_points(md):
    rub = re.search(r'## Project rubric \(60\).*?\n\n(\|.*?)\n\n', md, re.S).group(1)
    rubric = sum(int(r.split('|')[2]) for r in rub.split('\n')[2:])
    grade = re.search(r'## Grading.*?\n\n.*?\n\n(\|.*?)\n\n', md, re.S).group(1).split('\n')[2:]
    base = sum(int(re.sub(r'\D', '', r.split('|')[2])) for r in grade if '**Total**' not in r)
    print(f'rubric = {rubric} (must be 60) · grading = {base} (must be 100)')
    assert rubric == 60 and base == 100
    return rubric, base


FORM = '''    <section class="panel brief" id="team">
      <div>
        <h2>Project form</h2>
        <p>One person per team fills this in. Submit it on <strong>Sunday night</strong> with your team and idea, and <strong>again on Thursday before 1:00</strong> with the final repo link. You can submit as often as you like. Musa sees the latest one. What you type is also kept on this computer.</p>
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
          <div class="f wide"><label for="p-repo">GitHub repo link (needed by Thursday at 1:00)</label><input type="text" id="p-repo" name="repo" maxlength="200" placeholder="https://github.com/..."></div>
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
               'Teams of 2–3 choose their own problem, build, test and present on Thursday. This page has the steps, the grading, the deadlines, ten ideas, the repo template and the form.',
               body, css_links=['../assets/names.css'], style=STYLE, scripts=SCRIPT)
    with open(os.path.join(ROOT, 'project', 'index.html'), 'w', encoding='utf-8', newline='\n') as fh:
        fh.write(out)
    print('wrote project/index.html')


if __name__ == '__main__':
    main()
