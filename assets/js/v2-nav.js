// v2.0 top nav (task 1.3): one menu panel open at a time.
// Click a menu button to open or close its panel; Escape or a click outside closes it.
(function () {
  var nav = document.querySelector('.v2nav');
  if (!nav) return;
  var buttons = nav.querySelectorAll('.v2nav-bar button[aria-controls]');
  function closeAll(except) {
    buttons.forEach(function (b) {
      if (b === except) return;
      b.setAttribute('aria-expanded', 'false');
      var p = document.getElementById(b.getAttribute('aria-controls'));
      if (p) p.hidden = true;
    });
  }
  buttons.forEach(function (b) {
    b.addEventListener('click', function () {
      var open = b.getAttribute('aria-expanded') === 'true';
      closeAll(b);
      b.setAttribute('aria-expanded', open ? 'false' : 'true');
      var p = document.getElementById(b.getAttribute('aria-controls'));
      if (p) p.hidden = open;
    });
  });
  document.addEventListener('keydown', function (e) {
    if (e.key !== 'Escape') return;
    var openBtn = nav.querySelector('.v2nav-bar button[aria-expanded="true"]');
    if (openBtn) { closeAll(); openBtn.focus(); }
  });
  document.addEventListener('click', function (e) {
    if (!nav.contains(e.target)) closeAll();
  });
})();
