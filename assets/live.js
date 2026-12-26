/* live.js: lets a visual inside a slide pass "next slide" and "previous slide" to the deck.
   While the mouse is in the picture, the keyboard belongs to the picture. PageDown, PageUp and
   a presenter's clicker still move the deck. assets/visual.js sends the message. */
(function () {
  'use strict';
  window.addEventListener('message', function (e) {
    var key = e.data && e.data.deckKey;
    if (key !== 'PageDown' && key !== 'PageUp') return;
    document.dispatchEvent(new KeyboardEvent('keydown', { key: key, bubbles: true }));
  });
})();
