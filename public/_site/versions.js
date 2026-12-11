// app.put.gd/versions: renders the anonymous version count totals from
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
  function setHidden(selector, hidden) {
    var node = document.querySelector(selector);
    if (node) node.hidden = Boolean(hidden);
  }
  function sum(rows, field) {
    var total = 0;
    Object.keys(rows).forEach(function (name) { total += Math.max(0, rows[name][field] || 0); });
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
    if (!data || !Array.isArray(data.days) || !data.days.length ||
        !Array.isArray(data.weeks) || !data.weeks.length ||
        !Array.isArray(data.months) || !data.months.length) {
      throw new Error('invalid summary');
    }

    var current = data.days[0];
    var versions = current.versions || {};
    var todayInProgress = Boolean(current.inProgress);
    set('[data-today-label]', todayInProgress ? 'Today' : 'Yesterday');
    set('[data-today]', '(' + current.day + ' UTC)');
    setHidden('[data-today-progress]', !todayInProgress);
    set('[data-stat="active"]', sum(versions, 'active'));
    set('[data-stat="updated"]', sum(versions, 'updated'));
    set('[data-stat="new"]', sum(versions, 'new'));

    ['stable', 'nightly'].forEach(function (channel) {
      var names = Object.keys(versions).filter(function (v) {
        return VERSION.test(v) && /-nightly$/.test(v) === (channel === 'nightly') && (versions[v].active || 0) > 0;
      }).sort(newer);
      var total = 0;
      names.forEach(function (v) { total += versions[v].active || 0; });
      var body = document.querySelector('[data-table="' + channel + '"] tbody');
      body.textContent = '';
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
    var day = Date.parse(current.day + 'T00:00:00Z');
    Object.keys(versions).forEach(function (v) {
      if (!VERSION.test(v)) return;
      var n = Math.max(0, versions[v].active || 0);
      if (!n) return;
      if (/-nightly$/.test(v)) {
        nightlyAll += n;
        var b = built(v);
        if (b !== null && day - b <= 7 * 86400000) nightlyFresh += n;
      } else {
        stableAll += n;
        if (v === latest.stable) stableLatest += n;
      }
    });
    set('[data-stat="fresh-stable"]', latest.stable ? percent(stableLatest, stableAll) : '–');
    set('[data-stat="fresh-nightly"]', percent(nightlyFresh, nightlyAll));

    var week = data.weeks[0], month = data.months[0];
    var weekInProgress = Boolean(week.inProgress);
    var monthInProgress = Boolean(month.inProgress);
    set('[data-week-label]', weekInProgress ? 'Installs this week' : 'Installs in the last full week');
    set('[data-week]', week.week);
    setHidden('[data-week-progress]', !weekInProgress);
    set('[data-month-label]', monthInProgress ? 'Installs this month' : 'Installs in the last full month');
    set('[data-month]', month.month);
    setHidden('[data-month-progress]', !monthInProgress);
    set('[data-kept-label]', monthInProgress ? '… of them also counted last month' : '… of them also counted the month before');
    set('[data-new-label]', monthInProgress ? '… of them new this month' : '… of them new that month');
    var weekChannels = week.channels || {}, monthChannels = month.channels || {};
    ['stable', 'nightly'].forEach(function (channel) {
      var w = weekChannels[channel] || {}, m = monthChannels[channel] || {};
      set('[data-period="week-' + channel + '"]', Math.max(0, w.active || 0));
      set('[data-period="month-' + channel + '"]', Math.max(0, m.active || 0));
      set('[data-period="kept-' + channel + '"]', Math.max(0, m.kept || 0));
      set('[data-period="new-' + channel + '"]', Math.max(0, m.new || 0));
    });

    var rows = data.days.map(function (d) {
      var stable = 0, nightly = 0;
      var vmap = d.versions || {};
      Object.keys(vmap).forEach(function (v) {
        if (!VERSION.test(v)) return;
        var active = Math.max(0, vmap[v].active || 0);
        if (!active) return;
        if (/-nightly$/.test(v)) nightly += active; else stable += active;
      });
      return { day: d.day, inProgress: Boolean(d.inProgress), stable: stable, nightly: nightly };
    });
    var most = 1;
    rows.forEach(function (r) { most = Math.max(most, r.stable + r.nightly); });
    var days = document.querySelector('[data-days] tbody');
    days.textContent = '';
    rows.forEach(function (r) {
      var row = el('tr');
      var dayCell = el('td', r.day);
      if (r.inProgress) {
        dayCell.appendChild(document.createTextNode(' '));
        dayCell.appendChild(el('span', 'in progress', 'versions-progress'));
      }
      row.appendChild(dayCell);
      row.appendChild(el('td', r.stable));
      row.appendChild(el('td', r.nightly));
      var cell = el('td');
      cell.appendChild(bar(100 * (r.stable + r.nightly) / most));
      row.appendChild(cell);
      days.appendChild(row);
    });

    setHidden('[data-state]', true);
    Array.prototype.forEach.call(document.querySelectorAll('[data-section]'), function (s) { s.hidden = false; });
  }

  if (typeof module === 'object' && module.exports) {
    module.exports = { render: render };
  } else {
    fetch('/api/v1/version-count', { credentials: 'omit' })
      .then(function (answer) { if (!answer.ok) throw new Error(String(answer.status)); return answer.json(); })
      .then(render)
      .catch(function () { set('[data-state]', 'The counts could not be loaded. Try again in a few minutes.'); });
  }
})();
