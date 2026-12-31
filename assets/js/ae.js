/* Astro Explorer: the sky, the search and the list. Everything is worked out here for the date and hour shown,
   so the sky is right whenever the page is opened and nothing has to be rebuilt. */
(function () {
  var $ = function (i) { return document.getElementById(i); }, root = $('ae'), read = function (i) { return JSON.parse($(i).textContent); };
  var all = read('ae-data'), bg = read('ae-bg'), NS = 'http://www.w3.org/2000/svg', LAT = 42.7, LON = -73.1, MIN = 15, SHOW = 9, rad = Math.PI / 180;
  var MON = 'January February March April May June July August September October November December'.split(' '), syms = {}, kind = '', full = false, when, lst, tipped = null, Z = 1, cx = 0, cy = 0, NEAR = 2, shown = [], hx = 108, hy = 108, ppu = 1; // hx, hy: half the view, in map units (the dome is 100 across its radius); ppu: pixels per unit before zoom
  [].forEach.call($('ae-syms').content.querySelectorAll('i'), function (i) { syms[i.dataset.k] = i.innerHTML; });
  var sinL = Math.sin(LAT * rad), cosL = Math.cos(LAT * rad);
  function tonight() { var t = new Date(); t.setHours(21, 0, 0, 0); return t; }
  // Altitude, and the place on the round map: stereographic, which keeps the shapes of constellations. North up, east left.
  function sky(ra, dec) {
    var h = (lst - ra) * rad, d = dec * rad, s = sinL * Math.sin(d) + cosL * Math.cos(d) * Math.cos(h);
    var e = -Math.cos(d) * Math.sin(h), n = cosL * Math.sin(d) - sinL * Math.cos(d) * Math.cos(h), k = 100 / (1 + s);
    return { alt: Math.asin(Math.max(-1, Math.min(1, s))) / rad, x: -e * k, y: -n * k };
  }
  // Planets, from JPL's approximate elements (ssd.jpl.nasa.gov/planets/approx_pos.html, Table 1, 1800 to 2050): a, e, I, L, long. of perihelion, long. of node, then the change in each per century.
  var ORB = {
    Mercury: [.38709927, .20563593, 7.00497902, 252.2503235, 77.45779628, 48.33076593, .00000037, .00001906, -.00594749, 149472.67411175, .16047689, -.12534081],
    Venus: [.72333566, .00677672, 3.39467605, 181.9790995, 131.60246718, 76.67984255, .0000039, -.00004107, -.0007889, 58517.81538729, .00268329, -.27769418],
    Earth: [1.00000261, .01671123, -.00001531, 100.46457166, 102.93768193, 0, .00000562, -.00004392, -.01294668, 35999.37244981, .32327364, 0],
    Mars: [1.52371034, .0933941, 1.84969142, -4.55343205, -23.94362959, 49.55953891, .00001847, .00007882, -.00813131, 19140.30268499, .44441088, -.29257343],
    Jupiter: [5.202887, .04838624, 1.30439695, 34.39644051, 14.72847983, 100.47390909, -.00011607, -.00013253, -.00183714, 3034.74612775, .21252668, .20469106],
    Saturn: [9.53667594, .05386179, 2.48599187, 49.95424423, 92.59887831, 113.66242448, -.0012506, -.00050991, .00193609, 1222.49362201, -.41897216, -.28867794],
    Uranus: [19.18916464, .04725744, .77263783, 313.23810451, 170.9542763, 74.01692503, -.00196176, -.00004397, -.00242939, 428.48202785, .40805281, .04240589],
    Neptune: [30.06992276, .00859048, 1.77004347, -55.12002969, 44.96476227, 131.78422574, .00026291, .00005105, .00035372, 218.45945325, -.32241464, -.00508664]
  };
  function helio(p, T) {
    var v = [0, 1, 2, 3, 4, 5].map(function (i) { return p[i] + p[i + 6] * T; }), e = v[1], M = (v[3] - v[4]) * rad, E = M, w = (v[4] - v[5]) * rad, O = v[5] * rad, I = v[2] * rad;
    for (var i = 0; i < 12; i++) E -= (E - e * Math.sin(E) - M) / (1 - e * Math.cos(E));
    var x = v[0] * (Math.cos(E) - e), y = v[0] * Math.sqrt(1 - e * e) * Math.sin(E), a = x * Math.cos(w) - y * Math.sin(w), b = x * Math.sin(w) + y * Math.cos(w);
    return [a * Math.cos(O) - b * Math.cos(I) * Math.sin(O), a * Math.sin(O) + b * Math.cos(I) * Math.cos(O), b * Math.sin(I)];
  }
  function place(x, y, z) { var c = Math.cos(23.43928 * rad), s = Math.sin(23.43928 * rad), q = y * c - z * s; return [Math.atan2(q, x) / rad, Math.atan2(y * s + z * c, Math.hypot(x, q)) / rad]; }
  function wander(name, T) {
    if (name === 'Sun') { var g = helio(ORB.Earth, T); return place(-g[0], -g[1], -g[2]); }
    if (name === 'Moon') { // The Moon to a fraction of a degree, from the main terms of its motion
      var S = function (a, b) { return Math.sin((a + b * T) * rad); };
      var l = 218.32 + 481267.881 * T + 6.29 * S(135, 477198.87) - 1.27 * S(259.3, -413335.36) + .66 * S(235.7, 890534.22) + .21 * S(269.9, 954397.74) - .19 * S(357.5, 35999.05) - .11 * S(186.5, 966404.03) - 1.397 * T;
      var b = 5.13 * S(93.3, 483202.02) + .28 * S(228.2, 960400.89) - .28 * S(318.3, 6003.15) - .17 * S(217.6, -407332.21);
      return place(Math.cos(b * rad) * Math.cos(l * rad), Math.cos(b * rad) * Math.sin(l * rad), Math.sin(b * rad));
    }
    var p = helio(ORB[name], T), e = helio(ORB.Earth, T); return place(p[0] - e[0], p[1] - e[1], p[2] - e[2]);
  }
  // North poles, from JPL Horizons (RA, dec). The Moon's stays within 2 degrees of the ecliptic pole.
  var POLE = { Mercury: [281, 61.41], Venus: [272.76, 67.16], Mars: [317.65, 52.87], Jupiter: [268.06, 64.5], Saturn: [40.58, 83.54], Uranus: [257.31, -15.18], Neptune: [299.51, 42.96], Moon: [270, 66.56] };
  // How big each is drawn, to match layouts/partials/ae/sym.html
  var DISC = { Mercury: 5.4, Venus: 7.4, Mars: 6.4, Jupiter: 9, Saturn: 4.2, Uranus: 4.8, Neptune: 5.8, Moon: 9 };
  function vec(p) { var c = Math.cos(p[1] * rad); return [c * Math.cos(p[0] * rad), c * Math.sin(p[0] * rad), Math.sin(p[1] * rad)]; }
  function dot(a, b) { return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]; }
  // How it looks from here at the moment shown: how much is lit, which way the Sun and its north pole lie on this map, and how far it's tipped toward us
  function look(o, T) {
    var s = wander('Sun', T), a = vec([o.ra, o.dec]), b = vec(s), pole = vec(POLE[o.label]), d = dot(a, b);
    var way = function (v) { var n = a.map(function (x, i) { return x + .001 * v[i]; }), p = sky(o.ra, o.dec), q = sky(Math.atan2(n[1], n[0]) / rad, Math.atan2(n[2], Math.hypot(n[0], n[1])) / rad); return Math.atan2(q.y - p.y, q.x - p.x) / rad; };
    o.sun = way(b); o.north = way(pole) + 90; o.tip = -Math.asin(dot(pole, a)) / rad;
    if (!o.moon) { var p = helio(ORB[o.label], T), e = helio(ORB.Earth, T), g = p.map(function (x, i) { return x - e[i]; }); o.lit = (1 + dot(p, g) / Math.sqrt(dot(p, p) * dot(g, g))) / 2; }
    else {
      var el = Math.acos(d) / rad, turn = ((o.ra - s[0]) % 360 + 360) % 360 < 180 ? el : 360 - el; o.lit = (1 - d) / 2;
      o.phase = turn < 10 || turn > 350 ? 'New Moon' : turn < 80 ? 'Waxing crescent' : turn < 100 ? 'First quarter' : turn < 170 ? 'Waxing gibbous' : turn < 190 ? 'Full Moon' : turn < 260 ? 'Waning gibbous' : turn < 280 ? 'Last quarter' : 'Waning crescent';
    }
    o.about = o.moon ? o.phase + ', ' + Math.round(o.lit * 100) + '% lit' : /Mercury|Venus/.test(o.label) ? 'Planet, ' + Math.round(o.lit * 100) + '% lit' : o.label === 'Saturn' ? 'Planet, rings tilted ' + Math.round(Math.abs(o.tip)) + '°' : 'Planet';
  }
  // Turn, tip and shade a drawing to match. In the list it's north up.
  function pose(svg, o, onMap) {
    var north = onMap ? o.north : 0, sun = onMap ? o.sun : o.sun - o.north, R = DISC[o.label], k = Math.sin(o.tip * rad), g = svg.querySelector('.turn'), n;
    g.setAttribute('transform', 'rotate(' + f(north) + ')');
    if (n = g.querySelector('.far')) { k = Math.abs(k) < .04 ? .04 : k; n.setAttribute('transform', 'scale(1 ' + k.toFixed(3) + ')'); g.querySelector('.near').setAttribute('transform', 'scale(1 ' + (-k).toFixed(3) + ')'); }
    if (n = g.querySelector('.pole')) n.setAttribute('cy', f(-R * .6 * Math.cos(o.tip * rad) * (k < 0 ? -1 : 1)));
    if (n = g.querySelector('.cap')) n.setAttribute('transform', o.tip < 0 ? 'scale(1 -1)' : '');
    if (o.lit < .985) {
      n = document.createElementNS(NS, 'path'); n.setAttribute('class', 'night'); n.setAttribute('transform', 'rotate(' + f(sun) + ')'); R += .15;
      n.setAttribute('d', 'M0 ' + -R + 'A' + R + ' ' + R + ' 0 0 0 0 ' + R + 'A' + f(R * Math.abs(2 * o.lit - 1)) + ' ' + R + ' 0 0 ' + (o.lit < .5 ? 0 : 1) + ' 0 ' + -R + 'Z'); svg.appendChild(n);
    }
    return svg;
  }
  var f = function (v) { return v.toFixed(2); };
  // The Moon is close enough that we see it up to a degree lower than the Earth's centre would
  function lower(q) { var alt = q.alt - .95 * Math.cos(q.alt * rad), h = Math.hypot(q.x, q.y) || 1, k = 100 * Math.tan((90 - alt) / 2 * rad) / h; return { alt: alt, x: q.x * k, y: q.y * k }; }
  function face(o) { var old = o.el.querySelector('svg'), s = art(o), k = o.label === 'Saturn' ? 13 : 10; [['width', k], ['height', k], ['x', -k / 2], ['y', -k / 2]].forEach(function (n) { s.setAttribute(n[0], n[1]); }); o.el.replaceChild(pose(s, o, true), old); }
  function art(o) { var t = document.createElementNS(NS, 'g'); t.innerHTML = syms[o.sym]; return t.firstChild; }
  // Zoomed in, symbols stay near their usual size while the sky spreads out, so crowded ones come apart.
  function size() { return Math.min(1, 2.7 / ppu) * Math.pow(Z, -.85); }
  function measure() { var b = $('ae-sky').getBoundingClientRect(), w = b.width || 216, h = b.height || 216; ppu = Math.min(w, h) / 216; hx = w / ppu / 2; hy = h / ppu / 2; $('ae-sky').style.setProperty('--nm', (w < 600 ? 10 : 14) / ppu + 'px'); }
  function view() {
    var w = hx / Z, h = hy / Z, mx = Math.max(0, 108 - w), my = Math.max(0, 108 - h); cx = Math.max(-mx, Math.min(mx, cx)); cy = Math.max(-my, Math.min(my, cy));
    $('ae-sky').setAttribute('viewBox', [cx - w, cy - h, 2 * w, 2 * h].map(f).join(' ')); $('ae-sky').style.setProperty('--z', Z);
    $('ae-sky').style.touchAction = Z > 1 ? 'none' : 'auto'; $('ae-sky').style.cursor = Z > 1 ? 'grab' : '';
  }
  function zoom(k, x, y) { var old = Z; Z = Math.max(1, Math.min(10, Z * k)); if (x != null) { cx = x + (cx - x) * old / Z; cy = y + (cy - y) * old / Z; } $('ae-out').disabled = $('ae-all').disabled = Z === 1; $('ae-in').disabled = Z === 10; view(); draw(); }
  function at(e) { var b = $('ae-sky').getBoundingClientRect(), u = 1 / ppu / Z; return [cx + (e.clientX - b.left - b.width / 2) * u, cy + (e.clientY - b.top - b.height / 2) * u, u]; }
  function draw() {
    lst = (280.46061837 + 360.98564736629 * (when / 864e5 + 2440587.5 - 2451545) + LON) % 360;
    var p = '';
    bg.lines.forEach(function (l) { var pen = false; l.forEach(function (c) { var q = sky(c[0], c[1]); if (q.alt < -40) { pen = false; return; } p += (pen ? 'L' : 'M') + f(q.x) + ' ' + f(q.y); pen = true; }); });
    $('ae-lines').setAttribute('d', p); p = '';
    bg.stars.forEach(function (c) { var q = sky(c[0], c[1]), r = Math.max(.25, 1.35 - .24 * c[2]) / Math.sqrt(Z) * Math.min(1, 2.7 / ppu); if (q.alt > 0) p += 'M' + f(q.x - r) + ' ' + f(q.y) + 'a' + r.toFixed(2) + ' ' + r.toFixed(2) + ' 0 1 0 ' + (2 * r).toFixed(2) + ' 0a' + r.toFixed(2) + ' ' + r.toFixed(2) + ' 0 1 0 ' + (-2 * r).toFixed(2) + ' 0'; });
    $('ae-stars').setAttribute('d', p);
    var g = $('ae-names'); g.textContent = '';
    var put = [], nm = (hx * ppu < 300 ? 10 : 14) / ppu / Z;
    bg.names.slice().sort(function (a, b) { return a[1] - b[1]; }).forEach(function (c) {
      var q = sky(c[2], c[3]), w = c[0].length * nm * .29; if (c[1] > (kind === 'none' || Z >= NEAR ? 3 : 2) || q.alt < 9) return;
      var y = [q.y, q.y + nm * 1.3, q.y - nm * 1.3].find(function (y) { return !put.some(function (u) { return Math.abs(u[0] - q.x) < u[2] + w && Math.abs(u[1] - y) < nm * 1.1; }); }); if (y == null) return;
      put.push([q.x, y, w]); var t = document.createElementNS(NS, 'text'); t.setAttribute('x', f(q.x)); t.setAttribute('y', f(y)); t.setAttribute('class', 'r' + c[1]); t.textContent = c[0]; g.appendChild(t);
    });
    var T = (when / 864e5 + 2440587.5 - 2451545) / 36525;
    all.forEach(function (o) { o.up = false; if (!o.el) return; if (o.moves) { var m = wander(o.label, T); o.ra = m[0]; o.dec = m[1]; } var q = sky(o.ra, o.dec); if (o.moves) { look(o, T); if (o.moon) q = lower(q); face(o); } o.up = q.alt > MIN; o.down = q.alt < 0; o.x = q.x; o.y = q.y; o.el.setAttribute('transform', 'translate(' + f(q.x) + ' ' + f(q.y) + ') scale(' + f(size()) + ')'); });
    show();
  }
  all.forEach(function (o) {
    var l = o.label;
    o.s = (' ' + [l, l.replace(/^Messier /, 'M '), l.replace(/^Caldwell /, 'C '), l.replace(/^Messier /, 'M').replace(/^Caldwell /, 'C').replace(/^NGC /, 'NGC'), o.name, o.alt, o.type, o.con].join(' ') + ' ').toLowerCase();
    o.moves = o.kind === 'solar' && (o.label === 'Moon' || (ORB[o.label] && o.label !== 'Earth')); if (o.ra == null && !o.moves) return;
    o.moon = o.moves && o.label === 'Moon';
    var a = document.createElementNS(NS, 'a'), h = document.createElementNS(NS, 'circle'), k = o.moves ? 8 : Math.min(6.4, 4 + o.n * .35); a.setAttribute('href', o.url); a.setAttribute('tabindex', '-1'); a.innerHTML = syms[o.sym];
    var s = a.querySelector('svg'); s.setAttribute('width', k); s.setAttribute('height', k); s.setAttribute('x', -k / 2); s.setAttribute('y', -k / 2);
    h.setAttribute('r', o.moves ? 5 : 3); h.setAttribute('class', 'hit'); a.appendChild(h);
    var t = document.createElementNS(NS, 'text'); t.setAttribute('x', 4.5); t.setAttribute('y', 1.6); t.textContent = o.name || o.label; a.appendChild(t); if (o.moves) a.dataset.moves = 1;
    a.addEventListener('mouseenter', function () { tip(o); }); a.addEventListener('mouseleave', function () { tip(null); });
    $('ae-dots').appendChild(a); o.el = a;
  });
  // Where symbols overlap, the ones we've written most about go on top
  all.filter(function (o) { return o.el; }).sort(function (a, b) { return (a.moves ? 1 : 0) - (b.moves ? 1 : 0) || a.n - b.n; }).forEach(function (o) { $('ae-dots').appendChild(o.el); });
  // The name beside a symbol, while it's pointed at (on the map or in the list) or after a tap.
  function tip(o) {
    if (tipped && tipped.el) tipped.el.classList.remove('hot'); tipped = o; var t = $('ae-tip'); t.hidden = !o; if (!o) return;
    o.el.classList.add('hot'); t.href = o.url; t.querySelector('b').textContent = o.name || o.label;
    t.querySelector('span').textContent = (o.name ? o.label + ' · ' : '') + (o.moves ? o.about : o.type + (o.con ? ' in ' + o.con : '')); t.querySelector('i').textContent = 'Read ' + (o.n === 1 ? 'the article' : o.n + ' articles');
    var b = $('ae-sky').getBoundingClientRect(), k = ppu * Z, x = (o.x - cx) * k + b.width / 2, y = (o.y - cy) * k + b.height / 2, w = t.offsetWidth, h = t.offsetHeight;
    if (x < 0 || y < 0 || x > b.width || y > b.height) { t.hidden = true; return; }
    t.style.left = Math.max(0, Math.min(b.width - w, x > b.width / 2 ? x - w - 16 : x + 16)) + 'px'; t.style.top = (y > b.height / 2 ? y - h - 14 : y + 14) + 'px';
  }
  // Names on the map: planets always, stars when they're picked, and everything once zoomed in. Each takes whichever side is free, most-written-about first.
  function names(hit) {
    shown = hit; var used = [], picked = kind || $('ae-q').value.trim(), k = size(), z = innerWidth < 640 ? 7 : 5, h = hy / Z, v = hx / Z;
    var near = function (o) { return o.el && !o.down && Math.abs(o.x - cx) < v && Math.abs(o.y - cy) < h; }, wants = function (o) { return o.moves || Z >= NEAR || (picked && o.kind === 'star'); };
    all.forEach(function (o) { if (!o.el) return; o.el.querySelector('text').style.display = 'none'; if (near(o) && (o.moves || hit.indexOf(o) > -1) && (picked || o.moves || Z >= NEAR)) used.push([o.x - 2 * k, o.y - 2 * k, o.x + 2 * k, o.y + 2 * k]); });
    if (kind === 'none') return;
    hit.filter(function (o) { return near(o) && wants(o); }).sort(function (a, b) { return (b.moves ? 1 : 0) - (a.moves ? 1 : 0) || b.n - a.n; }).forEach(function (o) {
      var t = o.el.querySelector('text'), w = t.textContent.length * z * .52, g = o.moves ? 6 : 3.4;
      [[g, z * .35], [-g - w, z * .35], [-w / 2, -g - 1], [-w / 2, g + z]].some(function (c) {
        var r = [o.x + c[0] * k, o.y + (c[1] - z * .8) * k, o.x + (c[0] + w) * k, o.y + (c[1] + z * .2) * k];
        if (r[0] < cx - v || r[2] > cx + v || Math.max(Math.hypot(r[0], r[1]), Math.hypot(r[2], r[3])) > 99) return false;
        if (used.some(function (u) { return r[0] < u[2] && r[2] > u[0] && r[1] < u[3] && r[3] > u[1]; })) return false;
        used.push(r); t.setAttribute('x', c[0]); t.setAttribute('y', c[1]); t.style.display = 'block'; return true;
      });
    });
  }
  function item(o) {
    var a = document.createElement('a'); a.className = 'ae-item'; a.href = o.url; a.innerHTML = syms[o.sym] + '<span><b></b><i></i></span>'; if (o.moves) pose(a.querySelector('svg'), o);
    a.querySelector('b').textContent = o.name || o.label;
    a.querySelector('i').textContent = (o.name ? o.label + ' · ' : '') + (o.moves ? o.about : o.type + (o.con ? ' in ' + o.con : '')) + ' · ' + o.n + (o.n === 1 ? ' article' : ' articles') + (o.moves ? (o.up ? ' · up' : ' · not up') : o.el && !o.up && o.best ? ' · best in ' + MON[o.best - 1] : '');
    if (o.el && !o.down) a.addEventListener('mouseenter', function () { tip(o); }), a.addEventListener('mouseleave', function () { tip(null); }); return a;
  }
  function show() {
    var w = $('ae-q').value.trim().toLowerCase().split(/\s+/).filter(Boolean), txt = ' ' + w.join(' ') + ' ';
    var hit = all.filter(function (o) {
      if (w.length) return w.every(function (x) { return o.s.indexOf(' ' + x) > -1; });
      return kind && kind !== 'none' ? o.kind === kind || (kind === 'nebula' && o.kind === 'snr') : o.up;
    });
    var exact = function (o) { return w.length && o.s.indexOf(txt) > -1 ? 1 : 0; };
    hit.sort(function (a, b) { return exact(b) - exact(a) || (kind === 'solar' ? (b.up ? 1 : 0) - (a.up ? 1 : 0) || (b.moves ? 1 : 0) - (a.moves ? 1 : 0) : 0) || b.n - a.n || (b.name ? 1 : 0) - (a.name ? 1 : 0); });
    var on = new Set(hit); all.forEach(function (o) { if (o.el) o.el.setAttribute('class', o.down ? 'down' : on.has(o) && kind !== 'none' ? '' : 'off'); });
    names(hit);
    var hr = when.getHours(), at = (hr % 12 || 12) + (hr < 12 ? ' a.m.' : ' p.m.'), day = MON[when.getMonth()] + ' ' + when.getDate();
    $('ae-title').textContent = w.length ? hit.length + (hit.length === 1 ? ' match' : ' matches') : kind && kind !== 'none' ? hit.length + ' ' + (kind === 'solar' ? 'in the Solar System' : root.querySelector('.on').textContent.trim().toLowerCase()) : +when === +tonight() ? hit.length + ' of our objects up at 9 tonight' : hit.length + ' of our objects up ' + day + ', ' + at;
    $('ae-day').textContent = MON[when.getMonth()].slice(0, 3) + ' ' + when.getDate(); $('ae-hour').textContent = at;
    $('ae-tonight').textContent = +when === +tonight() ? 'Up tonight' : 'Up ' + day + ', ' + at;
    var l = $('ae-list'); l.textContent = ''; hit.slice(0, full ? 999 : SHOW).forEach(function (o) { l.appendChild(item(o)); });
    $('ae-sky').setAttribute('class', kind === 'none' ? 'bare' : w.length || kind ? 'pick' : ''); tip(null);
    $('ae-more').hidden = full || hit.length <= SHOW; $('ae-more').textContent = 'Show all ' + hit.length;
  }
  function pick(k) { kind = k; [].forEach.call(root.querySelectorAll('.ae-kinds button'), function (b) { var on = b.dataset.k === k; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); }); }
  $('ae-q').addEventListener('input', function () { full = false; pick($('ae-q').value.trim() ? null : ''); show(); });
  $('ae-more').addEventListener('click', function () { full = true; show(); });
  root.querySelector('.ae-kinds').addEventListener('click', function (e) { var b = e.target.closest('button'); if (!b) return; full = false; $('ae-q').value = ''; pick(b.dataset.k); draw(); });
  root.querySelector('.ae-when').addEventListener('click', function (e) {
    var b = e.target.closest('button'); if (!b) return; var t = new Date(when);
    if (b.dataset.now) t = tonight(); else if (b.dataset.h) t.setHours(t.getHours() + +b.dataset.h);
    else { var d = t.getDate(); t.setDate(1); t.setMonth(t.getMonth() + +b.dataset.m); t.setDate(Math.min(d, new Date(t.getFullYear(), t.getMonth() + 1, 0).getDate())); }
    when = t; full = false; draw();
  });
  $('ae-in').addEventListener('click', function () { zoom(1.6); }); $('ae-out').addEventListener('click', function () { zoom(1 / 1.6); }); $('ae-all').addEventListener('click', function () { zoom(.01); });
  $('ae-sky').addEventListener('dblclick', function (e) { if (e.target.closest('a')) return; var p = at(e); zoom(2, p[0], p[1]); });
  // Drag to move around once zoomed in, or pinch
  var drag = null, moved = false, fingers = {}, gap = 0;
  $('ae-sky').addEventListener('pointerdown', function (e) { fingers[e.pointerId] = e; moved = false; gap = 0; drag = Z > 1 ? [e.clientX, e.clientY, cx, cy] : null; });
  addEventListener('pointermove', function (e) {
    if (!fingers[e.pointerId]) return; fingers[e.pointerId] = e; var ids = Object.keys(fingers);
    if (ids.length === 2 && Z > 1) { var a = fingers[ids[0]], b = fingers[ids[1]], d = Math.hypot(a.clientX - b.clientX, a.clientY - b.clientY); if (gap && Math.abs(d / gap - 1) > .08) { var p = at({ clientX: (a.clientX + b.clientX) / 2, clientY: (a.clientY + b.clientY) / 2 }); zoom(d / gap, p[0], p[1]); gap = d; } gap = gap || d; moved = true; drag = null; return; }
    if (!drag) return; var x = e.clientX - drag[0], y = e.clientY - drag[1]; if (!moved && Math.hypot(x, y) < 5) return;
    moved = true; tip(null); var u = at(e)[2]; cx = drag[2] - x * u; cy = drag[3] - y * u; view();
  });
  ['pointerup', 'pointercancel'].forEach(function (n) { addEventListener(n, function (e) { if (!fingers[e.pointerId]) return; delete fingers[e.pointerId]; drag = null; if (moved) names(shown); }); });
  $('ae-sky').addEventListener('dragstart', function (e) { e.preventDefault(); });
  // A drag isn't a click. On a touch screen a tap names the nearest symbol, and the name is the link; a tap on empty sky closes it.
  $('ae-sky').addEventListener('click', function (e) {
    if (moved) { e.preventDefault(); return; } if (!matchMedia('(hover: none)').matches) return; e.preventDefault(); var p = at(e), near = null, d = 24 * p[2], on = e.target.closest('a'); if (on) { tip(all.find(function (o) { return o.el === on; })); return; }
    all.forEach(function (o) { if (!o.el || o.down || o.el.classList.contains('off')) return; var h = Math.hypot(o.x - p[0], o.y - p[1]); if (h < d) { d = h; near = o; } }); tip(near);
  });
  [].forEach.call(root.querySelectorAll('.ae-find,.ae-top'), function (e) { e.hidden = false; });
  measure(); view(); addEventListener('resize', function () { measure(); view(); draw(); });
  when = tonight(); draw();
})();
