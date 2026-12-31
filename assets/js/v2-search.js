/* v2.0 search overlay (task 3.8). Pagefind JS API (pagefind.app/docs/api/): the nav box searches as
   you type; results show under the bar as compact rows, the first 8 then "Show all", with type chips
   built from the "type" filter that head.html writes on every page. */
(function () {
  var q = document.getElementById('v2s-q'), box = document.getElementById('v2s');
  if (!q || !box) return;
  var chipsEl = box.querySelector('.v2s-chips'), statusEl = box.querySelector('.v2s-status'),
      listEl = box.querySelector('.v2s-list'), allBtn = box.querySelector('.v2s-all'),
      closeBtn = box.querySelector('.v2s-close');
  var ORDER = ['Article', 'Quiz', 'Education', 'Sky object', 'Newsletter', 'Club', 'Guide', 'Page'];
  var PLURAL = { 'Article': 'Articles', 'Quiz': 'Quizzes', 'Education': 'Education', 'Sky object': 'Sky objects', 'Newsletter': 'Newsletters', 'Club': 'Club', 'Guide': 'Guides', 'Page': 'Pages' };
  var FIRST = 8, pf = null, type = '', results = [], shown = 0, seq = 0;

  function load() {
    /* filters() loads the filter data, so each search also returns totalFilters (pagefind.app/docs/js-api-filtering/) */
    if (!pf) pf = import('/pagefind/pagefind.js').then(function (m) { return m.filters().then(function () { return m; }); });
    return pf;
  }
  function open() { box.hidden = false; q.setAttribute('aria-expanded', 'true'); }
  function close() { box.hidden = true; q.setAttribute('aria-expanded', 'false'); }
  function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; }

  function chips(counts) {
    chipsEl.textContent = '';
    var total = 0; ORDER.forEach(function (k) { total += counts[k] || 0; });
    var list = [['', 'All', total]];
    ORDER.forEach(function (k) { if (counts[k]) list.push([k, PLURAL[k], counts[k]]); });
    list.forEach(function (c) {
      var b = el('button', 'v2s-chip', c[1]); b.type = 'button';
      b.setAttribute('aria-pressed', c[0] === type ? 'true' : 'false');
      var n = el('span', null, String(c[2])); b.appendChild(n);
      b.addEventListener('click', function () { type = c[0]; run(true); });
      chipsEl.appendChild(b);
    });
  }

  function addRows(n) {
    var batch = results.slice(shown, shown + n); shown += batch.length;
    return Promise.all(batch.map(function (r) { return r.data(); })).then(function (rows) {
      rows.forEach(function (d) {
        var li = el('li', 'v2s-row'), a = el('a'); a.href = d.url;
        a.appendChild(el('span', 'v2s-type', (d.meta && d.meta.type) || 'Page'));
        a.appendChild(el('span', 'v2s-title', (d.meta && d.meta.title) || d.url));
        var ex = el('span', 'v2s-ex');
        /* Pagefind's excerpt is text from our own pages with <mark> around the hits */
        ex.innerHTML = d.excerpt || '';
        a.appendChild(ex); li.appendChild(a); listEl.appendChild(li);
      });
      var left = results.length - shown;
      allBtn.hidden = left <= 0;
      if (left > 0) allBtn.textContent = 'Show all ' + results.length + ' results';
    });
  }

  function run(now) {
    var term = q.value.trim(), my = ++seq;
    if (term.length < 2) { close(); return; }
    open();
    load().then(function (p) {
      var opts = type ? { filters: { type: type } } : {};
      var s = now ? p.search(term, opts) : p.debouncedSearch(term, opts, 250);
      return Promise.resolve(s).then(function (res) {
        if (!res || my !== seq) return;
        results = res.results; shown = 0; listEl.textContent = '';
        /* totalFilters: counts per type for the term alone, so every chip stays visible */
        chips((res.totalFilters && res.totalFilters.type) || {});
        statusEl.textContent = results.length ? results.length + (results.length === 1 ? ' result' : ' results') + ' for \u201c' + term + '\u201d' : 'No results for \u201c' + term + '\u201d';
        return addRows(FIRST);
      });
    }).catch(function () { open(); statusEl.textContent = 'Search is not available on this page right now.'; });
  }

  q.addEventListener('input', function () { type = ''; run(false); });
  /* a click in the box reopens the last results (not focus, so Escape can hand focus back without reopening) */
  q.addEventListener('click', function () { if (q.value.trim().length >= 2 && listEl.children.length) open(); });
  q.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') { close(); }
    if (e.key === 'Enter') { e.preventDefault(); run(true); }
    if (e.key === 'ArrowDown') { if (box.hidden && listEl.children.length) open(); var f = listEl.querySelector('a'); if (f) { e.preventDefault(); f.focus(); } }
  });
  allBtn.addEventListener('click', function () { addRows(results.length - shown); });
  closeBtn.addEventListener('click', function () { close(); q.focus(); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !box.hidden) { close(); q.focus(); } });
  document.addEventListener('click', function (e) { if (!box.hidden && !box.contains(e.target) && e.target !== q) close(); });
})();
