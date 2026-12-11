// Kora247 service worker: OneSignal push + offline pages + unread badge
importScripts("https://cdn.onesignal.com/sdks/web/v16/OneSignalSDK.sw.js");
const C = 'k247-v2';
self.addEventListener('install', e => { self.skipWaiting(); e.waitUntil(caches.open(C).then(c => c.addAll(['/', '/assets/logo-clear.png', '/assets/icon-192.png']))); });
self.addEventListener('activate', e => e.waitUntil(self.clients.claim()));
self.addEventListener('fetch', e => {
  const r = e.request;
  if (r.method !== 'GET' || new URL(r.url).origin !== location.origin) return;
  if (r.mode === 'navigate' || r.url.endsWith('news.json')) {
    e.respondWith(fetch(r, {cache: 'no-store'}).then(res => { const cp = res.clone(); caches.open(C).then(c => c.put(r, cp)); return res; }).catch(() => caches.match(r).then(m => m || caches.match('/'))));
  }
});
async function readList() { const c = await caches.open('k247-state'); const m = await c.match('/__read'); return m ? m.json() : null; }
self.addEventListener('message', async e => {
  if (e.data && e.data.read) { const c = await caches.open('k247-state'); await c.put('/__read', new Response(JSON.stringify(e.data.read))); }
});
async function updateBadge() {
  const read = await readList(); if (!read || !self.navigator.setAppBadge) return;
  const d = await (await fetch('/news.json', {cache: 'no-store'})).json();
  const n = d.ids.filter(i => !read.includes(i)).length;
  n ? self.navigator.setAppBadge(n) : self.navigator.clearAppBadge();
}
self.addEventListener('periodicsync', e => { if (e.tag === 'k247-news') e.waitUntil(updateBadge()); });
self.addEventListener('push', e => e.waitUntil(updateBadge()));
