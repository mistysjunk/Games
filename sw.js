/* Offline support for My Games.
   Every game file is saved on the device the first time it is opened online.
   After that the game opens straight from the device (no Wi-Fi needed), and when online
   it quietly checks for a newer copy, so updates show up the next time the game is opened. */
var CACHE = "my-games-87";   // Dec 31: 2 more in Through the Ages, 1 in Rainbow Ribbon Fairies, 2 in Candy Fairies
var FILES = ["./", "icon-my-games-180.png", "icon-my-games-192.png", "icon-my-games-512.png", "icon-rainbow-ribbons-180.png", "icon-rainbow-ribbons-192.png", "icon-rainbow-ribbons-512.png", "index.html", "my-games.webmanifest", "rainbow-ribbons.html", "rainbow-ribbons.webmanifest", "icon-ribbon-hunt-candy-fairies-180.png", "icon-ribbon-hunt-candy-fairies-192.png", "icon-ribbon-hunt-candy-fairies-512.png", "ribbon-hunt-candy-fairies.html", "ribbon-hunt-candy-fairies.webmanifest", "icon-fairy-boutique-180.png", "icon-fairy-boutique-192.png", "icon-fairy-boutique-512.png", "fairy-boutique.html", "fairy-boutique.webmanifest", "icon-fairytales-180.png", "icon-fairytales-192.png", "icon-fairytales-512.png", "fairytales.html", "fairytales.webmanifest", "icon-rainbow-ribbon-fairies-180.png", "icon-rainbow-ribbon-fairies-192.png", "icon-rainbow-ribbon-fairies-512.png", "rainbow-ribbon-fairies.html", "rainbow-ribbon-fairies.webmanifest", "icon-fairies-through-the-ages-180.png", "icon-fairies-through-the-ages-192.png", "icon-fairies-through-the-ages-512.png", "fairies-through-the-ages.html", "fairies-through-the-ages.webmanifest", "icon-beauty-palace-180.png", "icon-beauty-palace-192.png", "icon-beauty-palace-512.png", "beauty-palace.html", "beauty-palace.webmanifest"];
self.addEventListener("install", function (e) {
  e.waitUntil(caches.open(CACHE).then(function (c) { return c.addAll(FILES); }).then(function () { return self.skipWaiting(); }));
});
self.addEventListener("activate", function (e) {
  e.waitUntil(caches.keys().then(function (ks) { return Promise.all(ks.filter(function (k) { return k !== CACHE; }).map(function (k) { return caches.delete(k); })); }).then(function () { return self.clients.claim(); }));
});
self.addEventListener("fetch", function (e) {
  var req = e.request;
  if (req.method !== "GET" || new URL(req.url).origin !== location.origin) return;
  e.respondWith(caches.open(CACHE).then(function (c) {
    return c.match(req, { ignoreSearch: true }).then(function (hit) {
      var fresh = fetch(req, { cache: "no-cache" }).then(function (res) {
        if (res && res.ok) c.put(req, res.clone());
        return res;
      }).catch(function () { return hit; });
      if (hit) { e.waitUntil(fresh.then(function () {}, function () {})); return hit; }
      return fresh;
    });
  }));
});
