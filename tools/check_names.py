"""check_names.py: the names list on every form, in a real browser against a small fake server.

    python tools/check_names.py            (add --shots <folder> to save pictures)

The fake server answers the same calls as content/supabase-names.sql, so this
never touches the real database. Checked: wrong class code, a new name, an
existing name with other capitals and spaces, no internet, the whole pre-test,
the project form with four members, the teams on the results page (also from the
old form, invented rows), and the Names tab.
"""
import json
import os
import re
import sys

from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
URL = 'file:///' + ROOT.replace('\\', '/').replace(' ', '%20') + '/'
SHOTS = sys.argv[sys.argv.index('--shots') + 1] if '--shots' in sys.argv else ''
CODE, PASS = 'test-code', 'test-password'          # only for the fake server
fails, done = [], 0
LONG = ['عبدالرحمن بن عبدالعزيز بن محمد آل عبداللطيف الاسم المخترع', 'عبدالمحسن بن عبدالرحمن بن إبراهيم آل عبدالقادر الاسم المخترع']      # invented


def project(at, desc, repo='', **more):
    """An invented project row, as the old or the new form sends it."""
    p = dict(more, desc=desc, repo=repo)
    names = ', '.join(p[k] for k in ('m1', 'm2', 'm3', 'm4') if p.get(k))
    return dict(id=desc, kind='project-team', name=names[:120], team=p.get('team'), payload=p, created_at=f'2026-12-{at}:00:00Z')


def clean(s):
    return re.sub(r'\s+', ' ', s or '').strip()


class Server:
    def __init__(self):
        self.names, self.rows, self.code, self.up, self.calls = ['Sara Omar', 'Ahmed Ali', 'Noura Hassan'], [], CODE, True, []

    def find(self, n):
        return next((x for x in self.names if x.lower() == clean(n).lower()), None)

    def handle(self, route):
        req = route.request
        if not self.up:
            return route.abort('internetdisconnected')
        head = {'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Headers': '*', 'Access-Control-Allow-Methods': '*'}
        if req.method == 'OPTIONS':
            return route.fulfill(status=204, headers=head)
        name, b = req.url.split('?')[0].split('/')[-1], json.loads(req.post_data or '{}')
        self.calls.append(name)

        def ok(x, status=200):
            route.fulfill(status=status, headers=head, content_type='application/json', body='' if x is None else json.dumps(x))

        def no(msg):
            ok({'code': 'P0001', 'message': msg}, 400)
        if name == 'submissions':
            self.rows.append(b if isinstance(b, dict) else b[0])
            return ok(None, 201)
        if name in ('get_names', 'add_name'):
            if clean(b['p_code']).lower() != self.code:
                return no('wrong class code')
            if name == 'get_names':
                return ok([{'name': n} for n in sorted(self.names, key=str.lower)])
            n = self.find(b['p_name'])
            if not n:
                n = clean(b['p_name'])
                self.names.append(n)
            return ok(n)
        if b.get('pass') != PASS:
            return no('wrong password')
        if name == 'get_results':
            return ok([{'created_at': '2026-12-27T07:00:00Z', **r} for r in self.rows])
        if name == 'admin_list_names':
            return ok([{'name': n, 'added_by': 'instructor', 'created_at': '2026-12-26T20:00:00Z'} for n in sorted(self.names)])
        if name == 'admin_add_names':
            new = [clean(n) for n in re.split(r'[,\n]', b['p_names']) if clean(n) and not self.find(n)]
            self.names += new
            return ok(len(new))
        if name == 'admin_remove_name':
            self.names = [n for n in self.names if n != b['p_name']]
            return ok(1)
        if name == 'admin_merge_names':
            to, k = self.find(b['p_to']), 0
            for r in self.rows:
                if clean(r.get('name')).lower() == clean(b['p_from']).lower():
                    r['name'], k = to, k + 1
            self.names = [n for n in self.names if n.lower() != clean(b['p_from']).lower()]
            return ok(k)
        if name == 'admin_set_code':
            self.code = b['p_code']
            return ok(None)
        no('unknown call ' + name)


def check(what, good, more=''):
    global done
    done += 1
    if not good:
        fails.append(what)
    print(('  ok   ' if good else '  FAIL ') + what + ('' if good else f'   {more}'))


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    with sync_playwright() as p:
        br = p.chromium.launch(channel='chrome')

        def fresh(srv, path, width=1280):
            ctx = br.new_context(viewport={'width': width, 'height': 800})
            ctx.route('**/*.supabase.co/**', srv.handle)
            pg = ctx.new_page()
            pg.set_default_timeout(8000)
            pg.errs = []
            pg.on('pageerror', lambda e: pg.errs.append(str(e)))
            pg.on('dialog', lambda d: d.accept())
            pg.goto(URL + path)
            return ctx, pg

        def shot(pg, name):
            if SHOTS:
                os.makedirs(SHOTS, exist_ok=True)
                pg.screenshot(path=os.path.join(SHOTS, name + '.png'), full_page=True)

        def code(pg, c=CODE):
            pg.fill('#names-code', c)
            pg.click('.nm-gate .btn')

        print('Pre-test')
        s = Server()
        ctx, pg = fresh(s, 'assessment/pretest.html')
        check('the name is hidden until the class code is right', not pg.is_visible('#t-name') and pg.is_visible('#names-code'))
        shot(pg, 'n1-code')
        code(pg, 'wrong')
        pg.wait_for_selector('.nm-bad')
        check('a wrong code says so and lets you try again', 'not right' in pg.inner_text('.nm-gate') and not pg.is_visible('#t-name'))
        code(pg)
        pg.wait_for_selector('#t-name', state='visible')
        pg.click('#t-name')
        check('three names are offered', pg.locator('.nm-menu li').count() == 3, pg.inner_text('.nm-menu'))
        pg.keyboard.type('omar')
        check('typing a family name finds the person', 'Sara Omar' in pg.inner_text('.nm-menu'))
        shot(pg, 'n2-list')
        pg.fill('#t-name', '  sara   OMAR ')
        pg.keyboard.press('Enter')
        check('other capitals and spaces give the name on the list', pg.input_value('#t-name') == 'Sara Omar' and len(s.names) == 3)
        shot(pg, 'n3-chosen')
        pg.click('.nm-done button')
        pg.fill('#t-name', 'Khalid Al-Harbi')
        check('a missing name can be added', 'Add "Khalid Al-Harbi"' in pg.inner_text('.nm-menu'), pg.inner_text('.nm-menu'))
        pg.keyboard.press('Enter')
        pg.wait_for_selector('.nm-done', state='visible')
        check('the new name reaches the server', 'Khalid Al-Harbi' in s.names and pg.input_value('#t-name') == 'Khalid Al-Harbi')
        pg.click('#t-start-form button[type=submit]')
        for i in range(20):
            pg.keyboard.press('ABCD'[i % 4])
            if i == 6:
                pg.reload()                              # a crash in the middle loses nothing
                check('after a reload the name and seven answers are still there',
                      pg.input_value('#t-name') == 'Khalid Al-Harbi' and pg.is_visible('#t-resume'))
                pg.click('#t-start-form button[type=submit]')
            pg.click('#t-next')
        pg.click('#t-submit')
        pg.wait_for_function("document.getElementById('t-sync') && /Sent/.test(document.getElementById('t-sync').textContent)")
        r = s.rows[0]
        check('the result is sent with name, score and letters', r['name'] == 'Khalid Al-Harbi' and r['kind'] == 'pretest' and len(r['answers']) == 20, r)
        check('20 explanations are shown', pg.locator('#t-answers .rv').count() == 20)
        shot(pg, 'n4-result')
        check('no script errors', not pg.errs, pg.errs)

        print('Project form')
        pg.goto(URL + 'project/index.html')
        pg.wait_for_selector('.nm-done', state='visible')
        check('the class code is not asked again and the name is filled in', pg.input_value('#p-m1') == 'Khalid Al-Harbi')
        pg.click('#send')
        says = lambda: pg.inner_text('#status')
        check('a missing second member is explained', 'member 2' in says(), says())
        for f, n in (('#p-m2', 'noura'), ('#p-m3', LONG[0]), ('#p-m4', LONG[1])):
            pg.click(f)
            pg.keyboard.type(n)
            pg.keyboard.press('Enter')
            pg.wait_for_function(f"!document.querySelector('{f}').parentNode.querySelector('.nm-done').hidden")
        check('one member from the list, two new ones', [pg.input_value(f) for f in ('#p-m2', '#p-m3', '#p-m4')] == ['Noura Hassan', *LONG])
        pg.click('#send')
        check('a missing description is explained', 'description' in says(), says())
        pg.fill('#p-desc', 'An agent for the front desk of a clinic.')
        pg.click('#send')
        check('a missing repo link is explained', 'GitHub repo' in says(), says())
        pg.fill('#p-repo', 'github.com/clinic')
        pg.click('#send')
        check('a wrong repo link is explained', 'should look like' in says() and len(s.rows) == 1, says())
        pg.fill('#p-repo', 'https://github.com/invented/clinic-agent')
        check('the form has exactly the six fields', pg.evaluate("[...document.querySelectorAll('#team-form [name]')].map(e => e.name).join()") == 'm1,m2,m3,m4,desc,repo')
        pg.click('#send')
        pg.wait_for_function("/Submitted/.test(document.getElementById('status').textContent)")
        d = s.rows[1]
        check('the team arrives with four members in the payload', d['team'] is None and [d['payload'][k] for k in ('m1', 'm2', 'm3', 'm4')] == ['Khalid Al-Harbi', 'Noura Hassan', *LONG], d)
        check('their names together are longer than the name column', len(d['name']) == 120)
        pg.locator('#team').scroll_into_view_if_needed()
        shot(pg, 'n5-project')
        check('no script errors', not pg.errs, pg.errs)
        ctx.close()

        print('No internet')
        s2 = Server()
        s2.up = False
        ctx, pg = fresh(s2, 'assessment/pretest.html')
        code(pg)
        pg.wait_for_selector('#t-name', state='visible')
        check('a normal text box appears with a short explanation', 'cannot be reached' in pg.inner_text('.nm-gate'))
        shot(pg, 'n6-offline')
        pg.fill('#t-name', 'Huda Saleh')
        pg.click('#t-start-form button[type=submit]')
        check('the test starts', pg.is_visible('#t-question'))
        for i in range(20):
            pg.click('#t-next')
        pg.click('#t-submit')
        pg.wait_for_timeout(300)
        check('the result waits on the computer', 'Saved on this device' in pg.inner_text('#t-sync') and not s2.rows)
        s2.up = True
        pg.reload()
        pg.wait_for_timeout(800)
        check('and is sent when the internet is back', len(s2.rows) == 1 and s2.rows[0]['name'] == 'Huda Saleh', s2.rows)
        ctx.close()
        ctx, pg = fresh(Server(), 'assessment/pretest.html')
        pg.click('text=I cannot use the code')
        check('a student without the code can type a name', pg.is_visible('#t-name') and pg.get_attribute('#t-name', 'placeholder') == 'First and family name')
        ctx.close()

        print('Results page')
        s.rows.append(dict(s.rows[0], id='x', name='Sarah Omar', kind='pretest', score=11))
        s.rows[1]['created_at'] = '2026-12-30T12:00:00Z'
        s.rows += [project('27T18', 'old clinic idea', team='Falcons', m1='noura  hassan', m2='Ahmed Ali', m3='', io='In: a message', kind='Tools'),      # old form, then the new one above
                   project('27T19', 'old shop idea', team='Shop Team', m1='Sara Omar', m2='Huda Saleh', m3='', io='In: a question', kind='Both'),           # old form only
                   project('30T09', 'first gym', 'https://github.com/invented/gym', m1='Omar Zaki', m2='Lina Faisal', m3='', m4=''),
                   project('30T11', 'second gym', 'https://github.com/invented/gym2', m1='Lina Faisal', m2='Omar Zaki', m3='Maha Adel', m4=''),
                   project('30T10', 'middle gym', 'https://github.com/invented/gym3', m1='Maha Adel', m2='Omar Zaki', m3='', m4='')]
        ctx, pg = fresh(s, 'results/index.html')
        pg.fill('#pass, input[type=password]', PASS)
        pg.keyboard.press('Enter')
        pg.wait_for_selector('.tabs', state='visible')
        teams = [pg.locator('#t-teams tbody tr').nth(i).inner_text() for i in range(pg.locator('#t-teams tbody tr').count())]
        row = lambda word: next((t for t in teams if word in t), '')
        check('six submissions of the project are three teams', len(teams) == 3, teams)
        check('shared members make one team, and the latest one wins', 'clinic-agent' in row('Khalid') and 'old clinic' not in row('Khalid') and '2 submissions' in row('Khalid'), row('Khalid'))
        check('a member of an earlier submission is still named', 'earlier submission: Ahmed Ali' in row('Khalid'), row('Khalid'))
        check('long names are complete in the table', all(n in row('Khalid') for n in LONG), row('Khalid'))
        check('a team that used only the old form still shows', all(w in row('Sara Omar') for w in ('Huda Saleh', 'old shop idea', 'Shop Team', 'In: a question')), row('Sara Omar'))
        check('the order in which rows arrive does not matter', 'second gym' in row('Maha') and '3 submissions' in row('Maha'), row('Maha'))
        check('the hardest questions are listed', pg.locator('#t-hard tbody tr').count() == 5 and 'Pre-test' in pg.inner_text('#t-hard'), pg.inner_text('#t-hard')[:300])
        shot(pg, 'n7-results')
        pg.click('#b-names')
        pg.wait_for_selector('#t-names td')
        t = pg.inner_text('#tab-names')
        check('who has not submitted is listed', '1 of 6 sent' in t and '6 of 6 sent' in t and 'Missing: Ahmed Ali' in t, t[:900])
        rows_ = [pg.locator('#t-names tbody tr').nth(i).inner_text() for i in range(pg.locator('#t-names tbody tr').count())]
        check('long names are complete in the Names tab', all(any(n in r and 'Project form' in r for r in rows_) for n in LONG), rows_)
        check('a name outside the list is marked', 'not on the list' in t)
        shot(pg, 'n8-names')
        pg.fill('#n-names', 'Lina Faisal, ahmed ali,\nOmar Zaki')
        pg.click('#n-add-form button')
        pg.wait_for_function("/2 new names/.test(document.getElementById('n-msg').textContent)")
        check('pasting names adds only the new ones', len(s.names) == 8, s.names)
        pg.select_option('#n-from', 'Sarah Omar')
        pg.select_option('#n-to', 'Sara Omar')
        pg.click('#n-merge-form button')
        pg.wait_for_function("/1 submission moved/.test(document.getElementById('n-msg').textContent)")
        pg.wait_for_function("!/Sarah Omar/.test(document.getElementById('t-names').textContent)")
        check('two spellings are merged', any(r['name'] == 'Sara Omar' for r in s.rows))
        pg.click('[data-gone="Omar Zaki"]')
        pg.wait_for_function("/off the list/.test(document.getElementById('n-msg').textContent)")
        check('a name can be removed', 'Omar Zaki' not in s.names)
        pg.fill('#n-code', 'new-code')
        pg.click('#n-code-form button')
        pg.wait_for_function("/is now/.test(document.getElementById('n-msg').textContent)")
        check('the class code can be changed', s.code == 'new-code')
        s.up = False
        pg.fill('#n-names', 'Someone Else')
        pg.click('#n-add-form button')
        pg.wait_for_selector('#n-msg.err')
        check('no internet is explained', 'Could not reach' in pg.inner_text('#n-msg'))
        check('no script errors', not pg.errs, pg.errs)
        ctx.close()
        br.close()
    print(f'\n{done - len(fails)} of {done} checks pass')
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main())
