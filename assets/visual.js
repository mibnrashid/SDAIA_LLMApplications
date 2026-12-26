/* visual.js: small helpers shared by the moving pictures in visuals/.
     V.glide(from, to, draw)   move numbers from old to new so the eye can follow
     V.esc(text)               safe text for innerHTML
   Also: ?embed hides the page header, and PageDown / PageUp go to the slide deck. */
var V = (function () {
  'use strict';
  if (/[?&]embed\b/.test(location.search)) document.body.classList.add('embed');
  var still = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  document.addEventListener('keydown', function (e) {
    if ((e.key === 'PageDown' || e.key === 'PageUp') && window.parent !== window) {
      window.parent.postMessage({ deckKey: e.key }, '*');
      e.preventDefault();
    }
  });
  var frames = {};
  /* from, to: arrays of numbers. draw(values, done) is called on every frame. id: one running move per id. */
  function glide(from, to, draw, ms, id) {
    id = id || 'main';
    cancelAnimationFrame(frames[id]);
    if (still || !from) { draw(to.slice(), true); return; }
    var t0 = null, d = ms || 380;
    (function tick(t) {
      if (t0 === null) t0 = t;
      var k = Math.min(1, Math.max(0, (t - t0) / d)), s = 1 - Math.pow(1 - k, 3);
      draw(to.map(function (v, i) { return from[i] + (v - from[i]) * s; }), k >= 1);
      if (k < 1) frames[id] = requestAnimationFrame(tick);
    })(performance.now());
  }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  return { glide: glide, esc: esc, still: still };
})();
