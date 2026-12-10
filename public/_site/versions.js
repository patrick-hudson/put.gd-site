// app.put.gd/versions: renders the anonymous version count's completed totals from
// /api/v1/version-count. Every value from the API goes in through textContent.
(function () {
  'use strict';

  var VERSION = /^([2-9][0-9])\.([1-9][0-9]{2,3})\.([1-9][0-9]{0,8})(-nightly)?$/;

  function key(version) {
    var m = VERSION.exec(version);
    return m ? [Number(m[1]), Number(m[2]), Number(m[3]), m[4] ? 0 : 1] : [0, 0, 0, 0];
  }
  function newer(a, b) {
    var x = key(a), y = key(b);
    for (var i = 0; i < 4; i++) if (x[i] !== y[i]) return y[i] - x[i];
    return 0;
  }
  function built(version) {
    var m = VERSION.exec(version);
    if (!m) return null;
    var md = Number(m[2]);
    return Date.UTC(2000 + Number(m[1]), Math.floor(md / 100) - 1, md % 100);
  }
  function el(tag, text, cls) {
    var node = document.createElement(tag);
    if (text !== undefined) node.textContent = String(text);
    if (cls) node.className = cls;
    return node;
  }
  function set(selector, text) {
    var node = document.querySelector(selector);
    if (node) node.textContent = String(text);
  }
  function sum(rows, field) {
    var total = 0;
    Object.keys(rows).forEach(function (name) { total += rows[name][field] || 0; });
    return total;
  }
  function percent(part, whole) {
    return whole ? Math.round(100 * part / whole) + '%' : '–';
  }
  function bar(share) {
    var outer = el('span', undefined, 'versions-bar');
    var inner = el('span');
    inner.style.width = Math.max(0, Math.min(100, share)) + '%';
    outer.appendChild(inner);
    return outer;
  }

  function render(data) {
    var yesterday = data.days[0];
    var versions = yesterday.versions;
    set('[data-yesterday]', '(' + yesterday.day + ')');
    set('[data-stat="active"]', sum(versions, 'active'));
    set('[data-stat="updated"]', sum(versions, 'updated'));
    set('[data-stat="new"]', sum(versions, 'new'));

    ['stable', 'nightly'].forEach(function (channel) {
      var names = Object.keys(versions).filter(function (v) {
        return VERSION.test(v) && /-nightly$/.test(v) === (channel === 'nightly');
      }).sort(newer);
      var total = 0;
      names.forEach(function (v) { total += versions[v].active || 0; });
      var body = document.querySelector('[data-table="' + channel + '"] tbody');
      if (!names.length) {
        var row = el('tr');
        var cell = el('td', 'No installs on this channel checked in.', 'versions-empty');
        cell.colSpan = 3;
        row.appendChild(cell);
        body.appendChild(row);
      }
      names.forEach(function (v) {
        var count = versions[v].active || 0;
        var row = el('tr');
        row.appendChild(el('td', v, 'channel-ver'));
        row.appendChild(el('td', count));
        var cell = el('td');
        cell.appendChild(bar(total ? 100 * count / total : 0));
        row.appendChild(cell);
        body.appendChild(row);
      });
    });

    var latest = data.latest || {};
    set('[data-latest="stable"]', latest.stable || 'unknown');
    var stableAll = 0, stableLatest = 0, nightlyAll = 0, nightlyFresh = 0;
    var day = Date.parse(yesterday.day + 'T00:00:00Z');
    Object.keys(versions).forEach(function (v) {
      if (!VERSION.test(v)) return;
      var n = versions[v].active || 0;
      if (/-nightly$/.test(v)) {
        nightlyAll += n;
        if (day - built(v) <= 7 * 86400000) nightlyFresh += n;
      } else {
        stableAll += n;
        if (v === latest.stable) stableLatest += n;
      }
    });
    set('[data-stat="fresh-stable"]', latest.stable ? percent(stableLatest, stableAll) : '–');
    set('[data-stat="fresh-nightly"]', percent(nightlyFresh, nightlyAll));

    var week = data.weeks[0], month = data.months[0];
    set('[data-week]', week.week);
    set('[data-month]', month.month);
    ['stable', 'nightly'].forEach(function (channel) {
      var w = week.channels[channel] || {}, m = month.channels[channel] || {};
      set('[data-period="week-' + channel + '"]', w.active || 0);
      set('[data-period="month-' + channel + '"]', m.active || 0);
      set('[data-period="kept-' + channel + '"]', m.kept || 0);
      set('[data-period="new-' + channel + '"]', m.new || 0);
    });

    var rows = data.days.map(function (d) {
      var stable = 0, nightly = 0;
      Object.keys(d.versions).forEach(function (v) {
        if (/-nightly$/.test(v)) nightly += d.versions[v].active || 0; else stable += d.versions[v].active || 0;
      });
      return { day: d.day, stable: stable, nightly: nightly };
    });
    var most = 1;
    rows.forEach(function (r) { most = Math.max(most, r.stable + r.nightly); });
    var days = document.querySelector('[data-days] tbody');
    rows.forEach(function (r) {
      var row = el('tr');
      row.appendChild(el('td', r.day));
      row.appendChild(el('td', r.stable));
      row.appendChild(el('td', r.nightly));
      var cell = el('td');
      cell.appendChild(bar(100 * (r.stable + r.nightly) / most));
      row.appendChild(cell);
      days.appendChild(row);
    });

    document.querySelector('[data-state]').hidden = true;
    Array.prototype.forEach.call(document.querySelectorAll('[data-section]'), function (s) { s.hidden = false; });
  }

  fetch('/api/v1/version-count', { credentials: 'omit' })
    .then(function (answer) { if (!answer.ok) throw new Error(String(answer.status)); return answer.json(); })
    .then(render)
    .catch(function () { set('[data-state]', 'The counts could not be loaded. Try again in a few minutes.'); });
})();
