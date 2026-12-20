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

// Observe card (task 1.4): Tonight / Tomorrow for North Adams, worked out in the browser with
// astronomy.js (Astronomy Engine, loaded site-wide by head.html). "Dark" = the Sun reaching -18 degrees
// (end of astronomical twilight). Times show in America/New_York with a zone label.
(function () {
  var box = document.getElementById('v2nav-tonight');
  var btn = document.querySelector('.v2nav-bar button[aria-controls="v2nav-observe"]');
  if (!box || !btn) return;
  var done = false;
  function fmt(t) {
    if (!t) return null;
    return t.date.toLocaleTimeString('en-US', { hour: 'numeric', minute: '2-digit', timeZone: 'America/New_York', timeZoneName: 'short' });
  }
  function day(offset) {
    var A = window.Astronomy, obs = new A.Observer(42.70, -73.11, 215);
    var noon = new Date(); noon.setHours(12, 0, 0, 0); noon.setDate(noon.getDate() + offset);
    var sunset = A.SearchRiseSet(A.Body.Sun, obs, -1, noon, 1);
    var dark = A.SearchAltitude(A.Body.Sun, obs, -1, noon, 1, -18);
    var at = dark ? dark.date : noon;
    var lit = Math.round(A.Illumination(A.Body.Moon, at).phase_fraction * 100);
    var waxing = A.MoonPhase(at) < 180;
    return { sunset: fmt(sunset), dark: fmt(dark), moon: 'Moon ' + lit + '% lit, ' + (waxing ? 'waxing' : 'waning') };
  }
  function fill() {
    if (done || !window.Astronomy) return;
    done = true;
    try {
      var d0 = day(0), d1 = day(1);
      box.querySelector('[data-t="dark0"]').textContent = d0.dark ? 'Dark at ' + d0.dark : 'No full darkness tonight';
      box.querySelector('[data-t="line0"]').textContent = 'Sunset ' + d0.sunset + ' · ' + d0.moon;
      box.querySelector('[data-t="line1"]').textContent = (d1.dark ? 'Dark at ' + d1.dark : 'No full darkness') + ' · Sunset ' + d1.sunset + ' · ' + d1.moon;
    } catch (e) { done = false; }
  }
  btn.addEventListener('click', fill);
})();

/* Events card (task 1.6): hide upcoming rows whose event time has passed since the site was built. */
(function () {
  var panel = document.getElementById('v2nav-events');
  if (!panel) return;
  var rows = panel.querySelectorAll('.v2nav-row[data-end]');
  if (!rows.length) return;
  var now = Date.now() / 1000, left = 0;
  rows.forEach(function (r) {
    if (Number(r.getAttribute('data-end')) < now) r.hidden = true; else left++;
  });
  if (left === 0) {
    var empty = rows[0].parentNode.querySelector('.v2nav-empty');
    if (empty) empty.hidden = false;
  }
})();

/* Next meeting box (task 1.7): show the first meeting whose time has not passed. */
(function () {
  document.querySelectorAll('.v2nav-meeting').forEach(function (box) {
    var now = Date.now() / 1000, shown = false;
    box.querySelectorAll('.v2nav-meet[data-end]').forEach(function (m) {
      var future = Number(m.getAttribute('data-end')) > now;
      m.hidden = !(future && !shown);
      if (future && !shown) shown = true;
    });
  });
})();

/* NBAS calendar cell (task 1.10): drop rows that have passed or that are not after the meeting
   the Next meeting box now shows, then show the first three left. */
(function () {
  var cal = document.querySelector('.v2-nbascal');
  if (!cal) return;
  var now = Date.now() / 1000, meet = 0;
  var shown = document.querySelector('.v2nav-meeting .v2nav-meet:not([hidden])');
  if (shown) meet = Number(shown.getAttribute('data-end'));
  var left = 0;
  cal.querySelectorAll('.v2-cal[data-end]').forEach(function (r) {
    var t = Number(r.getAttribute('data-end'));
    var keep = t > now && t > meet && left < 3;
    r.hidden = !keep;
    if (keep) left++;
  });
  if (left === 0) cal.hidden = true;
})();
