const CACHE_NAME = "artifex-v1";
const APP_FILES = [
  "./",
  "./index.html",
  "./manifest.webmanifest",
  "./Icons/artifix-icon-180.png",
  "./Icons/artifix-icon-192.png",
  "./Icons/artifix-icon-512.png",
  "./Icons/artifix-icon-1024.png",
  "./Pictures%20Vault/The%20Starry%20Night/The%20Starry%20Night.jpeg",
  "./Pictures%20Vault/Mona%20Lisa/Mona%20Lisa.webp",
  "./Pictures%20Vault/Girl%20with%20a%20Pearl%20Earring/Girl%20with%20a%20Pearl%20Earring.webp"
];

self.addEventListener("install", event => {
  event.waitUntil(
    caches.open(CACHE_NAME)
      .then(cache => cache.addAll(APP_FILES))
      .then(() => self.skipWaiting())
  );
});

self.addEventListener("activate", event => {
  event.waitUntil(
    caches.keys()
      .then(keys => Promise.all(
        keys.filter(key => key !== CACHE_NAME)
          .map(key => caches.delete(key))
      ))
      .then(() => self.clients.claim())
  );
});

self.addEventListener("fetch", event => {
  if (event.request.method !== "GET") return;

  event.respondWith(
    caches.match(event.request).then(cached => {
      if (cached) return cached;

      return fetch(event.request).then(response => {
        if (!response || response.status !== 200 || response.type === "opaque") {
          return response;
        }

        const copy = response.clone();
        caches.open(CACHE_NAME).then(cache => cache.put(event.request, copy));
        return response;
      });
    })
  );
});
