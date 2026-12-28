/* Dec 27: a second copy of her progress. Her Found marks got wiped off the iPad, so each game also keeps a copy in the device's other storage (IndexedDB),
   puts back anything that goes missing, and asks the iPad not to clear this site. A blank or older save can never replace a fuller copy. */
(function () {
  var KEY = "@@KEY@@", PK = KEY + "-prog", DB = "my-games-keep", last = "", busy = false, ready = false;
  try { if (navigator.storage && navigator.storage.persist) navigator.storage.persisted().then(function (p) { if (!p) return navigator.storage.persist(); }).catch(function () {}); } catch (e) {}
  if (!window.indexedDB) return;
  function parse(s) { try { return JSON.parse(s || "null") || {}; } catch (e) { return {}; } }
  function newest(a, b) { var o = {}; [a, b].forEach(function (m) { if (m && typeof m === "object") Object.keys(m).forEach(function (k) { var v = +m[k]; if (v > (o[k] || 0)) o[k] = v; }); }); return o; }
  function read() { var o = {}; for (var i = 0; i < localStorage.length; i++) { var k = localStorage.key(i); if (k && k.indexOf(KEY) === 0) o[k] = localStorage.getItem(k); } return o; }
  function join(a, b) { // a = what the game has now, b = the second copy: Found marks from both, unless she scrambled that drawing later; the newer half-done place wins
    var out = {}; Object.keys(b).forEach(function (k) { out[k] = b[k]; }); Object.keys(a).forEach(function (k) { out[k] = a[k]; });
    var x = parse(a[KEY]), y = parse(b[KEY]), m = {}, has = {};
    if (a[KEY] || b[KEY]) {
      Object.keys(y).forEach(function (k) { m[k] = y[k]; }); Object.keys(x).forEach(function (k) { m[k] = x[k]; });
      m.gone = newest(x.gone, y.gone); m.when = newest(x.when, y.when); m.solved = [];
      [x.solved, y.solved].forEach(function (l) { if (Array.isArray(l)) l.forEach(function (id) { if (typeof id === "string" && !has[id] && !((m.gone[id] || 0) > (m.when[id] || 0))) { has[id] = 1; m.solved.push(id); } }); });
      out[KEY] = JSON.stringify(m);
    }
    if (a[PK] || b[PK]) {
      var p = parse(a[PK]), q = parse(b[PK]), d = {};
      [q.d, p.d].forEach(function (l) { if (l) Object.keys(l).forEach(function (id) { if (l[id] && (!d[id] || (+l[id].at || 0) >= (+d[id].at || 0))) d[id] = l[id]; }); });
      out[PK] = JSON.stringify({ d: d, last: a[PK] ? (p.last || null) : (q.last || null), at: Math.max(+p.at || 0, +q.at || 0) });
    }
    return out;
  }
  function count(o) { return (parse(o[KEY]).solved || []).length; }
  function lost(a, b) { // is anything in the joined copy missing from what the game has now?
    var h = {}, n = 0; (parse(a[KEY]).solved || []).forEach(function (id) { h[id] = 1; }); (parse(b[KEY]).solved || []).forEach(function (id) { if (!h[id]) n++; });
    var p = parse(a[PK]).d || {}, q = parse(b[PK]).d || {}, ids = Object.keys(p);
    if (!ids.length && Object.keys(q).length) n++;   // only when every half-done place is gone (the game itself lets the oldest ones go)
    return n;
  }
  function open(cb) { var r = indexedDB.open(DB, 1); r.onupgradeneeded = function () { r.result.createObjectStore("s"); }; r.onsuccess = function () { cb(r.result); }; r.onerror = function () { cb(null); }; }
  function sync(first) {
    var now; try { now = read(); } catch (e) { return; }
    var js = JSON.stringify(now); if (busy || (!first && (!ready || js === last))) return;
    busy = true;
    open(function (db) {
      if (!db) { busy = false; return; }
      var tx = db.transaction("s", "readwrite"), st = tx.objectStore("s"), g = st.get(KEY), all = null;
      g.onsuccess = function () { all = join(now, g.result || {}); if (Object.keys(all).length) st.put(all, KEY); };
      tx.oncomplete = function () {
        db.close(); busy = false; last = js;
        if (first && all && lost(now, all)) {
          var tried = null; try { tried = sessionStorage.getItem(KEY + "-back"); } catch (e) {}
          if (!tried) {
            try { var fresh = join(read(), all); Object.keys(fresh).forEach(function (k) { localStorage.setItem(k, fresh[k]); }); sessionStorage.setItem(KEY + "-back", "1"); location.reload(); return; } catch (e) {}
          }
        }
        ready = true;
      };
      tx.onerror = tx.onabort = function () { try { db.close(); } catch (e) {} busy = false; ready = true; };
    });
  }
  try { if (sessionStorage.getItem(KEY + "-back")) { var pm = document.getElementById("pmsg"); if (pm) pm.textContent = "Some of your progress went missing, so it was put back from your second copy."; } } catch (e) {}
  sync(true);
  setInterval(function () { sync(false); }, 3000);
  document.addEventListener("visibilitychange", function () { if (document.visibilityState === "hidden") sync(false); });
  window.addEventListener("pagehide", function () { sync(false); });
})();
