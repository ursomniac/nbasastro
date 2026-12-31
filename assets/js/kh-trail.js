/* Knowledge Hub. On the hub: flips the question cards. On a path's page: when a stop is opened, the path goes
   into sessionStorage (this tab only), and the article then shows a bar with the previous and next stops. */
(function () {
  var KEY = 'nbas-kh-path';
  function get() { try { return JSON.parse(sessionStorage.getItem(KEY)); } catch (e) { return null; } }
  function set(v) { try { v ? sessionStorage.setItem(KEY, JSON.stringify(v)) : sessionStorage.removeItem(KEY); } catch (e) { /* storage off: no bar */ } }
  var hub = document.getElementById('kh2');

  if (hub) {
    /* On a path: a season's button also unfolds that season */
    var unfold = function () {
      var el = document.getElementById(decodeURIComponent(location.hash.slice(1)));
      var shut = el && el.querySelector(':scope > .kh2-leghead + details');
      if (shut) { shut.open = true; el.scrollIntoView(); }
    };
    window.addEventListener('hashchange', unfold); unfold();

    hub.addEventListener('click', function (e) {
      var a = e.target.closest('a[data-stop]'); if (!a) return;
      var p = a.closest('.kh2-path');
      set({ title: p.dataset.title, hub: p.dataset.url, all: hub.dataset.hub,
        stops: Array.prototype.filter.call(p.querySelectorAll('a[data-stop]'), function (s) { return !s.closest('details:not([open])'); }).map(function (s) { return [s.querySelector('.kh2-stoptitle').textContent, new URL(s.href).pathname]; }) });
    });

    var data = document.getElementById('kh2-qs'), q = document.getElementById('kh2-q');
    if (data && q) {
      var order = JSON.parse(data.textContent);
      for (var i = order.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), t = order[i]; order[i] = order[j]; order[j] = t; }
      var at = 0, img = q.querySelector('img');
      var put = function (step) {
        at = (at + step + order.length) % order.length;
        var o = order[at];
        q.href = o.u; img.hidden = !o.i; if (o.i) img.src = o.i;
        q.querySelector('.kh2-qtext').textContent = o.q; q.querySelector('.kh2-qread b').textContent = o.t;
        document.getElementById('kh2-at').textContent = (at + 1) + ' of ' + order.length;
        if (step) { q.classList.remove('is-new'); void q.offsetWidth; q.classList.add('is-new'); }
        new Image().src = order[(at + 1) % order.length].i;
      };
      put(0);
      if (order.length > 1) {
        hub.querySelector('.kh2-flip').hidden = false;
        document.getElementById('kh2-next').addEventListener('click', function () { put(1); });
        document.getElementById('kh2-prev').addEventListener('click', function () { put(-1); });
      }
    }
    return;
  }

  var t = get(); if (!t || !t.stops) return;
  var here = -1; t.stops.forEach(function (s, n) { if (s[1] === location.pathname) here = n; });
  if (here < 0) return;
  var bar = document.createElement('nav'); bar.className = 'kh2-bar'; bar.setAttribute('aria-label', 'Your path: ' + t.title); bar.setAttribute('data-pagefind-ignore', '');
  function link(cls, href, small, text) {
    var a = document.createElement('a'); a.className = cls; a.href = href;
    var s = document.createElement('small'); s.textContent = small; a.appendChild(s);
    var b = document.createElement('span'); b.textContent = text; a.appendChild(b); return a;
  }
  /* The Knowledge Hub's mark: the Big Dipper from the top of the hub, turned on its side */
  var mark = document.createElement('a'); mark.className = 'kh2-barmark'; mark.href = t.hub;
  mark.innerHTML = '<svg viewBox="0 0 182 86" width="66" height="31" aria-hidden="true"><path d="M9.2 8L43.4 33.1L72.1 33.4L107.3 37.7L160.5 76.6L173 45.6L128.9 18.4L107.3 37.7"/><circle cx="9.2" cy="8" r="7"/><circle cx="43.4" cy="33.1" r="7"/><circle cx="72.1" cy="33.4" r="7"/><circle cx="107.3" cy="37.7" r="7"/><circle cx="160.5" cy="76.6" r="7"/><circle cx="173" cy="45.6" r="7"/><circle cx="128.9" cy="18.4" r="7"/></svg><b>Knowledge Hub</b>';
  bar.appendChild(mark);
  bar.appendChild(link('kh2-barhome', t.hub, 'Your path · ' + (here + 1) + ' of ' + t.stops.length, t.title));
  if (here > 0) bar.appendChild(link('kh2-barprev', t.stops[here - 1][1], '← Back', t.stops[here - 1][0]));
  if (here < t.stops.length - 1) bar.appendChild(link('kh2-barnext', t.stops[here + 1][1], 'Next →', t.stops[here + 1][0]));
  else bar.appendChild(link('kh2-barnext', t.all || t.hub, 'Path finished', 'Choose another'));
  var x = document.createElement('button'); x.type = 'button'; x.textContent = '✕'; x.setAttribute('aria-label', 'Leave this path');
  x.addEventListener('click', function () { set(null); bar.remove(); document.body.classList.remove('has-kh2-bar'); });
  bar.appendChild(x);
  document.body.appendChild(bar); document.body.classList.add('has-kh2-bar');
})();
