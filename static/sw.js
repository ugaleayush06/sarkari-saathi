// Service worker: lets Sarkari Saathi be installed on a phone and load fast on slow networks.
// - Design files (/static/...): use the saved copy first, so repeat visits load almost instantly.
// - Pages: try the network first (always fresh), use the saved copy if offline.
// - /api/ and /admin are never saved: answers depend on what the person says, and admin pages are private.
const CACHE = "sarkari-saathi-v11";
const APP_SHELL = ["/", "/speak", "/schemes", "/manifest.webmanifest",
                   "/static/style.css?v=11", "/static/icon-192.png", "/static/icon-512.png", "/static/logo.svg"];

self.addEventListener("install", event => {
  event.waitUntil(caches.open(CACHE).then(cache => cache.addAll(APP_SHELL)));
  self.skipWaiting();
});

self.addEventListener("activate", event => {
  event.waitUntil(
    caches.keys().then(keys => Promise.all(keys.filter(k => k !== CACHE).map(k => caches.delete(k))))
  );
  self.clients.claim();
});

function saveCopy(request, response) {
  if (response.ok) {
    const copy = response.clone();
    caches.open(CACHE).then(cache => cache.put(request, copy));
  }
  return response;
}

self.addEventListener("fetch", event => {
  const url = new URL(event.request.url);
  if (event.request.method !== "GET" || url.origin !== location.origin ||
      url.pathname.startsWith("/api/") || url.pathname.startsWith("/admin") || url.pathname === "/ping") {
    return;   // let the browser handle these normally
  }
  if (url.pathname.startsWith("/static/")) {
    // Saved copy first, and refresh it in the background
    event.respondWith(
      caches.match(event.request).then(saved => {
        const fresh = fetch(event.request).then(r => saveCopy(event.request, r)).catch(() => saved);
        return saved || fresh;
      })
    );
    return;
  }
  event.respondWith(
    fetch(event.request)
      .then(response => saveCopy(event.request, response))
      .catch(() => caches.match(event.request))
  );
});
