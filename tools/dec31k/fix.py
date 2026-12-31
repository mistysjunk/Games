"""Dec 31 (eleventh job): Rainbow Ribbons remembers every half-done drawing. Already run, do not run again."""
f='rainbow-ribbons.html'; s=open(f,encoding='utf-8',newline='').read()
def one(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
one('''  function saveNow() { // remember exactly''','''  /* ---------- Dec 31: every half-done drawing is remembered, so the girls can leave one, play another and come back. No limit: one place for each drawing ---------- */
  var PKEY = KEY + "-prog", PROG = { d: {}, last: null, at: 0 }, moved = false;
  function goodP(p) { return !!p && p.seed > 0 && Array.isArray(p.t) && p.t.length > 0 && p.t.every(function (v) { return typeof v === "number" && isFinite(v); }); }
  function cleanProg(o) { // keep only well-formed places
    var out = { d: {}, last: null, at: 0 };
    if (!o || typeof o !== "object") return out;
    Object.keys(o.d || {}).forEach(function (id) { var p = o.d[id]; if (p && p.done === true) out.d[id] = { done: true, at: +p.at || 0 }; else if (goodP(p)) out.d[id] = { seed: p.seed, t: p.t.slice(), at: +p.at || 0 }; });
    out.last = typeof o.last === "string" ? o.last : null;
    out.at = +o.at || 0;
    return out;
  }
  try { PROG = cleanProg(JSON.parse(localStorage.getItem(PKEY) || "null")); } catch (e) {}
  function keepPlace() {
    if (!strokes.length) return;
    var id = LEVELS[level].id, old = PROG.d[id], had = goodP(old);
    if (!moved && !had) return;                                         // a drawing only counts as half-done once a line has been moved
    var now = moved ? Date.now() : (old.at || 1);
    if (strokes.every(function (_, i) { return placed(i); })) { PROG.d[id] = { done: true, at: now }; if (PROG.last === id) PROG.last = null; }   // finished: nothing to come back to
    else { PROG.d[id] = { seed: seed, t: t.slice(), at: now }; PROG.last = id; }
    if (moved) PROG.at = now;
    try { localStorage.setItem(PKEY, JSON.stringify(PROG)); } catch (e) {}
  }
  function saveNow() { // remember exactly''')
one('''seed: seed, t: t })); } catch (e) {}
  }
  function restore() {''','''seed: seed, t: t })); } catch (e) {}
    keepPlace();
  }
  function restore() {''')
one('''    level = li;
    seed = useSeed || Math.floor(Math.random() * 4294967296); // a fresh scramble every time''','''    level = li;
    moved = !!scramble;                                                 // Reset and Scramble replace the old place; just opening a drawing does not
    var pv = !scramble && !useSeed && !solved[LEVELS[li].id] && goodP(PROG.d[LEVELS[li].id]) ? PROG.d[LEVELS[li].id] : null;   // a drawing left half-done carries on where it was
    seed = useSeed || (pv ? pv.seed : Math.floor(Math.random() * 4294967296)); // otherwise a fresh scramble every time''')
one('''Scramble plays it again
    shown = t.slice();
    cur = [];''','''Scramble plays it again
    if (pv && pv.t.length === t.length) t = pv.t.slice();
    shown = t.slice();
    cur = [];''')
one('''    drag = null;
    if (together())''','''    drag = null;
    moved = true;
    if (together())''')
one('''* px(3, sel);
      if (together())''','''* px(3, sel);
      moved = true;
      if (together())''')
one('''        Object.keys(data.keys).forEach(function (k) { if (k.indexOf(KEY) === 0 && k !== KEY && localStorage''','''        var gp = {}, mp = {};
        try { gp = cleanProg(JSON.parse(data.keys[PKEY] || "null")); } catch (e) { gp = cleanProg(null); }
        mp = cleanProg(JSON.parse(localStorage.getItem(PKEY) || "null"));
        Object.keys(gp.d).forEach(function (id) { if (!mp.d[id] || gp.d[id].at > mp.d[id].at) mp.d[id] = gp.d[id]; });
        if (!mp.last) mp.last = gp.last;
        localStorage.setItem(PKEY, JSON.stringify(mp));                       // half-done drawings: the newer one wins
        Object.keys(data.keys).forEach(function (k) { if (k.indexOf(KEY) === 0 && k !== KEY && k !== PKEY && localStorage''')
one('''    function fits(s)''','''    if (now && goodP(now) && INDEX[now.level] !== undefined && !solved[now.level] && !PROG.d[now.level]) PROG.d[now.level] = { seed: now.seed, t: now.t.slice(), at: 1 };   // carry over the one place saved before Dec 31
    function fits(s)''')
one('''fits(now) && !solved[now.level] ? now : null;''','''fits(now) && !solved[now.level] && !goodP(PROG.d[now.level]) ? now : null;''')
open(f,'w',encoding='utf-8',newline='').write(s)
