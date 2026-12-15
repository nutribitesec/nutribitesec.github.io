// Service worker del app del vendedor (solo /vendedor/). Red primero: siempre intenta traer la versión nueva y,
// si no hay internet, abre la última copia guardada de la app. No toca datos de Supabase ni mapas (otros dominios).
const V = 'nb-vendedor-v3';
const BASE = ['./', 'index.html', 'vendedor.js', 'manifest.webmanifest', 'icons/icon-192-v3.png',
  '../assets/theme.css', '../assets/kooky.css', '../assets/common.js', '../assets/data.js', '../assets/login.js', '../assets/config.js',
  '../assets/logo-nutribites.png', '../assets/vendor/leaflet/leaflet.js', '../assets/vendor/leaflet/leaflet.css'];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(V).then(c => Promise.all(BASE.map(u => c.add(u).catch(() => null)))).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== V).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  const r = e.request, u = new URL(r.url);
  if (r.method !== 'GET' || u.origin !== location.origin) return;           // Supabase, mapas y fuentes los maneja el navegador
  e.respondWith(
    fetch(r, { cache: 'no-cache' }).then(res => {
      if (res.ok) { const copia = res.clone(); caches.open(V).then(c => c.put(r, copia)); }
      return res;
    }).catch(() => caches.match(r).then(c => c || (r.mode === 'navigate' ? caches.match('index.html') : Response.error())))
  );
});
