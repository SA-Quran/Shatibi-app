/* عامل الخدمة: يحفظ نسخة من الصفحة والأيقونات لتفتح بلا إنترنت. البيانات نفسها تحتاج اتصالاً. */
const V = 'shatibi-v1';
self.addEventListener('install', (e) => { self.skipWaiting(); });
self.addEventListener('activate', (e) => { e.waitUntil((async () => { for (const k of await caches.keys()) if (k !== V) await caches.delete(k); await self.clients.claim(); })()); });
self.addEventListener('fetch', (e) => {
  const r = e.request, u = new URL(r.url);
  if (r.method !== 'GET' || u.origin !== location.origin) return;
  e.respondWith((async () => {
    const c = await caches.open(V);
    try { const res = await fetch(r); if (res && res.ok) c.put(r, res.clone()); return res; }
    catch (err) { const m = await c.match(r, { ignoreSearch: true }); if (m) return m; if (r.mode === 'navigate') { const any = await c.match(self.registration.scope); if (any) return any; } throw err; }
  })());
});
