/* ============================================================
   names.js: one shared list of student names for every form.

   First visit   the student types the class code once (it is on the board).
   After that    a search box with the names. If a name is missing, the same
                 box offers to add it, and uses the spelling the server returns.
   No internet, no code, server down: a normal text box. A test must never be
   blocked by this file.

   Names.start({ gate: element, fields: [input, ...], ready: fn })
     gate     an empty element above the fields, used for the class code
     fields   ordinary text inputs. The first one is "you" and is remembered.
     ready    called when the fields can be used
   The value is always in input.value, so the page reads it as before.
   ============================================================ */
var Names = (function () {
  'use strict';
  var WAIT = 7000;                       // give up on the server after this
  var list = Store.get('names', []) || [];
  var mode = 'code';                     // code | list | free

  function clean(s) { return String(s || '').replace(/\s+/g, ' ').trim(); }
  function key(s) { return clean(s).toLowerCase(); }
  function find(s) { var k = key(s); return list.filter(function (n) { return key(n) === k; })[0] || null; }

  /* 'down' = no internet or server problem, 'code' = wrong class code, 'no' = refused */
  function rpc(fn, body) {
    var ctl = window.AbortController ? new AbortController() : null;
    var timer = setTimeout(function () { if (ctl) ctl.abort(); }, WAIT);
    return fetch(Store.SB_URL + '/rest/v1/rpc/' + fn, {
      method: 'POST',
      headers: { apikey: Store.SB_KEY, 'Content-Type': 'application/json' },
      body: JSON.stringify(body),
      signal: ctl ? ctl.signal : undefined
    }).then(function (res) {
      return res.json().then(function (j) {
        clearTimeout(timer);
        if (res.ok) return j;
        var m = (j && j.message) || '';
        throw { why: /class code/.test(m) ? 'code' : /name|list/.test(m) && res.status < 500 ? 'no' : 'down', text: m };
      }, function () { throw { why: 'down' }; });
    }).catch(function (e) { clearTimeout(timer); throw e && e.why ? e : { why: 'down' }; });
  }
  function base(code) { return { p_course: Store.COURSE, p_cohort: Store.COHORT, p_code: code }; }

  function load(code) {
    return rpc('get_names', base(code)).then(function (rows) {
      list = rows.map(function (r) { return r.name; });
      Store.set('names', list); Store.set('class-code', code);
      return list;
    });
  }
  function add(name) {
    var b = base(Store.get('class-code', '')); b.p_name = name;
    return rpc('add_name', b).then(function (stored) {
      stored = clean(stored) || name;
      if (!find(stored)) { list.push(stored); list.sort(function (a, c) { return key(a) < key(c) ? -1 : 1; }); Store.set('names', list); }
      return stored;
    });
  }

  function el(tag, cls, text) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text) e.textContent = text;
    return e;
  }

  /* ---- the class code ---------------------------------------- */
  function gate(box, open) {
    box.innerHTML = '';
    var id = 'names-code';
    var lab = el('label', '', 'Class code'); lab.setAttribute('for', id);
    var row = el('div', 'nm-row'), inp = el('input'), go = el('button', 'btn', 'Continue');
    inp.type = 'text'; inp.id = id; inp.maxLength = 20; inp.autocomplete = 'off'; inp.setAttribute('autocapitalize', 'none');
    go.type = 'button';
    row.appendChild(inp); row.appendChild(go);
    var msg = el('p', 'small nm-msg', 'It is on the board. You type it once on this computer.');
    msg.setAttribute('role', 'status');
    var skip = el('button', 'nm-link', 'I cannot use the code, let me type my name');
    skip.type = 'button';
    [lab, row, msg, skip].forEach(function (x) { box.appendChild(x); });
    function send() {
      var code = clean(inp.value);
      if (!code) { inp.focus(); return; }
      go.disabled = true; msg.className = 'small nm-msg'; msg.textContent = 'Checking…';
      load(code).then(function () { open('list'); }, function (e) {
        go.disabled = false;
        if (e.why === 'code') {
          msg.className = 'small nm-msg nm-bad'; msg.textContent = 'That code is not right. Look at the board and try again.';
          inp.select(); return;
        }
        open('free', 'The list of names cannot be reached, so type your full name. Everything else works.');
      });
    }
    go.addEventListener('click', send);
    inp.addEventListener('keydown', function (e) { if (e.key === 'Enter') { e.preventDefault(); send(); } });
    skip.addEventListener('click', function () { open('free'); });
  }

  /* ---- one field --------------------------------------------- */
  function combo(input, first) {
    if (input.dataset.names) return;
    input.dataset.names = '1';
    var wrap = el('div', 'nm'), menu = el('ul', 'nm-menu'), done = el('p', 'nm-done'), at = -1, opts = [];
    var note = el('p', 'small nm-msg'); note.setAttribute('role', 'status');
    input.parentNode.insertBefore(wrap, input);
    wrap.appendChild(input); wrap.appendChild(menu); wrap.appendChild(done); wrap.appendChild(note);
    menu.id = (input.id || input.name) + '-list'; menu.hidden = true; done.hidden = true;
    menu.setAttribute('role', 'listbox');
    input.setAttribute('role', 'combobox'); input.setAttribute('aria-controls', menu.id);
    input.setAttribute('aria-expanded', 'false'); input.setAttribute('aria-autocomplete', 'list');
    input.setAttribute('autocomplete', 'off');
    if (first) input.placeholder = 'Type a few letters of your name';

    function close() { menu.hidden = true; input.setAttribute('aria-expanded', 'false'); at = -1; }
    function fire() { input.dispatchEvent(new Event('input', { bubbles: true })); }
    function choose(name) {
      input.value = name; close(); note.textContent = '';
      if (first) Store.set('my-name', name);
      picked = true; showDone(); fire(); picked = false;
    }
    var picked = false;
    function showDone() {
      done.innerHTML = '';
      done.appendChild(el('strong', '', input.value));
      var ch = el('button', 'nm-link', first ? 'Not you? Change' : 'Change'); ch.type = 'button';
      ch.addEventListener('click', function () {
        done.hidden = true; input.hidden = false; input.value = '';
        if (first) Store.remove('my-name');
        picked = true; fire(); picked = false;
        input.focus();
      });
      done.appendChild(ch);
      done.hidden = false; input.hidden = true;
    }
    function build() {
      if (mode !== 'list') return close();
      var q = key(input.value), words = q.split(' ');
      var hits = list.filter(function (n) { var k = key(n); return words.every(function (w) { return k.indexOf(w) >= 0; }); });
      opts = hits.slice(0, 8).map(function (n) { return { name: n }; });
      if (q.length >= 2 && !find(q)) opts.push({ name: clean(input.value), add: true });
      menu.innerHTML = '';
      if (!opts.length) {
        menu.appendChild(el('li', 'nm-none', list.length ? 'Type a little more' : 'Nobody is on the list yet. Type your full name.'));
      }
      opts.forEach(function (o, i) {
        var li = el('li', o.add ? 'nm-add' : '', o.add ? 'Add "' + o.name + '"' : o.name);
        li.setAttribute('role', 'option'); li.id = menu.id + '-' + i;
        li.addEventListener('mousedown', function (e) { e.preventDefault(); take(i); });
        menu.appendChild(li);
      });
      menu.hidden = false; input.setAttribute('aria-expanded', 'true');
      mark(opts.length && q ? 0 : -1);
    }
    function mark(i) {
      at = i;
      Array.prototype.forEach.call(menu.children, function (li, k) { li.classList.toggle('is-on', k === i); });
      if (i >= 0) { input.setAttribute('aria-activedescendant', menu.id + '-' + i); menu.children[i].scrollIntoView({ block: 'nearest' }); }
      else input.removeAttribute('aria-activedescendant');
    }
    function take(i) {
      var o = opts[i]; if (!o) return;
      if (!o.add) return choose(o.name);
      close(); note.className = 'small nm-msg'; note.textContent = 'Adding…';
      add(o.name).then(choose, function (e) {
        if (e.why === 'no') { note.className = 'small nm-msg nm-bad'; note.textContent = e.text.charAt(0).toUpperCase() + e.text.slice(1) + '.'; return; }
        choose(o.name);                                   // offline: keep what was typed
        note.textContent = 'Saved on this computer. The list could not be reached.';
      });
    }
    input.addEventListener('input', function () { if (!picked) build(); });
    input.addEventListener('focus', function () { if (!picked) build(); });
    input.addEventListener('blur', function () {
      setTimeout(close, 120);
      var same = find(input.value);                       // typed in full, or with other capitals
      if (mode === 'list' && same && !input.hidden) choose(same);
    });
    input.addEventListener('keydown', function (e) {
      if (menu.hidden) return;
      if (e.key === 'ArrowDown') { e.preventDefault(); mark(Math.min(opts.length - 1, at + 1)); }
      if (e.key === 'ArrowUp') { e.preventDefault(); mark(Math.max(0, at - 1)); }
      if (e.key === 'Enter' && at >= 0) { e.preventDefault(); take(at); }
      if (e.key === 'Escape') { e.stopPropagation(); close(); }
    });
    input.nmShow = function () { if (clean(input.value)) showDone(); else { done.hidden = true; input.hidden = false; } };
  }

  function start(o) {
    var holders = o.fields.map(function (f) { return f.closest('[data-name-field]') || f; });
    function open(m, why) {
      mode = m;
      o.gate.innerHTML = '';
      if (why) { var p = el('p', 'small nm-msg', why); p.setAttribute('role', 'status'); o.gate.appendChild(p); }
      if (m === 'free') {
        var again = el('button', 'nm-link', 'Use the class list instead'); again.type = 'button';
        again.addEventListener('click', function () { mode = 'code'; hide(true); gate(o.gate, open); });
        o.gate.appendChild(again);
      }
      hide(false);
      var mine = Store.get('my-name', '');
      if (mine && !clean(o.fields[0].value)) { o.fields[0].value = mine; o.fields[0].dispatchEvent(new Event('input', { bubbles: true })); }
      o.fields.forEach(function (f, i) {
        if (m === 'list') { combo(f, i === 0); f.nmShow(); }
        else { f.hidden = false; f.placeholder = i === 0 ? 'First and family name' : ''; if (f.nmShow) { f.closest('.nm').querySelector('.nm-done').hidden = true; } }
      });
      if (m === 'free' && o.fields[0].dataset.keep !== '1') {
        o.fields[0].dataset.keep = '1';
        o.fields[0].addEventListener('change', function () { if (mode === 'free') Store.set('my-name', clean(o.fields[0].value)); });
      }
      if (o.ready) o.ready(m);
    }
    function hide(yes) { holders.forEach(function (h) { h.hidden = yes; }); if (o.toggle) o.toggle(!yes); }

    var code = Store.get('class-code', '');
    if (!code) { hide(true); return gate(o.gate, open); }
    if (list.length) {                                    // known list first, then refresh it quietly
      open('list');
      load(code).then(null, function (e) { if (e.why === 'code') { Store.remove('class-code'); hide(true); gate(o.gate, open); } });
      return;
    }
    hide(true); o.gate.textContent = 'Loading the names…';
    load(code).then(function () { open('list'); }, function (e) {
      if (e.why === 'code') { Store.remove('class-code'); return gate(o.gate, open); }
      open('free', 'The list of names cannot be reached, so type your full name. Everything else works.');
    });
  }

  return { start: start, clean: clean, key: key };
})();
